#!/usr/bin/env python3
"""Build inventory_parts/group_15.jsonl from the historical records of group_15.

Group_15 = passes 201-212, ranges 0x14233a850-0x142521b30 (12 records).
New entities take INV-0730.. in address order at first merge;
cross-group constructs are emitted as {"continue": "INV-NNNN", ...} directives.
Every occurrence quotes/paraphrases its record; address spans use the record's
own forms (en-dash); chunks come from the record's own chunk headings/zone maps.
"""
import json
import os

from g15_common import (RECORDS, rec_rel, group_copy, chunks, occ, ENTITIES,
                        CONTINUES, entity, continue_with)

from g15_entities_a import build_a
from g15_entities_b import build_b
from g15_entities_c import build_c

build_a(entity, continue_with, occ, chunks)
build_b(entity, continue_with, occ, chunks)
build_c(entity, continue_with, occ, chunks)

# assign ids in address order of first-occurrence start
def start_key(e):
    return int(e['address_span']['start'], 16)

ENTITIES.sort(key=start_key)
for i, e in enumerate(ENTITIES):
    e['id'] = 'INV-%04d' % (730 + i)

PART = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    'inventory_parts', 'group_15.jsonl')
with open(PART, 'w', encoding='utf-8') as f:
    for e in ENTITIES:
        f.write(json.dumps(e, ensure_ascii=False) + '\n')
    for c in CONTINUES:
        f.write(json.dumps(c, ensure_ascii=False) + '\n')

print('wrote %s: %d new entities (INV-0730..INV-%04d), %d continue directives'
      % (PART, len(ENTITIES), 729 + len(ENTITIES), len(CONTINUES)))
