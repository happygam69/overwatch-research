# Inventory protocol — the architectural inventory over the historical records

Companion to `PROTOCOL.md` (the pass-read protocol). The pass loop consumed the
corpus; the inventory loop re-reads the **records that consumption produced**
and indexes the conceptual architecture they describe. Same evidence discipline
applies: every claimed fact is evidence (visible in a record / measured by a repo
script) or inference (a shape-based guess the record itself labels). The
inventory is derived data; the records are the source of truth and remain
unchanged — on any conflict the record wins and the inventory is corrected.

## Files

| file | role |
|---|---|
| `inventory.jsonl` | one JSON object per entity (schema below), sorted by first `.text` address |
| `inventory_state.json` | machine ledger: counts, per-group stats, merge log, coverage, the stable `name->id` map, names-index metadata, next group |
| `inventory_names.tsv` | queryable side-index of the decoded pool names in the records' post-hoc string inventories (schema below) |
| `scripts/inventory_names.py` | generator/query tool for `inventory_names.tsv` (records read-only; `--write`, `--check`, `--find`, `--record`, `--kind`, `--section`, `--addr`, `--band`) |
| `scripts/inv_find.py` | read-only entity-name lookup over `inventory.jsonl` (`python scripts/inv_find.py [-i] [--all] [--json] REGEX`) |
| `scripts/audit_inventory.py` | read-only audit of `inventory.jsonl`, `inventory_state.json` and `inventory_names.tsv` against the records and manifest |
| `INVENTORY_PROTOCOL.md` | this file — the rules for producing the files above |

Sources read (never written): `ranges_groups/group_NN/*.md` (byte-identical
copies of `ranges/*.md`, verified per group; `ranges_groups/manifest.json`
defines the 20 address-ordered groups, ~600 KiB each), `ranges/`, `chunks/`,
`index.json`, `state.json`, `CODE_MAP.md`, `docs/` (+ `docs/README.md`),
`SYNTHESIS.md` for naming alignment and corrections context.

## What an entity is

A meaningful conceptual unit — **not necessarily a function**. Granularity:

- a record's zone-map entry ("Z1 — DEFLATE inflate, 12 functions") is ONE
  implementation family, not 12 functions;
- a named "master" function a record singles out by role/size may be ONE
  component;
- a tier named in `docs/README.md` whose zone lies in the group must appear as
  system/subsystem;
- vendored-library evidence (version strings, API names) is a `library`.

Kinds (closed vocabulary): `system` (top-level conceptual system), `subsystem`
(named functional tier inside a system), `component` (bounded object/functional
unit), `library` (embedded third-party instance), `implementation_family`
(functions sharing one template/shape), `construct` (everything else meaningful:
data structures, protocols/grammars, registries, state machines, idioms).

Exhaustive in **discovery**, selective in **depth**: register everything a
record identifies; keep summaries shallow (1–3 sentences). The inventory is the
discovery layer — choosing what to investigate deeply comes later.

## Traceability contract

Every entity carries ≥1 occurrence; every occurrence carries:

- `pass` — from the record's own `# Pass N` heading;
- `record` — `ranges/<first>-<last>.md`, the historical record;
- `group_copy` — `ranges_groups/group_NN/<first>-<last>.md` (byte-identical);
- `zone` — the record's own zone id when the occurrence maps to one zone,
  else `null` (pass-wide or multi-zone occurrences, data-side bands, and
  records after pass 22 carry no Z-ids);
- `address_span` — as the record itself writes it (en-dash forms, abbreviated
  short forms like `11ef90`, data-side bands like `0x143b77xx` allowed);
- `chunks` — `chunk_NNNN.txt` ids the record ties to the construct (its own
  zone maps, census tables, explicit mentions; derived from `index.json` only
  when re-anchoring a mis-cited occurrence);
- `note` — tight paraphrase / short quote of what the record says;
- `status` — `evidence` or `inference`, **carried from the record's own
  labelling**. `confidence` at entity level is the roll-up.

