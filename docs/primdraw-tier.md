# The PrimDraw / uber-shader debug-draw tier

This page covers the render manager's primitive-drawing subsystem — the code that
draws boxes, spheres, lines and grids for debug and overlay rendering — read whole
at pass 166 (`.text` `0x141e2d260`–`0x141e40c10`, chunks 1391–1399, 81 functions).
It sits directly on the device context and render-thread tiers of passes 164–165;
nothing below it in the render stack is still unread at this cursor.

The evidence for every statement below is in
[`ranges/0x141e2d260-0x141e40c10.md`](../ranges/0x141e2d260-0x141e40c10.md)
(the pass-166 record), with the device-context background in
[`ranges/0x141de7370-0x141e00e20.md`](../ranges/0x141de7370-0x141e00e20.md) and
[`ranges/0x141e013a0-0x141e2ce60.md`](../ranges/0x141e013a0-0x141e2ce60.md).

## What it is

The subsystem is a classic immediate-mode debug-draw library built on one
"uber shader". When game code wants a debug shape — a wireframe box around a
collision volume, a line for a raycast, a sphere for a trigger radius — it
calls one of the thin wrapper functions at the top of the range
(`FUN_141e30c20`, `FUN_141e31080`, `FUN_141e314c0`, `FUN_141e31d80`,
`FUN_141e321e0`, `FUN_141e32640` and the giant wrappers `FUN_141e2fe00`,
`FUN_141e30340`, `FUN_141e307b0`). Each wrapper normalises its geometry into a
12-float vertex block, tags it with a shape id, and forwards to the submit
master `FUN_141e34700` — 17 direct calls from this range alone, which is the
tier's entire outbound API.

The shape ids seen in the wrappers are 1, 3, 4, 5, 7, 8, 9, 0xb, 0xc, 0xd, 0xe
and 10 (evidence: the `FUN_141e34700(param_1, <id>, …)` calls in each body).
Reading the shape-library initialiser against them gives the catalogue below.

## The two techniques

Everything renders through two named techniques in the `0xe10000000000…0` slot
namespace first seen at pass 164:

- **'UBER_SHADER_DEBUG_SHAPE'** at slot `0xe1000000000001e`, created by
  `FUN_141e2f320` with load callback `FUN_141e34e50`. The callback is
  instructive: it queries the shader pair through the pass-165 slot-pair probe
  `FUN_141e22250(param_2, 0, 3, 0/1)` and creates the pipeline state with the
  six-dword descriptor `{0x20000, 0x4000000, 0x90001, 0x400c000, 0x20c000f,
  0x1000011}` via vtable slot `+0x388`. That same descriptor appears in
  `FUN_141e33390` and `FUN_141e3b000`, so it is the tier's standing
  depth-test/blend state description, not a one-off.
- A second, unnamed debug technique at slot `0xe1000000000000c`, created by
  `FUN_141e3ec80` with callback `FUN_141e3f320`. The callback resolves six
  material slots by fixed key hashes (`-0xe4f13f7`, `0x2183b37b`,
  `0x70a01b84`, `-0xdfc2c4b`, `-0x42646cf9`, `-0x40da8867`) and creates five
  pipeline-state variants, one per render-target format family.

The names are stored XOR-8 encrypted in the `.rdata` pages `0x143A6BFB0`
('PrimDraw Instance'), `0x143A6BFD0` ('PrimDraw Inst VB') and
`0x143A6C118` ('UBER_SHADER_DEBUG_SHAPE'); two further encrypted pages at
`0x143a6c1f4` and `0x143a6c224` (17-character names) are decoded inline by
`FUN_141e3ec80`, `FUN_141e36000` and `FUN_141e40c10` and passed to
`FUN_141c4b050` as material names.

## The shape library

`FUN_141e359b0` is the library's initialiser: a thirteen-step ladder, each step
procedurally building one shape family's vertex buffer, index buffer and index
count and storing them as {VB, IB, count} triples in the global band
`_DAT_1441acea0`–`_DAT_1441acfc0`. The steps in call order are
`FUN_141e34fa0` (box), `FUN_141e39220` (wire-box), `FUN_141e3ca80`'s tail
ring family, `FUN_141e3be10` (dome, a 5×12 lattice), `FUN_141e39bf0`
(sphere-with-poles, 17×16 grid), `FUN_141e38870` (disc/cone),
`FUN_141e37330` (sphere, 16 lat/long rings), `FUN_141e36000` (grid +
material binding), `FUN_141e36890` (ring grid), `FUN_141e3ab70`
(capsule/cylinder, 12 segments), `FUN_141e3b000` (octahedron — its vertex
data is the float constants 0x3f3504f3 = cos 45° and 0x3f13cd3a = 1/√3 — plus
128-segment rings), `FUN_141e3b570` (the octahedron twin) and
`FUN_141e3a570` (the last family plus the vertex-format table). Where a
shape has a parametric ring, the generator uses the `rsqrtss` Newton-Raphson
inverse to normalise points on the unit sphere, so the constants
`_DAT_143339d80/d90` and `_DAT_142f85130/142f80ff8` appear in every builder.

## The instance rings and the per-frame flow

