#!/usr/bin/env python3
"""Per-pass vtable census: PTR_tls_callback_0_143xxxxx bands + ctor/dtor pairing.

usage (from work/flood/):
  python scripts/vt_census.py 1150 1157      # per-pass report (+1 look-ahead chunk)
  python scripts/vt_census.py 1153 1153 --json
  python scripts/vt_census.py --check

Ghidra calls every vtable pointer `PTR_tls_callback_0_<addr>` (a symbol artefact,
CODE_MAP conventions), so the spelling is a reliable vt marker. `strscan` resolves XOR-8
name pages only: a pass whose runtime half is dtors/factories (pass 136's chunk 1153,
the pass's biggest, with **zero** strscan rows) is otherwise invisible. This census
reads that half of the object model instead:

  * seed the pass's vt bands from the corpus (chunks FIRST..LAST + one look-ahead
    chunk, like `strscan --x8`);
  * find every site that stores a band into an object (`*obj = &PTR_tls_callback_0_…`
    = ctor/factory, with the store offset and the allocator's object size), corpus-wide;
  * read the band's own qword table from the image (`img.py`, so a bare clone works
    through `image/` slices) and resolve each slot to its FUN;
  * mark a slot as a deleting destructor when its body calls `141baff90(obj, size)`
    and print that free size next to the ctor's alloc size.

The pairing is evidence, not a class name: the vt address, the ctor that stamps it and
the dtor in its slot table are all cited with addresses. A slot with no body in the
corpus (ahead of / behind the read cursor) is labelled `code`, never guessed to be a
dtor; only a body with a `141baff90` call is labelled `dtor`.

Read-only, standard library only, no paths outside this repository (image reads go
through `scripts/img.py` like every other script here).
"""
import bisect
import collections
import json
import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FLOOD = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import img                                   # noqa: E402
import pass_measure                          # noqa: E402

HDR = pass_measure.HDR
VT = re.compile(r'PTR_tls_callback_0_([0-9a-f]{7,16})')
ALLOC = re.compile(r'\bFUN_141baff30\(\s*(0x[0-9a-f]+|\d+)')
FREE = re.compile(r'(?:func_0x000|)141baff90\([^,()]+,\s*(0x[0-9a-f]+|\d+)')
LHS = re.compile(r'([^;\n]*?)\s*=\s*&?PTR_tls_callback_0_')
STUB = re.compile(r'\{\s*return;\s*\}')
MAXQ = 0x20                                  # a vt is read at most 0x100 bytes


def num(s):
    """Decompiler literals are mixed hex (0x20) and decimal (2000)."""
    try:
        return int(s, 0)
    except ValueError:
        return int(s, 10)


def store_offset(lhs):
    """Byte offset of a vt store from its left-hand side (qword-index or +offset)."""
    m = re.search(r'\[(0x[0-9a-f]+|\d+)\]', lhs)
    if m:
        return num(m.group(1)) * 8
    m = re.search(r'\+\s*(0x[0-9a-f]+|\d+)', lhs)
    return num(m.group(1)) if m else 0


def corpus_index():
    """One corpus scan: {vt: {'chunks':set, 'sites':[(chunk,addr,off,hits)]}}.

    Also returns {addr: free sizes} (deleting destructors), {addr: alloc sizes}, and
    the set of no-op stub bodies, used to annotate the vt's own slots.
    """
    with open(os.path.join(FLOOD, 'index.json'), encoding='utf-8') as fh:
        chunks = json.load(fh)['chunks']
    bands = collections.defaultdict(lambda: {'chunks': set(), 'sites': []})
    dtors, allocs, stubs = collections.defaultdict(set), collections.defaultdict(set), set()
    for c in chunks:
        n = int(re.search(r'(\d+)', os.path.basename(c['path'])).group(1))
        text = open(pass_measure.chunk_path(n), encoding='utf-8', errors='replace').read()
        for addr, name, _decl, _size, body in pass_measure.functions(text):
            a = int(addr, 16)
            for ln in body.splitlines():
                for vt in VT.findall(ln):
                    v = int(vt, 16)
                    b = bands[v]
                    b['chunks'].add(n)
                    if '= &PTR_tls_callback_0_' not in ln and '= PTR_tls_callback_0_' not in ln:
                        continue
                    lhs = LHS.search(ln)
                    off = store_offset(lhs.group(1)) if lhs else 0
                    b['sites'].append((n, a, off, 1))
            # Allocation / deletion sizes are per function, independent of the vt;
            # a store site's alloc size is joined at format time from allocs[a].
            ma = ALLOC.search(body)
            if ma:
                allocs[a].add(num(ma.group(1)))
            mf = FREE.search(body)
            if mf:
                dtors[a].add(num(mf.group(1)))
            if STUB.search(body):
                stubs.add(a)
    # Collapse repeated stores of the same vt in the same function.
    for b in bands.values():
        counts = collections.Counter((n, a, off) for n, a, off, _ in b['sites'])
        b['sites'] = [(n, a, off, c) for (n, a, off), c in sorted(counts.items())]
    return bands, dtors, allocs, stubs


