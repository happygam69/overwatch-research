#!/usr/bin/env python3
"""Pre-merge validation of inventory_parts/group_20.jsonl against the
records: occurrence address tokens must be traceable (literal, short form,
or inside the record's .text coverage), chunks must overlap the record,
and continue targets must exist. Mirrors audit_inventory.py's rules but
runs before the merge so the merge script can be fixed first."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PART = os.path.join(ROOT, 'inventory_parts', 'group_20.jsonl')

HEX_WORD_RE = re.compile(r'(?<![0-9a-f])([0-9a-f]{5,16})(?![0-9a-f])')


def hex_literal(needle, text_lower):
    if not needle:
        return False
    pat = r'(?<![0-9a-f])' + re.escape(needle) + r'(?![0-9a-f])'
    return re.search(pat, text_lower) is not None


def is_traceable(raw, text_lower, lo, hi):
    low = raw.lower()
    is_prefixed = low.startswith('0x')
    body = low[2:] if is_prefixed else low
    pm = re.match(r'[0-9a-f]+', body)
    if not pm:
        return False
    prefix = pm.group(0)
    if hex_literal(low, text_lower) or hex_literal(prefix, text_lower):
        return True
    value = int(prefix, 16)
    return lo <= value <= hi


def main():
    errors = []
    with open(PART, encoding='utf-8') as f:
        rows = [json.loads(l) for l in f if l.strip()]

    inventory_ids = set()
    with open(os.path.join(ROOT, 'inventory.jsonl'), encoding='utf-8') as f:
        for l in f:
            inventory_ids.add(json.loads(l)['id'])

    # load records once
    cache = {}
    def rec(name):
        if name not in cache:
            path = os.path.join(ROOT, name)
            with open(path, encoding='utf-8') as fh:
                text = fh.read()
            m = re.search(r'0x([0-9a-f]+)-0x([0-9a-f]+)\.md$', name)
            cache[name] = (text, text.lower(), int(m.group(1), 16),
                           int(m.group(2), 16))
        return cache[name]

    n_new = n_cont = 0
    for i, row in enumerate(rows):
        if 'continue' in row:
            n_cont += 1
            if row['continue'] not in inventory_ids:
                errors.append('row %d: continue target %s not in inventory'
                              % (i, row['continue']))
            occs = row['occurrences']
        else:
            n_new += 1
            occs = row['occurrences']
            for k in ('name', 'kind', 'aliases', 'summary', 'confidence',
                      'address_span', 'first_pass', 'occurrences'):
                if k not in row:
                    errors.append('row %d: missing key %s' % (i, k))
            spans = []
            for occ in occs:
                for tok in re.split(r'\u2013', occ['address_span']):
                    tok = tok.strip()
                    body = tok[2:] if tok.startswith('0x') else tok
                    pm = re.match(r'[0-9a-f]+', body)
                    if not pm:
                        errors.append('row %d: bad token %r' % (i, tok))
                        continue
                    spans.append(int(pm.group(0), 16))
            if spans:
                ent_lo = int(row['address_span']['start'], 16)
                ent_hi = int(row['address_span']['end'], 16)
                if ent_lo != min(spans) or ent_hi != max(spans):
                    errors.append('row %d (%s): entity span %s-%s != union %x-%x'
                                  % (i, row['name'][:40],
                                     row['address_span']['start'],
                                     row['address_span']['end'],
                                     min(spans), max(spans)))
            passes = [o['pass'] for o in occs]
            if row.get('first_pass') != min(passes):
                errors.append('row %d: first_pass != min occ pass' % i)
        for j, occ in enumerate(occs):
            text, tl, lo, hi = rec(occ['record'])
            gp = os.path.join(ROOT, occ['group_copy'])
            if not os.path.exists(gp):
                errors.append('row %d occ %d: group_copy missing %s'
                              % (i, j, occ['group_copy']))
            elif open(gp, 'rb').read() != open(os.path.join(ROOT, occ['record']), 'rb').read():
                errors.append('row %d occ %d: group_copy not identical %s'
                              % (i, j, occ['group_copy']))
            for tok in re.split(r'\u2013', occ['address_span']):
                tok = tok.strip()
                if not is_traceable(tok, tl, lo, hi):
                    errors.append('row %d occ %d: token %r not traceable into %s'
                                  % (i, j, tok, occ['record']))
            if not occ['chunks']:
                errors.append('row %d occ %d: empty chunks' % (i, j))
            for ch in occ['chunks']:
                nm = int(ch.split('_')[1].split('.')[0])
                if not (2127 <= nm <= 2227):
                    errors.append('row %d occ %d: chunk %s outside group_20'
                                  % (i, j, ch))
            # chunk ids must be sorted and unique
            if occ['chunks'] != sorted(set(occ['chunks'])):
                errors.append('row %d occ %d: chunks not sorted/unique'
                              % (i, j))
            if not occ['note'].strip():
                errors.append('row %d occ %d: empty note' % (i, j))
            if occ.get('zone') is not None:
                errors.append('row %d occ %d: zone must be null (post-22 record)'
                              % (i, j))

    print('part rows: %d new + %d continues' % (n_new, n_cont))
    if errors:
        for e in errors:
            print('ERROR:', e)
        return 1
    print('all checks passed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
