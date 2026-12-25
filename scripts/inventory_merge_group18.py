#!/usr/bin/env python3
"""Merge inventory_parts/group_18.jsonl into the canonical inventory + state.

Reads the staged part (new entities INV-0826.. + continue directives),
applies the continues to the existing entities, re-sorts inventory.jsonl by
address, and rewrites inventory_state.json (counts, groups, coverage, notes,
name_to_id, next_group). Historical records are never touched.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PART = os.path.join(ROOT, 'inventory_parts', 'group_18.jsonl')
INV = os.path.join(ROOT, 'inventory.jsonl')
STATE = os.path.join(ROOT, 'inventory_state.json')
MANIFEST = os.path.join(ROOT, 'ranges_groups', 'manifest.json')
GROUP = 'group_18'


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
    next_num = 826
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
            'first': 'chunk_1959.txt',
            'last': 'chunk_2041.txt',
        },
        'passes': '239-250 (12 records, all after pass 22 -- no post-hoc appendix; every record read line by line per its method section; every record quotes one pass_index.py run verbatim and re-verifies its >1-KiB gaps with pdata_gaps.py (239/240/241/244/245/246/247/248/250 zero holes/offcuts clean outright, 242 two clean passes, 243 one pdata-resolved ledger-75 offcut, 249 one pdata-resolved ledger-75 hole artifact)); each pass closes or opens a numbered thread: the per-voice criterion/randomisation tier whole (239, T-238-1 bulk CLOSED), the device/spatialiser tier + the T-235-2 priority/kill engine (240, T-239-1 bulk CLOSED), the mixing core + AkSoundSeedWind (241, T-240-1 CLOSED), the SoundSeedWoosh/StereoDelay/streaming-device/SynthOne/TimeStretch/ToneGen/Tremolo wave + the Vorbis decoder opens (242, T-241-1 CLOSED), the Vorbis tail + ATVIQuadDelay/MasteringSuite/McDSP-FutzBox (243, T-242-1 CLOSED), the McDSP Limiter + the Dolby Atmos renderer opens (244, T-243-1 ANSWERED), the Atmos DSP core (245, T-244-1 ANSWERED), the Atmos re-render tier (246, T-245-1 ANSWERED), the Atmos parameter tier closes the plugin + the Enlighten solve core opens (247, T-246-1 ANSWERED), the Enlighten solve runtime (248, T-247-1 bulk), the Enlighten task/dispatch tier (249, T-247-1 named set delivered), and the Enlighten hlrt object model + update engine + analytic kernels (250, T-247-1 narrowed to the GeoCore root band))',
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
            'end': '0x142b10ad0',
        },
        'note': state['coverage'].get('note', '') if isinstance(state['coverage'], dict) else '',
    }
    state['next_group'] = 'group_19'

    # name_to_id: add new canonical names + their aliases
    for e in new_entities:
        state['name_to_id'][e['name']] = e['id']
        for a in e['aliases']:
            state['name_to_id'].setdefault(a, e['id'])

    # notes: retire the group_17 closing notes, append the group_18 notes
    state['notes'] = [
        n for n in state['notes']
        if 'inventory_parts/group_17.jsonl' not in n
        and 'working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_17' not in n
    ]
    state['notes'].extend([
        'Pass numbering: group_18 covers passes 239-250 in 12 records (0x142942680-0x142b10ad0); pass numbers are taken from each record\'s own heading.',
        'Id continuity: group_18\'s %d new entities take INV-0826..INV-%04d in address order at first merge; the part carries the SoundEngine belt\'s closing tiers whole (the per-voice criterion/randomisation tier, the device/spatialiser tier, the mixing core + source-codec tail), the first-party/partner plugin wave (SoundSeedWoosh, StereoDelay, SynthOne, TimeStretch/PhaseVocoder, ToneGen, Tremolo, ATVIQuadDelay, the Mastering Suite, McDSP FutzBox + Limiter), the Wwise Vorbis decoder whole, the Dolby Atmos renderer whole (the read\'s longest named-plugin belt, 4 passes), and the Enlighten SDK 3.10.r.0 _blizzard solve core (a second, separately-compiled Enlighten instance beneath the pass-162/170 wrapper tier) with all anchors in-range, so inventory.jsonl stays address-sorted.' % (len(new_entities), next_num - 1),
        'No entity-entity merges in group_18: every cross-group construct sighted in passes 239-250 was absorbed as new occurrences into the existing entities (14 continued entities; the key continuations are the SoundEngine subsystem INV-0816 extended by the criterion/device/mixing tiers (T-234-2 CLOSED at 241), the plugin FX tier INV-0817 extended by the second and third plugin waves (7 + 4 more families), the source-codec belt INV-0819 extended by the Wwise-internal raw Vorbis decoder (the \'B\'-magic RFC-3533 grammar, closed at 243), the Enlighten wrapper subsystem INV-0515 extended by the vendor solve core beneath it, the CRT primitives INV-0029 with the belt\'s densest UCRT consumers, the UCRT belt INV-0793 with the Debug-CRT /GS flavour + the x200 CPU-probe spike, the 181-B TLS-guard idiom INV-0013 with the belt\'s closing magic-statics, the introsort family INV-0084 with the Vorbis merge sort + the Enlighten SAH sort, the 27-prime hash family INV-0055 with its 3rd/4th tables, the thread pools INV-0062 with the Enlighten worker/queue machinery, the SBA allocator INV-0484 with the Oodle-heap guard pair, the font engine INV-0498 with the carried T-231 lines, the 191 WWise belt INV-0689 with the two-integration distinction held at the device tier, and the build-path roots INV-0522 gaining the C:\\Jenkins\\ws\\wwise_v2022.1 + the c:\\dev2\\enlighten roots).',
        'Confidence roll-up: 7 of the %d new entities are evidence (their summaries quote the records\' own findings and string/constant evidence -- the IAkPluginMemAlloc.h/AkVBAP/AkSinkCoreAudio SDK paths, the "AK::IOThread" and "AK_MSCoreAudioThread" thread names, the dvlim/GEIW/GEOSC/GESH/GESG/GERD/GEVS/GEMS/GEMF/BODY magic + assert-string families, the GeoArray.inl enlightensdk-3.10.r.0_blizzard path, the named Enlighten task APIs, the s_1_1_4_ version row); 1 is mixed (the Dolby Atmos renderer, whose Debug-CRT "non-ship build" reading is the record\'s own labelled inference while the vendor identity, version and extent are evidence).' % len(new_entities),
        'The names index is unchanged: group_18 records carry no Post-hoc string inventory appendix (passes 239-250), so scripts/inventory_names.py --write regenerates the same rows and the audit\'s names_index check is unaffected.',
        'No historical record, CODE_MAP.md, SYNTHESIS.md, docs/ or state.json was modified; the working tree changes inventory.jsonl, inventory_state.json and INVENTORY_PROTOCOL.md (coverage snapshot only); inventory_parts/group_18.jsonl is new (built by scripts/g18_entities_{a,b,c,d}.py via scripts/inventory_part_group18.py).',
    ])
    state['merge_note'] = (
        'No entity-entity merges in group_18: every cross-group construct '
        'sighted in passes 239-250 was absorbed as new occurrences into the '
        'existing entities (14 continued entities; the widest are the '
        'SoundEngine subsystem INV-0816 (the criterion/device/mixing tier '
        'closures, T-234-2 CLOSED), the plugin FX tier INV-0817 (the second '
        'and third plugin waves), the source-codec belt INV-0819 (the '
        'Wwise-internal raw Vorbis decoder whole) and the Enlighten wrapper '
        'subsystem INV-0515 (the vendor solve core beneath it); the rest are '
        'single-sight idiom/consumer continuations: INV-0029 (the UCRT '
        'workhorses at their densest), INV-0793 (the Debug-CRT /GS flavour '
        '+ the CPU-probe spike), INV-0013 (the closing magic-statics), '
        'INV-0084 (the Vorbis merge sort + the Enlighten SAH sort), '
        'INV-0055 (the 3rd/4th 27-prime tables), INV-0062 (the Enlighten '
        'worker/queue machinery), INV-0484 (the Oodle-heap guard pair), '
        'INV-0498 (the carried T-231 lines), INV-0689 (the two-integration '
        'distinction at the device tier) and INV-0522 (the Jenkins + dev2 '
        'build roots).'
    )

    with open(STATE, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
        f.write('\n')

    print('merged: %d entities, %d occurrences; group_18 contributed %d entities, %d occurrences'
          % (len(inventory), total_occ, len(new_entities), group_occ))


if __name__ == '__main__':
    main()
