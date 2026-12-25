#!/usr/bin/env python3
"""Merge inventory_parts/group_20.jsonl into the canonical inventory + state.

Reads the staged part (new entities INV-0843.. + continue directives),
applies the continues to the existing entities, re-sorts inventory.jsonl by
address, and rewrites inventory_state.json (counts, groups, coverage, notes,
name_to_id, next_group = None -- the final group). Historical records are
never touched.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PART = os.path.join(ROOT, 'inventory_parts', 'group_20.jsonl')
INV = os.path.join(ROOT, 'inventory.jsonl')
STATE = os.path.join(ROOT, 'inventory_state.json')
MANIFEST = os.path.join(ROOT, 'ranges_groups', 'manifest.json')
GROUP = 'group_20'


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
    next_num = 843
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
        if any(o['pass'] < target['first_pass'] for o in c['occurrences']):
            target['first_pass'] = min(
                [o['pass'] for o in target['occurrences']])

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
            'first': 'chunk_2127.txt',
            'last': 'chunk_2227.txt',
        },
        'passes': ('264-276 (13 records, all after pass 22 -- no post-hoc appendix; every record read line by line per '
                   'its method section; every record quotes one pass_index.py run verbatim and re-verifies its >1-KiB '
                   'gaps with pdata_gaps.py (264 one pdata-resolved offcut, 265/266/268/269/270 zero holes/offcuts '
                   'clean outright with 265 the read\u2019s densest at 99.6% and 274 the cleanest at 100.1%, 267 one '
                   'pdata-resolved hole + 2 offcuts, 271 one pdata-resolved hole, 272 one pdata-resolved window '
                   'artifact + 5 offcuts + 1 giant, 273 one pdata-resolved hole + 1 offcut, 275 clean, 276 the 26 '
                   'stub-table gaps = IAT thunks, 17 offcut + 9 hole, pdata-verified)); the final-group arc: 264-267 the '
                   'Domino physics engine continuation and closure (the cook tail, the heightfield subsystem, the '
                   'joint census, the ragdoll, the cloth, the Delaunay tier, the hull builder named "Domino" by its own '
                   'warnings, the manifold census, the character-controller sweep, the tier ending 0x142cadf60-0x142d256xx), '
                   '267-268 the CustomGame schema-doc engine + CustomGame.pb.cc tier + the Contentful/rank-stat client, '
                   '268-271 the kind-id row-object library with the JamMessage runtime (T69-2 ANSWERED) + the ProTelemetry '
                   'Client pb tier + cmark named at 272, 272-273 the DXGI image tier + earcut + the Enlighten EEDC loader '
                   '+ the AWS S3 config, 273-275 the BNL SimpleCheckout browser + rapidjson + the Battle.net.client pb '
                   'tier + the second zstd instance closed whole, 275-276 the UCRT #2 + the QR generator + the '
                   'BNL_Browser/BNL_Scene out-of-process browser tier whole + the CRT #2 kernel + the atexit teardown '
                   'registrar belt -- THE FINAL PASS, the corpus read closes (2,228/2,228 chunks, 119,757/119,757 functions)'),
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
            'end': '0x142f2c360',
        },
        'note': state['coverage'].get('note', '') if isinstance(state['coverage'], dict) else '',
    }
    state['next_group'] = None

    # name_to_id: add new canonical names + their aliases
    for e in new_entities:
        state['name_to_id'][e['name']] = e['id']
        for a in e['aliases']:
            state['name_to_id'].setdefault(a, e['id'])

    # notes: retire the group_19 closing notes, append the group_20 notes
    state['notes'] = [
        n for n in state['notes']
        if 'inventory_parts/group_19.jsonl' not in n
        and 'working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_19' not in n
    ]
    state['notes'].extend([
        'Pass numbering: group_20 covers passes 264-276 in 13 records (0x142ccad80-0x142f2c360, the final group); pass numbers are taken from each record\u2019s own heading.',
        'Id continuity: group_20\u2019s 37 new entities take INV-0843..INV-0879 in address order at first merge (the first is the global type-object resolver FUN_141fd3a90, an out-of-range anchor sighted at 267; the last is the atexit teardown registrar belt); the part carries the Domino subsystem components (the cook tail, the heightfield subsystem, the narrowphase quartet, the hull runtime, the XPBD core, the joint belt, the ragdoll, the cloth, the Delaunay tier, the hull builder, the soft-body #2 instance tier, the manifold/clip belt, the character-controller sweep), the CustomGame schema-doc engine + pb tier + the Contentful/rank-stat client, the kind-id row-object library + its 0x142694 pool API, the JamMessage runtime, the ProTelemetry Client pb tier, cmark + utf8proc, the DXGI image tier + the bit-matrix solver + the cull kernels + earcut + the EEDC loader + the S3 config, the SimpleCheckout browser + rapidjson + the Battle.net.client pb tier + zstd #2, the UCRT #2 + the QR generator + the BNL_Browser/BNL_Scene tier + the teardown belt, and the two single-function components the records single out (FUN_141fd3a90, FUN_142159220); several carry out-of-range or band anchors, so inventory.jsonl stays address-sorted -- line number is not the id.',
        'No entity-entity merges in group_20: every cross-group construct sighted in passes 264-276 was absorbed as new occurrences into the existing entities (68 continue directives, 94 continued occurrences; the widest are INV-0446 (the _DAT_144188200 singleton\u2019s T-NEW-269a arc across eight passes, its role read at the final pass), INV-0842 (the Domino tier\u2019s four-pass continuation and closure), INV-0029 (the CRT workhorses incl. the memcpy kernel read in-range at 276 as the most-referenced corpus function), INV-0400 (three generated pb consumer belts), the kind-library support constants on INV-0450/INV-0055/INV-0013, and the ~40 far-band re-identifications -- the pass-1..16 0x142f0xxxx atexit anchors on INV-0020, the pass-44 0x142d26xxx anchors on INV-0212/0213, the Mongo-query/live-ops anchors on INV-0124/0125/0168, the JamMessage anchors on INV-0103/0329/0339/0104, and the image-tier anchors on INV-0498/0502/0568/0581/0523/0558/0570/0626/0649/0578/0567/0436/0469/0199/0729).',
        'Confidence roll-up: 34 of the 37 new entities are evidence (their summaries quote the records\u2019 own string/constant/shape evidence -- the dmHullBuilder warnings, the Contentful URL grammar, the CustomGame.pb.cc CHECK paths, the "earcut Node pool" tag, the "EEDC" magic, the S3Client key set, the BNL_Browser/BNL_Scene log tags, the zstd primes machine-verified, the cmark abort strings); 3 are mixed (the character-controller sweep and the bit-matrix solver, whose algorithm readings are the records\u2019 own labelled inferences, and the QR generator, whose qrcodegen identity is inference on evidence-grade mechanics).',
        'The names index is unchanged: group_20 records carry no Post-hoc string inventory appendix (passes 264-276), so scripts/inventory_names.py --write regenerates the same rows and the audit\u2019s names_index check is unaffected.',
        'No historical record, CODE_MAP.md, SYNTHESIS.md, docs/ or state.json was modified; the working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_20.jsonl is new (built by scripts/g20_entities_{a,b,c}.py via scripts/inventory_part_group20.py, pre-validated by scripts/g20_validate_part.py). Group_20 is the final group: next_group is null and the coverage totals reach all 275 records / the full .text 0x140001000-0x142f2c360.',
    ])
    state['merge_note'] = (
        'No entity-entity merges in group_20: every cross-group construct '
        'sighted in passes 264-276 was absorbed as new occurrences into the '
        'existing entities (68 continue directives, 94 continued occurrences; '
        'the widest are INV-0446 (the _DAT_144188200 singleton\u2019s T-NEW-269a '
        'arc, eight passes), INV-0842 (the Domino tier\u2019s four-pass continuation '
        'and closure), INV-0029 (the CRT workhorses incl. the memcpy kernel read '
        'at 276), INV-0400 (three generated pb consumer belts) and the ~40 '
        'far-band re-identifications (INV-0020\u2019s 0x142f0xxxx atexit anchors, '
        'INV-0212/0213\u2019s 0x142d26xxx, INV-0124/0125/0168\u2019s Mongo-query band, '
        'INV-0103/0329/0339/0104\u2019s JamMessage band, and the image-tier anchors '
        'on INV-0498/0502/0568/0581/0523/0558/0570/0626/0649/0578/0567/0436/'
        '0469/0199/0729).'
    )

    with open(STATE, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
        f.write('\n')

    print('merged: %d entities, %d occurrences; group_20 contributed %d entities, %d occurrences'
          % (len(inventory), total_occ, len(new_entities), group_occ))


if __name__ == '__main__':
    main()
