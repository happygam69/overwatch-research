#!/usr/bin/env python3
"""Build and query `inventory_names.tsv`, the decoded pool-name index.

The historical records append a `## Post-hoc string inventory` section whose
`Pool pages` subsections list every referenced pool page: decoded text, owner/
field annotations, and hash-only `Unknown` pages.  Those names (STUAnim*,
STUConfigVar*, STUCriteria*, ...) are the richest discovery signal in the early
records, so this script elevates their named rows into a dedicated side-file
instead of leaving them only in occurrence notes.

Row shape (UTF-8 TSV, sorted by address, record, section, kind, name):

    # addr	kind	section	name	record	pass

    addr     canonical lowercase pool address (`0x...`)
    kind     text | class | field | owner | enumtype | enumval | other
    section  decoded | annotation | unknown
    name     decoded text (outer quotes stripped) or annotation/placeholder name
    record   ranges/<first>-<last>.md
    pass     record pass number (consolidated pass -> 3)
    escaped  backslash, tab, CR/LF and control bytes escape as strings_index.tsv

Scope: every `ranges/*.md` carrying a `## Post-hoc string inventory` appendix.
Unnamed `(no annotation)` rows and the `.rdata`/inline-literal sections stay in
the record and are not part of this names index.

usage:
    python scripts/inventory_names.py                 # rebuild side-file
    python scripts/inventory_names.py --write         # rebuild side-file
    python scripts/inventory_names.py --check         # verify == records
    python scripts/inventory_names.py --find STUAnim  # regex over name/addr/record
    python scripts/inventory_names.py --record 0x14010c120 --kind class
    python scripts/inventory_names.py --section annotation --count
    python scripts/inventory_names.py --addr 0x1438892B0
    python scripts/inventory_names.py --band 0x143889000 0x14388a000

Read-only on the records; only `--write` overwrites `inventory_names.tsv`.
Standard library only.
"""
import argparse
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RANGES = os.path.join(ROOT, "ranges")
OUT = os.path.join(ROOT, "inventory_names.tsv")

HEADER = "# addr\tkind\tsection\tname\trecord\tpass"
POST_HOC = "## Post-hoc string inventory"
EM = "\u2014"

# Record heading prefix -> (section, parsed kind rule)
POOL_SECTIONS = (
    ("Pool pages " + EM + " decoded text", "decoded"),
    ("Pool pages " + EM + " owner/field annotations", "annotation"),
    ("Pool pages " + EM + " `Unknown`", "unknown"),
)

KINDS = ("text", "class", "field", "owner", "enumtype", "enumval", "other")
SECTIONS = ("decoded", "annotation", "unknown")
RECORD_RE = re.compile(r"^0x([0-9a-f]+)-0x([0-9a-f]+)\.md$")
HEADING_RE = re.compile(r"^(0x[0-9A-Fa-f]+)\s+([a-z]+)\s+(.+?)\s*$")
TEXT_RE = re.compile(r'^(0x[0-9A-Fa-f]+)\s+"(.*)"\s*$')
NO_ANNOT_RE = re.compile(r"^(0x[0-9A-Fa-f]+)\s+\(no annotation\)\s*$")


class NameIndexError(Exception):
    """Malformed post-hoc name section in a record."""


def esc(value):
    """TSV-safe field: escape backslash and control bytes (strindex.py rule)."""
    out = []
    for ch in value:
        code = ord(ch)
        if ch == "\\":
            out.append("\\\\")
        elif ch == "\t":
            out.append("\\t")
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\r":
            out.append("\\r")
        elif code < 32 or code == 127:
            out.append("\\x%02x" % code)
        else:
            out.append(ch)
    return "".join(out)


def unesc(value):
    """Inverse of esc()."""
    out = []
    i = 0
    simple = {"t": "\t", "n": "\n", "r": "\r", "\\": "\\"}
    while i < len(value):
        ch = value[i]
        if ch != "\\":
            out.append(ch)
            i += 1
            continue
        i += 1
        if i >= len(value):
            out.append("\\")
            break
        nxt = value[i]
        if nxt in simple:
            out.append(simple[nxt])
            i += 1
        elif nxt == "x" and i + 2 < len(value):
            try:
                out.append(chr(int(value[i + 1:i + 3], 16)))
                i += 3
            except ValueError:
                out.append("x")
                i += 1
        else:
            out.append(nxt)
            i += 1
    return "".join(out)


def canon_addr(addr):
    return "0x%x" % addr


