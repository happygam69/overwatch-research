# Pass 141 — chunks 1189–1196 — `.text` 0x1419ee580–0x141a1c6c0

Read in full (all 8 chunks, 34,919 lines, no span elided, collapsed,
filtered or summarised). Every line of `chunks/chunk_1189.txt …
chunks/chunk_1196.txt` was read with the read tool; the 12,807-B range max
`FUN_1419eecc0`, all 92 rebuild/merge masters, all 37 keyed-set delta
serializers, all 34 per-row decoders (including the 4,030-B composite
`FUN_141a1b1e0`) and the nine row-serializer drivers were each read in full
across multiple Read calls. The boundary state from the last record
(`ranges/0x1419becd0-0x1419ede40.md`) and `CODE_MAP.md` named one open
construct inside exactly this band: **T140-1** — the delta-serializer tier
plus the `FUN_141aacaf0`–`FUN_141ab7bd0` per-row serializer band pass 140
mapped as ahead of the cursor. Confirmed and landed, and this pass's
headline is bigger: the range is the delta-sync engine's **rebuild half** —
the tier's tail of delta serializers ends at `FUN_1419ff1b0`, then the
pass turns a corner into three new bands: the **row-serializer drivers**
(the `0xbb`-sentinel form, reading the T139-2 version-override cells), the
**keyed-set rebuild/merge masters** (92+3 bodies, the apply-side twins of
the read masters), and the **per-row decoder band**
(`FUN_141a18dc0`–`FUN_141a1c6c0`) — plus the subsystem that explains this
pass's whole call-target profile: **the set-version checksum machine**
(`FUN_1426936b0`/`FUN_142693840`, stack-canary `FUN_1426c3d40` ×137): a
set's "version" is not a counter but a 64-bit content hash, so the
delta-sync version handshake is a checksum comparison. The schema belt
does not re-appear: zero `d4f30`/`d4f70`/`c7880`/`atexit` calls, zero
vtable bands, zero registrations (seventh consecutive runtime pass). The
pass closes at `FUN_141a1c6c0`, itself a decoder whose id comes from the
far reader `FUN_141a5c690` — the tier continues behind the cursor (chunk
1197+).

## Headline numbers (quoted verbatim from the measure section of `scripts/pass_index.py 1189 1196`; measure digest `5c911716ab39885a`)

```
@@MEASURE@@
```

**Runtime-class pass, seventh consecutive** (evidence: `classes: other=188`;
all ten census call families `x0` except the canary; `registrations: 0`;
`roots:` empty). The one non-zero census line is the pass's signature:
`canary x137` = calls to `FUN_1426c3d40`, the stack-cookie check
(`local = _DAT_143ac5f40 ^ &stack` prologue, check at return) closing every
checksum-bearing body — 137 of them (9 set-level checksum rebuilders + 95
rebuild masters + 33 decoders, `FUN_141a1a7d0` excepted: 134 B, no canary).
The top call targets are the **checksum kit** this pass introduces:
`FUN_1426936b0` ×439 (hash-accumulate 8/4/1 bytes into a rolling 64-bit
state), `FUN_142693840` ×144 (finalize → 64-bit digest), then the rebuild
kit `FUN_141baff30` ×239 (0x10-B scratch rows), `FUN_1406b7500` ×190
(bucket-array regrow), `FUN_1426c3d40` ×137 (canary), the collect/sort pair
`FUN_14055ebf0`/`FUN_141950130` ×95 each, `FUN_1406264c0` ×361 +
`FUN_140655090` ×113 (bit-writer, from the delta serializers), the error
API `FUN_1421d6ab0` ×95, and `FUN_140a1ca40` ×37 / `FUN_141617510` ×37
(delta-serializer patch-back/reindex). `max refs:` names one other function
for the range max — resolved below (ledger 47). `corpus max:` unchanged
(`FUN_142b567b0` 571,552 B @2056), so no `NEW` claim arises.

## Gap caveat (quoted verbatim from the gap section of the same `pass_index.py` run)

```
@@GAP@@
```

