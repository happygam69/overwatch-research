#!/usr/bin/env python3
"""Audit the architectural inventory against INVENTORY_PROTOCOL.md.

usage (from work/flood/):
  python scripts/audit_inventory.py          # full audit, human summary
  python scripts/audit_inventory.py --json   # same result as one JSON object
  python scripts/audit_inventory.py --check  # self-test of the audit helpers

Read-only: verifies `inventory.jsonl` + `inventory_state.json` against the
records in `ranges/`, their byte-identical copies in `ranges_groups/`, the
group manifest, `index.json`, and the chunk files. The audit covers:

  * JSONL parsing, closed schema/enums, dense unique ids assigned once per
    contributing group in address order (never reassigned; line number is not
    the id because the file is address-sorted), sorted spans
  * occurrence record/group-copy/chunk existence and group-copy byte identity
  * every occurrence address token traceable to its record (literal, short
    form, or record .text coverage); zone/pass from the record itself
  * entity span = union of occurrence spans; first_pass = min occurrence pass;
    unique canonical names; aliases; resolved acyclic parents
  * state counts (entities/occurrences/kinds/confidence), name_to_id, merge log
  * per-group records, text, chunks, occurrence counts, contributed entities
  * coverage totals, contiguous done-group prefix, next_group
  * `inventory_names.tsv`: header/enums/order/duplicates and exact
    completeness against every record's post-hoc string inventory pool rows;
    state `names_index` metadata counts match the parsed records

Standard library only. Never writes any file. Exit status 0 = audit passed,
1 = audit failed, 2 = usage error.
"""
import bisect
import collections
import glob
import json
import os
import re
import sys
from dataclasses import dataclass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INVENTORY = os.path.join(ROOT, 'inventory.jsonl')
INVENTORY_STATE = os.path.join(ROOT, 'inventory_state.json')
INVENTORY_NAMES = os.path.join(ROOT, 'inventory_names.tsv')
MANIFEST = os.path.join(ROOT, 'ranges_groups', 'manifest.json')
INDEX = os.path.join(ROOT, 'index.json')

KINDS = ('system', 'subsystem', 'component', 'library',
         'implementation_family', 'construct')
CONFIDENCES = ('evidence', 'inference', 'mixed')
STATUSES = ('evidence', 'inference')
NAMES_HEADER = '# addr\tkind\tsection\tname\trecord\tpass'
NAME_SECTIONS = ('decoded', 'annotation', 'unknown')
NAME_KINDS = ('text', 'class', 'field', 'owner', 'enumtype', 'enumval',
              'other')
POST_HOC_HEADING = '## Post-hoc string inventory'
EM = '\u2014'
NAME_POOL_SECTIONS = (
    ('Pool pages ' + EM + ' decoded text', 'decoded'),
    ('Pool pages ' + EM + ' owner/field annotations', 'annotation'),
    ('Pool pages ' + EM + ' `Unknown`', 'unknown'),
)
NAME_TEXT_RE = re.compile(r'^(0x[0-9A-Fa-f]+)\s+"(.*)"\s*$')
NAME_ANNOT_RE = re.compile(r'^(0x[0-9A-Fa-f]+)\s+([a-z]+)\s+(.+?)\s*$')
NAME_NO_ANNOT_RE = re.compile(r'^(0x[0-9A-Fa-f]+)\s+\(no annotation\)\s*$')
NAMES_ADDR_RE = re.compile(r'^0x[0-9a-f]+$')
TOP_REQUIRED = ('id', 'name', 'kind', 'aliases', 'summary', 'confidence',
                'address_span', 'first_pass', 'occurrences')
TOP_ALLOWED = frozenset(TOP_REQUIRED + ('parent',))
OCC_REQUIRED = ('pass', 'record', 'group_copy', 'zone', 'address_span',
                'chunks', 'note', 'status')
OCC_ALLOWED = frozenset(OCC_REQUIRED)

ID_RE = re.compile(r'^INV-\d{4}$')
ENTITY_ADDR_RE = re.compile(r'^0x[0-9a-f]+(?:x+)?$')
RECORD_FILE_RE = re.compile(r'^0x([0-9a-f]+)-0x([0-9a-f]+)\.md$')
CHUNK_NAME_RE = re.compile(r'^chunk_\d{4}\.txt$')
OCC_TOKEN = r'(?:0[xX][0-9a-fA-F]+(?:[xX]+)?|[0-9a-fA-F]{4,16})'
OCC_SEP = r'(?:\s*(?:–|—|−|-|\.\.|to)\s*)'
OCC_SPAN_RE = re.compile(r'^\s*(' + OCC_TOKEN + r')' + OCC_SEP +
                         r'(' + OCC_TOKEN + r')\s*$')
OCC_SINGLE_RE = re.compile(r'^\s*(' + OCC_TOKEN + r')\s*$')
HEX_WORD_RE = re.compile(r'(?<![0-9a-f])([0-9a-f]{5,16})(?![0-9a-f])')


def is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


class Audit:
    """Collect unique, ordered errors."""

    def __init__(self):
        self.errors = []
        self._seen = set()

    def error(self, message):
        if message not in self._seen:
            self._seen.add(message)
            self.errors.append(message)


@dataclass(frozen=True)
class TokenSpan:
    raw: str
    kind: str                 # full | band | short
    lo: int
    hi: int
    sort_key: int


@dataclass(frozen=True)
class RecordInfo:
    rel: str
    name: str
    path: str
    lo: int
    hi: int
    group: object             # str or None
    data: bytes
    text: str
    text_lower: str
    hex_words: tuple
    pass_no: object           # int or None


@dataclass(frozen=True)
class ChunkInfo:
    name: str
    number: int
    lo: int
    hi: int
    path: str


def safe_rel_path(root, rel):
    """Resolve a repo-relative POSIX path, refusing escape attempts."""
    if not isinstance(rel, str) or not rel or '\\' in rel or ':' in rel:
        return None
    if rel.startswith('/'):
        return None
    parts = rel.split('/')
    if any(p in ('', '.', '..') for p in parts):
        return None
    return os.path.join(root, *parts)


def read_json(path, audit, label):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError) as exc:
        audit.error('%s: cannot read JSON: %s' % (label, exc))
        return None


def hex_literal(needle_lower, text_lower):
    """True when the hex string occurs as a hex-delimited token."""
    if not needle_lower:
        return False
    pat = r'(?<![0-9a-f])' + re.escape(needle_lower) + r'(?![0-9a-f])'
    return re.search(pat, text_lower) is not None


def is_hex_traceable(raw, rec):
    """Whether any part of a token is literally present in the record."""
    low = raw.lower()
    body = low[2:] if low.startswith('0x') else low
    prefix = re.match(r'[0-9a-f]+', body)
    if not prefix:
        return False
    pref = prefix.group(0)
    if hex_literal(low, rec.text_lower):
        return True
    if hex_literal(pref, rec.text_lower):
        return True
    return False


def modular_candidate(body, lo, hi):
    """Smallest x in [lo, hi] whose hex representation ends with body."""
    if not body:
        return None
    size = 1 << (4 * len(body))
    base = int(body, 16)
    x = lo + ((base - lo) % size)
    return x if x <= hi else None


def suffix_candidates(body, rec):
    """Record address literals inside coverage whose hex ends with body."""
    if len(body) < 4:
        return []
    out = set()
    for word in rec.hex_words:
        if len(word) > len(body) and word.endswith(body):
            value = int(word, 16)
            if rec.lo <= value <= rec.hi:
                out.add(value)
    return sorted(out)


