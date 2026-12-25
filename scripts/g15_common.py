#!/usr/bin/env python3
"""Shared helpers for building inventory_parts/group_15.jsonl.

Group_15 = passes 201-212, ranges 0x14233a850-0x142521b30 (12 records).
New entities take INV-0730.. in address order at first merge;
cross-group constructs are emitted as {"continue": "INV-NNNN", ...} directives.
Every occurrence quotes/paraphrases its record; address spans use the record's
own forms (en-dash); chunks come from the record's own chunk headings/zone maps.
"""
import json
import os

RECORDS = {
    201: ('ranges/0x14233a850-0x14235b170.md', 1670, 1677),
    202: ('ranges/0x14235b1d0-0x1423816e0.md', 1678, 1685),
    203: ('ranges/0x1423818c0-0x1423a5a70.md', 1686, 1691),
    204: ('ranges/0x1423aa990-0x1423d1f00.md', 1692, 1696),
    205: ('ranges/0x1423d2050-0x1423fc210.md', 1697, 1704),
    206: ('ranges/0x1423fc2d0-0x142427960.md', 1705, 1712),
    207: ('ranges/0x142428150-0x14244c9f0.md', 1713, 1720),
    208: ('ranges/0x14244cb20-0x142477070.md', 1721, 1728),
    209: ('ranges/0x142477770-0x1424a1630.md', 1729, 1736),
    210: ('ranges/0x1424a16e0-0x1424c9100.md', 1737, 1744),
    211: ('ranges/0x1424c9200-0x1424f48d0.md', 1745, 1752),
    212: ('ranges/0x1424f4b30-0x142521b30.md', 1753, 1760),
}


def rec_rel(p):
    return RECORDS[p][0]


def group_copy(p):
    name = os.path.basename(RECORDS[p][0])
    return 'ranges_groups/group_15/' + name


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
