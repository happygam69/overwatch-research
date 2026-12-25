#!/usr/bin/env python3
"""Shared helpers for building inventory_parts/group_19.jsonl.

Group_19 = passes 251-263, ranges 0x142b10c90-0x142cca460 (13 records):
the Enlighten GeoCore/GeoBase root band + the libvpx VP8/VP9 codec belt
whole (251-259), the GPU vendor-extension tier (AMD AGS/ADL + Intel INTC,
259-260), the second libcurl instance (260), the row/vector container
instantiation tier (261-262), the BNetCommon pb + presence-field tier
(262-263), the locale/message-format belt (263) and the opening of the
"dm" (Domino) physics engine (263).

New entities take INV-0834.. in address order at first merge (group_18's
part carries INV-0826..INV-0833); cross-group constructs are emitted as
{"continue": "INV-NNNN", ...} directives. Every occurrence quotes/paraphrases
its record; address spans use the record's own forms (en-dash); chunks come
from the record's own chunk headings.
"""
import json
import os

RECORDS = {
    251: ('ranges/0x142b10c90-0x142b393f0.md', 2042, 2049),
    252: ('ranges/0x142b39520-0x142b4bde0.md', 2050, 2054),
    253: ('ranges/0x142b4e520-0x142b567b0.md', 2055, 2056),
    254: ('ranges/0x142b5d360-0x142b69020.md', 2057, 2062),
    255: ('ranges/0x142b6a550-0x142b73cd0.md', 2063, 2066),
    256: ('ranges/0x142b74380-0x142b91fa0.md', 2067, 2073),
    257: ('ranges/0x142b92730-0x142bc5cb0.md', 2074, 2080),
    258: ('ranges/0x142bc5dd0-0x142be61e0.md', 2081, 2088),
    259: ('ranges/0x142be69e0-0x142c0c4a0.md', 2089, 2095),
    260: ('ranges/0x142c0c630-0x142c3cbf0.md', 2096, 2103),
    261: ('ranges/0x142c3ce20-0x142c72410.md', 2104, 2111),
    262: ('ranges/0x142c72570-0x142ca4880.md', 2112, 2119),
    263: ('ranges/0x142ca4a20-0x142cca460.md', 2120, 2126),
}


def rec_rel(p):
    return RECORDS[p][0]


def group_copy(p):
    name = os.path.basename(RECORDS[p][0])
    return 'ranges_groups/group_19/' + name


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