def resolve_occurrence_token(raw, rec, role):
    """Resolve one occurrence address token against the cited record.

    Returns (TokenSpan, None) or (None, reason). `role` is 'start' or 'end'
    and only disambiguates multiple suffix matches of a short form.
    """
    low = raw.lower()
    is_prefixed = low.startswith('0x')
    body = low[2:] if is_prefixed else low
    pm = re.match(r'[0-9a-f]+', body)
    if not pm:
        return None, 'is not a hex address token'
    prefix = pm.group(0)
    wild = len(body) - len(prefix)
    text_lower = rec.text_lower

    if is_prefixed and wild:
        # Band form 0x143b77xx: interval is the byte slot, sort key is the
        # prefix before the first non-hex char (as the protocol specifies).
        value = int(prefix, 16)
        lo = value << (4 * wild)
        hi = lo + (1 << (4 * wild)) - 1
        ok = (hex_literal(low, text_lower) or
              hex_literal('0x' + prefix, text_lower) or
              hex_literal(prefix, text_lower) or
              (lo <= rec.hi and hi >= rec.lo))
        if not ok:
            return None, ('is outside record .text 0x%x-0x%x and the band '
                          'does not occur literally in the record'
                          % (rec.lo, rec.hi))
        return TokenSpan(raw, 'band', lo, hi, value), None

    if is_prefixed:
        value = int(prefix, 16)
        if hex_literal(low, text_lower) or hex_literal(prefix, text_lower):
            return TokenSpan(raw, 'full', value, value, value), None
        if rec.lo <= value <= rec.hi:
            return TokenSpan(raw, 'full', value, value, value), None
        # Tolerate an explicitly 0x-prefixed abbreviated short form too.
        candidates = suffix_candidates(prefix, rec)
        chosen = None
        if candidates:
            chosen = candidates[0] if role == 'start' else candidates[-1]
        else:
            chosen = modular_candidate(prefix, rec.lo, rec.hi)
        if chosen is not None:
            return TokenSpan(raw, 'short', chosen, chosen, chosen), None
        return None, ('is neither literal in the record, an abbreviated '
                      'short form of a record address, nor inside record '
                      '.text 0x%x-0x%x' % (rec.lo, rec.hi))

    # Bare hex token: 11ef90 (abbreviated short form) or a bare full address.
    value = int(prefix, 16)
    literal_ok = hex_literal(body, text_lower) or (
        len(prefix) >= 9 and rec.lo <= value <= rec.hi)
    if len(prefix) >= 9 and rec.lo <= value <= rec.hi:
        return TokenSpan(raw, 'short', value, value, value), None

    candidates = suffix_candidates(prefix, rec)
    if not candidates and hex_literal(body, text_lower):
        # A literal short token can point at any matching address in coverage.
        mod = modular_candidate(prefix, rec.lo, rec.hi)
        if mod is not None:
            candidates = [mod]
    if candidates:
        chosen = candidates[0] if role == 'start' else candidates[-1]
        if literal_ok or rec.lo <= chosen <= rec.hi:
            return TokenSpan(raw, 'short', chosen, chosen, value), None
    if literal_ok:
        # Literal but no way to expand it inside coverage: keep the raw value
        # for traceability; union checks still use it only if spans agree.
        return TokenSpan(raw, 'short', value, value, value), None
    mod = modular_candidate(prefix, rec.lo, rec.hi)
    if mod is not None:
        return TokenSpan(raw, 'short', mod, mod, value), None
    return None, ('is neither literal in the record, an abbreviated short '
                  'form of a record address, nor inside record .text '
                  '0x%x-0x%x' % (rec.lo, rec.hi))


def split_occurrence_span(raw):
    """Return (first_token, second_token) or None for a malformed span."""
    if not isinstance(raw, str):
        return None
    m = OCC_SPAN_RE.match(raw)
    if m:
        return m.group(1), m.group(2)
    m = OCC_SINGLE_RE.match(raw)
    if m:
        return m.group(1), m.group(1)
    return None


def parse_entity_addr(raw):
    """Parse a canonical lowercase entity-level span endpoint."""
    if not isinstance(raw, str) or not ENTITY_ADDR_RE.match(raw):
        return None
    body = raw[2:]
    m = re.match(r'([0-9a-f]+)(x*)$', body)
    if not m:
        return None
    prefix, wild = m.group(1), len(m.group(2))
    value = int(prefix, 16)
    if wild:
        lo = value << (4 * wild)
        hi = lo + (1 << (4 * wild)) - 1
        return TokenSpan(raw, 'band', lo, hi, value)
    return TokenSpan(raw, 'full', value, value, value)


# ---------------------------------------------------------------------------
# Shared repository context
# ---------------------------------------------------------------------------

class AuditContext:
    def __init__(self, root, audit):
        self.root = root
        self.audit = audit
        self.manifest_groups = {}     # group name -> info (manifest order)
        self.manifest_names = []
        self.record_group = {}        # ranges/... -> group name
        self.ordered_records = []     # ranges/... in address/manifest order
        self.manifest_loaded = False
        self.record_cache = {}
        self.copy_cache = {}
        self.chunk_by_name = {}
        self.chunk_firsts = []
        self.chunk_ends = []
        self.chunk_names_sorted = []
        self.chunk_file_cache = {}
        self.pass_map = {}

    # -- manifest / group copies -------------------------------------------
    def load_manifest(self):
        data = read_json(os.path.join(self.root, 'ranges_groups',
                                      'manifest.json'),
                         self.audit, 'ranges_groups/manifest.json')
        if not isinstance(data, dict):
            return
        groups = data.get('groups')
        if not isinstance(groups, list):
            self.audit.error('ranges_groups/manifest.json: groups is not a list')
            return
        self.manifest_loaded = True
        seen_files = set()
        for gi, group in enumerate(groups, 1):
            if not isinstance(group, dict):
                self.audit.error('ranges_groups/manifest.json: group entry %d '
                                 'is not an object' % gi)
                continue
            name = group.get('name')
            files = group.get('files')
            if not isinstance(name, str) or not name:
                self.audit.error('ranges_groups/manifest.json: group entry %d '
                                 'has no name' % gi)
                continue
            if name in self.manifest_groups:
                self.audit.error('ranges_groups/manifest.json: duplicate group '
                                 'name %r' % name)
                continue
            if not isinstance(files, list) or not files:
                self.audit.error('ranges_groups/manifest.json: group %s has no '
                                 'files list' % name)
                continue
            bad = [f for f in files if not isinstance(f, str) or
                   not RECORD_FILE_RE.match(f) or '/' in f or '\\' in f]
            if bad:
                self.audit.error('ranges_groups/manifest.json: group %s has '
                                 'malformed file name(s)' % name)
                continue
            if group.get('file_count') is not None and \
                    group.get('file_count') != len(files):
                self.audit.error('ranges_groups/manifest.json: group %s '
                                 'file_count != len(files)' % name)
            if group.get('first_file') is not None and \
                    group.get('first_file') != files[0]:
                self.audit.error('ranges_groups/manifest.json: group %s '
                                 'first_file mismatch' % name)
            if group.get('last_file') is not None and \
                    group.get('last_file') != files[-1]:
                self.audit.error('ranges_groups/manifest.json: group %s '
                                 'last_file mismatch' % name)
            recs = []
            starts = []
            ends = []
            for fname in files:
                m = RECORD_FILE_RE.match(fname)
                lo, hi = int(m.group(1), 16), int(m.group(2), 16)
                if lo > hi:
                    self.audit.error('ranges_groups/manifest.json: group %s '
                                     'file %s has start > end' % (name, fname))
                if fname in seen_files:
                    self.audit.error('ranges_groups/manifest.json: duplicate '
                                     'record %s across groups' % fname)
                    continue
                seen_files.add(fname)
                rel = 'ranges/' + fname
                self.record_group[rel] = name
                recs.append(rel)
                starts.append(lo)
                ends.append(hi)
            if not recs:
                continue
            self.manifest_groups[name] = {
                'files': files,
                'records': recs,
                'start': min(starts),
                'end': max(ends),
            }
            self.manifest_names.append(name)
        self.ordered_records = sorted(
            self.record_group, key=lambda rel: self.record_group_lo(rel, seen_files))
        expected_total = data.get('file_count')
        if expected_total is not None and expected_total != len(self.record_group):
            self.audit.error('ranges_groups/manifest.json: file_count %r != %d '
                             'listed records' % (expected_total,
                                                len(self.record_group)))
        if data.get('group_count') is not None and \
                data.get('group_count') != len(self.manifest_groups):
            self.audit.error('ranges_groups/manifest.json: group_count %r != %d '
                             'groups' % (data.get('group_count'),
                                         len(self.manifest_groups)))
        actual = set(os.path.basename(p) for p in
                     glob.glob(os.path.join(self.root, 'ranges', '*.md')))
        listed = set(os.path.basename(rel) for rel in self.record_group)
        missing = sorted(listed - actual)
        extra = sorted(actual - listed)
        if missing:
            self.audit.error('ranges_groups/manifest.json: listed record(s) '
                             'missing in ranges/: %s' % ', '.join(missing[:5]))
        if extra:
            self.audit.error('ranges_groups/manifest.json: ranges/ has '
                             'unlisted record(s): %s' % ', '.join(extra[:5]))
        for rel in self.record_group:
            group = self.record_group[rel]
            copy_rel = 'ranges_groups/%s/%s' % (group, os.path.basename(rel))
            copy_path = safe_rel_path(self.root, copy_rel)
            if copy_path is None or not os.path.isfile(copy_path):
                self.audit.error('group_copy missing: %s' % copy_rel)
        self.build_pass_map()

    def record_group_lo(self, rel, _seen_files):
        m = RECORD_FILE_RE.match(os.path.basename(rel))
        return int(m.group(1), 16) if m else 0

    # -- pass numbers from record headings ---------------------------------
    def build_pass_map(self):
        ordered = self.ordered_records
        direct = []
        for rel in ordered:
            path = safe_rel_path(self.root, rel)
            heading = ''
            try:
                with open(path, encoding='utf-8', errors='replace') as f:
                    heading = f.readline()
            except OSError:
                pass
            m = re.search(r'\bPass\s+(\d+)\b', heading, re.I)
            direct.append(int(m.group(1)) if m else None)
        inferred = infer_missing_passes(direct)
        self.pass_map = dict(zip(ordered, inferred))

    # -- index.json chunks --------------------------------------------------
    def load_chunks(self):
        data = read_json(os.path.join(self.root, 'index.json'),
                         self.audit, 'index.json')
        if not isinstance(data, dict):
            return
        chunks = data.get('chunks')
        if not isinstance(chunks, list):
            self.audit.error('index.json: chunks is not a list')
            return
        infos = []
        for pos, entry in enumerate(chunks):
            if not isinstance(entry, dict):
                self.audit.error('index.json: chunk entry %d is not an object'
                                 % pos)
                continue
            number = entry.get('chunk', pos)
            if not is_int(number) or number < 0:
                self.audit.error('index.json: chunk entry %d has bad chunk id'
                                 % pos)
                continue
            name = 'chunk_%04d.txt' % number
            first = str(entry.get('first', ''))
            last = str(entry.get('last', ''))
            m1 = re.search(r'([0-9a-fA-F]{16})_', first)
            m2 = re.search(r'([0-9a-fA-F]{16})_', last)
            if not m1 or not m2:
                self.audit.error('index.json: chunk %s lacks first/last '
                                 'address' % name)
                continue
            lo, hi = int(m1.group(1), 16), int(m2.group(1), 16)
            path = entry.get('path')
            if not isinstance(path, str) or not path:
                path = 'chunks/' + name
            info = ChunkInfo(name, number, lo, hi, path)
            self.chunk_by_name[name] = info
            infos.append(info)
        infos.sort(key=lambda c: (c.lo, c.number))
        self.chunk_firsts = [c.lo for c in infos]
        self.chunk_ends = [c.hi for c in infos]
        self.chunk_names_sorted = [c.name for c in infos]

    def chunk_at(self, addr):
        if not self.chunk_firsts:
            return None
        i = bisect.bisect_right(self.chunk_firsts, addr) - 1
        if i >= 0 and addr <= self.chunk_ends[i]:
            return self.chunk_names_sorted[i]
        return None

    def chunk_status(self, name):
        info = self.chunk_by_name.get(name)
        if info is None:
            return False, 'does not exist in index.json'
        if name not in self.chunk_file_cache:
            path = safe_rel_path(self.root, info.path)
            self.chunk_file_cache[name] = bool(path and os.path.isfile(path))
        if not self.chunk_file_cache[name]:
            return False, 'file %s does not exist on disk' % info.path
        return True, ''

    # -- records and group copies -----------------------------------------
    def load_record(self, rel):
        if rel in self.record_cache:
            return self.record_cache[rel]
        info = self._load_record(rel)
        self.record_cache[rel] = info
        return info

    def _load_record(self, rel):
        if not isinstance(rel, str) or not rel:
            self.audit.error('record path must be a non-empty string')
            return None
        path = safe_rel_path(self.root, rel)
        if path is None:
            self.audit.error('record path is not a safe repo-relative POSIX '
                             'path: %r' % rel)
            return None
        if not os.path.isfile(path):
            self.audit.error('record missing: %s' % rel)
            return None
        name = os.path.basename(rel)
        m = RECORD_FILE_RE.match(name)
        if not m:
            self.audit.error('record file name is not 0x<first>-0x<last>.md: '
                             '%s' % rel)
            return None
        lo, hi = int(m.group(1), 16), int(m.group(2), 16)
        try:
            with open(path, 'rb') as f:
                data = f.read()
            text = data.decode('utf-8')
        except (OSError, UnicodeDecodeError) as exc:
            self.audit.error('record %s cannot be read as UTF-8: %s'
                             % (rel, exc))
            return None
        lower = text.lower()
        return RecordInfo(
            rel=rel, name=name, path=path, lo=lo, hi=hi,
            group=self.record_group.get(rel), data=data, text=text,
            text_lower=lower, hex_words=tuple(HEX_WORD_RE.findall(lower)),
            pass_no=self.pass_map.get(rel))

    def expected_copy_rel(self, rec_rel):
        group = self.record_group.get(rec_rel)
        if not group:
            return None
        return 'ranges_groups/%s/%s' % (group, os.path.basename(rec_rel))

    def verify_group_copy(self, rec_rel, expected_rel, provided_rel=None,
                          tag=''):
        if provided_rel is not None:
            if not isinstance(provided_rel, str) or not provided_rel:
                self.audit.error('%s: group_copy must be a non-empty string'
                                 % tag)
                provided_rel = None
            elif expected_rel is not None and provided_rel != expected_rel:
                self.audit.error('%s: group_copy %r != expected %r'
                                 % (tag, provided_rel, expected_rel))
        if expected_rel is None:
            return
        if expected_rel in self.copy_cache:
            return
        copy_path = safe_rel_path(self.root, expected_rel)
        if copy_path is None:
            self.audit.error('group_copy path is not safe: %r' % expected_rel)
            self.copy_cache[expected_rel] = False
            return
        if not os.path.isfile(copy_path):
            self.audit.error('group_copy missing: %s' % expected_rel)
            self.copy_cache[expected_rel] = False
            return
        rec = self.load_record(rec_rel) if rec_rel else None
        if rec is None:
            self.copy_cache[expected_rel] = False
            return
        try:
            with open(copy_path, 'rb') as f:
                copy_data = f.read()
        except OSError as exc:
            self.audit.error('group_copy %s cannot be read: %s'
                             % (expected_rel, exc))
            self.copy_cache[expected_rel] = False
            return
        if copy_data != rec.data:
            self.audit.error('group_copy is not byte-identical to %s: %s'
                             % (rec_rel, expected_rel))
            self.copy_cache[expected_rel] = False
            return
        self.copy_cache[expected_rel] = True


