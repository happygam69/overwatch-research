#!/usr/bin/env python3
"""Merge inventory_parts/group_14.jsonl into the canonical inventory + state.

Reads the staged part (new entities + continue directives), applies the
continues to the existing entities, re-sorts inventory.jsonl by address, and
rewrites inventory_state.json (counts, groups, coverage, notes, name_to_id,
next_group). Historical records are never touched.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PART = os.path.join(ROOT, 'inventory_parts', 'group_14.jsonl')
INV = os.path.join(ROOT, 'inventory.jsonl')
STATE = os.path.join(ROOT, 'inventory_state.json')
MANIFEST = os.path.join(ROOT, 'ranges_groups', 'manifest.json')
GROUP = 'group_14'


def load_manifest_group():
    with open(MANIFEST, encoding='utf-8') as f:
        m = json.load(f)
    for g in m['groups']:
        if g['name'] == GROUP:
            return g
    raise SystemExit('group_14 not in manifest')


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
    next_num = 671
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
    group_occ = 0
    for e in inventory:
        for o in e['occurrences']:
            if o['record'] in set(group_files):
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
            'first': 'chunk_1572.txt',
            'last': 'chunk_1669.txt',
        },
        'passes': '189-200 (12 records, all after pass 22 -- no post-hoc appendix; every record read line by line per its method section; every record quotes one pass_index.py run verbatim and re-verifies its >1-KiB gaps with pdata_gaps.py (189 zero holes, 190 three pdata-covered funclet families, 191 one pdata-covered 231x window, 192 two ledger-75 artifacts, 193/194/195/196/199/200 zero holes, 197 one artifact + three obfuscated giant tails, 198 five artifacts + four offcuts); each pass closes or opens a numbered thread: the resolver belt T-184-2 advanced + T-177-1 advanced + the 0x142cb octet read in use (189), all pass-189 watch items read as bodies + the anti-tamper ladder family (190), the two look-ahead items + the callee belt read (191), T95-5 CLOSED with its 13 sibling threads + T192-1/2/3 opened (192), T192-1 CLOSED NEGATIVE + T193-3 answered + the listener belt half-read (193), T193-4 read as bodies + T194-1 opened (194), T-NEW cursor belt + merge-core blob (195), T195 CLOSED + two T-NEWs (196), five entry points of the obfuscated library + the 0x14248 log builder named (197), the offcut belt closed + MF/WebM/Vorbis/VP8 tiers (198), T-198 closed + the Battle.net client SDK + the Valve check + the 0x142c08e0x trio (199), T-199 bgs tail closed + the .pb.cc belt + the protobuf runtime target (200))',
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
            'end': '0x14233a2e0',
        },
        'note': state['coverage'].get('note', '') if isinstance(state['coverage'], dict) else '',
    }
    state['next_group'] = 'group_15'

    # name_to_id: add new canonical names + their aliases
    for e in new_entities:
        state['name_to_id'][e['name']] = e['id']
        for a in e['aliases']:
            state['name_to_id'].setdefault(a, e['id'])

    # notes: retire the group_13 closing notes, append the group_14 notes
    state['notes'] = [
        n for n in state['notes']
        if 'inventory_parts/group_13.jsonl' not in n
        and 'working tree changes inventory.jsonl, inventory_state.json, inventory_parts/group_13' not in n
    ]
    state['notes'].extend([
        'Pass numbering: group_14 covers passes 189-200 in 12 records (0x14213a310-0x14233a2e0); pass numbers are taken from each record\'s own heading.',
        'Id continuity: group_14\'s %d new entities take INV-0671..INV-%04d in address order at first merge; three of them are data-side constructs outside the group\'s .text range (the WWise page families, the obfuscated-ladder constants and the fmix64 hash law anchor at their in-range consumer addresses) so inventory.jsonl stays address-sorted with them after the .text entities.' % (len(new_entities), next_num - 1),
        'No entity-entity merges: every cross-group construct sighted in passes 189-200 was absorbed as new occurrences into the existing entities (47 continued entities absorb 165 occurrences; the widest continuations are the XOR-8 page mechanism INV-0010 with one occurrence per record run (7 records), the manager tables INV-0453 (five new addresses incl. the two new bases _DAT_1439af028/_DAT_1439aef88), the schema API INV-0399 (T95-5 CLOSED whole), the hash families C/A/F (INV-0075/0057/0229), the S-box INV-0439 (consumers #20-21), the Vivox/voice tiers INV-0053/0193, the protobuf tiers INV-0388/0400, and the UI tiers INV-0170/0199/0498).',
        'Group_14 continuations resolved by constants: the records\' own labels carry the merges (the pass-191 "fxhash probe id*0x40000+~id, *0x15, *0x41" of FUN_1421a9960 is hash A INV-0057; the pass-191 "fxhash id remove id*0x200000+~id, *0x109, *0x15, *0x80000001" of FUN_1421b2a30 is hash C INV-0075; the pass-192 "hash-D-variant *0x40000+~id -> x0x15 -> x0x41" is hash A again and the "*0x1001+0x7ed55d16" id maps are family F INV-0229; the pass-197/199 fmix64 finalizer is the legacy -0xae502812aa7333 family recorded in INV-0486\'s belt and left as the bgs SDK\'s own map hash; the pass-196 "-0xae502812aa7333 * -0x3b314601e57a13ad" hash-A ladder over the 0x90-slot map continues INV-0057) -- every continuation was made on exact ladder/table constants quoted by the record.',
        'Confidence roll-up: all %d new entities are evidence (their summaries quote the records\' own findings and naming); the one inference-flavoured item (the movie-playback subsystem naming from the MP-/movie-playback literals) is carried in the record\'s own evidence/inference split and stays evidence at the entity level per the record\'s "evidence: the trace strings + the complete state machine" line.' % len(new_entities),
        'The names index is unchanged: group_14 records carry no Post-hoc string inventory appendix (passes 189-200), so scripts/inventory_names.py --write regenerates the same rows and the audit\'s names_index check is unaffected.',
        'No historical record, CODE_MAP.md, SYNTHESIS.md, docs/ or state.json was modified; the working tree changes inventory.jsonl, inventory_state.json, inventory_parts/group_14.jsonl and INVENTORY_PROTOCOL.md (coverage snapshot only).',
    ])
    state['merge_note'] = (
        'No entity-entity merges in group_14: every cross-group construct sighted in passes 189-200 '
        'was absorbed as new occurrences into the existing entities (47 continued entities, 165 '
        'occurrences; the key continuations are the XOR-8 page mechanism INV-0010 with one '
        'occurrence per decoded-page run across seven records, the manager tables INV-0453 '
        '(the new addresses _DAT_1439aeff0/_DAT_1439aefe8/_DAT_1439aef88 and the two new '
        'bases _DAT_1439af028/_DAT_1439af010 with 8 total ladder sightings), the schema API '
        'INV-0399 read whole (T95-5 CLOSED), the hash families A/C/F resolved by exact ladder '
        'constants, the S-box INV-0439 consumers #20-21, the Vivox/voice-client tiers '
        'INV-0053/0193/0161, the protobuf tiers INV-0388/0400 (the voice telemetry and the '
        'pb runtime belt), the UI tiers INV-0170/0199/0498/0476/0371, the bitstream codec '
        'INV-0071, the SSO kit INV-0444, the allocator/library INV-0055, the lazy-init '
        'INV-0469, the JSON DOM INV-0096, and the Battle.net web tiers INV-0458/0160/0455).'
    )

    with open(STATE, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
        f.write('\n')

    print('merged: %d entities, %d occurrences; group_14 contributed %d entities, %d occurrences'
          % (len(inventory), total_occ, len(new_entities), group_occ))


if __name__ == '__main__':
    main()
