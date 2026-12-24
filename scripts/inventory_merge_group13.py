#!/usr/bin/env python3
"""Merge inventory_parts/group_13.jsonl into the canonical inventory + state.

Reads the staged part (new entities INV-0630..INV-0670 + continue directives),
applies the continues to the existing entities, re-sorts inventory.jsonl by
address, and rewrites inventory_state.json (counts, groups, coverage, notes,
name_to_id, next_group). Historical records are never touched.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PART = os.path.join(ROOT, 'inventory_parts', 'group_13.jsonl')
INV = os.path.join(ROOT, 'inventory.jsonl')
STATE = os.path.join(ROOT, 'inventory_state.json')
MANIFEST = os.path.join(ROOT, 'ranges_groups', 'manifest.json')
GROUP = 'group_13'


def load_manifest_group():
    with open(MANIFEST, encoding='utf-8') as f:
        m = json.load(f)
    for g in m['groups']:
        if g['name'] == GROUP:
            return g
    raise SystemExit('group_13 not in manifest')


def span_sort_key(span):
    # band notation truncates at the first non-hex char for sort keys only
    s = span['start'][2:]
    prefix = ''
    for ch in s:
        if ch in '0123456789abcdef':
            prefix += ch
        else:
            break
    return int(prefix, 16)


def occ_sort_key(o):
    s = o['address_span'].split('–')[0].strip()
    body = s[2:] if s.startswith('0x') else s
    prefix = ''
    for ch in body:
        if ch in '0123456789abcdef':
            prefix += ch
        else:
            break
    return int(prefix, 16) if prefix else 0


def union_span(occurrences):
    # parse each occurrence span (en-dash or single) into (lo, hi) ints,
    # resolving abbreviated short forms/bands conservatively via prefix math
    lo = None
    hi = None
    for o in occurrences:
        raw = o['address_span']
        parts = raw.split('–')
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

    # 1. apply continues: append occurrences, widen the span, extend summary tail
    for c in continues:
        target = by_id.get(c['continue'])
        if target is None:
            raise SystemExit('continue target missing: %s' % c['continue'])
        target['occurrences'].extend(c['occurrences'])
        lo, hi = union_span(target['occurrences'])
        # keep entity span only if wider (far-band anchors already accounted)
        cur_lo = int(target['address_span']['start'], 16)
        cur_hi = int(target['address_span']['end'], 16)
        new_lo, new_hi = min(cur_lo, lo), max(cur_hi, hi)
        if (new_lo, new_hi) != (cur_lo, cur_hi):
            target['address_span'] = {'start': fmt(new_lo), 'end': fmt(new_hi)}

    # 2. add new entities (recompute the span as the union of occurrence spans)
    for e in new_entities:
        if e['name'] in names:
            raise SystemExit('duplicate canonical name: %s' % e['name'])
        names.add(e['name'])
        lo, hi = union_span(e['occurrences'])
        e['address_span'] = {'start': fmt(lo), 'end': fmt(hi)}
        by_id[e['id']] = e
        inventory.append(e)

    # 3. sort by address-span start (stable, ids keep assignment order)
    inventory.sort(key=lambda e: span_sort_key(e['address_span']))

    with open(INV, 'w', encoding='utf-8') as f:
        for e in inventory:
            f.write(json.dumps(e, ensure_ascii=False) + '\n')

    # 4. update state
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

    # group entry
    group_occ = 0
    for e in inventory:
        for o in e['occurrences']:
            if o['record'] in set('ranges/' + n for n in mg['files']):
                group_occ += 1
    state['groups'][GROUP] = {
        'status': 'done',
        'records': len(mg['files']),
        'record_files': ['ranges/' + n for n in mg['files']],
        'text': {
            'start': mg['files'][0].split('-')[0],
            'end': mg['files'][-1].split('-')[1].split('.')[0],
        },
        'chunks': {
            'first': 'chunk_1503.txt',
            'last': 'chunk_1571.txt',
        },
        'passes': '180-188 (9 records, all after pass 22 -- no post-hoc appendix; every record read line by line per its method section; every record quotes one pass_index.py run verbatim and re-verifies its >1-KiB gaps with pdata_gaps.py (passes 180/183/184/185/186 zero holes; pass 181 two pdata-covered funclet families; pass 182 one pdata-covered body; pass 187 two ledger-75 artifacts; pass 188 one 146x window funclet cascade); each pass closes or opens a numbered thread: T179-1 CLOSED (180), T180-1 read (181), T181-1 CLOSED (182), T182-1 CLOSED (183), T183-1 CLOSED (184), T184-1 CLOSED (185), T185-1 CLOSED (186), T186-1 CLOSED (187), T184-2 advanced + T177-1 partially closed + T32 far window resolved (188))',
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
            'end': '0x142139a70',
        },
        'note': state['coverage'].get('note', '') if isinstance(state['coverage'], dict) else '',
    }
    state['next_group'] = 'group_14'

    # name_to_id: add new canonical names + their aliases
    for e in new_entities:
        state['name_to_id'][e['name']] = e['id']
        for a in e['aliases']:
            state['name_to_id'].setdefault(a, e['id'])

    # notes: append the group_13 notes
    state['notes'] = [
        n for n in state['notes']
        if 'inventory_parts/group_12.jsonl' not in n and 'working tree changes inventory.jsonl, inventory_state.json, inventory_parts/group_12' not in n
    ]
    state['notes'].extend([
        'Pass numbering: group_13 covers passes 180-188 in 9 records (0x142044960-0x142139a70); pass numbers are taken from each record\'s own heading.',
        'Id continuity: group_13\'s 41 new entities take INV-0630..INV-0670 in address order at first merge; one of them is a data-side anchor outside the group\'s .text range (the 0x1441bac.. per-type channel dispatch-table band at 0x1441bac40, sighted through its in-range consumers FUN_1420a63a0/FUN_1420abaa0) so inventory.jsonl stays address-sorted with it after the .text entities.',
        'No entity-entity merges: every cross-group construct sighted in passes 180-188 was absorbed as new occurrences into the existing entities (23 continued entities, 73 occurrences; the widest: INV-0010 with 7 -- one per record, the XOR-8 page run 0x143aa07f8-0x143aa120c read through all nine passes).',
        'Group_13 merges resolved by constants: the records\' own labels drift again (the pass-182/183/185 "murmur-style bone-id hash" and "*0x1001+0x7ed55d16" ladder are the ledger-62 family F INV-0229 verbatim; the pass-184 "hash-A get-or-create" FUN_1420b1860 is hash C INV-0075 (the k*0x200000+~k ladder), while the pass-183 "hash-A-variant 0x40000/~k" FUN_1420a6250 is hash A INV-0057; the pass-186/187 "&DAT_14328d4b0 S-box table" is the pass-148 CRC-64 T-table INV-0439; the pass-180 "type-object barrier" FUN_141c524c0 is the pass-154 handle resolver of INV-0462) -- every merge was made on exact ladder/table constants, and each note quotes the record\'s own wording.',
        'Confidence roll-up: 40 of the 41 new entities are evidence (summaries quote the records\' own findings); 1 is mixed where the record\'s own labelled inference carries the framing (the fxhash-style 17-slot track hash -- the record labels the family "fxhash-style" by shape).',
        'The names index is unchanged: group_13 records carry no Post-hoc string inventory appendix (passes 180-188), so scripts/inventory_names.py --write regenerates the same rows and the audit\'s names_index check is unaffected.',
        'No historical record, CODE_MAP.md, SYNTHESIS.md, docs/ or state.json was modified; the working tree changes inventory.jsonl, inventory_state.json, inventory_parts/group_13.jsonl and INVENTORY_PROTOCOL.md (coverage snapshot only).',
    ])
    state['merge_note'] = (
        'No entity-entity merges in group_13: every cross-group construct sighted in passes 180-188 '
        'was absorbed as new occurrences into the existing entities (23 continued entities absorb 73 '
        'occurrences; the key continuations are the XOR-8 page mechanism INV-0010 with one occurrence '
        'per record, the masked-pointer ladder re-keyings INV-0046 (the third key set 0x6c3aa1633857406a, '
        'the owner-table fold 0x18317a531d116c0c/c14, the second +0x104 ladder slot), the hash families '
        '(C INV-0075, A INV-0057, F INV-0229) resolved by exact ladder constants, the CRC-64/S-box table '
        'INV-0439, the schema-API consumers INV-0399 (T95-5\'s first three in-range consumers + the '
        '0x1421c neighborhood sight), the manager tables INV-0453 (third/fourth addresses '
        '0x1439aeff0/0x1439af010), and the scene-object tier umbrella INV-0602 with its three quarter-reads.'
    )

    with open(STATE, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
        f.write('\n')

    print('merged: %d entities, %d occurrences; group_13 contributed %d entities, %d occurrences'
          % (len(inventory), total_occ, len(new_entities), group_occ))


if __name__ == '__main__':
    main()