def infer_missing_passes(direct):
    """Fill heading-less records from their neighbours when unambiguous.

    The historical consolidated pass (heading '# Consolidated pass' with no
    number) sits between pass 2 and pass 4, so it resolves to pass 3. A run of
    k heading-less records between passes a and b resolves only if b == a+k+1.
    """
    result = list(direct)
    i = 0
    n = len(direct)
    while i < n:
        if direct[i] is not None:
            i += 1
            continue
        j = i
        while j < n and direct[j] is None:
            j += 1
        run = j - i
        prev = direct[i - 1] if i > 0 else None
        nxt = direct[j] if j < n else None
        if prev is not None and nxt is not None:
            if nxt - prev == run + 1:
                for k in range(run):
                    result[i + k] = prev + k + 1
        elif prev is None and nxt is not None:
            if nxt == run + 1:
                for k in range(run):
                    result[i + k] = k + 1
        elif prev is not None and nxt is None:
            for k in range(run):
                result[i + k] = prev + k + 1
        elif prev is None and nxt is None:
            for k in range(run):
                result[i + k] = k + 1
        i = j
    return result


# ---------------------------------------------------------------------------
# Names index (inventory_names.tsv) validation
# ---------------------------------------------------------------------------

def tsv_unescape(value):
    """Decode TSV field escaping used by inventory_names.tsv / strindex.py."""
    out = []
    i = 0
    simple = {'t': '\t', 'n': '\n', 'r': '\r', '\\': '\\'}
    while i < len(value):
        ch = value[i]
        if ch != '\\':
            out.append(ch)
            i += 1
            continue
        i += 1
        if i >= len(value):
            out.append('\\')
            break
        nxt = value[i]
        if nxt in simple:
            out.append(simple[nxt])
            i += 1
        elif nxt == 'x' and i + 2 < len(value):
            try:
                out.append(chr(int(value[i + 1:i + 3], 16)))
                i += 3
            except ValueError:
                out.append('x')
                i += 1
        else:
            out.append(nxt)
            i += 1
    return ''.join(out)


def expected_names_for_record(audit, rec):
    """Parse named pool rows from rec's post-hoc string inventory.

    Returns (covered, rows) with rows as
    (addr_int, addr, kind, section, name, record_rel, pass_no).
    """
    text = rec.text
    idx = text.find(POST_HOC_HEADING)
    if idx < 0:
        return False, []
    region = text[idx:]
    nl = region.find('\n')
    if nl >= 0:
        region = region[nl + 1:]
    m = re.search(r'(?m)^## ', region)
    if m:
        region = region[:m.start()]
    headings = list(re.finditer(r'(?m)^### (.+?) \((\d+)\)[ \t]*$',
                                region))
    rows = []
    for hi, hm in enumerate(headings):
        heading, count = hm.group(1), int(hm.group(2))
        section = None
        for prefix, sec in NAME_POOL_SECTIONS:
            if heading.startswith(prefix):
                section = sec
                break
        if section is None:
            continue
        end = headings[hi + 1].start() if hi + 1 < len(headings) \
            else len(region)
        body = region[hm.end():end]
        cm = re.search(r'(?m)^```[ \t]*\n(.*?)^```[ \t]*$', body, re.S)
        lines = [] if not cm else [
            line.strip() for line in cm.group(1).splitlines()
            if line.strip()]
        if len(lines) != count:
            audit.error('%s: post-hoc section %r advertises %d rows, parsed %d'
                        % (rec.rel, heading, count, len(lines)))
        for line in lines:
            if section == 'decoded':
                tm = NAME_TEXT_RE.match(line)
                if not tm:
                    audit.error('%s: malformed post-hoc decoded row %r'
                                % (rec.rel, line))
                    continue
                addr_int = int(tm.group(1), 16)
                kind, name = 'text', tm.group(2)
            else:
                nm = NAME_NO_ANNOT_RE.match(line)
                if nm:
                    if section == 'unknown':
                        continue
                    audit.error('%s: unexpected unnamed row in %r'
                                % (rec.rel, heading))
                    continue
                rm = NAME_ANNOT_RE.match(line)
                if not rm:
                    audit.error('%s: malformed post-hoc annotation row %r'
                                % (rec.rel, line))
                    continue
                addr_int = int(rm.group(1), 16)
                kind, name = rm.group(2), rm.group(3)
                if kind not in NAME_KINDS or kind == 'text':
                    audit.error('%s: post-hoc annotation kind %r outside '
                                'vocabulary' % (rec.rel, kind))
                    continue
            if not name:
                audit.error('%s: empty post-hoc name row' % rec.rel)
                continue
            addr = '0x%x' % addr_int
            rows.append((addr_int, addr, kind, section, name, rec.rel,
                         rec.pass_no))
    return True, rows


