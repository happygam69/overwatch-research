# The Domino physics engine (open) — and the cloth solver it closed

This page is the findings account of the physics tier that opens at
`0x142cadf60` (pass 263) and of the two subsystems that closed inside it at
pass 265: the cloth/soft-body solver and — the page's headline — the
identification of the engine itself. The tier is the game's own in-house
3D physics engine, and at pass 265 it told us its name in its own words:
**Domino**.

The engine is still open at the time of this page (read through
`0x142d042b0`, pass 265). The evidence pointers are to the pass records in
`ranges/`: pass 263 (`0x142ca4a20-0x142cca460.md`), pass 264
(`0x142ccad80-0x142ce67a0.md`), and pass 265
(`0x142ce82e0-0x142d042b0.md`).

## The name

The 263 record guessed the belt from its structure alone and called it the
`"dm"` engine, after the `FUN_142cadf60`-band entry that opens it. The 264
record confirmed the physics content but noted the absence of any string
anywhere in 27,050 lines — a belt identified purely by its mathematics.

At pass 265 the strings arrived, from the one place 264 had not reached: the
hull builder. Five plaintext warnings sit in `.rdata` at
`0x1435ed510`–`0x1435ed628`, all emitted through one printer,
`FUN_142cfea40` (`0x142cfea40`):

- `"Domino Warning: dmHullBuilder failed to compute a cluster normal"`
- `"Domino Warning: dmHullBuilder exceeded the iteration limit"`
- `"Domino Warning: dmHullBuilder failed to compute a cluster offset"`
- `"Domino Warning: dmHullBuilder obtained less than 4 clusters"`
- `"Domino Warning: dmHullBuilder metric checks failed"`

Four more guard messages live in the initial-simplex builder
`FUN_142d00520` (`0x142d00520`): `"Not enough vertices to form simplex
volume: %d < %d"` and three `CreateInitialSimplex failed: points are
coincident/coplanar in 2-/3-/4-simplex` variants. So the `"dm"` prefix of
the 263 guess was the engine's own abbreviation all along: **`dm` =
Domino**.

The name is corroborated from three independent corners of the image
(found with `scripts/strindex.py --find "Domino"`, pass 265):

- The engine's own scheduler phase names, as pool rows at
  `0x143aa0280`–`0x143aa0340`: `PreDominoUpdate`, `DominoStep`,
  `PostDominoUpdate`, `UpdateDominoBodies`, `DominoCollisionEffects` —
  the frame-phase list of the physics tick.
- The game-side config rows of the 137-era AnimGameData belt (first seen
  at chunk 1242): `"Enable 'Domino' foot IK (raise to) to ground
  contours."`, `"Currently disabled but would enable hip offset to fix up
  Domino foot IK so lowest foot is on ground."`, and `"Enable domino
  procedural animation. i.e. ragdoll and (domino) IK"` — which also
  tells us what the game uses the ragdoll half of this engine for.
- A render-side row `DrawDefaultShaderDomino` (`0x143a35a80`, first seen
  at chunk 1374) — the debug-draw hook of the same engine.

So the tier that 263 opened as a structural guess is now, two passes
later, a named, in-house engine with a known frame contract
(Pre/Step/Post/CollisionEffects) and known game-side consumers (ragdoll
plus procedural foot IK). The `"Domino"` foot-IK cvar rows connect this
belt forward to the animation tier that closed at pass 150
(`animation-runtime.md`): the ragdoll solver of 264 and the pose
consumers still ahead (`FUN_142d11840`/`FUN_142d11c70`, named in the 265
record) are the physics half of that partnership.

## What the engine is, so far

Three passes have read the belt from `0x142cadf60` to `0x142d042b0`. In
reading order:

- **263** — the world and its broadphase: the schema/config head, the
  obfuscated world-slot table (the
  `(p ^ 0x77600ba5adcc265c) + 0x4cd964772bb2a04e` handle decode), world
  init, broadphase, the LOCK-guarded step with island/CCD, the GJK outer
  loop `FUN_142cc9460`, and the mesh-cook head.
