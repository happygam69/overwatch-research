#!/usr/bin/env python3
"""Merge inventory_parts/group_17.jsonl into the canonical inventory + state.

Reads the staged part (new entities INV-0795.. + continue directives),
applies the continues to the existing entities, re-sorts inventory.jsonl by
address, and rewrites inventory_state.json (counts, groups, coverage, notes,
name_to_id, next_group). Historical records are never touched.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PART = os.path.join(ROOT, 'inventory_parts', 'group_17.jsonl')
INV = os.path.join(ROOT, 'inventory.jsonl')
STATE = os.path.join(ROOT, 'inventory_state.json')
MANIFEST = os.path.join(ROOT, 'ranges_groups', 'manifest.json')
GROUP = 'group_17'


def load_manifest_group():
    with open(MANIFEST, encoding='utf-8') as f:
        m = json.load(f)
    for g in m['groups']:
        if g['name'] == GROUP:
            return g
    raise SystemExit('%s not in manifest' % GROUP)


def span_sort_key(span):
    s = span['start'][2:]
    prefix = ''
    for ch in s:
        if ch in '0123456789abcdef':
            prefix += ch
        else:
            break
    return int(prefix, 16)


def union_span(occurrences):
    lo = None
    hi = None
    for o in occurrences:
        raw = o['address_span']
        parts = raw.split('\u2013')
        vals = []
        for p in parts:
            p = p.strip()
            body = p[2:] if p.startswith('0x') else p
            prefix = ''
            wild = 0
            for ch in body:
                if ch in '0123456789abcdef':
                    prefix += ch
                else:
                    wild += 1
            v = int(prefix, 16)
            if wild:
                v_lo = v << (4 * wild)
                v_hi = v_lo + (1 << (4 * wild)) - 1
            else:
                v_lo = v_hi = v
            vals.append((v_lo, v_hi))
        o_lo = min(v[0] for v in vals)
        o_hi = max(v[1] for v in vals)
        lo = o_lo if lo is None else min(lo, o_lo)
        hi = o_hi if hi is None else max(hi, o_hi)
    return lo, hi


def fmt(v):
    return '0x%x' % v


def main():
    with open(PART, encoding='utf-8') as f:
        part = [json.loads(l) for l in f if l.strip()]
    with open(INV, encoding='utf-8') as f:
        inventory = [json.loads(l) for l in f if l.strip()]
    with open(STATE, encoding='utf-8') as f:
        state = json.load(f)

    by_id = {e['id']: e for e in inventory}
    names = {e['name'] for e in inventory}

    new_entities = [e for e in part if 'id' in e]
    continues = [c for c in part if 'continue' in c]

    # 1. ids already assigned in the part file (address order of the union of
    #    occurrence spans); verify no duplicates and no existing collisions.
    seen = set()
    for e in new_entities:
        if e['id'] in by_id or e['id'] in seen:
            raise SystemExit('duplicate/allocated id: %s' % e['id'])
        seen.add(e['id'])
    next_num = 795
    while ('INV-%04d' % next_num) in seen:
        next_num += 1

    # 2. apply continues: append occurrences, widen the span
    for c in continues:
        target = by_id.get(c['continue'])
        if target is None:
            raise SystemExit('continue target missing: %s' % c['continue'])
        target['occurrences'].extend(c['occurrences'])
        lo, hi = union_span(target['occurrences'])
        cur_lo = int(target['address_span']['start'], 16)
        cur_hi = int(target['address_span']['end'], 16)
        new_lo, new_hi = min(cur_lo, lo), max(cur_hi, hi)
        if (new_lo, new_hi) != (cur_lo, cur_hi):
            target['address_span'] = {'start': fmt(new_lo), 'end': fmt(new_hi)}

    # 3. add new entities (recompute the span as the union of occurrence spans)
    for e in new_entities:
        if e['name'] in names:
            raise SystemExit('duplicate canonical name: %s' % e['name'])
        names.add(e['name'])
        lo, hi = union_span(e['occurrences'])
        e['address_span'] = {'start': fmt(lo), 'end': fmt(hi)}
        by_id[e['id']] = e
        inventory.append(e)

    # 4. sort by address-span start (stable, ids keep assignment order)
    inventory.sort(key=lambda e: span_sort_key(e['address_span']))

    with open(INV, 'w', encoding='utf-8') as f:
        for e in inventory:
            f.write(json.dumps(e, ensure_ascii=False) + '\n')

    # 5. update state
    mg = load_manifest_group()
    total_occ = sum(len(e['occurrences']) for e in inventory)
    kind = {}
    conf = {}
    for e in inventory:
        kind[e['kind']] = kind.get(e['kind'], 0) + 1
        conf[e['confidence']] = conf.get(e['confidence'], 0) + 1
    state['counts'] = {
        'entities': len(inventory),
        'occurrences': total_occ,
        'by_kind': kind,
        'by_confidence': conf,
    }
    state['generated'] = '2026-12-26'
    state['source_group'] = state['source_group'] + ' + ' + GROUP

    group_files = ['ranges/' + n for n in mg['files']]
    group_files_set = set(group_files)
    group_occ = 0
    for e in inventory:
        for o in e['occurrences']:
            if o['record'] in group_files_set:
                group_occ += 1
    state['groups'][GROUP] = {
        'status': 'done',
        'records': len(mg['files']),
        'record_files': group_files,
        'text': {
            'start': mg['files'][0].split('-')[0],
            'end': mg['files'][-1].split('-')[1].split('.')[0],
        },
        'chunks': {
            'first': 'chunk_1858.txt',
            'last': 'chunk_1958.txt',
        },
        'passes': '226-238 (13 records, all after pass 22 -- no post-hoc appendix; every record read line by line per its method section; every record quotes one pass_index.py run verbatim and re-verifies its >1-KiB gaps with pdata_gaps.py (226/227/230/231 zero holes/offcuts clean outright, 228 one pdata-resolved ledger-75 giant, 229 one offcut artifact, 232/233 one pdata-verified stub/offcut each, 234-238 five consecutive fully-clean reports); each pass closes or opens a numbered thread: the Oodle newLZF/LZB/LRM body (226), the finisher/quantum/SuffixTrie2/newlzhc tail (227, T-224 CLOSED then corrected by 228), the TANS/arrays tail + the DS4 SDK + jemalloc opens (228, ledger 119/120), jemalloc 5.2.0 closes + FreeType opens (229), the FreeType driver belt (230), WinFNT/PCF/BDF/sfnt/rasterizer + zlib 1.1.4 + HarfBuzz 1.3.1 opens (231), the HB shaper machinery closes + NGX + the Wwise plugin FX tier opens (232), the FFT/convolution kernels + six FX families (233), AkFDNReverb closes the FX belt + the dlmalloc heap + the SoundEngine core opens (234), the Ogg/Opus/Vorbis source-codec belt + AkParametricEQ/PeakLimiter/PitchShifter + AkRoomVerb opens (235), AkRoomVerb closes the FX tier for good + Init/Term + the command interpreter (236), the .bnk/HIRC data tier (237), and the CAkLEngine render core + the VBAP/conversion-matrix engine (238))',
        'entities_contributed': len(new_entities),
        'occurrences': group_occ,
    }

    # coverage
    done_records = sum(g['records'] for g in state['groups'].values())
    state['coverage'] = {
        'records_done': done_records,
        'records_total': 275,
        'text': {
            'start': '0x140001000',
            'end': '0x1429425c0',
        },
        'note': state['coverage'].get('note', '') if isinstance(state['coverage'], dict) else '',
    }
    state['next_group'] = 'group_18'

    # name_to_id: add new canonical names + their aliases
    for e in new_entities:
        state['name_to_id'][e['name']] = e['id']
        for a in e['aliases']:
            state['name_to_id'].setdefault(a, e['id'])

    # notes: retire the group_15 closing notes, append the group_17 notes
    state['notes'] = [
        n for n in state['notes']
        if 'inventory_parts/group_16.jsonl' not in n
        and 'working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_16' not in n
    ]
    state['notes'].extend([
        'Pass numbering: group_17 covers passes 226-238 in 13 records (0x142731b60-0x1429425c0); pass numbers are taken from each record\'s own heading.',
        'Id continuity: group_17\'s %d new entities take INV-0795..INV-%04d in address order at first merge; the part carries the post-Oodle vendor-SDK strata whole (the Oodle body/tail codecs, the Sony DualShock/DualSense HID SDK, the embedded jemalloc 5.2.0, the embedded FreeType font library + HarfBuzz 1.3.1 + the zlib 1.1.4 wrapper, the NVIDIA NGX loader, and the Wwise 2022.1 SoundEngine with its plugin FX tier, source-codec belt, command/render core, HIRC data tier and VBAP/conversion-matrix engine) with all anchors in-range, so inventory.jsonl stays address-sorted.' % (len(new_entities), next_num - 1),
        'No entity-entity merges in group_17: every cross-group construct sighted in passes 226-238 was absorbed as new occurrences into the existing entities (14 continued entities; the key continuations are the Oodle library INV-0794 extended by the 226-228 body/tail with the 228 ledger-119 boundary correction (the island ends 0x14277af60), the font engine INV-0498 gaining its rasteriser-library half, the WWise belt INV-0689 gaining the second 2022.1 integration, the input tier INV-0091 gaining the Sony pad SDK, the SBA allocator INV-0484 resolved against the identified jemalloc belt, the PDB build-path roots INV-0522 gaining the D:\DEV\Prometheus tree, the DEFLATE family INV-0001 gaining the FreeType-internal zlib 1.1.4 instance, the TLS-guard idiom INV-0013 with the Wwise magic-statics, the introsort family INV-0084 with the Oodle sort set, the CRT primitives INV-0029 with the memset/memcpy/qsort consumers, the thread pools INV-0062 with the AudioMgr JobMgr, the container library INV-0055 with the 27-prime rehash family, the winapi tier INV-0488 with the Wwise delayed-import consumers, and the 191 sample-stream tier INV-0691 distinguished from the 2022.1 belt\'s own codec streams).',
        'Confidence roll-up: 30 of the %d new entities are evidence (their summaries quote the records\' own findings and string/constant evidence -- the Oodle source-file inventory, the DS4 VID/PID set, the jemalloc 5.2.0 version string, the FreeType/HarfBuzz assert-path trees, the NGX export names, the Wwise licence GUID and the quoted thread/task names); 1 is mixed (the dlmalloc-shaped SoundEngine heap, whose malloc-family identity is the record\'s own shape-inference while the belt\'s extent and consumption are evidence).' % len(new_entities),
        'The names index is unchanged: group_17 records carry no Post-hoc string inventory appendix (passes 226-238), so scripts/inventory_names.py --write regenerates the same rows and the audit\'s names_index check is unaffected.',
        'No historical record, CODE_MAP.md, SYNTHESIS.md, docs/ or state.json was modified; the working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_17.jsonl is new (built by scripts/g17_entities_{a,b,c,d}.py via scripts/inventory_part_group17.py).',
    ])
    state['merge_note'] = (
        'No entity-entity merges in group_17: every cross-group construct sighted '
        'in passes 226-238 was absorbed as new occurrences into the existing '
        'entities (14 continued entities; the widest are the Oodle library '
        'INV-0794 (three occurrences covering the 226 body, the 227 tail and the '
        '228 ledger-119 boundary correction), the font engine INV-0498 (the '
        'FreeType rasteriser half + the HarfBuzz shaper half), the WWise belt '
        'INV-0689 (the second 2022.1 integration) and the input tier INV-0091 '
        '(the Sony pad SDK); the rest are single-sight idiom/consumer '
        'continuations: INV-0484 (the JeMalloc metrics resolved against the '
        'identified 5.2.0 belt), INV-0522 (the D:\DEV\Prometheus build tree), '
        'INV-0001 (the FreeType-internal zlib 1.1.4), INV-0013 (the Wwise '
        'magic-statics), INV-0084 (the Oodle sort set), INV-0029 (the CRT '
        'workhorses from their biggest consumer), INV-0062 (the AudioMgr '
        'JobMgr), INV-0055 (the 27-prime rehash family), INV-0488 (the Wwise '
        'delayed-import consumers) and INV-0691 (the 191 belt\'s stream tier '
        'distinguished from the 2022.1 belt\'s own).'
    )

    with open(STATE, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
        f.write('\n')

    print('merged: %d entities, %d occurrences; group_17 contributed %d entities, %d occurrences'
          % (len(inventory), total_occ, len(new_entities), group_occ))


if __name__ == '__main__':
    main()
