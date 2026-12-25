#!/usr/bin/env python3
"""Shared helpers for building inventory_parts/group_17.jsonl.

Group_17 = passes 226-238, ranges 0x142731b60-0x1429425c0 (13 records):
the Oodle LZ tier body/tail (newLZF/LZB/LRM/finishers/quantum/TANS), the Sony
DualShock 4/DualSense controller HID SDK, the embedded jemalloc 5.2.0 belt,
the embedded FreeType font library + HarfBuzz 1.3.1 + zlib 1.1.4 wrapper, the
NVIDIA NGX (DLSS) SDK loader, and the Wwise 2022.1 SoundEngine (plugin FX
tier, source-codec belt, command/render core, HIRC/bank data tier, CAkLEngine
render + VBAP/conversion-matrix engine).
New entities take INV-0795.. in address order at first merge (group_16's part
carries INV-0757..INV-0794); cross-group constructs are emitted as
{"continue": "INV-NNNN", ...} directives. Every occurrence quotes/paraphrases
its record; address spans use the record's own forms (en-dash); chunks come
from the record's own chunk headings.
"""
import json
import os

RECORDS = {
    226: ('ranges/0x142731b60-0x142750020.md', 1858, 1864),
    227: ('ranges/0x142750730-0x14276e2c0.md', 1865, 1871),
    228: ('ranges/0x14276f780-0x142793a20.md', 1872, 1879),
    229: ('ranges/0x142794280-0x1427c28b0.md', 1880, 1887),
    230: ('ranges/0x1427c2b60-0x1427efb80.md', 1888, 1895),
    231: ('ranges/0x1427eff10-0x14281dc50.md', 1896, 1903),
    232: ('ranges/0x14281de60-0x14284a850.md', 1904, 1911),
    233: ('ranges/0x14284aa50-0x14286d440.md', 1912, 1919),
    234: ('ranges/0x14286da30-0x1428978e0.md', 1920, 1927),
    235: ('ranges/0x142897990-0x1428c1e10.md', 1928, 1935),
    236: ('ranges/0x1428c2fc0-0x1428ef410.md', 1936, 1943),
    237: ('ranges/0x1428ef620-0x14291a2c0.md', 1944, 1951),
    238: ('ranges/0x14291a3a0-0x1429425c0.md', 1952, 1958),
}


def rec_rel(p):
    return RECORDS[p][0]


def group_copy(p):
    name = os.path.basename(RECORDS[p][0])
    return 'ranges_groups/group_17/' + name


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