def audit_names(audit, ctx):
    """Validate inventory_names.tsv against all records' post-hoc sections."""
    expected = []
    covered = 0
    for rel in ctx.ordered_records:
        rec = ctx.load_record(rel)
        if rec is None:
            continue
        is_covered, rows = expected_names_for_record(audit, rec)
        if is_covered:
            covered += 1
            expected.extend(rows)
    stats = {
        'records': covered,
        'rows': len(expected),
        'by_section': dict(sorted(collections.Counter(
            r[3] for r in expected).items())),
        'by_kind': dict(sorted(collections.Counter(
            r[2] for r in expected).items())),
    }

    actual = []
    try:
        with open(INVENTORY_NAMES, encoding='utf-8') as fh:
            lines = fh.read().splitlines()
    except OSError as exc:
        audit.error('inventory_names.tsv: cannot read: %s' % exc)
        return stats
    if not lines:
        audit.error('inventory_names.tsv: empty file')
        return stats
    if lines[0] != NAMES_HEADER:
        audit.error('inventory_names.tsv: header is %r, expected %r'
                    % (lines[0], NAMES_HEADER))
    for lineno, line in enumerate(lines[1:], 2):
        if not line.strip():
            audit.error('inventory_names.tsv line %d: blank line' % lineno)
            continue
        parts = line.split('\t')
        if len(parts) != 6:
            audit.error('inventory_names.tsv line %d: expected 6 tab fields '
                        '(got %d)' % (lineno, len(parts)))
            continue
        addr, kind, section, raw_name, rel, pass_text = parts
        row_ok = True
        if not NAMES_ADDR_RE.match(addr):
            audit.error('inventory_names.tsv line %d: addr %r is not '
                        'canonical lowercase 0x hex' % (lineno, addr))
            row_ok = False
            addr_int = 0
        else:
            addr_int = int(addr, 16)
            if '0x%x' % addr_int != addr:
                audit.error('inventory_names.tsv line %d: non-canonical '
                            'addr %r' % (lineno, addr))
                row_ok = False
        if kind not in NAME_KINDS:
            audit.error('inventory_names.tsv line %d: kind %r outside '
                        'vocabulary' % (lineno, kind))
            row_ok = False
        if section not in NAME_SECTIONS:
            audit.error('inventory_names.tsv line %d: section %r outside '
                        'vocabulary' % (lineno, section))
            row_ok = False
        elif section == 'decoded' and kind != 'text':
            audit.error('inventory_names.tsv line %d: decoded rows must use '
                        'kind text' % lineno)
            row_ok = False
        elif section != 'decoded' and kind == 'text':
            audit.error('inventory_names.tsv line %d: annotation/unknown rows '
                        'cannot use kind text' % lineno)
            row_ok = False
        name = tsv_unescape(raw_name)
        if not name:
            audit.error('inventory_names.tsv line %d: empty name' % lineno)
            row_ok = False
        if not isinstance(rel, str) or rel not in ctx.record_group:
            audit.error('inventory_names.tsv line %d: record %r is not a '
                        'manifest record' % (lineno, rel))
            row_ok = False
            expected_pass = None
        else:
            expected_pass = ctx.pass_map.get(rel)
        try:
            pass_no = int(pass_text)
        except ValueError:
            audit.error('inventory_names.tsv line %d: pass %r is not an int'
                        % (lineno, pass_text))
            row_ok = False
            pass_no = None
        if expected_pass is not None and pass_no is not None and \
                pass_no != expected_pass:
            audit.error('inventory_names.tsv line %d: pass %d != record pass '
                        '%d for %s' % (lineno, pass_no, expected_pass, rel))
            row_ok = False
        if row_ok:
            actual.append((addr_int, addr, kind, section, name, rel, pass_no))

    sort_key = lambda r: (r[0], r[5], r[3], r[2], r[4])
    prev_key = None
    for r in actual:
        key = sort_key(r)
        if prev_key is not None:
            if key == prev_key:
                audit.error('inventory_names.tsv: duplicate row for %s in %s'
                            % (r[1], r[5]))
            elif key < prev_key:
                audit.error('inventory_names.tsv: rows out of order at %s '
                            '(%s)' % (r[1], r[5]))
        prev_key = key

    exp_counter = collections.Counter(expected)
    act_counter = collections.Counter(actual)
    missing = exp_counter - act_counter
    extra = act_counter - exp_counter
    if missing:
        sample = next(iter(missing))
        audit.error('inventory_names.tsv: %d missing row(s) vs records, e.g. '
                    '%s %s %s %r (%s)'
                    % (sum(missing.values()), sample[1], sample[2],
                       sample[3], sample[4], sample[5]))
    if extra:
        sample = next(iter(extra))
        audit.error('inventory_names.tsv: %d unexpected row(s), e.g. '
                    '%s %s %s %r (%s)'
                    % (sum(extra.values()), sample[1], sample[2],
                       sample[3], sample[4], sample[5]))
    if not missing and not extra and len(lines) - 1 != len(actual):
        audit.error('inventory_names.tsv: %d data line(s), %d parsed rows'
                    % (len(lines) - 1, len(actual)))
    return stats


# ---------------------------------------------------------------------------
# Entity validation
# ---------------------------------------------------------------------------

def audit_id_assignment(audit, ctx, entities):
    """Check ids were allocated in address order per first-contributing group.

    inventory.jsonl is address-sorted, while ids are assigned once at first
    merge and never reassigned.  A later group's entities can therefore sit
    before an earlier group's out-of-group anchor in file order, so line number
    is not an id invariant.  The invariant that survives both rules: ids form a
    dense 1..N sequence, and within each contributing group (in manifest order)
    new entities take the next free numbers in address order.
    """
    if not ctx.manifest_loaded or not ctx.manifest_names:
        return
    if len({e.get('id') for e in entities}) != len(entities):
        return  # duplicate ids already reported
    manifest_index = {name: i for i, name in enumerate(ctx.manifest_names)}
    members_by_group = collections.defaultdict(list)
    for e in entities:
        if not isinstance(e.get('id'), str) or not ID_RE.match(e['id']):
            return  # malformed ids already reported; avoid cascades
        idxs = []
        for oi in e['occ_infos']:
            rec = oi['record']
            grp = ctx.record_group.get(rec) if isinstance(rec, str) else None
            if grp in manifest_index:
                idxs.append(manifest_index[grp])
        if not idxs or e.get('start_key') is None:
            return  # unattributed/malformed occurrence already reported
        gname = ctx.manifest_names[min(idxs)]
        members_by_group[gname].append(
            (e['start_key'], e['line_no'], e['id'], e.get('name')))
    next_num = 1
    for gname in ctx.manifest_names:
        members = members_by_group.get(gname)
        if not members:
            continue
        for _start, line_no, rid, name in sorted(
                members, key=lambda m: (m[0], m[1])):
            expected = 'INV-%04d' % next_num
            if rid != expected:
                audit.error('%s (%r, inventory line %d): id %r != expected %r '
                            'for its address-order slot within %s (ids are '
                            'assigned once at first merge and never reassigned; '
                            'file order is address-sorted, so line number is '
                            'not the id)'
                            % (rid, name, line_no, rid, expected, gname))
            next_num += 1


