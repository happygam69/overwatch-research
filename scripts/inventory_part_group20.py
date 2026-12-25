#!/usr/bin/env python3
"""Build inventory_parts/group_20.jsonl from the historical records of group_20.

Group_20 = passes 264-276, ranges 0x142ccad80-0x142f2c360 (13 records, the
final group). New entities take INV-0843.. (next free after group_19's
INV-0842) in address order at first merge; cross-group constructs are emitted
as {"continue": "INV-NNNN", ...} directives. Every occurrence quotes/paraphrases
its record; address spans use the record's own forms (en-dash); chunks come
from the record's own chunk headings.
"""
import json
import os

import g20_common
from g20_common import ENTITIES, CONTINUES

import g20_entities_a  # noqa: F401  (module-level build: populates ENTITIES/CONTINUES)
import g20_entities_b  # noqa: F401
import g20_entities_c  # noqa: F401


def start_key(e):
    s = e['address_span']['start'][2:]
    prefix = ''
    for ch in s:
        if ch in '0123456789abcdef':
            prefix += ch
        else:
            break
    return int(prefix, 16)


# the entity modules build ENTITIES/CONTINUES at import time (module-level)


ENTITIES.sort(key=start_key)
NEXT_ID = 843  # group_19 contributed INV-0834..INV-0842
for i, e in enumerate(ENTITIES):
    e['id'] = 'INV-%04d' % (NEXT_ID + i)

PART = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    'inventory_parts', 'group_20.jsonl')
with open(PART, 'w', encoding='utf-8') as f:
    for e in ENTITIES:
        f.write(json.dumps(e, ensure_ascii=False) + '\n')
    for c in CONTINUES:
        f.write(json.dumps(c, ensure_ascii=False) + '\n')

print('wrote %s: %d new entities (INV-0843..INV-%04d), %d continue directives, %d continued occurrences'
      % (PART, len(ENTITIES), NEXT_ID + len(ENTITIES) - 1, len(CONTINUES),
         sum(len(c['occurrences']) for c in CONTINUES)))
