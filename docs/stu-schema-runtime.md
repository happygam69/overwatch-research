# The STU / structured-data runtime (the schema API)

This page covers the client's generated-data runtime: the layer that takes the
compiled game-data schema (the "STU" types — the same `STU*` names seen since the
schema-era passes) and turns it into loadable, saveable, queryable objects at
runtime. The subsystem spans `0x1421bc040`–`0x1421e8f90` (pass 192) with its
producer half in the schema-era records (`0x140f7ade0` onward, passes 95–137) and
its first big consumers in the request-executor family (pass 186) and the WWise
audio provider belt (pass 191). It was open as thread T95-5 from pass 95 until it
closed at pass 192.

## What it is, in one paragraph

Game data (heroes, cosmetics, abilities, sound definitions, everything authored)
is compiled into typed records described by a schema. At runtime the client keeps
that schema in memory as a forest of *type descriptors*, and this tier is the
machinery that walks those descriptors to create, read, write, diff, serialize,
and deserialize the records — plus the session/entity layer that instantiates
records into live objects with components. The whole tier is generated-looking,
uniform code: the same ~30 field-kind cases appear in loader, writer, size
calculator, fixup pass, compare, default-check, and clear — one machine, seven
mirrors.

## The pieces, in load order

### The type-descriptor registry

- Six per-scope singletons at `0x143aa6be0..0x143aa6cd8` hold fxhash tables from
  type id to descriptor (`FUN_1421c14f0` is the lookup the whole corpus uses).
- The descriptors themselves carry a `'RAPS'` (0x53504152) magic header: word 0 is
  the magic, word 1 the field count, then a `count*0x10+0x1c` byte layout of
  field rows. Field walking is done by the cursor `FUN_1421c36c0`, which returns
  each field's address as `base + align_up(offset)` using the alignment at
  `type+0xa4`, the offset at `type+0xa0`, and the group flags at `type+0xa8`.
- Four flag tables classify the 403 type ids: `0x143aa4b50`/`0x143aa6590` (kinds —
  0x22 marks an STU type, 10 an inline struct) and `0x143aa4500`/`0x143aa5f40`
  (capability bits — resolvability, immutability, array/map membership).

### The two STU stores and the registration path

- Two store instances live at `DAT_1441d12d0` and `DAT_1441d13d0`/`DAT_1441d1570`
  (init `FUN_1421d9060`/`FUN_1421d2a70`; reset `FUN_1421d9120`). A store is a
  typed object pool: rows keyed by type id, sub-rows by 64-bit field ids, with
  free-lists and pow2 bucket growth.
