#!/usr/bin/env python3
"""Tally a `strscan --x8` run: rows by chunk and kind, named rows, enum/owner rows.

usage: python scripts/strscan_tally.py strscan_1110_1117.txt 1110 1117

`tally_rows(lines, first, last)` and `fmt(t, first, last)` are the reusable half:
`scripts/pass_index.py` feeds them the captured output of `strscan.x8_report()`
directly, so one invocation does the scan and the tally without a saved file.
The CLI above still reads a saved file and prints byte-identical output.
"""
import re
import sys
import collections

ROW = re.compile(
    r"^(0x[0-9A-Fa-f]+)\s+'([^']*)'\s+\[(\w+)"
    r"(?:\s+0x([0-9A-Fa-f]+))?(?:\s+(\S+))?\]\s+"
    r"chunk_(\d+)\s+(\S+)"
)


def tally_rows(lines, first, last):
    """Parse x8 rows; return the counters/lists the report needs."""
    by_chunk = collections.Counter()
    kind_by_chunk = collections.defaultdict(collections.Counter)
    named = []          # rows whose decoded text is a real m_*/s_*/STU* name
    enumtype = []
    enumval = []
    owner = []

    for ln in lines:
        m = ROW.match(ln.strip())
        if not m:
            continue
        addr, text, kind, h, extra, chunk, fn = m.groups()
        c = int(chunk)
        by_chunk[c] += 1
        k = kind
        if k == 'enumtype':
            enumtype.append((c, addr, text, extra, fn))
        elif k == 'enumval':
            enumval.append((c, addr, text, extra, fn))
        elif k == 'owner':
            owner.append((c, addr, text, extra, fn))
        # a "named" row: the bracket's second token is a real pool name
        # (m_*/s_*/STU*), not the bare field_<HASH> echo
        if extra and not re.fullmatch(r'field_[0-9A-Fa-f]+', extra):
            named.append((c, addr, kind, extra, fn))
        kind_by_chunk[c][k] += 1

    return {'by_chunk': by_chunk, 'kind_by_chunk': kind_by_chunk, 'named': named,
            'enumtype': enumtype, 'enumval': enumval, 'owner': owner}


def fmt(t, first, last):
    """The canonical tally block (same lines the standalone CLI always printed)."""
    by_chunk = t['by_chunk']
    kind_by_chunk = t['kind_by_chunk']
    named = t['named']
    enumtype = t['enumtype']
    enumval = t['enumval']
    owner = t['owner']
    L = []
    A = L.append

    in_range = {c: n for c, n in by_chunk.items() if first <= c <= last}
    ahead = {c: n for c, n in by_chunk.items() if c > last}
    A("rows total %d; in-range %d (%s); look-ahead %d (%s)"
      % (sum(by_chunk.values()), sum(in_range.values()),
         ', '.join('%d x%d' % (c, n) for c, n in sorted(in_range.items())),
         sum(ahead.values()),
         ', '.join('%d x%d' % (c, n) for c, n in sorted(ahead.items()))))
    kinds = collections.Counter()
    for c in in_range:
        kinds.update(kind_by_chunk[c])
    A('in-range kinds: %s' % dict(kinds))
    A('named rows: in-range %d look-ahead %d'
      % (sum(1 for n in named if first <= n[0] <= last),
         sum(1 for n in named if n[0] > last)))
    for c, addr, kind, text, fn in named:
        if first <= c <= last:
            A('  chunk %d %s [%s] %s %s' % (c, addr, kind, text, fn))
    A('enumtype rows (in-range):')
    for c, addr, text, extra, fn in enumtype:
        if first <= c <= last:
            A('  chunk %d %s %s %s %s' % (c, addr, text, extra, fn))
    A('owner rows (in-range):')
    for c, addr, text, extra, fn in owner:
        if first <= c <= last:
            A('  chunk %d %s %s %s %s' % (c, addr, text, extra, fn))
    return '\n'.join(L)


def main(argv):
    if len(argv) < 3:
        print(__doc__.strip())
        return 2
    path, first, last = argv[0], int(argv[1]), int(argv[2])
    with open(path, encoding='utf-8', errors='replace') as f:
        t = tally_rows(f, first, last)
    print(fmt(t, first, last))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
