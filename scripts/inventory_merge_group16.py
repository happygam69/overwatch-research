#!/usr/bin/env python3
"""Merge inventory_parts/group_16.jsonl into the canonical inventory + state.

Reads the staged part (new entities INV-0757..INV-0794 + continue directives),
applies the continues to the existing entities, re-sorts inventory.jsonl by
address, and rewrites inventory_state.json (counts, groups, coverage, notes,
name_to_id, next_group). Historical records are never touched.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PART = os.path.join(ROOT, 'inventory_parts', 'group_16.jsonl')
INV = os.path.join(ROOT, 'inventory.jsonl')
STATE = os.path.join(ROOT, 'inventory_state.json')
MANIFEST = os.path.join(ROOT, 'ranges_groups', 'manifest.json')
GROUP = 'group_16'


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
    next_num = 757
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
            'first': 'chunk_1761.txt',
            'last': 'chunk_1857.txt',
        },
        'passes': '213-225 (13 records, all after pass 22 -- no post-hoc appendix; every record read line by line per its method section; every record quotes one pass_index.py run verbatim and re-verifies its >1-KiB gaps with pdata_gaps.py (213-216/218-221/224-225 zero holes/offcuts, 217 one pdata-covered ledger-75 artifact, 222 one pdata-covered hole + two offcuts, 223 one offcut); each pass closes or opens a numbered thread: the zlib core + SQLite opens (213, T-213), the SQLite write/compiler half (214), select/VDBE/pragma/vtab/fts3/rtree/geopoly/fts5 (215-216), the VDBE interpreter + lemon parser + WAL + WHERE (217-218), SQLite closes + the second LZ4 instance + pm_dx12 (219), pm_dx11 + the deferred-context interpreter (220), libwebm + BC tier + crypto library (221), UCRT + Oodle opens (222-223), the Oodle Kraken/Leviathan kernels (224), the Oodle codecs tail (225, T-224))',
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
            'end': '0x1427313a0',
        },
        'note': state['coverage'].get('note', '') if isinstance(state['coverage'], dict) else '',
    }
    state['next_group'] = 'group_17'

    # name_to_id: add new canonical names + their aliases
    for e in new_entities:
        state['name_to_id'][e['name']] = e['id']
        for a in e['aliases']:
            state['name_to_id'].setdefault(a, e['id'])

    # notes: retire the group_15 closing notes, append the group_16 notes
    state['notes'] = [
        n for n in state['notes']
        if 'inventory_parts/group_15.jsonl' not in n
        and 'working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_15' not in n
    ]
    state['notes'].extend([
        'Pass numbering: group_16 covers passes 213-225 in 13 records (0x142521c70-0x1427313a0); pass numbers are taken from each record\'s own heading.',
        'Id continuity: group_16\'s %d new entities take INV-0757..INV-%04d in address order at first merge; the part carries the third-party runtime belt whole (the zlib core, the SQLite 3.45.2 amalgamation with its 23 component tiers, the second LZ4 instance, the Prism graphics platform with its four backends, libwebm, the BC platform-support tier, the embedded crypto library, the UCRT belt and the Oodle head) with data-side anchors at their in-range consumer addresses, so inventory.jsonl stays address-sorted with them after the .text entities.' % (len(new_entities), next_num - 1),
        'No entity-entity merges in group_16: every cross-group construct sighted in passes 213-225 was absorbed as new occurrences into the existing entities (17 continued entities; the key continuations are the async-IO family INV-0472, the DEFLATE inflate family INV-0001 (the zlib core is a new library entity beside it), the anti-tamper traps INV-0048, the CRT math band INV-0282, the CRT primitives INV-0029, the upscaler wrappers INV-0563/0587, the PDB build-path roots INV-0522 (the libwebm version string and the Oodle build-tree prefix), the streaming tier umbrella INV-0596, the printf engine INV-0463, the wyhash family INV-0494, the MD5/SHA-1 families INV-0470/0460, the FNV-1a gates INV-0525/0517, the thread pools INV-0062 and the teMoviePlayer tier INV-0567 (the libwebm muxer as its writer side)).',
        'Generator drift resolved: the committed g16 generator scripts did not reproduce three hand-corrected occurrence spans in the committed part (INV-0783 pass 220, INV-0789 pass 222, INV-0792 pass 223 -- each re-anchored to an address literal in its own record for traceability); the generator was updated to match the corrected part, so inventory_part_group16.py now regenerates it byte-identically.',
        'Confidence roll-up: all %d new entities are evidence (their summaries quote the records\' own findings and naming; version identities rest on the records\' own string/constant evidence -- the SQLite amalgamation tag and "SQLite format 3" magic, the LZ4_compress_HC_continue PDB symbol, the libwebm version format, the Oodle v:\\devel build-tree prefix).' % len(new_entities),
        'The names index is unchanged: group_16 records carry no Post-hoc string inventory appendix (passes 213-225), so scripts/inventory_names.py --write regenerates the same rows and the audit\'s names_index check is unaffected.',
        'No historical record, CODE_MAP.md, SYNTHESIS.md, docs/ or state.json was modified; the working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_16.jsonl was already staged (commit dd65637) and is merged here unchanged.',
    ])
    state['merge_note'] = (
        'No entity-entity merges in group_16: every cross-group construct sighted '
        'in passes 213-225 was absorbed as new occurrences into the existing '
        'entities (17 continued entities; the key continuations are the async-IO '
        'family INV-0472, the DEFLATE inflate family INV-0001 (the zlib 1.2.x '
        'core is a new library entity beside the family), the anti-tamper traps '
        'INV-0048, the CRT math band INV-0282, the CRT primitives INV-0029, the '
        'upscaler wrappers INV-0563/0587 (the Streamline interposers and the '
        'pm_dxgi rows), the PDB build-path roots INV-0522 (the libwebm version '
        'string and the 224 Oodle build-tree prefix), the streaming tier '
        'umbrella INV-0596 (the second LZ4 instance\'s consumer closed by '
        'crossref), the printf engine INV-0463, the wyhash family INV-0494, the '
        'MD5/SHA-1 families INV-0470/0460 (the BC-tier trio and the SHA-1 '
        'whole), the FNV-1a gates INV-0525/0517 (the pm_dxgi driver hash), the '
        'thread pools INV-0062 (the pm_dx11 deferred work pump) and the '
        'teMoviePlayer tier INV-0567 (the libwebm muxer as its writer side)).'
    )

    with open(STATE, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
        f.write('\n')

    print('merged: %d entities, %d occurrences; group_16 contributed %d entities, %d occurrences'
          % (len(inventory), total_occ, len(new_entities), group_occ))


if __name__ == '__main__':
    main()