- **264** — the cook tail and the solvers: the 64-bin SAH BVH builder, the
  heightfield subsystem with its Amanatides–Woo sweep, the mass-properties
  family with the 1/6, 1/24, 1/60 tetra-moment constants, the 9-type
  joint census (`FUN_142cd8b60`), the ragdoll/linked-body solver whole
  (the 103,656-B single-entry `FUN_142cdbf60`), and the opening of the
  cloth solver at `0x142ce0740`.
- **265** — the closures and the name: the cloth solver closed whole; the
  constrained-Delaunay triangulation tier read whole in-range; the
  `dmHullBuilder` convex-decomposition read whole; the second soft-body
  instance tier opened; and the per-type joint solve bodies begun (types
  1–5 of 9 read).

The engine's own allocator stack is distinctive and worth naming: beside
the arena pair of 264 (`func_0x000142cadee0`/`cadf00`) and the
`_DAT_1442a0160` custom-allocator hook, the 265 tiers carry their own
generation — a 16-entry size-class pool (`FUN_142cede40`, the class table
at `&DAT_1442a1270`) and a bump arena with a global spill latch
(`FUN_142cee0e0`, the `DAT_1442a1771` flag). Three allocator generations
in one engine belt, each tied to a different subsystem generation — the
same layering the audio belt showed between its core, its heap, and the
CRT.

## The cloth solver (closed at pass 265)

The cloth/soft-body solver is the tier's constraint-solver for deformables,
opened at pass 264 (`0x142ce0740`) and closed whole at pass 265 — every
body between the build master and the factory pair was read. Its pieces:

- **The build master** `FUN_142ce0740` (264): a single-arena layout —
  0x1b0-B joint rows, 0x90-B skin/collision rows, 0x30-B state rows.
- **The iterate master** `FUN_142ce2510` (264, 64,153 B): the substep loop
  — joint-row prep, constraint-group build, the edge/distance kernel, the
  bend kernel, skinning, the pin/tether solve, collision, the velocity
  write-back, the convergence test.
- **The collision master** `FUN_142ce67a0` (264, 93,524 B): the
  cloth-vs-world contact pass driving a family of XPBD-style 4-vertex
  constraint kernels (the quartet `FUN_142ce4c10`/`53f0`/`5a40` and the
  edge kernel `FUN_142ce6300`).
- **The commit master** `FUN_142ce8870` (265, 79,815 B, single-entry): the
  whole per-frame pipeline — kinematic restore, the dt² scale, the frame
  push, the per-skin-vertex and per-joint frame prep, the kinematic
  rebuild, gravity/wind, the group solve, collision, and the commit. This
  is the body that ties every other piece together in one call order.
- **The support cast** (265): the constraint-group build `FUN_142ceb9c0`
  (the frame-motion slerp test), the pin/tether apply kernel
  `FUN_142ce82e0` (single- and 4-weight arms), the rest-pose normal
  recompute + world commit `FUN_142cea7a0`, and the kinematic-state
  restore `FUN_142ce3e80` (264).
- **The factory pair** `FUN_142cec0d0`/`FUN_142cec140` (265): create
  (0x360-B object → build master) and destroy. Their presence at the
  2135 head brackets the belt and is the closure evidence.

The solver's physics vocabulary is coherent and consistent across the
belt: XPBD-style position corrections with compliance/λ (the
`compliance − len·compliance` chain and the `_DAT_14306ad20` lambda
clamp), `rsqrtps`+NR normalized directions, the `_DAT_1430a4b40..c`
precision masks on every frame product, and the quaternion
outer-product constant bands `_DAT_143110d50..7c` for the per-joint
inertia frames. No vendor string, no version tag — an in-house solver,
now under the Domino name with the rest of the engine.

## The Delaunay triangulation tier (read whole in-range at pass 265)

