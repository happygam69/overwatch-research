#!/usr/bin/env python3
"""Merge inventory_parts/group_19.jsonl into the canonical inventory + state.

Reads the staged part (new entities INV-0834.. + continue directives),
applies the continues to the existing entities, re-sorts inventory.jsonl by
address, and rewrites inventory_state.json (counts, groups, coverage, notes,
name_to_id, next_group). Historical records are never touched.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PART = os.path.join(ROOT, 'inventory_parts', 'group_19.jsonl')
INV = os.path.join(ROOT, 'inventory.jsonl')
STATE = os.path.join(ROOT, 'inventory_state.json')
MANIFEST = os.path.join(ROOT, 'ranges_groups', 'manifest.json')
GROUP = 'group_19'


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
    next_num = 834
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
            'first': 'chunk_2042.txt',
            'last': 'chunk_2126.txt',
        },
        'passes': ('251-263 (13 records, all after pass 22 -- no post-hoc appendix; every record read line by line per '
                   'its method section; every record quotes one pass_index.py run verbatim and re-verifies its >1-KiB '
                   'gaps with pdata_gaps.py (251/252/253/255/257/261/262 zero holes/offcuts clean outright, 254 one '
                   'pdata-resolved ledger-75 hole artifact, 256 one pdata-resolved ledger-75 giant artifact, 258 the '
                   'cleanest class + 98.8% the read\'s densest fill, 259 one pdata-resolved ledger-75 hole, 260 two '
                   'pdata-resolved ledger-75 holes + one offcut, 263 four pdata-resolved ledger-75 holes)); each pass '
                   'closes or opens a numbered thread: the Enlighten belt closes whole (251, T-247-1 CLOSED) and the '
                   'libvpx VP8/VP9 belt opens (251, T-251-1), the encoder mid tier + the vpx_dsp SSE2 kernel band '
                   '(252), the fwd-txfm rd arm band incl. the corpus max FUN_142b567b0 571,552 B (253), the '
                   'encoder-DSP band (254), the decoder DSP idct_add set + the loop-filter tier (255), the '
                   'loop-filter drivers + the VP8 decoder + the VP9 readers (256), the VP8 encoder whole (257), the '
                   '0x142be... transform/quant cluster closed (258, T-256-2 CLOSED), the VP8 RD/token/bitstream tier '
                   '+ the belt CLOSES (259, T-251-1 CLOSED), the vendor-extension tier whole + libcurl #2 opens '
                   '(260), the row/vector container instantiation tier opens (261), the container tier closes whole '
                   '+ the BNetCommon pb tier opens (262), and the locale belt whole + the Domino physics engine '
                   'opens with the container closure confirmed (263)'),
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
            'end': '0x142cca460',
        },
        'note': state['coverage'].get('note', '') if isinstance(state['coverage'], dict) else '',
    }
    state['next_group'] = 'group_20'

    # name_to_id: add new canonical names + their aliases
    for e in new_entities:
        state['name_to_id'][e['name']] = e['id']
        for a in e['aliases']:
            state['name_to_id'].setdefault(a, e['id'])

    # notes: retire the group_18 closing notes, append the group_19 notes
    state['notes'] = [
        n for n in state['notes']
        if 'inventory_parts/group_18.jsonl' not in n
        and 'working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_18' not in n
    ]
    state['notes'].extend([
        'Pass numbering: group_19 covers passes 251-263 in 13 records (0x142b10c90-0x142cca460); pass numbers are taken from each record\'s own heading.',
        'Id continuity: group_19\'s 9 new entities take INV-0834..INV-0842 in address order at first merge; the part carries the libvpx belt whole (the subsystem entity + the corpus-maximum kernel as its own component), the Enlighten GeoCore/GeoBase root band as the solve core\'s closing tier, the GPU vendor-extension tier, the second libcurl instance, the row/vector container instantiation tier, the BNetCommon pb + presence-field tier, the locale/message-format belt and the Domino ("dm") physics engine opening, all with in-range anchors, so inventory.jsonl stays address-sorted; INV-0834\'s span (0x142b10c90) precedes some earlier-group far-band anchors in file order -- line number is not the id.',
        'No entity-entity merges in group_19: every cross-group construct sighted in passes 251-263 was absorbed as new occurrences into the existing entities (17 continued entities, 31 occurrences; the widest are the CRT primitives INV-0029 with the belt\'s mem* pair at its densest (four passes), the SSO string kit INV-0444 with the container tier\'s string primitives (three passes), the carried T-231 FT-tail lines INV-0498 (five passes), the central allocator INV-0450 with the container tier\'s allocator pair, the container/allocator library INV-0055 with the murmur3-fmix64 house idiom, the introsort family INV-0084 with the collation + adapter sorts, the thread pools INV-0062 with the libvpx row-threaded encode + the physics job fan, the 181-B TLS-guard idiom INV-0013 with the dmBody/dmFixture magic-statics, the UCRT belt INV-0793 with the delayload fragment + the POD-resize mem* reuse, the build-path strings INV-0522 with the Worker\\2_25_0_1 BNetCommon stamp, the first libcurl INV-0492 with the two-instance distinction, the pb SDK belt INV-0728 with the three-belt consumer census, the pb runtime INV-0400 with the enriched T93-5 consumer map, the Enlighten solve core INV-0833 with the root-band closure, and the 0x142cbxxxx far-band anchor INV-0174 re-identified as the Domino physics tier).',
        'Confidence roll-up: 8 of the 9 new entities are evidence (their summaries quote the records\' own findings and string/constant evidence -- the verbatim VPX assert catalogue, the 0x9d 0x01 0x2a/0x49 0x83 0x42 sync codes, the cpi->/td->/ctx-> strings, the ADL2_*/_INTC_* name walls, the curl magic 0xc0dedbad/0xbab1e + the Netscape header verbatim, the vector law + the SSO sentinel, the Presence.pb.cc/Authentication.pb.cc assert paths, the "dmBody"/"dmFixture" field-name tables); 1 is mixed (the Domino physics engine, whose "dynamics-module namespace" reading and docs-side Domino naming are the record\'s own labelled inference while the field-name tables, the packed-handle grammar and the structural whole are evidence).',
        'The names index is unchanged: group_19 records carry no Post-hoc string inventory appendix (passes 251-263), so scripts/inventory_names.py --write regenerates the same rows and the audit\'s names_index check is unaffected.',
        'No historical record, CODE_MAP.md, SYNTHESIS.md, docs/ or state.json was modified; the working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_19.jsonl is new (built by scripts/g19_entities_{a,b,c}.py via scripts/inventory_part_group19.py, pre-validated by scripts/g19_validate_part.py).',
    ])
    state['merge_note'] = (
        'No entity-entity merges in group_19: every cross-group construct '
        'sighted in passes 251-263 was absorbed as new occurrences into the '
        'existing entities (17 continued entities, 31 occurrences; the widest '
        'are INV-0029 (the CRT workhorses at their densest, four passes), '
        'INV-0444 (the container tier\'s SSO string primitives), INV-0498 '
        '(the carried T-231 FT-tail lines, five passes), INV-0450 (the '
        'container tier\'s allocator pair), INV-0055 (the murmur3-fmix64 '
        'house idiom), INV-0084 (the collation + adapter sorts), INV-0062 '
        '(the libvpx row-threaded encode + the physics job fan), INV-0013 '
        '(the dmBody/dmFixture magic-statics), INV-0793 (the delayload '
        'fragment), INV-0522 (the Worker\\2_25_0_1 BNetCommon stamp), '
        'INV-0492 (the two-instance distinction), INV-0728 (the three-belt '
        'pb consumer census), INV-0400 (the enriched T93-5 consumer map), '
        'INV-0833 (the root-band closure) and INV-0174 (the 0x142cbxxxx '
        'far-band anchor re-identified as the Domino physics tier).'
    )

    with open(STATE, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
        f.write('\n')

    print('merged: %d entities, %d occurrences; group_19 contributed %d entities, %d occurrences'
          % (len(inventory), total_occ, len(new_entities), group_occ))


if __name__ == '__main__':
    main()