Never invent an address, chunk id, pass number, byte count or function count.
Numbers in notes quote the record. The audit below enforces this mechanically.

## JSONL schema

```
{"id":"INV-0001","name":"…","kind":"…","aliases":[…],"summary":"…",
 "confidence":"evidence|inference|mixed","address_span":{"start":"0x…","end":"0x…"},
 "first_pass":N,"parent":"…" (optional),"occurrences":[…]}
```

- `id`: stable `INV-NNNN` assigned once at first merge (see IDs and merging).
- `name`: canonical — reuse `CODE_MAP.md` / `docs/README.md` tier names for the
  same construct (e.g. "Startup type/object registry machine", "engine and
  runtime below the UI", "screen builder belt"); otherwise coin from the
  record's own terminology. Unique.
- `address_span` (entity level): union of occurrence spans, canonical lowercase
  hex; band notation (`0x143b77xx`) is truncated at the first non-hex char for
  sort keys only.
- `parent`: optional canonical name of the containing system/subsystem.

## Names index (`inventory_names.tsv`)

The historical records append a `## Post-hoc string inventory` appendix listing
the decoded string pool pages their chunks reference. Its decoded pool names
(`STUAnim*`, `STUConfigVar*`, `STUCriteria*`, class/owner/field annotations,
decoded text, hash-only placeholders) are the richest discovery signal in the
early records; the names index elevates them out of occurrence-note paraphrase
into a dedicated, queryable side-file. The records remain the source of truth.

- **Scope**: every `ranges/*.md` carrying `## Post-hoc string inventory`
  (currently 36 records: passes 1–37, groups 01–03). This coverage is
  independent of entity-group completion; rerunning the generator picks up any
  record with an appendix.
- **Rows**: one row per named pool page in its three `Pool pages` subsections:
  - `section=decoded`, `kind=text` — the decoded-text list, `name` = the
    record's quoted text with enclosing quotes stripped;
  - `section=annotation`, `kind=class|field|owner` (or `enumtype|enumval|other`
    where a record uses them) — the owner/field annotations;
  - `section=unknown`, same annotation kinds — hash-only `Unknown` pages whose
    names are synthetic placeholders (`STU_<hash>`, `field_<hash>`,
    `hash_<hash>`).
  Unnamed `(no annotation)` rows and the `.rdata` plaintext / inline-literal
  sections stay in the record and are not rows of the names index.
- **Format**: UTF-8 TSV, header `# addr\tkind\tsection\tname\trecord\tpass`,
  sorted by address, then record, section, kind, name. `addr` is canonical
  lowercase `0x` hex; `record` is `ranges/<first>-<last>.md`; `pass` is the
  record's pass number (the heading-less consolidated pass resolves to 3).
  Fields use backslash escaping for `\`, tab, CR/LF and control bytes (the
  `strings_index.tsv` convention).
- **Query/rebuild**: `python scripts/inventory_names.py --write` regenerates
  the file from the records; `--find REGEX`, `--record SUBSTR`, `--kind`,
  `--section`, `--addr` and `--band START END` query it; `--check` compares it
  byte-for-byte with the records. `scripts/audit_inventory.py` independently
  verifies every row against the records (header, enums, order, duplicates,
  exact completeness) and checks `inventory_state.json.names_index` counts.
- **Joining to entities**: the index is keyed by record/address, not entity;
  join to `inventory.jsonl` occurrences by `record` (and `pass`) to reach the
  entities that cite that record. Occurrence notes may keep a short summary,
  but the side-file is the complete queryable set.

## Finding existing entities (`scripts/inv_find.py`)

Merge-vs-new decisions start by checking whether the canonical inventory
already contains the construct. `scripts/inv_find.py REGEX` searches every
entity's canonical `name` and `aliases` (use `-i` for case-insensitive, `--all`
to search every field, `--json` for full entities):

```
python scripts/inv_find.py 'XOR.*name'          # names + aliases
python scripts/inv_find.py -i 'nvapi'           # case-insensitive
python scripts/inv_find.py --all '0x140d17280'  # every field
```

It prints one tab-separated row per matching entity, sorted by id:
`id  name  kind  parent  aliases` (missing parent is `-`; aliases join with
`; `). Exit status is 0 for matches, 1 for none, 2 for a bad regex or unreadable
`inventory.jsonl`. It is read-only; `inventory_state.json.name_to_id` stays
the derived canonical-name authority.

## IDs and merging

- `INV-NNNN`: assigned once, in address order within the contributing group,
  at first merge; **never reassigned**. Later groups append new entities with
  the next free number; `inventory_state.json.name_to_id` is the continuity
  authority across regenerations. Because `inventory.jsonl` stays
  address-sorted, a later group's entities can precede an earlier group's
  out-of-group anchor in file order, so **file line number is not the id**:
  ids form the dense unique sequence INV-0001..INV-N once, and each group's
  newly contributed entities occupy its next contiguous id block in address
  order. Never renumber an existing entity to restore id==line order.
- One construct = one entity. Constructs that continue across group boundaries
  are merged: the canonical system-level merges (registry machine 01→02,
  engine/runtime stratum 02→03) plus its sub-families (registration rows,
  builders, wrappers, sorted-inserts, {id,hash} rows, nested-atexit singletons,
  two-buffer helpers, pre-step bands, CompilerIDFilter shells, output bands,
  static-root band, the 181-B template, the XOR name-page mechanism, hash-map
  families, cvar registrar, MSVC concurrency bodies, gameplay event bus,
  replay, JamMessage dispatch). Every merge is logged in
  `inventory_state.json.merges` with members and rationale; losing names
  survive in `aliases`. Kind/parent come from the earliest-group entity;
  summaries concatenate; `first_pass` is the min; the span is the union.

## Group workflow (groups 01–20)

1. Records are read-only; outputs go to staging `inventory_parts/group_NN.jsonl` (+ summary).
2. Merge: the merge pass (`inventory_state.json` records the merge table)
   deduplicates cross-group constructs with `scripts/inv_find.py` name/alias
   lookups before classifying a staged construct as new, assigns ids, writes
   `inventory.jsonl` + `inventory_state.json`.
3. Audit (must pass before delivery): every line parses; ids are the dense
   unique sequence INV-0001..INV-N (never reassigned; line number is not the
   id because the file is address-sorted) with each group's new entities
   taking its next id block in address order; address-sorted; every `parent`
   resolves; every `record`/`group_copy`
   and every cited `chunk` exists; every occurrence's address tokens are
   traceable into the cited record (literal, abbreviated short form, or inside
   the record's own `.text` coverage); state counts match. Mis-cited
   occurrences are re-anchored to the record that actually contains them
   (chunks recomputed from `index.json`); spans crossing a record boundary are
   clipped to that record's coverage with a continuation occurrence added.
4. Historical records, `CODE_MAP.md`, `SYNTHESIS.md`, `docs/`, `state.json`
   are **never** modified by the inventory loop. The patch adds exactly
   `inventory.jsonl`, `inventory_state.json`, `inventory_names.tsv`,
   `INVENTORY_PROTOCOL.md`, `scripts/inventory_names.py`,
   `scripts/audit_inventory.py` and `scripts/inv_find.py`.

## Coverage snapshot (this file's cut)

groups 01–20 are done (of 20 — **ALL**; the final group closed the inventory
over the complete read: 275/275 records, `.text` `0x140001000`–`0x142f2c360`).
There is no next group.

## What the inventory is not

- Not a re-read of the corpus: it indexes the records' findings, it does not
  re-derive them; `ranges/` remains the evidence base.
- Not authoritative over the records, `CODE_MAP.md`, or `SYNTHESIS.md`; the
  corrections ledger supersedes it the same way it supersedes older prose.
- Not per-function: it is the conceptual layer (systems/subsystems/components/
  families/constructs) with references; the per-function facts live in the
  records and `index.json`/`state.json`.
