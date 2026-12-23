#!/usr/bin/env python3
"""One-run pass index: measure + gaps + strscan tally + vt census + fam + max-refs crossref.

usage (from work/flood/):
  python scripts/pass_index.py FIRST LAST
  python scripts/pass_index.py 1150 1157 --only measure,gap,strscan
  python scripts/pass_index.py 1150 1157 --gap-offcuts --gap-check --inplace
  python scripts/pass_index.py --check

One command replaces the 4-5 invocations a pass used to make (PROTOCOL.md step 2):

  python scripts/pass_measure.py FIRST LAST
  python scripts/gap_report.py FIRST LAST              (--offcuts / --check)
  python scripts/strscan.py --x8 FIRST LAST > strscan_FIRST_LAST.txt
  python scripts/strscan_tally.py strscan_FIRST_LAST.txt FIRST LAST
  python scripts/fam_<FIRST>_<LAST>.py                 (a per-pass copy; now fam_scan.py)
  python scripts/vt_census.py FIRST LAST              (vtable bands + ctor/dtor pairing)
  python scripts/crossref.py 0x<range max>             (the max-refs check)

Every section below is byte-identical to the output of the script it replaces
(the vt census is new rather than replacing a script, so its banner is its own).
The measure/gap/strscan/crossref banners are those scripts' own; `fam_scan`'s
banner is added (the old `fam_<FIRST>_<LAST>.py` copies printed the body only).
A record can quote a section as if the single script had run (PROTOCOL.md:
quote output, never retype numbers).
The `measure digest` is the same 16 hex as `pass_measure.py --json`: it covers
range facts only (corpus_max excluded), so it survives a later --maxscan.

The measure block and the explicit crossref block share ONE corpus crossref scan
of the range max: `max_refs:` and the `== crossref 0x… ==` section cannot drift.

Read-only: never touches state.json / NEXT.txt / ranges/. Run
`python scripts/pass_measure.py FIRST LAST --update` separately after writing the
record. Standard library only; no paths outside this repository.
"""
import contextlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FLOOD = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import crossref                                  # noqa: E402
import fam_scan                                  # noqa: E402
import gap_report                                # noqa: E402
import pass_measure                              # noqa: E402
import strscan                                   # noqa: E402
import strscan_tally                             # noqa: E402
import vt_census                                 # noqa: E402

SECTIONS = ('measure', 'gap', 'strscan', 'vt', 'fam', 'crossref')


def die(msg):
    sys.exit('pass_index: ' + msg)


def crossref_block(addr, found, defs):
    """The `crossref.py 0x<addr>` block, from the scan already made for `max refs:`."""
    rows = [(n, a, nm, c) for n in sorted(found) for a, nm, c in found[n]]
    L = ['== crossref 0x%s ==' % addr[2:]]
    for n, a, nm in list(dict.fromkeys(defs))[:4]:
        L.append('def: chunk_%04d 0x%x %s' % (n, a, nm))
    for n, a, nm, c in rows[:60]:
        L.append('  %04d 0x%x %-24s x%d' % (n, a, nm, c))
    if len(rows) > 60:
        L.append('  ... +%d more functions (--max 0 for all)' % (len(rows) - 60))
    L.append('chunks: %s   (%d chunks, %d functions, %d hits)'
             % (crossref.compact(sorted(found)), len(found), len(rows),
                sum(r[3] for r in rows)))
    return '\n'.join(L)


def check():
    """Assert the shared parsers/formats before trusting a combined block."""
    assert crossref.compact([1, 2, 3, 5]) == '0001-0003, 0005'
    row = "0x143853C18  'm_source'  [field 0xCC771BE2 m_source] chunk_1150 FUN_1418e8550"
    t = strscan_tally.tally_rows([row], 1150, 1157)
    assert t['by_chunk'][1150] == 1 and 'm_source' in strscan_tally.fmt(t, 1150, 1157)
    r = pass_measure.maxrefs_from_scan('0x1418f4f70', 'FUN_1418f4f70',
                                       {1152: [(0x1418f4f71, 'FUN_x', 2)]},
                                       [(1152, 0x1418f4f70, 'FUN_1418f4f70')])
    assert r['def'] == [1152] and r['other_count'] == 1 and len(r['others']) == 1
    assert pass_measure.zone_id('0x1418f4f70') == 'z0x1418f4f70'
    assert pass_measure.zone_lines({'runs': [
        ['0x10', '0x20', 'other', 2],
        ['0x30', '0x40', 'other', 3],
        ['0x50', '0x60', 'reg', 1]]}) == [
            '  id=z0x30  0x30-0x40  other x3',
            '  id=z0x50  0x50-0x60  reg x1']
    assert fam_scan.scan(0, -1)['n_calls'] == 0
    assert vt_census.num('0x20') == 32 and vt_census.store_offset('puVar1[3]') == 0x18
    print('check: OK')
    return 0


