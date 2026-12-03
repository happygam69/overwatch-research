#!/usr/bin/env python3
"""d4f70 argument-family scan over an arbitrary chunk range. stdlib only.

usage (from work/flood/):
  python scripts/fam_scan.py FIRST LAST       # same block the fam_<FIRST>_<LAST>.py files printed
  python scripts/fam_scan.py FIRST LAST --json # the two family tables as one JSON object

`d4f70(&DAT_..., &DAT_..., HASH, 0, OFFSET, SIXTH, TYPE, WIDTH)`: tabulate the 6th
argument (count|flags), the 7th (type) and the 8th (width|flags), then list every
non-2 width call with its function. This is the width/count family check of
passes 131-136; it replaces the per-pass copies `fam_1134_1141.py`,
`fam_1142_1149.py`, `fam_1150_1157.py`, whose only difference was `CHUNKS =
range(...)` (and one of them still carried the previous pass's name in its
docstring — the copy mistake this script removes).

Read-only, standard library only, no paths outside this repository.
"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FLOOD = os.path.dirname(HERE)
CHUNKS = os.path.join(FLOOD, 'chunks')

# SIXTH is the token right after the offset token; offsets may be decimal
# (200, 400) or hex (0x68, 0xc0). The optional 7th argument is the type.
CALL_RE = re.compile(
    r"func_0x0001421d4f70\(\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+?),\s*"
    r"([^,]+?),\s*(?:([^,]+?),\s*)?([^)]+)\)"
)
# non-2-width rows: the 7th argument is always present here
CALL_RE2 = re.compile(
    r"func_0x0001421d4f70\(\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+?),\s*"
    r"([^,]+?),\s*([^,]+?),\s*([^)]+)\)"
)
HDR = re.compile(r'^// ([0-9a-f]+)_FUN_')


def scan(lo, hi):
    """{sixth, typearg, width, n_calls, rows} for chunks lo..hi."""
    sixth, typearg, width = collections.Counter(), collections.Counter(), collections.Counter()
    rows = []
    n_calls = 0
    for n in range(lo, hi + 1):
        with open(os.path.join(CHUNKS, 'chunk_%04d.txt' % n), encoding='utf-8',
                  errors='replace') as f:
            text = f.read()
        for m in CALL_RE.finditer(text):
            n_calls += 1
            sixth[m.group(6).strip()] += 1
            if m.group(7):
                typearg[m.group(7).strip()] += 1
            width[m.group(8).strip()] += 1
        cur = None
        for ln in text.splitlines():
            h = HDR.match(ln)
            if h:
                cur = h.group(1)
            m = CALL_RE2.search(ln)
            if m and m.group(8).strip() != '2':
                rows.append((n, cur, m.group(8).strip(), ln.strip()[:150]))
    return {'sixth': sixth, 'typearg': typearg, 'width': width,
            'n_calls': n_calls, 'rows': rows}


def fmt(lo, hi, d):
    """The exact block the fam_<FIRST>_<LAST>.py scripts printed."""
    L = ['== fam_scan chunks %04d-%04d ==' % (lo, hi), 'calls matched: %d' % d['n_calls']]
    A = L.append
    A('6th-arg family (count|flags bitfield):')
    for k, v in d['sixth'].most_common():
        A('  %s x%d' % (k, v))
    A('7th-arg (type) family:')
    for k, v in d['typearg'].most_common():
        if k != 'uVar1':
            A('  %s x%d' % (k, v))
    A('  uVar1 x%d' % d['typearg']['uVar1'])
    A('8th-arg (width) family:')
    for k, v in d['width'].most_common():
        A('  %s x%d' % (k, v))
    A('non-2 width rows:')
    for n, cur, w, ln in d['rows']:
        A('  chunk %d FUN_%s w=%s: %s' % (n, cur, w, ln))
    return '\n'.join(L)


def report(lo, hi):
    print(fmt(lo, hi, scan(lo, hi)))
    return 0


def main(argv):
    args = [a for a in argv if not a.startswith('--')]
    if len(args) < 2 or '--help' in argv or '-h' in argv:
        print(__doc__.strip())
        return 2
    lo, hi = int(args[0]), int(args[1])
    if lo > hi or lo < 0:
        print('fam_scan: want FIRST <= LAST, both >= 0 (got %d %d)' % (lo, hi))
        return 2
    d = scan(lo, hi)
    if '--json' in argv:
        print(json.dumps({'chunks': [lo, hi], 'calls': d['n_calls'],
                          'sixth': dict(d['sixth']), 'type': dict(d['typearg']),
                          'width': dict(d['width']),
                          'non2': [[n, cur, w, ln] for n, cur, w, ln in d['rows']]},
                         indent=1, sort_keys=True))
    else:
        print(fmt(lo, hi, d))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