def audit_entities(audit, ctx, raw_rows):
    entities = []
    seen_names = set()
    seen_ids = set()
    id_numbers = []
    all_ids_valid = True
    prev_sort = None

    for line_no, row in enumerate(raw_rows, 1):
        if not isinstance(row, dict):
            audit.error('inventory.jsonl entry %d: not a JSON object' % line_no)
            continue
        rid = row.get('id')
        tag = rid if isinstance(rid, str) and rid else 'entry %d' % line_no

        missing = sorted(set(TOP_REQUIRED) - set(row))
        if missing:
            audit.error('%s: missing required key(s): %s'
                        % (tag, ', '.join(missing)))
        extra = sorted(set(row) - TOP_ALLOWED)
        if extra:
            audit.error('%s: unexpected key(s): %s'
                        % (tag, ', '.join(extra)))

        if not isinstance(rid, str) or not ID_RE.match(rid):
            audit.error('%s: id must match INV-NNNN (got %r)' % (tag, rid))
            all_ids_valid = False
        elif rid in seen_ids:
            audit.error('%s: duplicate id %r' % (tag, rid))
            all_ids_valid = False
        else:
            seen_ids.add(rid)
            id_numbers.append(int(rid[4:]))

        name = row.get('name')
        if not isinstance(name, str) or not name.strip():
            audit.error('%s: name must be a non-empty string' % tag)
            name = None
        elif name in seen_names:
            audit.error('%s: duplicate canonical name %r' % (tag, name))
        else:
            seen_names.add(name)

        kind = row.get('kind')
        if kind not in KINDS:
            audit.error('%s: kind %r is outside the closed vocabulary' %
                        (tag, kind))
        confidence = row.get('confidence')
        if confidence not in CONFIDENCES:
            audit.error('%s: confidence %r is not evidence|inference|mixed' %
                        (tag, confidence))

        summary = row.get('summary')
        if not isinstance(summary, str) or not summary.strip():
            audit.error('%s: summary must be a non-empty string' % tag)

        aliases = row.get('aliases')
        alias_list = []
        if not isinstance(aliases, list):
            audit.error('%s: aliases must be a list' % tag)
        else:
            bad_alias = False
            for a in aliases:
                if not isinstance(a, str) or not a.strip():
                    bad_alias = True
                else:
                    alias_list.append(a)
            if bad_alias:
                audit.error('%s: aliases must contain non-empty strings' % tag)
            if len(set(alias_list)) != len(alias_list):
                audit.error('%s: duplicate alias' % tag)
            if name is not None and name in alias_list:
                audit.error('%s: canonical name repeated in aliases' % tag)

        # Entity level address span.
        span = row.get('address_span')
        start_span = end_span = None
        if not isinstance(span, dict):
            audit.error('%s: address_span must be an object' % tag)
        else:
            extra_span = sorted(set(span) - {'start', 'end'})
            if extra_span:
                audit.error('%s: address_span has unexpected key(s): %s'
                            % (tag, ', '.join(extra_span)))
            if 'start' not in span or 'end' not in span:
                audit.error('%s: address_span must have start and end' % tag)
            else:
                start_span = parse_entity_addr(span.get('start'))
                end_span = parse_entity_addr(span.get('end'))
                if start_span is None:
                    audit.error('%s: address_span.start must be canonical '
                                'lowercase 0x hex (got %r)'
                                % (tag, span.get('start')))
                if end_span is None:
                    audit.error('%s: address_span.end must be canonical '
                                'lowercase 0x hex (got %r)'
                                % (tag, span.get('end')))
                if start_span and end_span:
                    if start_span.lo > end_span.hi:
                        audit.error('%s: address_span start > end' % tag)
                    if prev_sort is not None and start_span.sort_key < prev_sort:
                        audit.error('%s: inventory is not address-sorted '
                                    '(start key 0x%x < previous 0x%x)'
                                    % (tag, start_span.sort_key, prev_sort))
                    prev_sort = start_span.sort_key

        first_pass = row.get('first_pass')
        if not is_int(first_pass) or first_pass < 1:
            audit.error('%s: first_pass must be a positive integer' % tag)
            first_pass = None

        occurrences = row.get('occurrences')
        occ_infos = []
        occs_well_formed = isinstance(occurrences, list) and bool(occurrences)
        if not isinstance(occurrences, list) or not occurrences:
            audit.error('%s: occurrences must be a non-empty list' % tag)
            occurrences = []

        all_spans_ok = occs_well_formed
        for oi, occ in enumerate(occurrences, 1):
            otag = '%s occurrence %d' % (tag, oi)
            if not isinstance(occ, dict):
                audit.error('%s: occurrence is not an object' % otag)
                all_spans_ok = False
                continue
            missing_o = sorted(set(OCC_REQUIRED) - set(occ))
            if missing_o:
                audit.error('%s: missing required key(s): %s'
                            % (otag, ', '.join(missing_o)))
            extra_o = sorted(set(occ) - OCC_ALLOWED)
            if extra_o:
                audit.error('%s: unexpected key(s): %s'
                            % (otag, ', '.join(extra_o)))

            opass = occ.get('pass')
            if not is_int(opass) or opass < 1:
                audit.error('%s: pass must be a positive integer' % otag)
                opass = None
            ostatus = occ.get('status')
            if ostatus not in STATUSES:
                audit.error('%s: status %r is not evidence|inference'
                            % (otag, ostatus))
            note = occ.get('note')
            if not isinstance(note, str) or not note.strip():
                audit.error('%s: note must be a non-empty string' % otag)

            rec_rel = occ.get('record')
            rec = None
            if not isinstance(rec_rel, str) or not rec_rel:
                audit.error('%s: record must be a non-empty string' % otag)
                rec_rel = None
            else:
                if ctx.manifest_loaded and rec_rel not in ctx.record_group:
                    audit.error('%s: record %r is not listed in '
                                'ranges_groups/manifest.json'
                                % (otag, rec_rel))
                rec = ctx.load_record(rec_rel)
                if rec is not None and rec.pass_no is None:
                    audit.error('%s: cannot determine pass from record '
                                'heading for %s' % (otag, rec_rel))
                if rec is not None and opass is not None and \
                        rec.pass_no is not None and opass != rec.pass_no:
                    audit.error('%s: pass %d != record %s heading pass %d'
                                % (otag, opass, rec_rel, rec.pass_no))

            group_copy = occ.get('group_copy')
            if not isinstance(group_copy, str) or not group_copy:
                audit.error('%s: group_copy must be a non-empty string' % otag)
                group_copy = None
            if rec_rel is not None:
                expected = ctx.expected_copy_rel(rec_rel)
                if expected is not None:
                    ctx.verify_group_copy(rec_rel, expected, group_copy, otag)
                elif group_copy is not None:
                    # Unknown manifest record: at least require existence.
                    if safe_rel_path(ctx.root, group_copy) is None or \
                            not os.path.isfile(safe_rel_path(ctx.root,
                                                             group_copy)):
                        audit.error('%s: group_copy missing: %s'
                                    % (otag, group_copy))

            zone = occ.get('zone')
            if zone is not None:
                if not isinstance(zone, str) or not zone.strip():
                    audit.error('%s: zone must be null or a non-empty string'
                                % otag)
                elif rec is not None:
                    pat = (r'(?<![A-Za-z0-9])' + re.escape(zone) +
                           r'(?![A-Za-z0-9])')
                    if re.search(pat, rec.text) is None:
                        audit.error('%s: zone %r does not occur in %s'
                                    % (otag, zone, rec_rel))

            # Occurrence address span: parse, trace and resolve for union.
            occ_start = occ_end = None
            aspan = occ.get('address_span')
            parts = split_occurrence_span(aspan)
            if parts is None:
                audit.error('%s: malformed address_span %r' % (otag, aspan))
                all_spans_ok = False
            elif rec is not None:
                s_tok, s_err = resolve_occurrence_token(parts[0], rec, 'start')
                if s_tok is None:
                    audit.error('%s: address token %r %s'
                                % (otag, parts[0], s_err))
                    all_spans_ok = False
                e_tok, e_err = resolve_occurrence_token(parts[1], rec, 'end')
                if e_tok is None:
                    audit.error('%s: address token %r %s'
                                % (otag, parts[1], e_err))
                    all_spans_ok = False
                if s_tok is not None and e_tok is not None:
                    if s_tok.lo > e_tok.hi:
                        audit.error('%s: address_span start > end (%s)'
                                    % (otag, aspan))
                        all_spans_ok = False
                    else:
                        occ_start, occ_end = s_tok, e_tok
            else:
                all_spans_ok = False

            # Cited chunk ids.
            chunks = occ.get('chunks')
            if not isinstance(chunks, list) or not chunks:
                audit.error('%s: chunks must be a non-empty list' % otag)
                chunks = []
            seen_chunks = set()
            prev_chunk = None
            for ch in chunks:
                if not isinstance(ch, str) or not CHUNK_NAME_RE.match(ch):
                    audit.error('%s: malformed chunk id %r' % (otag, ch))
                    continue
                if ch in seen_chunks:
                    audit.error('%s: duplicate chunk id %s' % (otag, ch))
                if prev_chunk is not None and ch < prev_chunk:
                    audit.error('%s: chunks are not sorted ascending (%s after '
                                '%s)' % (otag, ch, prev_chunk))
                prev_chunk = ch
                seen_chunks.add(ch)
                ok, why = ctx.chunk_status(ch)
                if not ok:
                    audit.error('%s: cited %s %s' % (otag, ch, why))
                elif rec is not None:
                    ci = ctx.chunk_by_name[ch]
                    if not (ci.lo <= rec.hi and ci.hi >= rec.lo):
                        audit.error('%s: cited %s is outside record coverage '
                                    '%s' % (otag, ch, rec_rel))

            occ_infos.append({
                'pass': opass,
                'record': rec_rel,
                'start': occ_start,
                'end': occ_end,
                'parsed': occ_start is not None and occ_end is not None,
            })

        # Union of occurrence spans.
        if occurrences and all_spans_ok and len(occ_infos) == len(occurrences) \
                and all(o['parsed'] for o in occ_infos):
            union_start = min(o['start'].lo for o in occ_infos)
            union_end = max(o['end'].hi for o in occ_infos)
            if start_span and end_span:
                if start_span.lo != union_start or end_span.hi != union_end:
                    audit.error('%s: entity address_span 0x%x-0x%x != union of '
                                'occurrence spans 0x%x-0x%x'
                                % (tag, start_span.lo, end_span.hi,
                                   union_start, union_end))

        # first_pass = min occurrence pass.
        if first_pass is not None:
            passes = [o['pass'] for o in occ_infos
                      if is_int(o['pass']) and o['pass'] >= 1]
            if len(passes) == len(occ_infos) and occ_infos and \
                    len(passes) == len(occurrences):
                if first_pass != min(passes):
                    audit.error('%s: first_pass %d != min occurrence pass %d'
                                % (tag, first_pass, min(passes)))

        entities.append({
            'id': rid, 'name': name, 'kind': kind, 'confidence': confidence,
            'aliases': alias_list, 'row': row, 'occ_infos': occ_infos,
            'parent': row.get('parent'), 'line_no': line_no,
            'start_key': start_span.sort_key if start_span else None,
        })

    if all_ids_valid:
        expected_numbers = list(range(1, len(raw_rows) + 1))
        if sorted(id_numbers) != expected_numbers:
            missing_nums = sorted(set(expected_numbers) - set(id_numbers))
            extra_nums = sorted(set(id_numbers) - set(expected_numbers))
            parts = []
            if missing_nums:
                parts.append('missing ' + ', '.join(
                    'INV-%04d' % n for n in missing_nums))
            if extra_nums:
                parts.append('unexpected ' + ', '.join(
                    'INV-%04d' % n for n in extra_nums))
            audit.error('inventory.jsonl: ids are not the dense sequence '
                        'INV-0001..INV-%04d (%s)'
                        % (len(raw_rows), '; '.join(parts)))
    audit_id_assignment(audit, ctx, entities)

    # Parent resolution and acyclicity (canonical names only).
    by_name = {e['name']: e for e in entities if e['name']}
    parent_edges = {}
    for e in entities:
        if e['name'] is None:
            continue
        p = e['parent']
        if p is None:
            continue
        if not isinstance(p, str) or not p.strip():
            audit.error('%s: parent must be a canonical entity name or null'
                        % e['id'])
            continue
        if p == e['name']:
            audit.error('%s: parent resolves to itself' % e['id'])
            continue
        if p not in by_name:
            audit.error('%s: parent %r does not resolve to a canonical entity '
                        'name' % (e['id'], p))
            continue
        parent_edges[e['name']] = p

    color = {}
    reported = set()
    for start in parent_edges:
        if color.get(start, 0):
            continue
        path = []
        cur = start
        while cur in parent_edges and color.get(cur, 0) == 0:
            color[cur] = 1
            path.append(cur)
            cur = parent_edges[cur]
        if cur in parent_edges and color.get(cur) == 1 and cur in path:
            cycle = path[path.index(cur):] + [cur]
            key = frozenset(cycle)
            if key not in reported:
                reported.add(key)
                audit.error('parent cycle: %s' % ' -> '.join(cycle))
        for node in path:
            color[node] = 2

    return entities


