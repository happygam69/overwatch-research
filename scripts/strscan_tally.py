#!/usr/bin/env python3
"""strscan_tally.py — tally a strscan --x8 run: rows by chunk and kind,
named (non-'Unknown' / non-field_<HASH>) rows, enumtype/enumval/owner rows.
Usage: python scripts/strscan_tally.py strscan_1110_1117.txt 1110 1117
"""
import re
import sys
import collections

path = sys.argv[1]
first, last = int(sys.argv[2]), int(sys.argv[3])

by_chunk = collections.Counter()
kind_by_chunk = collections.defaultdict(collections.Counter)
named = []          # rows whose decoded text is a real m_*/s_* name
enumtype = []       # enumtype rows
enumval = []
owner = []

ROW = re.compile(
    r"^(0x[0-9A-Fa-f]+)\s+'([^']*)'\s+\[(\w+)"
    r"(?:\s+0x([0-9A-Fa-f]+))?(?:\s+(\S+))?\]\s+"
    r"chunk_(\d+)\s+(\S+)"
)

with open(path, encoding="utf-8", errors="replace") as f:
    for ln in f:
        m = ROW.match(ln.strip())
        if not m:
            continue
        addr, text, kind, h, extra, chunk, fn = m.groups()
        c = int(chunk)
        by_chunk[c] += 1
        k = kind
        if k == "enumtype":
            enumtype.append((c, addr, text, extra, fn))
        elif k == "enumval":
            enumval.append((c, addr, text, extra, fn))
        elif k == "owner":
            owner.append((c, addr, text, extra, fn))
        # a "named" row: the bracket's second token is a real pool name
        # (m_*/s_*/STU*), not the bare field_<HASH> echo
        if extra and not re.fullmatch(r"field_[0-9A-Fa-f]+", extra):
            named.append((c, addr, kind, extra, fn))
        kind_by_chunk[c][k] += 1

in_range = {c: n for c, n in by_chunk.items() if first <= c <= last}
ahead = {c: n for c, n in by_chunk.items() if c > last}
print(f"rows total {sum(by_chunk.values())}; in-range {sum(in_range.values())} "
      f"({', '.join(f'{c} x{n}' for c, n in sorted(in_range.items()))}); "
      f"look-ahead {sum(ahead.values())} ({', '.join(f'{c} x{n}' for c, n in sorted(ahead.items()))})")
kinds = collections.Counter()
for c in in_range:
    kinds.update(kind_by_chunk[c])
print("in-range kinds:", dict(kinds))
print("named rows: in-range", sum(1 for n in named if first <= n[0] <= last), "look-ahead", sum(1 for n in named if n[0] > last))
for c, addr, kind, text, fn in named:
    if first <= c <= last:
        print(f"  chunk {c} {addr} [{kind}] {text} {fn}")
print("enumtype rows (in-range):")
for c, addr, text, extra, fn in enumtype:
    if first <= c <= last:
        print(f"  chunk {c} {addr} {text} {extra} {fn}")
print("owner rows (in-range):")
for c, addr, text, extra, fn in owner:
    if first <= c <= last:
        print(f"  chunk {c} {addr} {text} {extra} {fn}")
