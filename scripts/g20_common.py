#!/usr/bin/env python3
"""Shared helpers for building inventory_parts/group_20.jsonl.

Group_20 = passes 264-276, ranges 0x142ccad80-0x142f2c360 (13 records, the
final group): the Domino physics engine's continuation and closure (264-267),
the CustomGame schema-doc + pb tier and the Contentful/rank-stat client
(267-268), the kind-id row-object library + the JamMessage runtime + the
ProTelemetry Client pb tier + cmark (268-272), the DXGI image tier + earcut +
Enlighten EEDC + AWS S3 (272-273), the BNL SimpleCheckout browser + rapidjson +
Battle.net.client pb #2 + the second zstd instance (273-275), the UCRT #2 +
the QR-code generator + the BNL_Browser/BNL_Scene out-of-process browser tier
(275-276), and the CRT #2 kernel + atexit teardown registrar belt (276, THE
FINAL PASS -- the corpus read closes).

New entities take INV-0843.. in address order at first merge (group_19's
part carries INV-0834..INV-0842); cross-group constructs are emitted as
{"continue": "INV-NNNN", ...} directives. Every occurrence quotes/paraphrases
its record; address spans use the record's own forms (en-dash); chunks come
from the record's own chunk headings. All 13 records are after pass 22, so no
occurrence carries a zone id.
"""
import json
import os

RECORDS = {
    264: ('ranges/0x142ccad80-0x142ce67a0.md', 2127, 2133),
    265: ('ranges/0x142ce82e0-0x142d042b0.md', 2134, 2140),
    266: ('ranges/0x142d04f00-0x142d236c0.md', 2141, 2147),
    267: ('ranges/0x142d23be0-0x142d50300.md', 2148, 2155),
    268: ('ranges/0x142d50600-0x142d7b660.md', 2156, 2163),
    269: ('ranges/0x142d7b930-0x142daf640.md', 2164, 2171),
    270: ('ranges/0x142daff50-0x142de6360.md', 2172, 2179),
    271: ('ranges/0x142de65a0-0x142e16340.md', 2180, 2187),
    272: ('ranges/0x142e16440-0x142e4a780.md', 2188, 2193),
    273: ('ranges/0x142e4cc60-0x142e75220.md', 2194, 2201),
    274: ('ranges/0x142e76b20-0x142e9bee0.md', 2202, 2209),
    275: ('ranges/0x142e9c520-0x142ec9600.md', 2210, 2217),
    276: ('ranges/0x142ec9700-0x142f2c360.md', 2218, 2227),
}


def rec_rel(p):
    return RECORDS[p][0]


def group_copy(p):
    name = os.path.basename(RECORDS[p][0])
    return 'ranges_groups/group_20/' + name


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


def _union_span(occurrences):
    lo = None
    hi = None
    for o in occurrences:
        raw = o['address_span']
        parts = raw.split('\u2013')
        vals = []
        for p in parts:
            p = p.strip()
            body = p[2:] if p.startswith('0x') else p
            prefix = ''
            wild = 0
            for ch in body:
                if ch in '0123456789abcdef':
                    prefix += ch
                else:
                    wild += 1
            v = int(prefix, 16)
            if wild:
                v_lo = v << (4 * wild)
                v_hi = v_lo + (1 << (4 * wild)) - 1
            else:
                v_lo = v_hi = v
            vals.append((v_lo, v_hi))
        o_lo = min(v[0] for v in vals)
        o_hi = max(v[1] for v in vals)
        lo = o_lo if lo is None else min(lo, o_lo)
        hi = o_hi if hi is None else max(hi, o_hi)
    return lo, hi


def fmt(v):
    return '0x%x' % v


def entity(name, kind, aliases, summary, confidence, parent, occurrences):
    """Register a new entity; the span and first_pass are computed."""
    lo, hi = _union_span(occurrences)
    ENTITIES.append({
        'name': name, 'kind': kind, 'aliases': aliases, 'summary': summary,
        'confidence': confidence,
        'address_span': {'start': fmt(lo), 'end': fmt(hi)},
        'first_pass': min(o['pass'] for o in occurrences),
        'parent': parent, 'occurrences': occurrences,
    })


def continue_with(inv, occurrences):
    CONTINUES.append({'continue': inv, 'occurrences': occurrences})


DOMINO = 'Domino ("dm") 3D physics engine (opens @0x142cadf60, 263)'
ENGINE = 'Engine and runtime below the UI'