# ---------------------------------------------------------------------------
# State validation
# ---------------------------------------------------------------------------

def parse_merge_log(audit, merges, entities):
    """Validate merge entries; return the number of merged-away entities."""
    if not isinstance(merges, list):
        audit.error('inventory_state.json: merges must be a list')
        return None
    canonical = {}
    alias_owner = collections.defaultdict(set)
    by_id = {}
    for e in entities:
        if e['name']:
            canonical[e['name']] = e['id']
        if e['id']:
            by_id[e['id']] = e
        for a in e['aliases']:
            alias_owner[a].add(e['id'])

    losers = 0
    for mi, merge in enumerate(merges, 1):
        tag = 'merges[%d]' % mi
        if not isinstance(merge, dict):
            audit.error('%s: merge entry is not an object' % tag)
            continue
        rationale = merge.get('rationale')
        if not isinstance(rationale, str) or not rationale.strip():
            audit.error('%s: rationale must be a non-empty string' % tag)
        members = merge.get('members')
        if not isinstance(members, list) or len(members) < 2:
            audit.error('%s: members must be a list of at least two names'
                        % tag)
            continue
        if any(not isinstance(m, str) or not m.strip() for m in members):
            audit.error('%s: members must be non-empty strings' % tag)
            continue
        if len(set(members)) != len(members):
            audit.error('%s: duplicate member name' % tag)
        resolved = set()
        member_ids = {}
        for member in members:
            ids = set()
            if member in canonical:
                ids.add(canonical[member])
            elif member in alias_owner:
                ids |= alias_owner[member]
            elif ID_RE.match(member) and member in by_id:
                ids.add(member)
            if not ids:
                audit.error('%s: member %r does not resolve to any entity or '
                            'alias' % (tag, member))
            elif len(ids) > 1:
                audit.error('%s: member %r is ambiguous (matches %s)'
                            % (tag, member, ', '.join(sorted(ids))))
            else:
                member_ids[member] = next(iter(ids))
                resolved.add(next(iter(ids)))
        if len(resolved) > 1:
            audit.error('%s: members resolve to multiple entities (%s); '
                        'losing names must be aliases of the survivor'
                        % (tag, ', '.join(sorted(resolved))))
        elif len(resolved) == 1:
            survivor = by_id.get(next(iter(resolved)))
            if survivor is not None:
                for member, mid in member_ids.items():
                    if ID_RE.match(member) and member == mid:
                        continue
                    if member == survivor['name']:
                        continue
                    if member not in survivor['aliases']:
                        audit.error('%s: losing member %r is not preserved in '
                                    'the survivor aliases' % (tag, member))
        losers += len(members) - 1
    return losers


