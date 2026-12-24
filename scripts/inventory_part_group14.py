#!/usr/bin/env python3
"""Build inventory_parts/group_14.jsonl from the historical records of group_14.

Group_14 = passes 189-200, ranges 0x14213a310-0x14233a2e0 (12 records).
New entities take INV-0671.. in address order at first merge;
cross-group constructs are emitted as {"continue": "INV-NNNN", ...} directives.
Every occurrence quotes/paraphrases its record; address spans use the record's
own forms (en-dash); chunks come from the record's own chunk headings/zone maps.
"""
import json
import os

RECORDS = {
    189: ('ranges/0x14213a310-0x142168660.md', 1572, 1579),
    190: ('ranges/0x1421687e0-0x142193090.md', 1580, 1586),
    191: ('ranges/0x142193e10-0x1421bbfe0.md', 1587, 1594),
    192: ('ranges/0x1421bc040-0x1421e8f90.md', 1595, 1602),
    193: ('ranges/0x1421e93f0-0x1422142c0.md', 1603, 1610),
    194: ('ranges/0x142214570-0x142242410.md', 1611, 1618),
    195: ('ranges/0x142242660-0x1422717d0.md', 1619, 1626),
    196: ('ranges/0x142271a30-0x14229f790.md', 1627, 1634),
    197: ('ranges/0x14229fd70-0x1422c1650.md', 1635, 1644),
    198: ('ranges/0x1422c17e0-0x1422e6cc0.md', 1645, 1653),
    199: ('ranges/0x1422e72b0-0x14231a0b0.md', 1654, 1661),
    200: ('ranges/0x14231a270-0x14233a2e0.md', 1662, 1669),
}

def rec_rel(p):
    return RECORDS[p][0]

def group_copy(p):
    name = os.path.basename(RECORDS[p][0])
    return 'ranges_groups/group_14/' + name

def chunks(p, lo=None, hi=None):
    first, last = RECORDS[p][1], RECORDS[p][2]
    if lo is not None:
        first = max(first, lo)
    if hi is not None:
        last = min(last, hi)
    return ['chunk_%04d.txt' % n for n in range(first, last + 1)]

def occ(p, span, note, lo=None, hi=None, status='evidence', zone=None):
    return {
        'pass': p,
        'record': rec_rel(p),
        'group_copy': group_copy(p),
        'zone': zone,
        'address_span': span,
        'chunks': chunks(p, lo, hi),
        'note': note,
        'status': status,
    }

ENTITIES = []   # new entities, address order
CONTINUES = []  # continue directives

def entity(name, kind, aliases, summary, confidence, start, end, first_pass,
           parent, occurrences):
    ENTITIES.append({
        'name': name, 'kind': kind, 'aliases': aliases, 'summary': summary,
        'confidence': confidence, 'address_span': {'start': start, 'end': end},
        'first_pass': first_pass, 'parent': parent, 'occurrences': occurrences,
    })

def continue_with(inv, occurrences):
    CONTINUES.append({'continue': inv, 'occurrences': occurrences})

from g14_entities_a import build_a
from g14_entities_b import build_b
from g14_entities_c import build_c

build_a(entity, continue_with, occ, chunks)
build_b(entity, continue_with, occ, chunks)
build_c(entity, continue_with, occ, chunks)

PART = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    'inventory_parts', 'group_14.jsonl')
with open(PART, 'w', encoding='utf-8') as f:
    for e in ENTITIES:
        f.write(json.dumps(e, ensure_ascii=False) + '\n')
    for c in CONTINUES:
        f.write(json.dumps(c, ensure_ascii=False) + '\n')

print('wrote %s: %d new entities, %d continue directives'
      % (PART, len(ENTITIES), len(CONTINUES)))
