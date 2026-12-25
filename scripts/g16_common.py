#!/usr/bin/env python3
"""Shared helpers for building inventory_parts/group_16.jsonl.

Group_16 = passes 213-225, ranges 0x142521c70-0x1427313a0 (13 records):
the SQLite/zlib belt, the second LZ4 instance, the Prism graphics platform
(pm_api/pm_dxgi/pm_dx12/pm_dx11), libwebm, the BC platform-support tier,
the embedded crypto library, the UCRT belt and the Oodle (OO2) tier head.
New entities take INV-0757.. in address order at first merge (group_15's
part carries INV-0730..INV-0756; the merge pass assigns ids across parts);
cross-group constructs are emitted as {"continue": "INV-NNNN", ...} directives.
Every occurrence quotes/paraphrases its record; address spans use the record's
own forms (en-dash); chunks come from the record's own chunk headings.
"""
import json
import os

RECORDS = {
    213: ('ranges/0x142521c70-0x14254daf0.md', 1761, 1768),
    214: ('ranges/0x14254dc70-0x14257afd0.md', 1769, 1776),
    215: ('ranges/0x14257bc50-0x1425a4eb0.md', 1777, 1783),
    216: ('ranges/0x1425a5210-0x1425ca310.md', 1784, 1790),
    217: ('ranges/0x1425ca420-0x1425f7c10.md', 1791, 1797),
    218: ('ranges/0x1425f7d60-0x14261f290.md', 1798, 1804),
    219: ('ranges/0x14261f3a0-0x142646a00.md', 1805, 1811),
    220: ('ranges/0x142648010-0x14266c690.md', 1812, 1818),
    221: ('ranges/0x142671260-0x14269ebf0.md', 1819, 1826),
    222: ('ranges/0x14269f910-0x1426c4ce0.md', 1827, 1834),
    223: ('ranges/0x1426c5620-0x1426e8bd4.md', 1835, 1842),
    224: ('ranges/0x1426e932c-0x14270fa20.md', 1843, 1850),
    225: ('ranges/0x142710000-0x1427313a0.md', 1851, 1857),
}


def rec_rel(p):
    return RECORDS[p][0]


def group_copy(p):
    name = os.path.basename(RECORDS[p][0])
    return 'ranges_groups/group_16/' + name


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
