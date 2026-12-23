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
| `inventory_state.json` | machine ledger: counts, per-group stats, merge log, coverage, the stable `name->id` map, next group |
| `INVENTORY_PROTOCOL.md` | this file — the rules for producing the two above |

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
- `zone` — the record's own zone id when it uses one, else `null`;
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

- `name`: canonical — reuse `CODE_MAP.md` / `docs/README.md` tier names for the
  same construct (e.g. "Startup type/object registry machine", "engine and
  runtime below the UI", "screen builder belt"); otherwise coin from the
  record's own terminology. Unique.
- `address_span` (entity level): union of occurrence spans, canonical lowercase
  hex; band notation (`0x143b77xx`) is truncated at the first non-hex char for
  sort keys only.
- `parent`: optional canonical name of the containing system/subsystem.

## IDs and merging

- `INV-NNNN`: assigned once, in address order, at first merge; **never
  reassigned**. Later groups append new entities with the next free number;
  `inventory_state.json.name_to_id` is the continuity authority across
  regenerations.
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
   deduplicates cross-group constructs, assigns ids, writes `inventory.jsonl`
   + `inventory_state.json`.
3. Audit (must pass before delivery): every line parses; ids sequential and
   unique; address-sorted; every `parent` resolves; every `record`/`group_copy`
   and every cited `chunk` exists; every occurrence's address tokens are
   traceable into the cited record (literal, abbreviated short form, or inside
   the record's own `.text` coverage); state counts match. Mis-cited
   occurrences are re-anchored to the record that actually contains them
   (chunks recomputed from `index.json`); spans crossing a record boundary are
   clipped to that record's coverage with a continuation occurrence added.
4. Historical records, `CODE_MAP.md`, `SYNTHESIS.md`, `docs/`, `state.json`
   are **never** modified by the inventory loop. The patch adds exactly
   `inventory.jsonl`, `inventory_state.json`, `INVENTORY_PROTOCOL.md`.

## Coverage snapshot (this file's cut)

groups 01–07 done (of 20); 114 of 275 records; `.text` 0x140001000–0x14140e3b0
(≈ the registry machine whole + the engine/runtime stratum through the
settings/menu/social, provider-belt, recorder/auth/entity-view, and
widget-attach/marker tiers, the ProTelemetry/Bleep protobuf tier whole (65
message classes / 44 `.pb.cc` units), the replay (`.owreplay`) `'prp'` v11
container tier, and the generated data-schema (STU) descriptor tier's first
two waves — the registrar API and cascades, the enum builder, the type-object
system, the reflection walker / default-ctor belt, both container libraries,
the generated class-vtable library, and the content generations through the
map/ruleset/unlock flat records); 968 entities (36+73+103+330+247+225+56
contributed, 102 merged away across 81 merge groups), 2,006 occurrences;
kinds: 9 systems, 220 subsystems, 274 components, 5 libraries, 140
implementation families, 320 constructs; confidence: 919 evidence / 40 mixed /
9 inference. Next group: `group_08` (`inventory_state.json.next_group`).

## What the inventory is not

- Not a re-read of the corpus: it indexes the records' findings, it does not
  re-derive them; `ranges/` remains the evidence base.
- Not authoritative over the records, `CODE_MAP.md`, or `SYNTHESIS.md`; the
  corrections ledger supersedes it the same way it supersedes older prose.
- Not per-function: it is the conceptual layer (systems/subsystems/components/
  families/constructs) with references; the per-function facts live in the
  records and `index.json`/`state.json`.