- The registration master `FUN_1421c27f0` (19,981 B — the range max of pass 192)
  walks the BSS registration lists (`_DAT_1441e1660/1668/2390`) and the
  per-type register stubs at `0x1422013xx..0x14224exxx` (summed by the counter
  masters `FUN_1421dc0f0`-family and `FUN_1421dd570` into `_DAT_1441e4690/4660/
  4680`). Those stub bodies are the open tail of the subsystem (next passes).
  *(Closed 2026-12-22 thread audit: read at pass 193 — the record's front names "0x1422013xx–0x14224exxx register stubs' first belt" and reads it — ranges/0x1421e93f0-0x1422142c0.md)*

### Immutable STUs and the S-box handle pack

- `FUN_1421bccc0` and `FUN_1421bd660` create *immutable* STU objects (the
  `'Failed to create immutable STU.'` pages): they resolve the type, check the
  immutability bit in the flag table, and cache the result in a handle table.
- Handles are packed by `FUN_1421bfcb0`, which runs the `&DAT_14328d4b0` S-box
  (the table behind the media tier's CRC64 gate) three times over the type id and
  field id and returns a 51-bit payload with a tag bit. The same S-box appears in
  the request-executor walk (pass 187) and the audio provider belt (pass 191) —
  this tier is the schema-side consumer.
- `FUN_1421ccc50` is the resolve-and-cache for those handles, gated by the
  display-LOD config (`_DAT_14414e45c == 2` skips cached resolution).

### The serializer (`teStructuredDataSerializer`)

- `FUN_1421c4250` (deserialize) and `FUN_1421c49f0` (serialize) are the per-field
  masters over a bit-level stream (the T138 reader `FUN_1406232f0`/writer
  `FUN_1406264c0`). Field kinds 0–0x12 cover scalars, strings (with an 11/28-bit
  compact length prefix), arrays, maps, optional handles, nested records, and
  opaque bytes.
- The document formats: loading a document starts with the `'DUTS'` (0x53545544)
  magic (`FUN_1421d26d0`); writing goes through `Save_InitMemStream`
  (`FUN_1421d2ab0`) which builds a flat, base-relative image and then rewrites
  every pointer into a relative offset (`FUN_1421d3710` — the fixup pass). The
  second store's format additionally obfuscates stored 64-bit ids: XOR with the
  duplicated type id and the store's salt, then byte-reverse
  (`FUN_1421d9740`/`FUN_1421d9860`).
- Versions are 64-bit content hashes (the `FUN_1426936b0/840` checksum kit);
  `'Loaded version %d does not match compiled version %d.'` is the mismatch
  error.

### The field API the game reads through

- Every gameplay access goes through the resolver `FUN_1422544f0` (type token +
  field id → storage), then a type-tagged getter (`FUN_1421e3920` ×149 callers
  for bytes, `FUN_1421e3d70` ×137 for ints, `FUN_1421e3de0` ×168 for u64s, the
  RGBA float↔byte pair `FUN_1421e3990`, …) or setter (`FUN_1421e41d0` ×361,
  `FUN_1421e4620` ×272, `FUN_1421e4860` ×275 …) which marks the field dirty via
  `FUN_14224eec0`.
- The notify trio (`FUN_1421e5310/5370/53d0`) and the property quintet at the
  range end (`FUN_1421e7760` clone, `FUN_1421e7d60` compare, `FUN_1421e8370`
  get, `FUN_1421e8740` set, `FUN_1421e8a70` is-default, `FUN_1421e8f90` clear)
  are the same field-kind machine in its final, most abstract form.
- Named fields surface as literals: `"mythic_skin_guid"` (the cosmetic tier's
  mythic-skin gate, types 0x103/0x173) and `"CompilerIDFilter"` (a hex-id allow
  list that filters which compiled types participate).

### The entity/session runtime that consumes it

- At `0x1421dde0` the tier turns into the live-object half: entities are
  0x3068 bytes, created by `FUN_1421e2760`, run through a 4-state lifecycle in
  `FUN_1421e1e40` (pending → spawning → live → destroy, the state word at
  `+0x3060`), and torn down by `FUN_1421e28f0`.
- Entities reference 64-bit ids through a generational handle scheme:
  `(slot-index | generation) << 8 | sub-slot`, allocated/freed from 0x10-stride
  slot tables (`FUN_1421e13e0`/`FUN_1421e1100`, cap 0x1000000 slots).
- A 13-entry subsystem vtable chain (`&DAT_1441e3da0..3e08`) initializes and
  ticks the entity's components; the components themselves live in pools of
  0x80-B rows keyed by `id>>3` (`FUN_1421e6160`), with slot allocators and
  refcounts (`FUN_1421e6350`).
- The session shutdown (`FUN_1421e1870`) also dumps the teConfigVarValue string
  and array pools on leak check — the `"teConfigVarValue s_stringPool leak
  start/end"` strings.

## Evidence and pointers

- The primary record is `ranges/0x1421bc040-0x1421e8f90.md` (pass 192) — every
  statement above is visible there, with the addresses quoted.
- The producer half (how the schema is built and registered at startup) is in
  the schema-era records; the summary rows are `CODE_MAP.md`'s coverage rows 93–138
  (row 137–138 carries the phrase "the 95–137 schema belt closes") and row 192–194
  ("192: **the STU/schema-API + entity-runtime tier whole (T95-5 CLOSED)**").
- The first consumer (the 17-group schema walk inside the request-executor
  giant `FUN_1420e5ed0`) is in the pass-186 record (`ranges/0x1420e4aa0-0x1420ec670.md`); the audio provider classes
  resolving through this API are in the pass-191 record.
- Open within the subsystem: the register-stub bodies at
  `0x1422013xx..0x14224exxx` and the resolver body of `FUN_1422544f0`
  (forward of the cursor at the time of writing).
