#!/usr/bin/env python3
"""Decode the schema-era "hole" bytes as registry init thunks. Read-only.

usage (from repo root):
  python scripts/thunk_scan.py 116 123          # per-gap rows for a pass range
  python scripts/thunk_scan.py --corpus         # whole-.text thunk census

The >=1 KiB "holes" that gap_report.py classifies inside the registration sea
(chunks 0000-0232 era, .text 0x140001000-0x1405xxxxx) are byte-patterned rows:

    cc cc cc cc cc cc cc          int3 padding
    4c 8d 05 <rel32>              lea r8,  [parent]     (reg output / BSS slot)
    48 8d 15 <rel32>              lea rdx,[node]       (== rcx in every row)
    48 8d 0d <rel32>              lea rcx,[node]
    e9 <rel32>                    jmp FUN_141c25110    (one dispatcher, all rows)

Each row is 26 B of code at a 32-B pitch. FUN_141c25110 (chunk_1285) is the
global intrusive-list push: node+0x98 = list head at 0x1441518f8, memset(node,
0, 0x80) via FUN_141c23430, node+0x88 = self, node+0x90 = parent. These are the
CRT dynamic-initializer thunks of the descriptor rows -- the callers the corpus
headers never show (callers=0): init-table slots, not code. Byte evidence only;
no chunk text is read.
"""
import argparse
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import img  # noqa: E402

TARGET = 0x141c25110
ROW = b'\x4c\x8d\x05'  # lea r8, [rip+rel32]


def rows_between(lo, hi):
    """[(addr, parent, node, target)] for every 3-lea+jmp row in [lo, hi)."""
    blob = img.read(lo, hi - lo)
    if blob is None:
        raise SystemExit('thunk_scan: 0x%x-0x%x is not file-backed' % (lo, hi))
    out, i = [], 0
    while i < len(blob) - 26:
        if (blob[i:i + 3] == ROW and blob[i + 7:i + 9] == b'\x48\x8d'
                and blob[i + 14:i + 16] == b'\x48\x8d' and blob[i + 21] == 0xe9):
            jt = lo + i + 26 + int.from_bytes(blob[i + 22:i + 26], 'little')
            if jt == TARGET:
                d1 = lo + i + 7 + int.from_bytes(blob[i + 3:i + 7], 'little')
                d2 = lo + i + 14 + int.from_bytes(blob[i + 10:i + 14], 'little')
                d3 = lo + i + 21 + int.from_bytes(blob[i + 17:i + 21], 'little')
                out.append((lo + i, d1, d2, d3))
                i += 26
                continue
        i += 1
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('first', nargs='?', type=int)
    ap.add_argument('last', nargs='?', type=int)
    ap.add_argument('--corpus', action='store_true')
    a = ap.parse_args(argv)

    if a.corpus:
        tva, tsz = img.section('.text')[:2]
        rows = rows_between(tva, tva + tsz)
        print('== thunk_scan --corpus: rows in the whole .text ==')
        print('rows (3x lea + jmp 0x%x): %d' % (TARGET, len(rows)))
        print('rdx-target == rcx-target: %d/%d' % (sum(1 for r in rows if r[2] == r[3]), len(rows)))
        bands = Counter('0x%x' % (r[0] >> 20 << 20) for r in rows)
        for b, c in sorted(bands.items()):
            print('  %s: %d' % (b, c))
        print('top parents (r8): %s' % Counter('%x' % r[1] for r in rows).most_common(8))
        return 0

    if a.first is None or a.last is None:
        ap.error('give FIRST LAST (chunk numbers) or --corpus')
    idx = os.path.join(HERE, '..', 'index.json')
    import json
    chunks = json.load(open(idx))['chunks']
    if not 0 <= a.first <= a.last < len(chunks):
        raise SystemExit('thunk_scan: want 0 <= FIRST <= LAST < %d' % len(chunks))
    ADDR = re.compile(r'// ([0-9a-f]{16})_')

    def first_last(n):
        m = ADDR.search(chunks[n]['first'])
        f = int(m.group(1), 16)
        m = ADDR.search(chunks[n]['last'])
        return f, int(m.group(1), 16)

    print('== thunk_scan chunks %04d-%04d (entry-to-entry span) ==' % (a.first, a.last))
    lo, _ = first_last(a.first)
    _, hi = first_last(a.last)
    rows = rows_between(lo, hi)
    same = sum(1 for r in rows if r[2] == r[3])
    print('rows (3x lea + jmp 0x%x): %d   rdx-target == rcx-target: %d/%d'
          % (TARGET, len(rows), same, len(rows)))
    parents = Counter('%x' % r[1] for r in rows)
    print('top parents (r8): %s' % parents.most_common(8))
    bss = sum(c for p, c in parents.items() if p.startswith('1441'))
    print('parents in 0x1441 band (BSS statics): %d rows; reg-output parents: %d rows'
          % (bss, len(rows) - bss))
    # split rows by the pass's >1KiB gap_report holes (entry-start convention)
    GAPS = [(0x140298f30, 0x14029a6e0), (0x1402ad5f0, 0x1402ae630),
            (0x1402baf50, 0x1402bb530), (0x1402bf7f0, 0x1402c10c0)]
    inside = set()
    for j, (s, e) in enumerate(GAPS):
        n = sum(1 for r in rows if s <= r[0] < e)
        inside.update(r[0] for r in rows if s <= r[0] < e)
        print('gap %d (0x%x-0x%x): %d rows' % (j + 1, s, e, n))
    other = [r[0] for r in rows if r[0] not in inside]
    print('rows outside the four holes: %d %s' % (len(other), ['0x%x' % a for a in other]))
    return 0


if __name__ == '__main__':
    sys.exit(main())