def audit_state(audit, ctx, state, entities, raw_rows, names_stats=None):
    if not isinstance(state, dict):
        audit.error('inventory_state.json: top-level value is not an object')
        return

    if state.get('inventory_file') != 'inventory.jsonl':
        audit.error('inventory_state.json: inventory_file must be '
                    '"inventory.jsonl" (got %r)' % state.get('inventory_file'))
    if state.get('protocol') != 'INVENTORY_PROTOCOL.md':
        audit.error('inventory_state.json: protocol must be '
                    '"INVENTORY_PROTOCOL.md" (got %r)' % state.get('protocol'))
    if 'generated' in state and not isinstance(state.get('generated'), str):
        audit.error('inventory_state.json: generated must be a string')
    if 'notes' in state and (not isinstance(state.get('notes'), list) or
                             any(not isinstance(x, str)
                                 for x in state.get('notes'))):
        audit.error('inventory_state.json: notes must be a list of strings')

    # ---- counts ----------------------------------------------------------
    total_occurrences = 0
    raw_occ_by_rec = collections.Counter()
    kind_counter = collections.Counter()
    conf_counter = collections.Counter()
    for row in raw_rows:
        if not isinstance(row, dict):
            continue
        kind_counter[row.get('kind')] += 1
        conf_counter[row.get('confidence')] += 1
        occs = row.get('occurrences')
        if isinstance(occs, list):
            total_occurrences += len(occs)
            for occ in occs:
                if isinstance(occ, dict) and isinstance(occ.get('record'), str):
                    raw_occ_by_rec[occ['record']] += 1

    counts = state.get('counts')
    if not isinstance(counts, dict):
        audit.error('inventory_state.json: counts must be an object')
    else:
        if counts.get('entities') != len(raw_rows):
            audit.error('inventory_state.json: counts.entities %r != %d '
                        'inventory lines' % (counts.get('entities'),
                                             len(raw_rows)))
        if counts.get('occurrences') != total_occurrences:
            audit.error('inventory_state.json: counts.occurrences %r != %d '
                        'occurrences in inventory.jsonl'
                        % (counts.get('occurrences'), total_occurrences))
        expected_kind = {k: v for k, v in sorted(kind_counter.items()) if v}
        expected_conf = {k: v for k, v in sorted(conf_counter.items()) if v}
        state_kind = counts.get('by_kind')
        state_conf = counts.get('by_confidence')
        if not isinstance(state_kind, dict):
            audit.error('inventory_state.json: counts.by_kind must be an '
                        'object')
        else:
            normalized = {k: v for k, v in state_kind.items() if v != 0}
            if normalized != expected_kind:
                audit.error('inventory_state.json: counts.by_kind %s != '
                            'computed %s'
                            % (json.dumps(state_kind, sort_keys=True),
                               json.dumps(expected_kind, sort_keys=True)))
        if not isinstance(state_conf, dict):
            audit.error('inventory_state.json: counts.by_confidence must be '
                        'an object')
        else:
            normalized = {k: v for k, v in state_conf.items() if v != 0}
            if normalized != expected_conf:
                audit.error('inventory_state.json: counts.by_confidence %s != '
                            'computed %s'
                            % (json.dumps(state_conf, sort_keys=True),
                               json.dumps(expected_conf, sort_keys=True)))

    # ---- names index metadata --------------------------------------------
    names_index = state.get('names_index')
    if not isinstance(names_index, dict):
        audit.error('inventory_state.json: names_index must be an object')
    else:
        if names_index.get('file') != 'inventory_names.tsv':
            audit.error('inventory_state.json: names_index.file must be '
                        '"inventory_names.tsv" (got %r)'
                        % names_index.get('file'))
        if names_index.get('generator') != 'scripts/inventory_names.py':
            audit.error('inventory_state.json: names_index.generator must be '
                        '"scripts/inventory_names.py" (got %r)'
                        % names_index.get('generator'))
        if names_stats is not None:
            if names_index.get('records') != names_stats['records']:
                audit.error('inventory_state.json: names_index.records %r != '
                            '%d records with post-hoc inventories'
                            % (names_index.get('records'),
                               names_stats['records']))
            if names_index.get('rows') != names_stats['rows']:
                audit.error('inventory_state.json: names_index.rows %r != %d '
                            'parsed rows'
                            % (names_index.get('rows'),
                               names_stats['rows']))
            for field in ('by_section', 'by_kind'):
                value = names_index.get(field)
                expected_map = names_stats[field]
                if not isinstance(value, dict):
                    audit.error('inventory_state.json: names_index.%s must be '
                                'an object' % field)
                else:
                    normalized = {k: v for k, v in value.items() if v != 0}
                    if normalized != expected_map:
                        audit.error('inventory_state.json: names_index.%s %s '
                                    '!= computed %s'
                                    % (field,
                                       json.dumps(value, sort_keys=True),
                                       json.dumps(expected_map,
                                                  sort_keys=True)))

    # ---- name_to_id ------------------------------------------------------
    name_to_id = state.get('name_to_id')
    canonical_map = {}
    alias_owners = collections.defaultdict(set)
    for e in entities:
        if e['name'] and e['id']:
            canonical_map[e['name']] = e['id']
        for a in e['aliases']:
            alias_owners[a].add(e['id'])
    if not isinstance(name_to_id, dict):
        audit.error('inventory_state.json: name_to_id must be an object')
    else:
        for name, ident in sorted(canonical_map.items()):
            if name not in name_to_id:
                audit.error('inventory_state.json: name_to_id missing '
                            'canonical name %r (%s)' % (name, ident))
            elif name_to_id[name] != ident:
                audit.error('inventory_state.json: name_to_id[%r] = %r, '
                            'expected %r' % (name, name_to_id[name], ident))
        for key, val in sorted(name_to_id.items()):
            if key in canonical_map:
                continue
            owners = alias_owners.get(key, set())
            if not owners:
                audit.error('inventory_state.json: name_to_id key %r is not '
                            'a canonical name or entity alias' % key)
            elif val not in owners:
                audit.error('inventory_state.json: name_to_id[%r] = %r, but '
                            'that alias belongs to %s'
                            % (key, val, ', '.join(sorted(owners))))

    # ---- merges ----------------------------------------------------------
    merges = state.get('merges')
    losers = parse_merge_log(audit, merges, entities)
    has_merges = isinstance(merges, list) and len(merges) > 0

    # ---- groups ----------------------------------------------------------
    groups_state = state.get('groups')
    valid_groups = []       # (group_name, state_entry, manifest_info)
    if not isinstance(groups_state, dict):
        audit.error('inventory_state.json: groups must be an object')
        groups_state = {}
    elif ctx.manifest_loaded:
        extra_groups = sorted(set(groups_state) - set(ctx.manifest_groups))
        for name in extra_groups:
            audit.error('inventory_state.json: groups.%s is not in the group '
                        'manifest' % name)
        for gname in ctx.manifest_names:
            if gname not in groups_state:
                continue
            g = groups_state[gname]
            mg = ctx.manifest_groups[gname]
            if not isinstance(g, dict):
                audit.error('inventory_state.json: groups.%s must be an object'
                            % gname)
                continue
            if g.get('status') != 'done':
                audit.error('inventory_state.json: groups.%s.status must be '
                            '"done" (got %r)' % (gname, g.get('status')))
            expected_records = mg['records']
            rec_files = g.get('record_files')
            if not isinstance(rec_files, list) or rec_files != expected_records:
                audit.error('inventory_state.json: groups.%s.record_files do '
                            'not match the manifest file list' % gname)
            if g.get('records') != len(expected_records):
                audit.error('inventory_state.json: groups.%s.records %r != %d'
                            % (gname, g.get('records'),
                               len(expected_records)))
            exp_start = '0x%x' % mg['start']
            exp_end = '0x%x' % mg['end']
            gtext = g.get('text')
            if not isinstance(gtext, dict) or \
                    gtext.get('start') != exp_start or \
                    gtext.get('end') != exp_end:
                audit.error('inventory_state.json: groups.%s.text %r != '
                            '%s-%s' % (gname, gtext, exp_start, exp_end))
            exp_first = ctx.chunk_at(mg['start'])
            exp_last = ctx.chunk_at(mg['end'])
            if exp_first and exp_last:
                gchunks = g.get('chunks')
                if not isinstance(gchunks, dict) or \
                        gchunks.get('first') != exp_first or \
                        gchunks.get('last') != exp_last:
                    audit.error('inventory_state.json: groups.%s.chunks %r != '
                                '%s..%s' % (gname, gchunks, exp_first,
                                            exp_last))
            if not is_int(g.get('entities_contributed')) or \
                    g.get('entities_contributed') < 0:
                audit.error('inventory_state.json: groups.%s.'
                            'entities_contributed must be a non-negative int'
                            % gname)
            if not is_int(g.get('occurrences')) or \
                    g.get('occurrences') < 0:
                audit.error('inventory_state.json: groups.%s.occurrences must '
                            'be a non-negative int' % gname)
            # All records of the group and their group copies must exist.
            for rel in expected_records:
                ctx.load_record(rel)
                copy_rel = 'ranges_groups/%s/%s' % (gname,
                                                    os.path.basename(rel))
                ctx.verify_group_copy(rel, copy_rel)
            valid_groups.append((gname, g, mg))

        # Done groups must be a contiguous prefix of the manifest.
        indices = [ctx.manifest_names.index(g[0]) for g in valid_groups]
        if indices != list(range(len(indices))):
            audit.error('inventory_state.json: done groups are not a '
                        'contiguous prefix of the group manifest (%s)'
                        % ', '.join(g[0] for g in valid_groups))
        else:
            next_expected = (ctx.manifest_names[len(indices)]
                             if len(indices) < len(ctx.manifest_names)
                             else None)
            if 'next_group' not in state:
                audit.error('inventory_state.json: next_group is missing')
            elif state.get('next_group') != next_expected:
                audit.error('inventory_state.json: next_group %r != %r'
                            % (state.get('next_group'), next_expected))

    # Group occurrence counts and entity contributions.
    if valid_groups:
        total_group_occ = 0
        all_group_occ_valid = True
        for gname, g, mg in valid_groups:
            expected_occ = sum(raw_occ_by_rec[rel]
                               for rel in mg['records'])
            if g.get('occurrences') != expected_occ:
                audit.error('inventory_state.json: groups.%s.occurrences %r '
                            '!= %d occurrences in its records'
                            % (gname, g.get('occurrences'), expected_occ))
            if is_int(g.get('occurrences')):
                total_group_occ += g['occurrences']
            else:
                all_group_occ_valid = False
        if all_group_occ_valid and total_group_occ != total_occurrences:
            audit.error('inventory_state.json: groups account for %d '
                        'occurrences but inventory.jsonl has %d'
                        % (total_group_occ, total_occurrences))

        # Every occurrence record must belong to a completed state group.
        done_group_names = set(gname for gname, g, mg in valid_groups)
        for e in entities:
            for oi in e['occ_infos']:
                rec = oi['record']
                if not isinstance(rec, str):
                    continue
                grp = ctx.record_group.get(rec)
                if grp in ctx.manifest_groups and grp not in done_group_names:
                    audit.error('%s: occurrence record %s belongs to %s, '
                                'which is not a completed state group'
                                % (e['id'], rec, grp))

        contrib_ints = [g.get('entities_contributed') for gname, g, mg
                        in valid_groups]
        if all(is_int(x) for x in contrib_ints):
            total_contrib = sum(contrib_ints)
            if has_merges:
                if losers is not None and total_contrib - losers != len(entities):
                    audit.error('inventory_state.json: contributed entities %d '
                                '- merged away %d != %d entities'
                                % (total_contrib, losers, len(entities)))
            else:
                if total_contrib != len(entities):
                    audit.error('inventory_state.json: groups.'
                                'entities_contributed sum %d != %d entities'
                                % (total_contrib, len(entities)))
                # With no merges, each entity belongs to its first group.
                manifest_index = {name: i for i, name
                                  in enumerate(ctx.manifest_names)}
                first_group = {}
                complete = True
                for e in entities:
                    idxs = []
                    for oi in e['occ_infos']:
                        rec = oi['record']
                        grp = ctx.record_group.get(rec) if isinstance(rec, str) \
                            else None
                        if grp in manifest_index:
                            idxs.append(manifest_index[grp])
                    if not idxs:
                        complete = False
                        continue
                    first_group[e['id']] = ctx.manifest_names[min(idxs)]
                if complete:
                    for gname, g, mg in valid_groups:
                        exp = sum(1 for grp in first_group.values()
                                  if grp == gname)
                        if g.get('entities_contributed') != exp:
                            audit.error('inventory_state.json: groups.%s.'
                                        'entities_contributed %r != %d '
                                        'entities whose first occurrence is '
                                        'in the group'
                                        % (gname,
                                           g.get('entities_contributed'), exp))

    # ---- coverage --------------------------------------------------------
    coverage = state.get('coverage')
    if not isinstance(coverage, dict):
        audit.error('inventory_state.json: coverage must be an object')
    elif ctx.manifest_loaded and valid_groups:
        expected_records_done = len({rel for gname, g, mg in valid_groups
                                     for rel in mg['records']})
        if coverage.get('records_done') != expected_records_done:
            audit.error('inventory_state.json: coverage.records_done %r != %d'
                        % (coverage.get('records_done'),
                           expected_records_done))
        expected_records_total = len(ctx.record_group)
        if coverage.get('records_total') != expected_records_total:
            audit.error('inventory_state.json: coverage.records_total %r != '
                        '%d' % (coverage.get('records_total'),
                                expected_records_total))
        exp_start = '0x%x' % min(mg['start'] for gname, g, mg in valid_groups)
        exp_end = '0x%x' % max(mg['end'] for gname, g, mg in valid_groups)
        ctext = coverage.get('text')
        if not isinstance(ctext, dict) or \
                ctext.get('start') != exp_start or ctext.get('end') != exp_end:
            audit.error('inventory_state.json: coverage.text %r != %s-%s'
                        % (ctext, exp_start, exp_end))


