#!/usr/bin/env python3
"""Merge inventory_parts/group_15.jsonl into the canonical inventory + state.

Reads the staged part (new entities INV-0730..INV-0756 + continue directives),
applies the continues to the existing entities, re-sorts inventory.jsonl by
address, and rewrites inventory_state.json (counts, groups, coverage, notes,
name_to_id, next_group). Historical records are never touched.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PART = os.path.join(ROOT, 'inventory_parts', 'group_15.jsonl')
INV = os.path.join(ROOT, 'inventory.jsonl')
STATE = os.path.join(ROOT, 'inventory_state.json')
MANIFEST = os.path.join(ROOT, 'ranges_groups', 'manifest.json')
GROUP = 'group_15'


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
    next_num = 730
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
            'first': 'chunk_1670.txt',
            'last': 'chunk_1760.txt',
        },
        'passes': '201-212 (12 records, all after pass 22 -- no post-hoc appendix; every record read line by line per its method section; every record quotes one pass_index.py run verbatim and re-verifies its >1-KiB gaps with pdata_gaps.py (passes 202/203/209 one pdata-covered offcut each, 204 one pdata-funclet hole, the rest zero holes/offcuts); each pass continues or closes a numbered thread: the Battle.net pb belt tail + the RPC-config/game-utilities pb novelties (201), the bgs RPC channel/router + the socket/proactor layer + the SSPI TLS backend (202-203), the PCRE2 tail + the blz telemetry SDK opens (204), the telemetry pb belt + the JSON DOM (205), the protobuf runtime whole T-200 CLOSED (206-208), the decompression belt codec-D/zstd + mimalloc (209), the TACT download client + libcurl (210), the CASC storage engine + dynamic container (211-212))',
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
            'end': '0x142521b30',
        },
        'note': state['coverage'].get('note', '') if isinstance(state['coverage'], dict) else '',
    }
    state['next_group'] = 'group_16'

    # name_to_id: add new canonical names + their aliases
    for e in new_entities:
        state['name_to_id'][e['name']] = e['id']
        for a in e['aliases']:
            state['name_to_id'].setdefault(a, e['id'])

    # notes: retire the group_14 closing notes, append the group_15 notes
    state['notes'] = [
        n for n in state['notes']
        if 'inventory_parts/group_14.jsonl' not in n
        and 'working tree changes inventory.jsonl, inventory_state.json, inventory_parts/group_14' not in n
    ]
    state['notes'].extend([
        'Pass numbering: group_15 covers passes 201-212 in 12 records (0x14233a850-0x142521b30); pass numbers are taken from each record\'s own heading.',
        'Id continuity: group_15\'s %d new entities take INV-0730..INV-%04d in address order at first merge; the part carries the third-party belt strata whole (the Battle.net pb/bgs/protobuf-runtime tiers, the blz telemetry SDK, the zstd/mimalloc decompression-allocator tier, the TACT/CASC storage stack) with the data-side anchors (the PDB-path families, the fmix64 fd table) at their in-range consumer addresses, so inventory.jsonl stays address-sorted with them after the .text entities.' % (len(new_entities), next_num - 1),
        'No entity-entity merges in group_15: every cross-group construct sighted in passes 201-212 was absorbed as new occurrences into the existing entities (16 continued entities; the key continuations are the pb belt umbrella INV-0728, the protobuf runtime INV-0400 read whole (T-200 CLOSED), the statsd wire grammar INV-0491, the libcurl layer INV-0492, the magic-static TLS-guard convention INV-0013, the mimalloc allocator singleton INV-0446, the thread-create wrapper INV-0062, the introsort ports INV-0084, the SSO string rows INV-0055, the anti-tamper gates INV-0046/0048, the fmix64 fd table INV-0727, the MD5 family INV-0470, the SSO-copy idiom INV-0444 and the PDB-path roots INV-0522).',
        'Confidence roll-up: all %d new entities are evidence (their summaries quote the records\' own findings and naming; version identities rest on the records\' own string/constant evidence -- the blz SDK 4.5.0 endpoint literal, the zstd FSE/HUF decoder shapes, the mimalloc segment shapes, the TACT/CASC "download" manifest and BLTE magics).' % len(new_entities),
        'The names index is unchanged: group_15 records carry no Post-hoc string inventory appendix (passes 201-212), so scripts/inventory_names.py --write regenerates the same rows and the audit\'s names_index check is unaffected.',
        'No historical record, CODE_MAP.md, SYNTHESIS.md, docs/ or state.json was modified; the working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_15.jsonl was already staged (commit 0ecfb20) and is merged here unchanged.',
    ])
    state['merge_note'] = (
        'No entity-entity merges in group_15: every cross-group construct sighted '
        'in passes 201-212 was absorbed as new occurrences into the existing '
        'entities (16 continued entities; the key continuations are the pb belt '
        'umbrella INV-0728 with its 201 tail, the protobuf runtime INV-0400 read '
        'whole across passes 201-208 (T-200 CLOSED), the statsd wire grammar '
        'INV-0491 (the TACT metric emitters and the CASC stats logger), the '
        'libcurl layer INV-0492, the magic-static TLS-guard convention INV-0013 '
        '(four in-range sightings), the mimalloc allocator singleton INV-0446 '
        '(five vt+0x40 free-path sightings), the thread-create wrapper '
        'INV-0062, the introsort ports INV-0084 (three passes), the SSO string '
        'rows INV-0055, the anti-tamper gates INV-0046/0048, the fmix64 fd '
        'table INV-0727 (the 199 law verbatim, six sightings), the MD5 family '
        'INV-0470, the SSO-copy idiom INV-0444 and the PDB-path roots INV-0522 '
        '(the D:\\Madness\\production\\Worker\\2_25_0_1 tree, four sightings).'
    )

    with open(STATE, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
        f.write('\n')

    print('merged: %d entities, %d occurrences; group_15 contributed %d entities, %d occurrences'
          % (len(inventory), total_occ, len(new_entities), group_occ))


if __name__ == '__main__':
    main()
