#!/usr/bin/env python3
"""Build inventory_parts/group_16.jsonl from the historical records of group_16.

Group_16 = passes 213-225, ranges 0x142521c70-0x1427313a0 (13 records).
New entities take INV-0757.. (next free after group_15's INV-0756) in
address order at first merge; cross-group constructs are emitted as
{"continue": "INV-NNNN", ...} directives. Every occurrence quotes/paraphrases
its record; address spans use the record's own forms (en-dash); chunks come
from the record's own chunk headings.
"""
import json
import os

from g16_common import ENTITIES, CONTINUES

from g16_entities_a import build_a
from g16_entities_b import build_b
from g16_entities_c import build_c, build_continues

build_a()
build_b()
build_c()
build_continues()

# assign ids in address order of first-occurrence start
def start_key(e):
    return int(e['address_span']['start'], 16)

ENTITIES.sort(key=start_key)
NEXT_ID = 757  # group_15 contributed INV-0730..INV-0756
for i, e in enumerate(ENTITIES):
    e['id'] = 'INV-%04d' % (NEXT_ID + i)

PART = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    'inventory_parts', 'group_16.jsonl')
with open(PART, 'w', encoding='utf-8') as f:
    for e in ENTITIES:
        f.write(json.dumps(e, ensure_ascii=False) + '\n')
    for c in CONTINUES:
        f.write(json.dumps(c, ensure_ascii=False) + '\n')

print('wrote %s: %d new entities (INV-0757..INV-%04d), %d continue directives'
      % (PART, len(ENTITIES), NEXT_ID + len(ENTITIES) - 1, len(CONTINUES)))