# ---------------------------------------------------------------------------
# Runner / CLI
# ---------------------------------------------------------------------------

def load_inventory(audit):
    rows = []
    try:
        with open(INVENTORY, encoding='utf-8') as f:
            for lineno, line in enumerate(f, 1):
                if not line.strip():
                    audit.error('inventory.jsonl line %d: blank line does not '
                                'parse as an entity' % lineno)
                    continue
                try:
                    rows.append(json.loads(line))
                except ValueError as exc:
                    audit.error('inventory.jsonl line %d: invalid JSON: %s'
                                % (lineno, exc))
    except OSError as exc:
        audit.error('inventory.jsonl: cannot read: %s' % exc)
    return rows


def run_audit():
    audit = Audit()
    ctx = AuditContext(ROOT, audit)
    ctx.load_manifest()
    ctx.load_chunks()
    raw_rows = load_inventory(audit)
    state = read_json(INVENTORY_STATE, audit, 'inventory_state.json')

    entities = audit_entities(audit, ctx, raw_rows)
    names_stats = audit_names(audit, ctx)
    if state is not None:
        audit_state(audit, ctx, state, entities, raw_rows, names_stats)

    stats = {
        'entities': len(raw_rows),
        'occurrences': sum(len(r.get('occurrences', []))
                           for r in raw_rows
                           if isinstance(r, dict) and
                           isinstance(r.get('occurrences'), list)),
        'records': len(ctx.ordered_records),
        'groups': len(state.get('groups', {}))
        if isinstance(state, dict) and isinstance(state.get('groups'), dict)
        else 0,
    }
    return {
        'ok': not audit.errors,
        'errors': audit.errors,
        'summary': stats,
    }


def self_check():
    # Heading-less consolidated record resolves to pass 3 between 2 and 4.
    assert infer_missing_passes([1, 2, None, 4, 5]) == [1, 2, 3, 4, 5]
    assert infer_missing_passes([1, None, 3]) == [1, 2, 3]

    # Entity span parsing, including sorted-band truncation.
    full = parse_entity_addr('0x140001000')
    assert full and full.kind == 'full' and full.lo == 0x140001000
    assert parse_entity_addr('0x14000100A') is None       # not lowercase
    band = parse_entity_addr('0x143b77xx')
    assert band and band.lo == 0x143b7700 and band.hi == 0x143b77ff
    assert band.sort_key == 0x143b77

    # Occurrence tracing: literal, FUN_ name, coverage, short form, band, fail.
    text = ('Pass 9 `0x140001000` `0x1400034b1` band `0x143b77xx` '
            'short 11ef90 FUN_141c23430')
    rec = RecordInfo(
        rel='ranges/0x140000000-0x141000000.md',
        name='0x140000000-0x141000000.md', path='', lo=0x140000000,
        hi=0x141000000, group=None, data=b'', text=text,
        text_lower=text.lower(), hex_words=tuple(HEX_WORD_RE.findall(
            text.lower())), pass_no=9)
    assert split_occurrence_span('0x140001000–0x1400034b1') == \
        ('0x140001000', '0x1400034b1')
    tok, err = resolve_occurrence_token('0x140001000', rec, 'start')
    assert tok and err is None and tok.lo == 0x140001000
    tok, err = resolve_occurrence_token('0x140050000', rec, 'start')
    assert tok and err is None and tok.lo == 0x140050000  # inside coverage
    tok, err = resolve_occurrence_token('0x143b77xx', rec, 'start')
    assert tok and err is None and tok.kind == 'band'
    tok, err = resolve_occurrence_token('11ef90', rec, 'start')
    assert tok and err is None and tok.lo == 0x14011ef90
    tok, err = resolve_occurrence_token('0x141c23430', rec, 'start')
    assert tok and err is None and tok.lo == 0x141c23430  # via FUN_ name
    tok, err = resolve_occurrence_token('0x14abcdef0', rec, 'start')
    assert tok is None and err

    # Id allocation: a later group's entity may precede an earlier group's
    # out-of-group anchor in address-sorted file order without changing ids.
    class _IdCtx:
        manifest_loaded = True
        manifest_names = ['group_01', 'group_02']
        record_group = {'ranges/a.md': 'group_01',
                        'ranges/b.md': 'group_02'}

    def _ent(rid, line_no, start_key, rec_rel):
        return {'id': rid, 'name': rid, 'line_no': line_no,
                'start_key': start_key,
                'occ_infos': [{'record': rec_rel}]}

    ok_ids = Audit()
    audit_id_assignment(ok_ids, _IdCtx(), [
        _ent('INV-0002', 1, 0x50, 'ranges/b.md'),
        _ent('INV-0001', 2, 0x100, 'ranges/a.md'),
        _ent('INV-0003', 3, 0x200, 'ranges/b.md'),
    ])
    assert not ok_ids.errors, ok_ids.errors
    bad_ids = Audit()
    audit_id_assignment(bad_ids, _IdCtx(), [
        _ent('INV-0001', 1, 0x50, 'ranges/b.md'),
        _ent('INV-0002', 2, 0x100, 'ranges/a.md'),
        _ent('INV-0003', 3, 0x200, 'ranges/b.md'),
    ])
    assert bad_ids.errors
    print('check: OK')
    return 0


def main(argv):
    as_json = False
    for arg in argv:
        if arg in ('-h', '--help'):
            print(__doc__.strip())
            return 0
        if arg == '--check':
            return self_check()
        if arg == '--json':
            as_json = True
            continue
        if arg.startswith('-'):
            sys.stderr.write('audit_inventory: unknown option %r\n' % arg)
            return 2
        sys.stderr.write('audit_inventory: unexpected argument %r\n' % arg)
        return 2

    try:
        sys.stdout.reconfigure(errors='replace')
        sys.stderr.reconfigure(errors='replace')
    except (AttributeError, ValueError):
        pass

    result = run_audit()
    if as_json:
        print(json.dumps(result, ensure_ascii=True, indent=2))
    else:
        for err in result['errors']:
            print('ERROR: ' + err, file=sys.stderr)
        s = result['summary']
        if result['ok']:
            print('audit_inventory: OK - %d entities, %d occurrences, '
                  '%d records, %d group(s)'
                  % (s['entities'], s['occurrences'], s['records'],
                     s['groups']))
        else:
            print('audit_inventory: FAILED - %d error(s)'
                  % len(result['errors']))
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv[1:]))
    except BrokenPipeError:
        os._exit(0)