def main(argv):
    want, pos = set(), []
    gap_offcuts = gap_check = inplace = False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--check':
            return check()
        if a in ('-h', '--help'):
            print(__doc__.strip())
            return 0
        if a == '--only':
            i += 1
            if i == len(argv):
                die('--only needs a comma-separated list of %s' % ', '.join(SECTIONS))
            want.update(s.strip() for s in argv[i].split(','))
        elif a.startswith('--only='):
            want.update(s.strip() for s in a.split('=', 1)[1].split(','))
        elif a in ('--gap-offcuts', '--offcuts'):
            gap_offcuts = True
        elif a == '--gap-check':
            gap_check = True
        elif a == '--inplace':
            inplace = True
        elif a.startswith('--'):
            die('unknown option %r' % a)
        else:
            pos.append(a)
        i += 1
    if not want:
        want = set(SECTIONS)
    bad = sorted(want - set(SECTIONS))
    if bad:
        die('unknown section(s) %s (want %s)' % (', '.join(bad), ', '.join(SECTIONS)))
    if len(pos) != 2 or not all(p.isdigit() for p in pos):
        print(__doc__.strip())
        return 2
    lo, hi = int(pos[0]), int(pos[1])
    n_chunks = gap_report.chunk_count()
    if not 0 <= lo <= hi < n_chunks:
        die('want 0 <= FIRST <= LAST < %d (got %d %d)' % (n_chunks, lo, hi))

    state = pass_measure.load_state() if os.path.exists(pass_measure.STATE) else {}
    corpus = state.get('max_text')
    known = set(state.get('reg_hashes', []))

    # One crossref scan of the range max feeds both the measure block's `max refs:`
    # line and the explicit crossref section. largest() only reads the range.
    top = pass_measure.largest(lo, hi, 1) if ('measure' in want or 'crossref' in want) else []
    max_addr = max_name = None
    found, defs, maxrefs = {}, [], {'name': None, 'def': [], 'others': [], 'other_count': 0}
    if top:
        max_addr, max_name = top[0][1], top[0][2]
        found, defs = crossref.scan(crossref.pattern('0x' + max_addr[2:]),
                                    range(crossref.n_chunks()))
        maxrefs = pass_measure.maxrefs_from_scan(max_addr, max_name, found, defs)

    out, stderr_notes, digest = {}, [], None

    if 'measure' in want:
        m = pass_measure.measure(lo, hi, maxrefs=maxrefs)
        known |= set(m['reg_hashes'])
        pass_measure.lo, pass_measure.hi = lo, hi   # fmt_out's historical globals
        mb = io.StringIO()
        with contextlib.redirect_stdout(mb):
            print(pass_measure.fmt_out(m, corpus))
            print(pass_measure.fmt_match(m, pass_measure.unmatched_records(m, known)))
        out['measure'] = mb.getvalue().rstrip('\n')
        digest = pass_measure.mdigest(pass_measure.facts(m, lo, hi))

    if 'gap' in want:
        gb = io.StringIO()
        with contextlib.redirect_stdout(gb):
            if gap_check:
                gap_report.check(lo, hi)
            elif gap_offcuts:
                gap_report.offcuts(lo, hi)       # prints report() then the sweep
            else:
                gap_report.report(lo, hi)
        out['gap'] = gb.getvalue().rstrip('\n')

    if 'strscan' in want:
        xb, xe = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(xb), contextlib.redirect_stderr(xe):
            strscan.x8_report(lo, hi)
        x8 = xb.getvalue()
        tally = strscan_tally.fmt(strscan_tally.tally_rows(x8.splitlines(), lo, hi), lo, hi)
        out['strscan'] = x8.rstrip('\n') + '\n\n' + tally
        if xe.getvalue():
            stderr_notes.append(xe.getvalue())
        if inplace:
            ib, ie = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(ib), contextlib.redirect_stderr(ie):
                strscan.inplace_report(lo, hi)
            out['inplace'] = ib.getvalue().rstrip('\n')
            if ie.getvalue():
                stderr_notes.append(ie.getvalue())

    if 'vt' in want:
        vb, ve = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(vb), contextlib.redirect_stderr(ve):
            vt_census.census(lo, hi)
        out['vt'] = vb.getvalue().rstrip('\n')
        if ve.getvalue():
            stderr_notes.append(ve.getvalue())

    if 'fam' in want:
        fb = io.StringIO()
        with contextlib.redirect_stdout(fb):
            fam_scan.report(lo, hi)
        out['fam'] = fb.getvalue().rstrip('\n')

    if 'crossref' in want and max_addr:
        out['crossref'] = crossref_block(max_addr, found, defs)

    order = [s for s in ('measure', 'gap', 'strscan', 'inplace', 'vt', 'fam', 'crossref')
             if s in out]
    print('== pass_index chunks %04d-%04d ==' % (lo, hi))
    print('sections: %s' % ' '.join(s for s in order if s in want or s == 'inplace'))
    if digest:
        print('measure digest %s' % digest)
    for s in order:
        print('\n' + out[s])
    for note in stderr_notes:
        sys.stderr.write(note)
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv[1:]))
    except BrokenPipeError:      # e.g. `| head` / `Select-Object -First N`
        os._exit(0)