**0 holes, 0 giant/offcut gaps** — the fourth clean gap report in a row
(138, 139, 140, 141). 103 padding gaps totalling 871 B and 4 `size=`
overruns totalling 91 B; the 80 "next entry inside the previous body"
overlaps are the measure's view of the byte-stride-adjacent delta
serializers and rebuild masters (e.g. the 79 × 1,024-B masters sit inside
the preceding body's declared `size=` at 8/16-byte spacing — same family as
pass 140's 204-B wrappers). `window reach: -` empties the ledger-53 watch
list. The ledger-75 `.pdata` re-check was not needed: no ≥1-KiB hole
exists.

## XOR-8 pages, vtable census, width/count family, range-max crossref (same `pass_index.py` run)

```
@@STRSCAN@@

@@VT@@

@@FAM@@

@@CROSSREF@@
```

The strscan, vt census and fam sections are all genuinely empty (0 rows, 0
bands, 0 matched calls) — the XOR-8 name-table band of passes 139/140
(`0x143990xxx`) has no member here; this pass's bodies never decrypt a
page. **The crossref resolves the `max refs:` second namer (ledger 47)**:
`FUN_1419eecc0` (12,807 B text, `size=` 2,121 → text/size = 6.04, far
below the >20 window test — not a window chunk) is named by exactly one
other function, `FUN_141ab1180` @chunk 1220 — a member of the
`FUN_141aac…`–`FUN_141ab…` per-row **serializer** band ahead of the
cursor. The nested-set pattern read here explains the call without reading
ahead: the drivers and decoders of this pass call whole delta/rebuild
masters on embedded sub-sets (e.g. `FUN_1419ffda0` → `FUN_1419d3dc0` at
row+0x70; `FUN_141a191c0` → `FUN_141a01580` at row+0x70), and pass 140's
`FUN_1419d80e0` called `FUN_1419d9890` the same way — so
`FUN_141ab1180` is (inference) a per-row serializer delegating its row's
**nested keyed set** to master `FUN_1419eecc0`. A genuine forward call, not
an overlapping window; ledger 47/48 answered by the crossref block itself.

## Zones and what they contain (evidence: every line read)

### 0. Naming: what this range is (evidence, stated first)

The range is the delta-sync engine's rebuild half, in five stacked bands:

1. **Keyed-set delta serializers, the tier's tail** — `0x1419ee580`–
   `0x1419ff1b0` (chunks 1189–1192, 37 bodies: 28 serializer-form 1,850 B +
   9 inline-form 1,976–2,121 B): the direct continuation of pass 140's
   zone 4 (`FUN_1419d24a0`–`FUN_1419ede40`); identical bit grammar; the
   band now reads `FUN_1419d24a0`–`FUN_1419ff1b0` end-to-end. **T140-1's
   delta-serializer half is closed.** Their per-row serializers
   (`FUN_141ab7dd0`–`FUN_141abf8a0` + the inline forms' scalar writers)
   remain ahead of the cursor, as pass 140 predicted.
2. **Row-serializer drivers** — `0x1419ff9e0`–`0x141a00350` (chunk 1192, 9
   bodies, 243–442 B): error-scope open, error check, **32-bit version read
   from the T139-2 override-cell pair**, serialized-bit, 64-bit row version,
   payload serializer (or nested master), then the literal **`0xbb`
   8-bit trailer** — the write-side twin of pass 139's 525-B frame-decode
   wrappers.
3. **The set-version checksum machine + row-array reserve kit** —
   `0x141a00450`–`0x141a01030` (chunk 1192, 13 bodies, 87–414 B).
4. **Keyed-set rebuild/merge masters** — `0x141a01180`–`0x141a189c0`
   (chunks 1192–1196, 95 bodies: 92 × 1,009/1,024 B + 3 inline-decoder
   variants 1,033/1,052 B): the apply-side twins of the pass-138 read
   masters — rebuild a whole set from a full-set frame.
5. **The per-row decoder band** — `0x141a18dc0`–`0x141a1c6c0` (chunk 1196,
   34 bodies, 134–4,030 B): rebuild each row's id and content-hash
   version; nested sub-set recursion; the composite-document row
   `FUN_141a1b1e0`.

### 1. The delta-serializer tail — `0x1419ee580`–`0x1419ff1b0` (chunks 1189–1192)

37 bodies, byte-identical to pass 140's zone-4 grammar (set, writer, pErr,
errArg; needs-serialize bit, version handshake, two patched 31-bit counts,
hash-C row walk with id 64-bit + payload, patch-back, removed-id list,
64-bit version, `FUN_141617510` reindex, `+0x10 = 1`). Roster (stride /
per-row serializer / error root, each from its own body; extracted by
`scripts/pass141_roster.py` and confirmed line-by-line in the read):

@@ROSTER_DSER@@

The nine inline forms (@@ROSTER_OTHER@@) carry the payload in-body instead
of calling a serializer, each with a second version pair on the payload
field: `FUN_1419eecc0` (2,121 B, the range max) 0x88 stride, four
`func_0x0001421d6770` scalar writes at +0x60/+0x68/+0x70/+0x78 around the
pair +0x78/+0x80, root `&DAT_143f6a3a0`; `FUN_1419f9ea0` (2,085 B) 0x80,
three scalars + pair +0x70/+0x78, root `143f6a500`; `FUN_1419f0ad0`/
`FUN_1419f5b80`/`FUN_1419f63b0` (2,093 B) 0x78, two scalars + pair
+0x68/+0x70, roots `143f6e460`/`143f6b840`/`143f6b6e0`; `FUN_1419fbc90`/
`FUN_1419fd340` (2,093 B) 0x78, 64-bit via `func_0x0001421d6770` + 32-bit
pair via `func_0x0001421d6730` at +0x68/+0x6c, roots `143f6e730`/
`143f6eb50`; `FUN_1419fdb70` (1,976 B, a new size) 0x68, a single scalar
at +0x60 with no pair, root `143f69050`; tier closer `FUN_1419ff1b0`
(2,093 B, callers=2) 0x78, 64-bit + **byte** pair at +0x68/+0x69 via the
new byte-width writer `func_0x000140cc6ca0`, root `143f67ba0` — the first
8-bit payload element seen in the tier. The stride census widens to
0x68–0x318 (`FUN_1419fcc00` is the 0x318 row, `plVar22 = plVar22 + 99`
qwords, matching the 0x318 rows of passes 139/140).

### 2. The row-serializer drivers — `0x1419ff9e0`–`0x141a00350` (chunk 1192)

The 243-B form (six bodies) — the write-side twin of pass 139's 525-B
decode wrappers, and the first band to read the **T139-2 cells**:
`func_0x0001421d6a90(param_3)` (error-scope open) → `func_0x0001421d68c0`
(error? → `func_0x0001421d6bd0(param_3,1,0,&root,0)`) → **`iVar =
_DAT_<base>; if (_DAT_<override> != 0) iVar = _DAT_<override>;` →
`FUN_1406264c0(param_2, iVar, 0x20)`** (32-bit version, override wins) →
serialized-bit → 64-bit row version at +0x48 → payload serializer
`(row, writer, pErr)` → the literal 8-bit **`0xbb` trailer** (the same
sentinel pass 139's nine frame-decode wrappers stripped, here written:
`*acc |= mask(0xbb) << bitpos`). The three larger variants: `FUN_1419ffae0`
(442 B) also calls `FUN_141aacca0(param_1+0x60,…)` (nested sub-record) and
`FUN_1421d6790(param_1+0x108, param_2)`; `FUN_1419ffda0` (424 B) calls
`FUN_1421d6790(param_1+0x60, …)` when not-yet-serialized and **the nested
delta master `FUN_1419d3dc0(param_1+0x70, param_2, param_3,
&DAT_143f70000)`** — a pass-140 band member reached from a driver, the
mirror of the crossref finding above. Roster (cell pair / root):

@@ROSTER_DRIVER@@

The serializer calls (`FUN_141aacca0`, `141aacf20`, `141ab1180`,
`141ab3d80`, `141ab3eb0`, `141ab5800`, `141ab58c0`) are all **ahead of the
cursor** — the drivers are the first in-range callers of the
`FUN_141aac…`/`FUN_141ab…` per-row serializer band (pass 140's T140-1
ahead-of-cursor list, now landing).

### 3. The checksum machine and the reserve kit — `0x141a00450`–`0x141a01030` (chunk 1192)

**Row-array reserve masters** (@@ROSTER_RSRV@@ — `FUN_141a00450`/
`FUN_141a004c0` 104 B for 0x68-byte elements, realloc via
`FUN_1415959a0`/`FUN_141598ce0`; `FUN_141a00530` 104 B for 8-byte elements
via `FUN_142efe2b0`; `FUN_141a005a0` 87 B, byte-array resize via
`FUN_141c23430`): the `{begin,count}` header idiom, allocation through
`func_0x000141c23490(&PTR_PTR_143a01d18, bytes, 1)`, free via
`func_0x000140578190` — the grow masters of the set containers, same
family as T131-2's.

**The set-version checksum machine** (evidence, the pass's structural
find): the container field the delta serializers write as "the version"
(`param_1[2]`, offset +0x10) is *computed here* as a 64-bit hash:
`FUN_141a00610`/`FUN_141a006f0`/`FUN_141a007e0` (224/228/228 B, callers
2/6/14) walk scalar rows of 1/4/8 bytes and fold them with
`FUN_1426936b0(&state, row, N)` → `FUN_142693840(&state, &digest)` →
`param_1[2] = digest`. Six row-shape variants rebuild *per-row* versions
first, then fold them into the set digest: `FUN_141a008d0` (303 B, 0x68
rows: hash ctx `func_0x00014096b050`, `FUN_1421d69d0(ctx, row+0x58, 8)` →
row+0x40, then fold row+0x40); `FUN_141a00a00`/`FUN_141a00b80` (370 B,
0x78 rows: fold id + a second 8/4-byte field); `FUN_141a00d00` (414 B,
0x98 rows: canonicalize `func_0x0001421d6580(row+0x58)`→+0x70 and
`(+0x78)`→+0x90, fold both); `FUN_141a00ea0` (393 B, 0x88 rows: fold three
qwords); `FUN_141a01030` (335 B, 0x68 rows: fold two dwords). Every body
is canary-checked (`FUN_1426c3d40`). So the delta-sync "version handshake"
(`set[3] == set[2]`? already at latest version) is a **content-checksum
comparison**: any row change flips the set digest and the set re-syncs.

### 4. The keyed-set rebuild/merge masters — `0x141a01180`–`0x141a189c0` (chunks 1192–1196, 95 bodies)

The pass's main family — the apply-side twins of the pass-138 read
masters. Grammar (evidence, identical in all bodies; `(set, frame, pErr)`):

1. Canary prologue; allocate a 16-B-per-row scratch array sized from the
   current row count (`func_0x000141c23490(&PTR_PTR_143a01d18, n<<4, 1)`),
   the scratch row being the hash-C bucket entry `{u32 hash, u32 next,
   u64 id}`.
2. `func_0x0001407525f0(param_1 + 10)` — clear/reindex the set's bucket
   array (the same call the delta serializers use before their row walk).
3. Per source row (byte stride from each body): the **per-row decoder**
   `FUN_141a1xxxx(row, frame, &root)` rebuilds the row's id (+0x58) and
   content-hash version (+0x40) in place; `FUN_14055ebf0(&scratch, &id)`
   collects the id; hash-C probe
   `h = id*0x40000 + ~id; h = ((h>>0x1f)^h)*0x15; h = ((h>>0xb)^h)*0x41;
   idx = ((h>>0x16)^h) & (cap-1) & 0x7fffffff` into the set's bucket array
   (`param_1[10]` heads, `param_1[0xb]` entries, `param_1[0xc]` row-index
   array, `param_1[0xd]` capacity).
4. **Hit** (id already present): record `{existing row, new row, index}`
   and `FUN_1421d6ab0(frame, pErr, &root, rowOffset)` — the conflict path
   (same error API as the drivers).
5. **Miss**: take a free slot from the free list (`param_1+0x74` count,
   `param_1[0xe]` head, relinked via the bucket entry's `next` field) or
   bump `param_1+0x6c` (live count), insert the bucket entry
   `{hash, head, id}`, and set the row-index cell.
6. **Finish**: `FUN_141950130(scratch, scratch + count*0x10,
   &LAB_141a00600)` — pass 139's id-sort/apply loop over the scratch
   entries, with the callback at code label `0x141a00600` (a Ghidra label
   between `FUN_141a005a0` and `FUN_141a00610` with no corpus entry of its
   own — pass 139 cites the same label); then **recompute the set version
   as a checksum of the scratch ids** (`FUN_1426936b0(&state,
   scratchRow+8, 8)` per row → `FUN_142693840` → `param_1[2]`); free the
   scratch; canary check.

Roster (stride / decoder / error root, extracted per body by
`scripts/pass141_roster.py`; the three inline variants marked \*):

@@ROSTER_MASTER@@

Three masters decode inline instead of calling a decoder: `FUN_141a05180`
(1,052 B, 0x70) — hash ctx + `FUN_1421d69d0(row+0x60, 4)` → id, second
ctx → version, root `143f69310`; `FUN_141a0bda0` (1,033 B, 0x68) — same
form with an 8-byte field, root `143f706e0`; `FUN_141a17db0` (1,033 B,
0x68) — same, root `143f69050`. Stride census 0x68–0x608: the **0x608
row** of passes 138–140 lands here as `FUN_141a03980` (decoder
`FUN_141a19d70`), and its two nested sub-sets are decoded (below).
`FUN_141a19290` is the busiest decoder (four masters at 0x78 share it:
`141a01980`, `141a01d80`, `141a0ada0`, plus the chunk-1196 trio). Callers
are 1 (rarely 2: `FUN_141a01580`, `FUN_141a069a0`, `FUN_141a189c0`) — the
dispatching band sits ahead of the cursor (T141-2).

### 5. The per-row decoder band — `0x141a18dc0`–`0x141a1c6c0` (chunk 1196, 34 bodies)

The decoders the masters call. Grammar (evidence): rebuild the **row id**
at +0x58 (from a field hash `func_0x00014096b050` + `FUN_1421d69d0(ctx,
row+off, 4/8)`, a canonicalizer `FUN_1421d65b0/500(row+off)` or
`func_0x0001421d6580(row+off)`, or — in three bodies — a **parameterless
far reader** `FUN_141a5c5d0()`/`FUN_141a5c690()`, the first in-range
references into the T138-1 reader band `FUN_141a5c…`–`FUN_141a76…`), then
rebuild the **row version** at +0x40 by folding the id and the row's
payload fields (8/4/2/1-byte `FUN_1426936b0` steps, canonicalized copies
written to scratch offsets first), close with `func_0x0001421d6880(row)`
and the canary. Nested recursion is the norm: sub-set rebuild masters and
checksum rebuilders are called on embedded offsets and their per-set
digests folded into the row version.

Machine roster (from `scripts/pass141_roster.py`; nested = in-band calls
on row offsets):

@@ROSTER_DEC@@

Key members (evidence, from the bodies): `FUN_141a18dc0` — id
`FUN_1421d65b0(+0x60)`, folds nested `FUN_141a007e0(+0x70)` (a checksum
rebuilder) + `+0x98`/`+0xa8`; `FUN_141a19d70` — **the 0x608 row decoded**:
id = hash of `+0x600`, nested sub-sets `FUN_141a1a150(+0x60)` and
`FUN_141a04580(+0x558)` — the two 0xa8-spaced sub-record chains passes
138–140 serialized; `FUN_141a1a150` (777 B) — the **0xa8 composite row
decoded**: eight sub-set rebuilds at +0x58/+0x80/+0xa8/+0xd0/+0x178/
+0x220/+0x2c8/+0x370 (`FUN_141a008d0` ×3, `FUN_141a189c0`,
`FUN_141a03d80`, `FUN_141a05180`, `FUN_141a069a0`, `FUN_141a04180`) +
canonicalized id `FUN_1421d65b0(+0x418)` + a scalar tail;
`FUN_141a1a460`/`FUN_141a1ab70` — id from the far reader
`FUN_141a5c5d0()`; `FUN_141a1aa20` and the pass closer `FUN_141a1c6c0` —
id from `FUN_141a5c690()`; `FUN_141a1a7d0` (134 B, callers=1) — the one
body with no canary, returns the version it just computed;
`FUN_141a1b1e0` (**4,030 B, callers=0, callees=70**) — **the
client-state document's composite row**: id `FUN_1421d6500(+0x1248)`, then
68 in-band nested calls — the head sub-sets at +0x60/+0xac8/+0x1008 via
decoders `FUN_141a1eea0`/`FUN_141a20920` (both ahead of the pass end) and
`FUN_141a18eb0`; an inline sub-object (base +0x10b0: canonicalized field
`func_0x0001421d6580(+0x1108)` → +0x1120, version +0x10f0) and two
checksum-rebuilt sub-sets (`FUN_141a00610` at +0x1190 → version +0x1178;
`FUN_141a007e0` at +0x1220 → version +0x1208); then the in-range master
band in address order from +0x1258 to +0x3a28 at 0xa8 spacing (several
twice: `FUN_141a03580` ×3, `FUN_141a04980` ×2, plus
`FUN_141a01030`/`FUN_141a00ea0` folded at +0x2218/+0x38b0), and a
trailing scalar tail (+0x3ad0–+0x3ba8 in 4-byte steps, byte at +0x3bb0) →
the document row's version at +0x40. (Inference: this is the root row
whose version the top-level frame compares — the "whole document"
checksum.) The decoder
band itself continues past the closer: in-range masters call decoders at
`FUN_141a1d020`–`FUN_141a21900` (see roster), all ahead of
`0x141a1c6c0`.

## Structural findings (evidence vs inference)

- **The delta-sync engine's version is a content hash, not a counter.**
  (Evidence: `FUN_141a00610/6f0/7e0` fold rows into `param_1[2]` — the
  exact field the serializers write as "the version" — via
  `FUN_1426936b0`/`FUN_142693840`; the rebuild masters recompute the same
  field as a checksum of the scratch ids; the row version at +0x40 is
  itself a fold of the row's fields; the pass-138 read masters and
  pass-140 delta serializers handshake on `set[3] == set[2]`.) The
  delta-sync protocol is therefore checksum-driven: any content change
  flips the digest. (Inference: `FUN_1426936b0/840` is a FNV-class rolling
  hash — the exact constants live in the far `0x142693xxx` bodies, ahead of
  the cursor; the canary `FUN_1426c3d40` is the `/GS` cookie check, i.e.
  this band is compiled with stack protection, not an anti-tamper gate.)
- **The rebuild/merge masters are the apply-side twins of the read
  masters.** (Evidence: same container layout `[0] header, [2] version,
  [4] bucket-array ptr, [5] entries, [6] row-index, [7] cap, [0xb–0xd]
  second index, [0xe]/+0x74 free list, +0x6c live count`; same hash-C
  probe; `FUN_14055ebf0` collect + `FUN_141950130` id-sort, both
  pass-139 kit; per-row id/version rebuilt by decoders.) (Inference: the
  masters are the "load whole set from full-set frame" path that pass
  139's 525-B decode wrappers and 69 full-set serializers feed, i.e. the
  frame-apply half; the free list makes it incremental.)
- **T140-1 is closed for the delta-serializer band; the serializer band
  proper is still ahead.** (Evidence: the 37-body band
  `FUN_1419d24a0`–`FUN_1419ff1b0` now reads end-to-end across passes
  140+141; the per-row serializers `FUN_141ab7dd0`–`FUN_141abf8a0` and the
  drivers' `FUN_141aac…`/`FUN_141ab…` calls are all > `0x141a1c6c0`.)
- **T139-2 advanced: the override cells are read, not just written-to by
  an unknown party.** (Evidence: nine drivers read
  `iVar = _DAT_<base>; if (_DAT_<base+4> != 0) iVar = _DAT_<base+4>;` and
  write that 32-bit value with `FUN_1406264c0(…, 0x20)`; the cell pairs
  sit on the `0x143f6xxx`/`0x143f7xxx` root band, e.g.
  `143f70218`/`143f7021c`.) (Inference: a nonzero override cell forces a
  specific 32-bit version on the wire — a "force resync" switch; the
  writer is still unseen → T141-3.)
- **The `0xbb` sentinel is a per-row trailer, not a frame-level magic.**
  (Evidence: each driver writes the literal 8-bit `0xbb` after its payload
  — the same value pass 139's nine decode wrappers consumed.) The
  `0x608`-stride row and the 0xa8-spaced composite row of passes 138–140
  are decoded here (`FUN_141a19d70`, `FUN_141a1a150`), closing their
  payload shapes.
- **The first in-range references into the T138-1 reader band.**
  (Evidence: `FUN_141a5c5d0()`/`FUN_141a5c690()` called parameterless as
  id sources by four decoders.) (Inference: those are the id-assignment
  readers — the band `FUN_141a5cd30`–`FUN_141a76340` remains ahead.)
- **No schema-tier constructs, no holes, no far-window stamps** (evidence:
  all censuses empty, the gap block above). Zero `d4f30`/`d4f70`/`c7880`/
  `atexit`/`cd360`/`canary`-schema calls; 0 registrations; the schema-era
  giants stay ahead of the cursor.

## Open threads (cheapest next query each)

- **T141-1 (new)** — the decoder band continues past the closer
  `FUN_141a1c6c0`: in-range masters call decoders `FUN_141a1d020`–
  `FUN_141a21900`, and the id-source readers `FUN_141a5c5d0/690` sit in
  the T138-1 band. No query needed — the cursor reaches them next.
- **T141-2 (new)** — who dispatches the 95 rebuild masters (callers=1,
  the callers are ahead)? Cheapest: `python scripts/crossref.py 141a01180`
  (first master).
- **T141-3 (new, from T139-2)** — who writes the version-override cells?
  The drivers read `_DAT_<base+4>`; the writer is still unseen. Cheapest:
  `python scripts/crossref.py 143f7021c` (the override half of the first
  cell pair, more selective than the base cell).
- **T140-2 (unchanged)** — the apply cascade `FUN_1419cf1f0`'s callers.
  Cheapest: `python scripts/crossref.py 1419cf1f0`.
- **T139-1 (advanced)** — wrapper/driver dispatch: this pass's drivers
  (243–442 B, callers=0) are a new dispatch surface, but the 525-B decode
  wrappers' dispatcher is still unseen. Cheapest unchanged:
  `python scripts/crossref.py 1419b5300`; add
  `python scripts/crossref.py 1419ff9e0` (first 243-B driver).
- **T137-2 (advanced)** — the transport feeding the reader: this pass
  adds the full rebuild/checksum half but the wire still ends at the bit
  reader/writer objects. Cheapest unchanged:
  `python scripts/crossref.py 142388dc0` / `python scripts/crossref.py
  1406232f0`.
- **T138-3 (unchanged)** — `FUN_14066ae00` journal collector. Cheapest:
  `python scripts/crossref.py 14066ae00`.
- Carried unchanged: T140-3 (row-materialization ctors `FUN_1413b`–
  `FUN_14160`, behind the cursor by ~450 chunks), T137-1, T137-3, T136-2,
  T135-1, T135-2 and the T95-x…T134-x lists except as noted; every one is
  checked against each new pass's measure block.

## Method notes

- Start chunk 1189 agreed with `state.json.next_chunk` and `NEXT.txt`
  (printed `note start 1189 agrees with state.json.next_chunk`); the
  printed range `0x1419ee580-0x141a1c6c0` overrides all other chunk
  counts.
- All 8 chunks read line-by-line with the read tool (34,919 lines);
  nothing elided, collapsed, filtered or summarised. The uniformity was
  verified per-member: every delta serializer's stride/serializer/root,
  every rebuild master's stride/decoder/root, every decoder's id source,
  nested calls and folded fields are recorded above from each body's own
  text — cross-checked by `scripts/pass141_roster.py` (a read-only corpus
  extractor kept in the repo; its 188 roster entries match the measure
  block's `files=188` exactly: 92 masters + 3 inline masters + 28
  serializer-form + 9 inline-form delta serializers + 9 drivers + 3
  scalar checksum rebuilders + 6 row-shape checksum rebuilders + 3
  reserves + 1 resize + 34 decoders = 188).
- `corpus max:` unchanged (`FUN_142b567b0` 571,552 B @2056); range max
  2.2% of it; `max refs` shows one other namer, resolved as a genuine
  forward call (nested-set delegation, see the crossref section) — not an
  overlapping window (text/size 6.04, ledger 47). Measure digest
  `5c911716ab39885a` (`pass_index.py`).
- The six index blocks came from one `python scripts/pass_index.py 1189
  1196` run (read-only), quoted verbatim via
  `scripts/pass141_write_record.py`; `--update` was a separate
  `pass_measure.py` call per the standing rule; the fam_scan section (0
  matched calls) is from the same run (the parameterized
  `scripts/fam_scan.py` is the tool — no per-pass copy was made).
- The gap report needed no `--offcuts`/`--gap-check` and no
  `pdata_gaps.py` re-checks: 0 holes, 0 overlaps beyond the 80 named
  in-body pairs, 0 windows.
- The image is not reachable in this sandbox, so `img.py export --cited`
  was not run and `dumpva`-class queries stay queued; the record quotes
  only corpus-visible addresses (all pages/roots/cells named are BSS/data
  cells referenced from decompiled text).
- Crossrefs run this pass: none beyond the measure block's own `max
  refs:` line (the crossref block of `pass_index.py`); the T141-2/T141-3/
  T139-1/T140-2 queries are queued for the next pass or user-run.
