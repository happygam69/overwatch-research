#!/usr/bin/env python3
"""Build inventory_parts/group_18.jsonl from the historical records of group_18.

Group_18 = passes 239-250, ranges 0x142942680-0x142b10ad0 (12 records).
New entities take INV-0826.. (next free after group_17's INV-0825) in
address order at first merge; cross-group constructs are emitted as
{"continue": "INV-NNNN", ...} directives. Every occurrence quotes/paraphrases
its record; address spans use the record's own forms (en-dash); chunks come
from the record's own chunk headings.
"""
import json
import os

import g18_common
from g18_common import ENTITIES, CONTINUES

from g18_entities_a import build_a
from g18_entities_b import build_b
from g18_entities_c import build_c
from g18_entities_d import build_d, build_continues

build_a()
build_b()
build_c()
build_d()
build_continues()

# assign ids in address order of the entity-level start span
def start_key(e):
    s = e['address_span']['start'][2:]
    prefix = ''
    for ch in s:
        if ch in '0123456789abcdef':
            prefix += ch
        else:
            break
    return int(prefix, 16)

ENTITIES.sort(key=start_key)
NEXT_ID = 826  # group_17 contributed INV-0795..INV-0825
for i, e in enumerate(ENTITIES):
    e['id'] = 'INV-%04d' % (NEXT_ID + i)

PART = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    'inventory_parts', 'group_18.jsonl')
with open(PART, 'w', encoding='utf-8') as f:
    for e in ENTITIES:
        f.write(json.dumps(e, ensure_ascii=False) + '\n')
    for c in CONTINUES:
        f.write(json.dumps(c, ensure_ascii=False) + '\n')

print('wrote %s: %d new entities (INV-0826..INV-%04d), %d continue directives'
      % (PART, len(ENTITIES), NEXT_ID + len(ENTITIES) - 1, len(CONTINUES)))