def read_text(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def record_files():
    """All ranges/*.md files in .text address order."""
    files = []
    for name in os.listdir(RANGES):
        if not name.endswith(".md"):
            continue
        m = RECORD_RE.match(name)
        if not m:
            continue
        files.append((int(m.group(1), 16), name))
    files.sort()
    return ["ranges/" + name for _, name in files]


def infer_missing_passes(direct):
    """Fill heading-less records between neighbouring numbered passes."""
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


def pass_map(records):
    """Map `ranges/...` -> pass number using the same heading rule as audit."""
    direct = []
    for rel in records:
        text = read_text(os.path.join(ROOT, rel))
        first = text.splitlines()[0] if text else ""
        m = re.search(r"\bPass\s+(\d+)\b", first, re.I)
        direct.append(int(m.group(1)) if m else None)
    return dict(zip(records, infer_missing_passes(direct)))


def fenced_lines(segment):
    m = re.search(r"(?m)^```[ \t]*\n(.*?)^```[ \t]*$", segment, re.S)
    if not m:
        return []
    return [line.strip() for line in m.group(1).splitlines() if line.strip()]


def parse_record(rel, text, pass_no):
    """Parse named pool rows from one record's post-hoc string inventory.

    Returns (covered, rows). `covered` is True when the record carries the
    appendix; rows are (addr_int, addr, kind, section, name, record, pass).
    Raises NameIndexError on a malformed appendix.
    """
    idx = text.find(POST_HOC)
    if idx < 0:
        return False, []
    region = text[idx:]
    nl = region.find("\n")
    if nl >= 0:
        region = region[nl + 1:]
    m = re.search(r"(?m)^## ", region)
    if m:
        region = region[:m.start()]

    headings = list(re.finditer(r"(?m)^### (.+?) \((\d+)\)[ \t]*$", region))
    rows = []
    for hi, hm in enumerate(headings):
        heading, count = hm.group(1), int(hm.group(2))
        section = None
        for prefix, sec in POOL_SECTIONS:
            if heading.startswith(prefix):
                section = sec
                break
        if section is None:
            continue
        end = headings[hi + 1].start() if hi + 1 < len(headings) else len(region)
        body = region[hm.end():end]
        lines = fenced_lines(body)
        if len(lines) != count:
            raise NameIndexError(
                "%s: section %r advertises %d rows, parsed %d"
                % (rel, heading, count, len(lines)))
        for line in lines:
            if section == "decoded":
                tm = TEXT_RE.match(line)
                if not tm:
                    raise NameIndexError(
                        "%s: malformed decoded text row %r" % (rel, line))
                addr_int = int(tm.group(1), 16)
                name = tm.group(2)
                kind = "text"
            else:
                nm = NO_ANNOT_RE.match(line)
                if nm:
                    if section == "unknown":
                        continue  # unnamed placeholder page, not a name row
                    raise NameIndexError(
                        "%s: unexpected unnamed row in %r: %r"
                        % (rel, heading, line))
                rm = HEADING_RE.match(line)
                if not rm:
                    raise NameIndexError(
                        "%s: malformed annotation row %r" % (rel, line))
                addr_int = int(rm.group(1), 16)
                kind = rm.group(2)
                name = rm.group(3)
                if kind not in KINDS or kind == "text":
                    raise NameIndexError(
                        "%s: unknown annotation kind %r in %r"
                        % (rel, kind, line))
            if not name:
                raise NameIndexError(
                    "%s: empty name row in %r" % (rel, line))
            rows.append((addr_int, canon_addr(addr_int), kind, section,
                         name, rel, pass_no))
    return True, rows


def build_index():
    """Parse the corpus and return (text, rows, stats)."""
    records = record_files()
    passes = pass_map(records)
    rows = []
    covered = 0
    for rel in records:
        text = read_text(os.path.join(ROOT, rel))
        is_covered, rec_rows = parse_record(rel, text, passes.get(rel))
        if is_covered:
            covered += 1
            rows.extend(rec_rows)
    rows.sort(key=lambda r: (r[0], r[5], r[3], r[2], r[4]))
    # Duplicate (addr, record) rows are not expected; preserve them if ever
    # present, but make the sorted order fully deterministic.
    seen = collections.Counter((r[1], r[5], r[3], r[2], r[4]) for r in rows)
    dups = [key for key, n in seen.items() if n > 1]
    if dups:
        raise NameIndexError("duplicate names rows present, e.g. %r" % dups[0])
    lines = [HEADER]
    for addr_int, addr, kind, section, name, rel, pass_no in rows:
        lines.append("\t".join((addr, kind, section, esc(name), rel,
                                str(pass_no))))
    text = "\n".join(lines) + "\n"
    stats = {
        "records": covered,
        "rows": len(rows),
        "by_section": dict(sorted(collections.Counter(
            r[3] for r in rows).items())),
        "by_kind": dict(sorted(collections.Counter(
            r[2] for r in rows).items())),
    }
    return text, rows, stats


def load_index():
    if not os.path.isfile(OUT):
        raise NameIndexError("missing %s; run with --write" %
                             os.path.relpath(OUT, ROOT))
    lines = read_text(OUT).splitlines()
    if not lines or lines[0] != HEADER:
        raise NameIndexError("bad or missing header in %s" %
                             os.path.relpath(OUT, ROOT))
    rows = []
    for lineno, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) != 6:
            raise NameIndexError("%s:%d: expected 6 tab fields" %
                                 (os.path.relpath(OUT, ROOT), lineno))
        addr, kind, section, name, rel, pass_text = parts
        try:
            addr_int = int(addr, 16)
            pass_no = int(pass_text)
        except ValueError:
            raise NameIndexError("%s:%d: bad addr/pass" %
                                 (os.path.relpath(OUT, ROOT), lineno))
        rows.append((addr_int, addr, kind, section, unesc(name), rel,
                     pass_no))
    return rows


