# The teMoviePlayer media tier

This page covers the movie/media/codec runtime and the model-instance draw belt that
carries it, opened at the tail of pass 171 (`0x141f15320`+, in chunk 1437) and closed at
pass 172 (`0x141f1af20`–`0x141f43ab0`, chunks 1438–1445). The evidence base is the two
pass records: [pass 171](../ranges/0x141eec400-0x141f1ae80.md) and
[pass 172](../ranges/0x141f1af20-0x141f43ab0.md).

## What the tier is

`teMoviePlayer` is the client's in-engine video and audio playback tier: it opens a
media stream (file or URL), splits and merges it, decodes frames, and drives a
per-eye camera for each frame. It sits on top of the pass-171
`teVidDevice_Prism` device tier: the movie player creates its windows and buffers
through the same 12-pool device object, and when the device is lost it rebuilds through
the same state machine. Around the movie player proper, the same range holds the
model-instance setup and occlusion-draw belt that the render tiers consume — the
instance rows, the skinning math, the cull data — because they share the tier-registry
boot and the row-copy primitives.

## The stream checksum gate (`0x144`)

Every stream open in the tier runs through one integrity check: a bit-scramble ladder
over the 64-bit stream id, which must produce the constant `0x144` for a valid stream.

- The ladder (evidence, `FUN_141f2bb70`, `FUN_141f2d0f0`, `FUN_141f2dc60`):
  `((id & 0xfff000000000000) << 3` xor the `0xffff…`-band product, `& 0xaaaa…` xor
  chain, then `>>2` with the `0xcccc…` mask, then the `>>4` nibble swap), and the
  test `((byte)(v >> 0x38) | ((v >> 0x20) & 0xff0000) >> 8) + 1 & 0xfff) == 0x144`.
- The 64-bit rolling checksum behind it is `FUN_141f35bf0`'s CRC64 over the
  `0x14328d4b0` 256×8 table (`&DAT_143359ad0` is the sibling CRC32 table used by the
  instance row builder).
- The same gates decide real-file vs stream in the alt-open family
  (`FUN_141f2efd0/2f380/2f800/30550/38f40`), which are wrapped in the anti-tamper
  opaque-predicate ladder `((u >> 0x38 | u << 8) + 0x4d79452d486f9431 ^
  *(_DAT_143b79598 + 0x198) ^ 0xec99e783d64e4c83) + 0xcd85133c0ae6db91 ^
  DAT_1438480f3` with `rdtsc`-seeded arms and a `halt_baddata` terminal.

## The movie frame family

- **Camera/projection**: `FUN_141f1b640` (chunk 1438, 13,496 B) builds the 16-float
  camera rows at a 0x1d0 stride, the 8-corner `maxps/minps` bounding lattice, and the
  `rcpps` Newton-Raphson inverse; the per-eye lerp tables are
  `0x143a715d4/0x143a715e8` (pass 171 read `0x143a714a0/0x143a71500/0x143a71560` —
  the same three-table family). The per-frame decode `FUN_141f1b030` probes the
  codec with the `0x2c8e20` gate (the Bink/subsystem availability check).
- **Open**: `FUN_141f2cd40` (4,536 B) is the media-open master — URL fetch via
  `FUN_1422c4fc0`, the `(vt+8) == 200` OK test, the 48000/0x3e8/1000/0x1e
  sample-rate family, and the stream open through `(vt+600)`.
- **Split/merge**: the 48-kHz stereo split is `FUN_141f2b7c0` (the `(count²)`
  sample-count `(n + (n>>0x1f & 7)) >> 3` family); the stream links are the
  `0x2e00000000000013/14` magic pair; the worker launches use the pass-164
  `FUN_141bb7520(0x10000, …, 0x14)` idiom (`FUN_141f37d30` for the split, 
  `FUN_141f38f40` for the clock).

## The tier-registry boot (0xb8)

