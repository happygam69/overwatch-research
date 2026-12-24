#!/usr/bin/env python3
"""Find existing inventory entities by name or alias regex.

Before deciding merge-vs-new for a staged construct, check whether the
canonical inventory already knows it.  By default the regex is searched against
each entity's canonical `name` and every `aliases` entry; `--all` also searches
id, kind, confidence, parent, summary, address span and all occurrence fields.

usage (from work/flood/):
    python scripts/inv_find.py 'XOR.*name'
    python scripts/inv_find.py -i 'nvapi'
    python scripts/inv_find.py --all '0x140d17280'
    python scripts/inv_find.py --json 'registry'

Default output is one tab-separated row per matching entity, sorted by id:

    id	name	kind	parent	aliases

(`parent` is `-` when absent; `aliases` are joined with `; `, or `-` if none.)
`--json` prints the full matching entity objects instead.

Exit status: 0 = matches, 1 = no matches, 2 = bad regex/usage/data.
Read-only and standard library only.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INVENTORY = os.path.join(ROOT, "inventory.jsonl")


class InvFindError(Exception):
    """Unreadable or malformed inventory.jsonl."""


def load_entities():
    try:
        fh = open(INVENTORY, encoding="utf-8")
    except OSError as exc:
        raise InvFindError("cannot read %s: %s" % (INVENTORY, exc))
    entities = []
    with fh:
        for lineno, line in enumerate(fh, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except ValueError as exc:
                raise InvFindError("inventory.jsonl:%d: bad JSON: %s" %
                                   (lineno, exc))
            if not isinstance(row, dict) or \
                    not isinstance(row.get("name"), str):
                raise InvFindError(
                    "inventory.jsonl:%d: entity without a name" % lineno)
            entities.append(row)
    return entities


def id_key(row):
    m = re.match(r"^INV-(\d+)$", str(row.get("id", "")))
    return (0, int(m.group(1))) if m else (1, str(row.get("id", "")))


def searchable_values(row, all_fields):
    """Text values REGEX is tested against for one entity."""
    values = [row.get("name", "")]
    aliases = row.get("aliases")
    if isinstance(aliases, list):
        values.extend(a for a in aliases if isinstance(a, str))
    if not all_fields:
        return values
    for key in ("id", "kind", "confidence", "parent", "summary"):
        value = row.get(key)
        if isinstance(value, str):
            values.append(value)
    first_pass = row.get("first_pass")
    if isinstance(first_pass, int) and not isinstance(first_pass, bool):
        values.append(str(first_pass))
    span = row.get("address_span")
    if isinstance(span, dict):
        values.extend(v for v in span.values() if isinstance(v, str))
    occurrences = row.get("occurrences")
    if isinstance(occurrences, list):
        for occ in occurrences:
            if not isinstance(occ, dict):
                continue
            for key in ("record", "group_copy", "zone", "address_span", "note",
                        "status", "pass"):
                value = occ.get(key)
                if isinstance(value, str):
                    values.append(value)
                elif isinstance(value, int) and not isinstance(value, bool):
                    values.append(str(value))
            chunks = occ.get("chunks")
            if isinstance(chunks, list):
                values.extend(c for c in chunks if isinstance(c, str))
    return values


def print_row(row):
    name = row.get("name", "")
    kind = str(row.get("kind", "") or "-")
    parent = str(row.get("parent") or "-")
    aliases = row.get("aliases")
    alias_text = "; ".join(a for a in aliases if isinstance(a, str)) \
        if isinstance(aliases, list) else ""
    print("\t".join((str(row.get("id", "")), name, kind, parent,
                     alias_text or "-")))


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("regex", metavar="REGEX",
                    help="regex over name and aliases (all fields with --all)")
    ap.add_argument("-i", "--ignore-case", action="store_true",
                    help="case-insensitive match")
    ap.add_argument("--all", action="store_true",
                    help="search every entity field, not just name/aliases")
    ap.add_argument("--json", action="store_true",
                    help="print full matching entities as JSON")
    args = ap.parse_args(argv)

    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

    flags = re.IGNORECASE if args.ignore_case else 0
    try:
        rx = re.compile(args.regex, flags)
    except re.error as exc:
        print("inv_find: bad regex: %s" % exc, file=sys.stderr)
        return 2
    try:
        entities = load_entities()
    except InvFindError as exc:
        print("inv_find: %s" % exc, file=sys.stderr)
        return 2

    matches = sorted(
        (row for row in entities
         if any(rx.search(value) for value in
                searchable_values(row, args.all))),
        key=id_key)
    if args.json:
        print(json.dumps(matches, ensure_ascii=False, indent=2))
    else:
        for row in matches:
            print_row(row)
    return 0 if matches else 1


if __name__ == "__main__":
    raise SystemExit(main())
