#!/usr/bin/env python3
"""Shared helpers for building inventory_parts/group_18.jsonl.

Group_18 = passes 239-250, ranges 0x142942680-0x142b10ad0 (12 records):
the Wwise 2022.1 SoundEngine per-voice criterion/randomisation tier (239),
the device/spatialiser tier (240), the mixing core + AkSoundSeedWind +
source-codec tail (241), the SoundSeedWoosh/StereoDelay/streaming-device/
SynthOne/TimeStretch/ToneGen/Tremolo wave + the Vorbis decoder (242), the
Vorbis tail + ATVIQuadDelay/MasteringSuite/McDSP-FutzBox (243), the McDSP
Limiter + the Dolby Atmos renderer (244), the Atmos DSP core (245), the
Atmos re-render tier (246), the Atmos parameter tier + the Enlighten SDK
solve core (247), the solve runtime (248), the task/dispatch tier (249) and
the hlrt object model (250).

New entities take INV-0826.. in address order at first merge (group_17's
part carries INV-0795..INV-0825); cross-group constructs are emitted as
{"continue": "INV-NNNN", ...} directives. Every occurrence quotes/paraphrases
its record; address spans use the record's own forms (en-dash); chunks come
from the record's own chunk headings.
"""
import json
import os

RECORDS = {
    239: ('ranges/0x142942680-0x14296d9d0.md', 1959, 1966),
    240: ('ranges/0x14296daf0-0x142995a40.md', 1967, 1974),
    241: ('ranges/0x142996100-0x1429affc0.md', 1975, 1981),
    242: ('ranges/0x1429b0380-0x1429d5430.md', 1982, 1988),
    243: ('ranges/0x1429d5fc0-0x1429f84a0.md', 1989, 1995),
    244: ('ranges/0x142a02d10-0x142a36e00.md', 1996, 2002),
    245: ('ranges/0x142a36e30-0x142a6b980.md', 2003, 2009),
    246: ('ranges/0x142a6b9f0-0x142aa0ae0.md', 2010, 2016),
    247: ('ranges/0x142aa0b20-0x142ac0c40.md', 2017, 2023),
    248: ('ranges/0x142ac25a0-0x142ad96b0.md', 2024, 2028),
    249: ('ranges/0x142adab70-0x142af5500.md', 2029, 2034),
    250: ('ranges/0x142af5ba0-0x142b10ad0.md', 2035, 2041),
}


def rec_rel(p):
    return RECORDS[p][0]


def group_copy(p):
    name = os.path.basename(RECORDS[p][0])
    return 'ranges_groups/group_18/' + name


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