`FUN_141f32c00/2ec0` install the tier's 0xb8-byte registry tables: the 0x32/0x33
two-gate import family `FUN_142e2e180/142e32010/142e31fb0` joined by
`FUN_141d41640`, installed into the `0x1441b09e8` 0x30-byte band with hosts at
`0x1441b0a30/0x1441b0a60`, and the `0x1441bd608/d78/be240/ec50` far hosts
`FUN_141f23790` quotes. The `0xb8` row is the tier-registry record — the same
shape as the pass-168 teCanvas node trees. The `FUN_141f30550` and
`FUN_141f2ff80` far-window stamps (ledger 53) are these registry hosts quoted as
code labels, not coverage.

## The model-instance and draw belt

- **Instance rows**: `FUN_141f264f0` (12,275 B, chunk 1440) — the instance vertex/
  index/mip builder with the `0x2c²·4`-padded ring and CRC32 over the packed nibble
  streams; the stream-remap twins `FUN_141f27260/274f0` carry the 8-stride `\b`/`\t`
  op-class pair (the ribbon/trail remap family).
- **Skinning**: `FUN_141f29070` (21,879 B) — the four-lambda SIMD skinning master:
  0x40-float weight bands, `rcpps` + `_DAT_143359f40` Newton-Raphson inverse, a
  `movmskps` 0x1f-lane mask, and a `(param_4 & 4)` two-path dispatch into the
  `FUN_141fbe8e0/141fbf930` backends.
- **Row copy**: `FUN_141f39160` (22,642 B) — the tier's runtime memcpy: a 0x0–0xf
  byte ladder, `vmovntdq_avx` 0x80/0x100/0x180000 bands, and the
  `&UNK_1436194c0/0x143619508` dispatch tables, dispatched on the `_DAT_143ac5f98`
  and `DAT_144229aa4` CPU gates.
- **Draw state machines**: `FUN_141f3a2a0` (17,444 B) and `FUN_141f3f350` (23,404 B)
  run the 0–9 / 0–7 state ladders; the per-instance pose/skin gather master — the
  range max `FUN_141f43ab0` (28,441 B) — feeds them through the
  `FUN_141db47b0/db6e70` triple over `FUN_141db5b30`'s page, with the `0x164` bit
  ladder and the `-NAN`/`0x1401_3e-45` sentinel families.
- **The one named cvar**: `render.OcclusionQueryMinDist` (default 2048.0), registered
  by `FUN_141f2a780` with its help text as the tier's only XOR-8 pages.

## What closed, what opened

- **T171-1 CLOSED** (pass 172): the movie-player media/codec tier whole, from the
  per-frame decode to the stream checksum to the split/merge. The `bitrate`/
  `h264-win32-*` cvar belt stays in chunk 1437 (pass 171, read).
- **T172-1 OPENED** (look-ahead evidence): the four 'Building Small/Medium/Large/
  Backdrop Inst Cull Data' builders (`FUN_141f44650`, chunk 1446) — the instance
  cull-data build tier, whose consumer belt (`FUN_141f34160`'s four-way size
  ladder) was already read in-range at pass 172. The range max's one forward
  consumer, `FUN_141f48060` @1447, is in the same belt.
  *(Closed 2026-12-22 thread audit: T172-1 read at pass 173 — the four 'Building … Inst Cull Data' builders FUN_141f44650 are chunk 1446's opening belt; CODE_MAP row 168–174: T167-1…T174-1 CLOSED — ranges/0x141f44650-0x141f6a1d0.md)*

## Why this matters

The media tier shows the same construction law as the rest of the runtime: one
checksum gate reused across a family of opens, one registry boot shared by the whole
belt, one row-copy primitive under every buffer. The movie player is not a separate
subsystem grafted onto the engine — it is another consumer of the device tier's
12-pool machine, which is why its whole footprint (348 functions, zero registrations)
reads as pure runtime.

## Scope of this snapshot

This page was added at pass 172, which ends at `0x141f43ab0` in chunk `1445`
(1,446 chunk indices, 81,112 functions, 27,288,812 B of declared `size=`, 63.66% of
`.text`). The instance-cull-data build tier is open; the render-graph node family
(`FUN_141f573e0/141f57b90/141f57d10/141f578f0`) sits inside the next belt
(`0x141f44650`–`0x141f6a1d0`).
*(Closed 2026-12-22 thread audit: that belt is pass 173's record — T172-1 read whole (the four inst-cull builders + the render-graph node family) — ranges/0x141f44650-0x141f6a1d0.md)*