Immediately after the cloth factory, the belt turns to computational
geometry: a complete constrained-triangulation tier, read from its
predicates to its driver in pass 265 (`0x142ceb9c0`–`0x142cf3f80`,
only the solver core `FUN_142d19ce0` remains ahead):

- Exact-integer orientation predicates (`FUN_142ceca20` family) doing
  64×64→128-bit products with 256-bit add/sub chains (`FUN_142cedae0`) —
  the read's first exact-arithmetic kernel outside the crypto belt, a
  robust-geometry design in the Shewchuk tradition.
- Two incremental algorithms side by side: the Bowyer–Watson cavity
  insertion `FUN_142ceeee0` and a divide-and-conquer hull merge
  `FUN_142cef7f0` (the Guibas–Stolfi shape), with the driver
  `FUN_142cf23c0` switching between them by a seed flag.
- A constraint edge tree with a Quad-Edge splice (`FUN_142cefe30`) and a
  6-case constraint driver.
- The clip master `FUN_142cf1160` (segment/polygon clipping over the
  triangle mesh, with 2D projection helpers) and an extrusion builder
  `FUN_142cf2010` (the ±z twin build for closed shells).
- The tier's own memory: the 16-class pool and the spill-latch arena
  named above, plus two private sort kits.

Its purpose is inferred (the 265 record labels this): the polygon input,
the extrusion, and the clip-over-mesh stages look like the input side of
a navmesh- or soft-body-target-style triangulation pipeline — the
cook-side geometry processing of the same engine that cooks trimeshes and
heightfields.

## The dmHullBuilder (read whole at pass 265)

The tier's third cook subsystem, and the source of the name. The hull
builder is a QuickHull core with a convex-decomposition layer on top:

- The QuickHull kit: the 6-extreme-point initial simplex
  (`FUN_142d00520`, with the four coincident/coplanar guards), the
  eye-priority heap (`FUN_142d01700`/`d01a70`), the conflict-set
  partition and eye recursion, the horizon merge, the face-plane
  recompute `FUN_142d00180` (reusing the SAT half-extent constants
  `_DAT_142f844e0..ec`), and the volume/inertia pass `FUN_142cfffd0`
  over the face fans (the 1/6-family constants again).
- The decomposition layer `FUN_142cfef20`: project the point cloud onto
  per-cluster planes, build 2D hulls (`FUN_142d01fa0`, the
  monotone-chain-shaped builder), take the cluster normals and offsets
  (the two "failed to compute a cluster …" warnings), require ≥4 clusters,
  rebuild on the projected cluster points, and verify with a
  relative-error metric (the "metric checks failed" warning) — an
  approximate convex decomposition by clustered 2D projections, the
  standard way to feed hull-based collision to a solver that only
  understands convex pieces.

Every warning string in the engine lives in this builder and its simplex
seed — which is why two passes of pure-solver code read as stringless:
the engine only speaks when its cook fails.

## What is still open

The tier continues past `0x142d042b0`. Named ahead (all recorded in the
265 record's watch list): the joint solve bodies 6–9 (types 1–5 of the
9-type census are read; the 264 dispatch names
`func_0x000142d026d0`/`d03a60`/`d0d620` and the `FUN_142d07170`+ bodies
are ahead), the ragdoll pose consumers `FUN_142d11840`/`d11c70`, the
Delaunay solver core `FUN_142d19ce0`, the six per-kind manifold solve
bodies (`FUN_142d21a30`+), the clip kernels
(`FUN_142d1e9e0`/`d20fc0`/`d1d170`), and the jointed-chain instance
subsystem (`FUN_142d1a090`+). The second soft-body instance tier (opened
at `0x142cf35a0` with its tick, pair-submit, transform-batch, publish and
manifold belt) will close when its named-ahead bodies are read. The
engine's end boundary has not been found: nothing non-physics has
appeared since `0x142cadf60`.

When the tier closes, this page should gain the end address and a
closing revision of the frame contract (which phase drives which master),
and the records will carry the per-pass evidence as they already do.