def scan_bands(lo, hi):
    """Cheap pass-only seed: vt -> (first chunk, first function, hits, {chunk: hits}).

    Kept separate from corpus_index() so a caller can seed a pass without the
    corpus-wide dtor index (and so pass_index can reuse the full index once).
    """
    chunks = os.path.join(FLOOD, 'chunks')
    stop = hi + 1 if os.path.exists(os.path.join(chunks, 'chunk_%04d.txt' % (hi + 1))) else hi
    found = {}
    for n in range(lo, stop + 1):
        text = open(pass_measure.chunk_path(n), encoding='utf-8', errors='replace').read()
        heads = [(m.start(), int(m.group(1), 16)) for m in HDR.finditer(text)]
        pos = [h[0] for h in heads]
        for m in VT.finditer(text):
            i = bisect.bisect_right(pos, m.start()) - 1
            v = int(m.group(1), 16)
            if v not in found:
                found[v] = [n, heads[i][1] if i >= 0 else 0, 0, collections.Counter()]
            found[v][2] += 1
            found[v][3][n] += 1
    return found, stop


def slots(vt, nxt, dtors, stubs):
    """Resolve one vt's qword table; return (slots, note) with note for absent bytes."""
    end = min(nxt or vt + MAXQ * 8, vt + MAXQ * 8)
    out, note = [], None
    for qva in range(vt, end, 8):
        raw = img.read(qva, 8)
        if raw is None:
            note = qva
            break
        q = struct.unpack('<Q', raw)[0]
        s = img.section_at(q)
        if q == 0:
            out.append((qva - vt, 'null'))
        elif s and s[0] == '.text':
            tag = 'dtor' if q in dtors else 'stub' if q in stubs else 'code'
            extra = (' free=0x%x' % min(dtors[q])) if q in dtors else ''
            out.append((qva - vt, 'FUN_%x [%s%s]' % (q, tag, extra)))
        elif s:
            out.append((qva - vt, 'data %s+0x%x' % (s[0], q - s[1])))
        else:
            out.append((qva - vt, '0x%x' % q))
    return out, note


def site_text(sites, allocs):
    """Compact ctor/factory list: FUN@+off(sz …), cap 3 with a +N tail."""
    parts = []
    for chunk, a, off, hits in sorted(sites, key=lambda r: (r[0], r[1])):
        sz = ','.join('0x%x' % s for s in sorted(allocs.get(a, ())))
        parts.append('FUN_%x@+0x%x(%s)' % (a, off, ('sz ' + sz) if sz else 'inplace'))
    return ', '.join(parts[:3]) + (' (+%d)' % (len(parts) - 3) if len(parts) > 3 else '')


