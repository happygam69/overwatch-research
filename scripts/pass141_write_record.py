#!/usr/bin/env python3
"""Assemble the pass-141 record: template + verbatim pass_index output + rosters.

The verbatim blocks come from /tmp/pass_index_1189_1196.txt (the tee'd stdout
of `python scripts/pass_index.py 1189 1196`); the rosters from
/tmp/roster141.txt (`python scripts/pass141_roster.py`). Nothing is retyped.
"""
import re

IDX = open('/tmp/pass_index_1189_1196.txt').read()
ROS = open('/tmp/roster141.txt').read().splitlines()


def block(start, end=None):
    i = IDX.find(start)
    assert i >= 0, start
    j = IDX.find(end, i) if end else -1
    assert end is None or j > 0, end
    return IDX[i:j if j > 0 else len(IDX)].rstrip('\n')


measure = block('== pass_index chunks 1189-1196 ==', '\n== gap_report')
gap = block('== gap_report chunks 1189-1196 ==', '\n== XOR-8 pages')
strscan = block('== XOR-8 pages, chunks 1189-1196', '\n== vtable census')
vt = block('== vtable census, chunks 1189-1196', '\n== fam_scan')
fam = block('== fam_scan chunks 1189-1196 ==', '\n== crossref')
crossref = block('== crossref 0x1419eecc0 ==')

dser = [l for l in ROS if l.startswith('DSER')]
master = [l for l in ROS if l.startswith('MASTER')]
driver = [l for l in ROS if l.startswith('DRIVER')]
dec = [l for l in ROS if l.startswith('DEC')]
other = [l for l in ROS if l.startswith('OTHER')]
cksum = [l for l in ROS if l.startswith('CKSUM')]
rsrv = [l for l in ROS if l.startswith(('RSRV', 'RESZ'))]


def fmt_dser(l):
    f = l.split()
    return '`%s` %s/`%s`/`%s`' % (f[1], f[3].split('=')[1], f[4].split('=')[1][4:],
                                   f[5].split('=')[1])


def fmt_master(l):
    f = l.split()
    return '`%s` %s/`%s`/`%s`' % (f[1], f[3].split('=')[1], f[4].split('=')[1][4:],
                                   f[5].split('=')[1])


roster_dser = '\n'.join('  ' + fmt_dser(l) + ';' for l in dser[:-1]) + '\n  ' + fmt_dser(dser[-1]) + '.'
roster_master = '\n'.join('`%s` %s/`%s`/`%s`;' % (l.split()[1], l.split()[3].split('=')[1],
                                                  l.split()[4].split('=')[1][4:],
                                                  l.split()[5].split('=')[1]) for l in master)
roster_driver = '\n'.join('`%s` (size %s): cell `_DAT_%s` (override `_DAT_%s`), root `&DAT_%s`' % (
    l.split()[1], l.split()[2].split('=')[1], l.split()[3].split('=')[1].split('/')[1],
    l.split()[3].split('=')[1].split('/')[0], l.split()[5].split('=')[1]) for l in driver)
roster_other = ', '.join('`%s`' % l.split()[1] for l in other)
roster_cksum = ', '.join('`%s`' % l.split()[1] for l in cksum)
roster_rsrv = ', '.join('`%s`' % l.split()[1] for l in rsrv)
roster_dec = '\n'.join('  ' + l for l in dec)

TPL = open('/home/z/my-project/overwatch-research/scripts/pass141_record_template.md').read()

out = (TPL
       .replace('@@MEASURE@@', measure)
       .replace('@@GAP@@', gap)
       .replace('@@STRSCAN@@', strscan)
       .replace('@@VT@@', vt)
       .replace('@@FAM@@', fam)
       .replace('@@CROSSREF@@', crossref)
       .replace('@@ROSTER_DSER@@', roster_dser)
       .replace('@@ROSTER_MASTER@@', roster_master)
       .replace('@@ROSTER_DRIVER@@', roster_driver)
       .replace('@@ROSTER_OTHER@@', roster_other)
       .replace('@@ROSTER_CKSUM@@', roster_cksum)
       .replace('@@ROSTER_RSRV@@', roster_rsrv)
       .replace('@@ROSTER_DEC@@', roster_dec))

open('ranges/0x1419ee580-0x141a1c6c0.md', 'w').write(out)
print('wrote ranges/0x1419ee580-0x141a1c6c0.md:', len(out.splitlines()), 'lines')
print('dser %d master %d driver %d dec %d other %d cksum %d rsrv %d' % (
    len(dser), len(master), len(driver), len(dec), len(other), len(cksum), len(rsrv)))