def summary_line(stats):
    return ("%d rows from %d records (sections: %s; kinds: %s)" %
            (stats["rows"], stats["records"],
             ", ".join("%s=%d" % kv for kv in stats["by_section"].items()),
             ", ".join("%s=%d" % kv for kv in stats["by_kind"].items())))


def print_rows(rows, as_json):
    if as_json:
        payload = [{
            "addr": r[1], "kind": r[2], "section": r[3], "name": r[4],
            "record": r[5], "pass": r[6],
        } for r in rows]
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    for r in rows:
        print("\t".join((r[1], r[2], r[3], esc(r[4]), r[5], str(r[6]))))


def query(args):
    rows = load_index()
    selected = rows
    if args.addr:
        want = {canon_addr(int(a, 16)) for a in args.addr}
        selected = [r for r in selected if r[1] in want]
    if args.band:
        lo, hi = (int(x, 16) for x in args.band)
        selected = [r for r in selected if lo <= r[0] < hi]
    if args.section:
        wanted = set(args.section)
        selected = [r for r in selected if r[3] in wanted]
    if args.kind:
        wanted = set(args.kind)
        selected = [r for r in selected if r[2] in wanted]
    if args.record:
        probe = args.record.lower()
        selected = [r for r in selected
                    if probe in r[5].lower() or probe in r[5].lower().split("/")[-1]]
    if args.find:
        flags = re.IGNORECASE if args.ignore_case else 0
        try:
            rx = re.compile(args.find, flags)
        except re.error as exc:
            ap_error = "bad --find regex: %s" % exc
            raise SystemExit(ap_error)
        def hit(r):
            return any(rx.search(value) for value in
                       (r[1], r[2], r[3], r[4], r[5]))
        selected = [r for r in selected if hit(r)]
    if args.count:
        print(len(selected))
        return 0
    print_rows(selected, args.json)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true",
                    help="rebuild inventory_names.tsv from records")
    ap.add_argument("--check", action="store_true",
                    help="verify inventory_names.tsv matches records")
    ap.add_argument("--find", metavar="REGEX",
                    help="regex over addr/kind/section/name/record")
    ap.add_argument("--record", metavar="SUBSTR",
                    help="match record path (path or file substring)")
    ap.add_argument("--kind", action="append", choices=KINDS,
                    help="filter by kind (repeatable)")
    ap.add_argument("--section", action="append", choices=SECTIONS,
                    help="filter by section (repeatable)")
    ap.add_argument("--addr", action="append",
                    help="exact pool address (repeatable)")
    ap.add_argument("--band", nargs=2, metavar=("START", "END"),
                    help="half-open address band [START, END)")
    ap.add_argument("-i", "--ignore-case", action="store_true",
                    help="case-insensitive --find")
    ap.add_argument("--count", action="store_true",
                    help="print only the number of matching rows")
    ap.add_argument("--json", action="store_true",
                    help="print matching rows as JSON")
    args = ap.parse_args(argv)

    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

    query_flags = bool(args.find or args.record or args.kind or args.section
                       or args.addr or args.band or args.count or args.json)
    if query_flags and not (args.write or args.check):
        return query(args)
    try:
        text, _rows, stats = build_index()
    except NameIndexError as exc:
        print("inventory_names: %s" % exc, file=sys.stderr)
        return 1
    if args.check:
        try:
            current = read_text(OUT)
        except OSError as exc:
            print("inventory_names: cannot read index: %s" % exc,
                  file=sys.stderr)
            return 1
        if current != text:
            print("inventory_names: FAILED - inventory_names.tsv differs from "
                  "records; rerun --write", file=sys.stderr)
            return 1
        print("inventory_names: OK - %s" % summary_line(stats))
        return 0
    if args.write or not query_flags:
        with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        print("inventory_names: wrote %s - %s" %
              (os.path.relpath(OUT, ROOT).replace("\\", "/"),
               summary_line(stats)))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