Submitted shapes do not draw immediately. `FUN_141e34700` acquires a 0x50-byte
row from the per-shape-type instance ring — 'PrimDraw Instance' at
`&DAT_143a6c000 + slot*0x20` — writes the 12-float vertex block, the
colour bytes scaled by `_DAT_142fac4ac` (1/255), and appends five indices per
instance (the `(base+write)*5` pattern) to the per-type index ring
('PrimDraw Inst VB' at `&DAT_143a6c090 + slot*0x20`, with sixteen more at
`&DAT_1441acfd0 + type*0x88`). Two index paths exist: a deduplicated path
that keeps a per-type counter row at `&DAT_1441ad880 + type*8` (capped at
0x100000 with a deferred counter), and a dynamic path for depth-sorted
shapes. A small alpha gate — `param_4[3] > 0xfd`, i.e. alpha 253 or above —
switches the colour scale.

At frame end the flow is: sort the instance rows (`FUN_141e2ec60`,
`FUN_141e40160`, `FUN_141e40620` — introsorts keyed on `(type@+0xc,
depth@+8 float)`), upload through the pass-165 cbuffer-map helper
`FUN_141e0c9f0` in `FUN_141e34010`/`FUN_141e34200` (which grows the rings
through `FUN_141e345f0`/`FUN_141e34670`), and draw. The drawing itself is
duplicated three times — `FUN_141e32b10` (97,495 B, the range maximum),
`FUN_141e32f30` (73,438 B) and `FUN_141e3ca80` (87,968 B) — a cascade of
stereo-aware master draws. Each one:

1. binds the technique (`vt+0x148/0x150/0x158/0x1d8`);
2. binds the instance, vertex and index buffers per shape type
   (`&DAT_143a6c000[slot*8]`, `&DAT_1441ace40 + slot*0x18`,
   `&DAT_1441acfd0 + (type*0x11 + slot)*8`);
3. culls each instance against the camera frustum by transforming its eight
   corners with the XOR-masked matrix table `_DAT_14328cd50/54/58/5c`;
4. for each eye (the `(vt+0x88)(+0x1600/+0x1700)` depth-view select), draws
   the instances in per-type batches, writing the four-dword instance
   constants `{baseIndex, mode + stereo*4, 0x3f8b55ef, 0x3d4ccccd}` and
   issuing `(vt+0x178)(0,4,…)` + `(vt+0x2b8)` chains;
5. and, when `FUN_14053a070()` reports it, runs the shadow pass with a
   `(width*height+0x3f)>>6` viewport dispatch.

The per-shape-type draw used inside the batch loop is factored out cleanly as
`FUN_141e33840`, and the material state — which textures and samplers to bind
— is applied by `FUN_141e3d400`, which maps about thirty material keys to
device slots through `FUN_141e43910`/`FUN_141e437d0` (those mapping bodies
are the next pass's belt; they were called 25 times from this range alone).

## Resource creation and the camera

Two support halves complete the picture:

- `FUN_141e3daf0` creates the tier's render targets and MSAA resources: an
  eighteen-slot band `_DAT_143a6c140`–`_DAT_143a6c1c8` of `(vt+0x258)` creates
  (formats 10/0xc/0x37/0x14, sample count gated by `DAT_14414ded8` at 8 vs 16)
  plus a `sampleCount²` array of `(vt+0x328)` creates at `_DAT_1441ad918`;
  `FUN_141e3dfd0` is the matching release.
- The camera family — `FUN_141e3f730`/`FUN_141e3f7d0`/`FUN_141e3f800` (a small
  owner/zoom object), `FUN_141e3f860` (fov/near/far recompute and view-matrix
  build, with `FUN_141d521f0` and `FUN_141e344a0` for axis rotations),
  `FUN_141e3fbb0` (the stereo eye-pair builder: six `rsqrtps` normalisations
  and cross products over the `_DAT_14328cdc0`-family axis constants) and
  `FUN_141e409e0` (the 0x290-byte camera-object constructor with sixteen −1
  texture slots) — maintains the view state the draw masters consume.

Finally `FUN_141e40c10` configures the whole thing from the device config
block: the format/sRGB/MSAA gates at `param_4+0x90..0x9f` become the
`+0x214..0x21d` fields, three vertex-element arrays are built at
`+0x110/+0x108/+0x100`, and the mipmap/view queries
`func_0x000141b2b590/2c330/2c470` set the texture families. The tiny draw
gates `FUN_141e3f170`, `FUN_141e3f200` (33 callers) and `FUN_141e3f290`
(10 callers) are the per-frame constant-buffer bind + draw-indexed trio that
everything else in the client reaches this tier through.

## What is still open

The tier's fragment bodies — `FUN_141e43910`, `FUN_141e44dc0`,
`func_0x000141e4e800`, `FUN_141e495f0` and the
`func_0x000141e4b760/4b300/4b9a0/4b530` key-hash query family — live one
chunk ahead of the cursor and are the next pass's first read target
(thread T166-2). The `0x14206a2b0/14206a4a0` camera far band is thread T166-1,
*(Closed 2026-12-22 thread audit: T166-2 CLOSED at passes 166–167 — CODE_MAP row 166–167: "the PrimDraw/uber-shader debug-draw tier + the render-manager middle (T165-1/T166-2 CLOSED)"; ranges/0x141e41550-0x141e6ec20.md)*
and the scene/package render-cache producer `FUN_141ff40f0` (thread T163-2)
is still further ahead.
*(Closed 2026-12-22 thread audit: T166-1 CLOSED at pass 167 (ranges/0x141e41550-0x141e6ec20.md:831); T163-2 CLOSED at pass 169 — "the element-pool near-family", far half carried in T167-2's belt (ranges/0x141e93aa0-0x141ec16e0.md:1082); CODE_MAP row 168–174: T167-1…T174-1 CLOSED)*