def census(lo, hi, as_json=False):
    bands, dtors, allocs, stubs = corpus_index()
    seed, stop = scan_bands(lo, hi)
    addresses = sorted(bands)
    paired, matched, absent = 0, 0, []
    rows, by_chunk = [], collections.Counter()
    for v in sorted(seed):
        b = bands[v]
        j = bisect.bisect_right(addresses, v)
        nxt = addresses[j] if j < len(addresses) else None
        ss, note = slots(v, nxt, dtors, stubs)
        if note is not None:
            absent.append(v)
        ds = [(off, txt) for off, txt in ss if txt.startswith('FUN_') and ' [dtor' in txt]
        paired += bool(ds)
        dtor_txt = ', '.join('FUN_%s@+0x%x%s'
                             % (txt[4:txt.index(' [')], off,
                                '(free 0x%x)' % int(re.search(r'free=0x([0-9a-f]+)', txt).group(1), 16)
                                if ' free=' in txt else '')
                             for off, txt in ds[:3]) or '-'
        ctor_sizes = {s for _n, a, _off, _c in b['sites'] for s in allocs.get(a, ())}
        free_sizes = {int(m.group(1), 16) for _o, txt in ds
                      for m in [re.search(r'free=0x([0-9a-f]+)', txt)] if m}
        if ctor_sizes & free_sizes:
            matched += 1
        first_chunk, first_fun, hits, per_chunk = seed[v]
        by_chunk.update(per_chunk)
        rows.append({
            'vt': '0x%X' % v,
            'ctor': site_text(b['sites'], allocs),
            'dtor': dtor_txt,
            'slots': '%d/%d' % (sum(1 for _o, t in ss if t.startswith('FUN_')), len(ss)),
            'hits': hits,
            'sites': len(b['sites']),
            'first': 'chunk_%04d' % first_chunk,
            'first_fun': 'FUN_%x' % first_fun,
            'per_chunk': dict(sorted(per_chunk.items())),
        })
    if as_json:
        print(json.dumps({
            'range': [lo, hi], 'look_ahead': stop > hi, 'bands': len(seed),
            'paired_dtor': paired, 'size_matched': matched,
            'absent_slots': ['0x%X' % v for v in absent],
            'by_chunk': dict(sorted(by_chunk.items())), 'rows': rows}, indent=1))
        return 0
    print('== vtable census, chunks %04d-%04d%s =='
          % (lo, hi, ' + look-ahead' if stop > hi else ''))
    print('bands: %d, corpus-wide ctor/factory sites: %d, paired with a deleting dtor: %d '
          '(ctor alloc size == dtor free size: %d), slots read from image: %d'
          % (len(seed), sum(r['sites'] for r in rows), paired, matched,
             len(seed) - len(absent)))
    print('by chunk: %s' % ', '.join('chunk_%04d x%d' % (n, c)
                                    for n, c in sorted(by_chunk.items())))
    for r in rows:
        print('%s  ctor %s  dtor %s  slots=%s  refs=%d  first=%s'
              % (r['vt'], r['ctor'], r['dtor'], r['slots'], r['hits'], r['first']))
    if absent:
        print('%d band(s) have no image bytes for their slots (e.g. %s) -- '
              'python scripts/img.py export 0x<vt> 0x20'
              % (len(absent), ', '.join('0x%X' % v for v in absent[:3])), file=sys.stderr)
    return 0


def check():
    """Assert the literal/offset/ctors parser and the slot-pair format."""
    assert num('0x20') == 32 and num('2000') == 2000
    assert store_offset('puVar1[3]') == 0x18
    assert store_offset('*(longlong **)(param_1 + 0x10)') == 0x10
    assert int(VT.search('*param_1 = &PTR_tls_callback_0_143279450;').group(1), 16) == 0x143279450
    assert FREE.search('func_0x000141baff90(param_1,2000);').group(1) == '2000'
    assert ALLOC.search('FUN_141baff30(0x7d0,0);').group(1) == '0x7d0'
    assert site_text([(1153, 0x1418f96b0, 0, 2)], {}) == 'FUN_1418f96b0@+0x0(inplace)'
    print('check: OK')
    return 0


def main(argv):
    if '--check' in argv:
        return check()
    pos = [a for a in argv if a.isdigit()]
    if len(pos) != 2 or len(pos) != len([a for a in argv if not a.startswith('--')]):
        print(__doc__.strip())
        return 2
    lo, hi = int(pos[0]), int(pos[1])
    if lo > hi:
        print('vt_census: want FIRST <= LAST')
        return 2
    return census(lo, hi, '--json' in argv)


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv[1:]))
    except BrokenPipeError:      # e.g. `| head` / `Select-Object -First N`
        os._exit(0)
