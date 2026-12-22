# The Domino physics engine (closed whole at pass 267) — and the cloth solver it closed

This page is the findings account of the physics tier that opened at
`0x142cadf60` (pass 263) and closed whole at `0x142d256xx` (pass 267):
the cloth/soft-body solver (265), the identification of the engine itself
as **Domino** (265), the constrained-Delaunay tier (266), the nine-type
joint census (266), the jointed-chain instance subsystem (266), the
six-body manifold/clip belt (266–267), and the character-controller
sweep front (267). The tier is the game's own in-house 3D physics
engine.

The evidence pointers are to the pass records in `ranges/`: pass 263
(`0x142ca4a20-0x142cca460.md`), pass 264
(`0x142ccad80-0x142ce67a0.md`), pass 265
(`0x142ce82e0-0x142d042b0.md`), pass 266
(`0x142d04f00-0x142d236c0.md`), and pass 267
(`0x142d23be0-0x142d50300.md`).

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
*(Closed 2026-12-22 thread audit: both read at pass 266 — "FUN_142d11840 (10,428 B, callers=1 — the 265 watch item, now read)" and FUN_142d11c70 (419 B) likewise — ranges/0x142d04f00-0x142d236c0.md)*

## What the engine is, so far

Four passes have read the belt from `0x142cadf60` to `0x142d236c0`. In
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
  constrained-Delaunay front-ends read; the `dmHullBuilder`
  convex-decomposition read whole; the second soft-body instance tier
  opened; and the per-type joint solve bodies begun (types 1–5 of 9 read).
- **266** — the solver tier completes: the joint census closed (types 6–9
  plus a tenth family), the Delaunay tier closed whole with its solver
  core, the instance subsystem completed, the ragdoll pose consumers read,
  five of six manifold bodies read, and a character-controller sweep
  opened.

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

## The Delaunay triangulation tier (closed whole at pass 266)

Immediately after the cloth factory, the belt turns to computational
geometry: a complete constrained-triangulation tier, read from its
predicates to its driver across passes 265–266
(`0x142ceb9c0`–`0x142d19ce0`). Pass 265 read the front half; pass 266
read the solver core and closed the tier:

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

## What closed at pass 266

- **The nine-type joint census (264's forecast) closed.** Types 6–9 were
  read (`FUN_142d04f00`, `FUN_142d07170`, `FUN_142d08360`,
  `FUN_142d09c50`), plus the type-3 init `FUN_142d0d670` (the 264
  `func_0x000142d0d620` name). The grammar is uniform across all nine:
  the `_DAT_142f88c18` dt² soft-constraint scale, the
  `_DAT_142fa62f0` mass-inverse, the `_DAT_142f817a0..ac` frame
  conjugation, the equal-and-opposite impulse split, and the
  0/1/2/3/4 limit-state ladder. And the band carries a **tenth family**
  the dispatch does not name: `FUN_142d0a4c0` (54,065 B) with its solve
  `FUN_142d0b9d0` — a two-anchor distance/pulley-style body with four
  anchor rows, the second-largest joint body of the belt after the
  ragdoll.
- **The ragdoll pose consumers were read.** The pose solve/init/limit
  bodies (`FUN_142d0df80` through `FUN_142d11430`), the skinned-pose
  scatter `FUN_142d11840` (per-row kind byte, quaternion bind-pose
  blend, 16-bit skin-index list — the ragdoll output written into the
  render pose rows), and the skin-graph builder `FUN_142d11c70` (an
  arena-allocated connected-component DFS that reorders the skin graph
  the scatter walks). This is the physics half of the Domino
  foot-IK/ragdoll partnership the config rows described.
- **The soft-body #2 / jointed-chain instance subsystem completed.**
  All seven 265-named bodies are now read: init `FUN_142d1a090` (the
  doc walk sizing ×0x1f0 contact rows, ×0xb0 body rows, ×0x60/×0x30
  state rows), free `FUN_142d1a1b0`, the joint-solve walk
  `FUN_142d1a220` (57,105 B — the per-constraint, per-skin-vertex XPBD
  solve with its stiffness/compliance constant bands), the contact
  apply `FUN_142d1b8e0`, and the warm start `FUN_142d1bec0`. The
  subsystem is closed end-to-end: document → init → per-frame solve →
  contact/warm-start → skinned-pose scatter.
- **Five of the six manifold solve bodies were read** (the
  `FUN_142cfd280` dispatch arms): sphere-sphere `FUN_142d21a30`,
  sphere-vs-static `FUN_142d21b80`, segment-segment `FUN_142d21dd0`
  (the Gram-matrix closest-point core), convex-vs-plane-set
  `FUN_142d22680`, and convex-vs-convex `FUN_142d22920` with its
  face/edge arms. The 265 "clip kernels" resolved into one shared
  Sutherland–Hodgman-style polygon clipper `FUN_142d1eaf0` (×8
  callers), per-kind fronts, and the >4-vertex contact reducer
  `FUN_142d21060` that caps every manifold at four points.
- **A character-controller sweep opened** at `FUN_142d1c790`
  (inference, labelled in the record): a ≤20-outer × ≤64-inner
  move-and-collide loop with LOCK-guarded global iteration counters
  (`_DAT_1442a1fe0..1ff0`), de-penetrating through the 265 joint-frame
  trio — the kinematic-controller grammar. It is the only body in the
  pass that consumes the joint-frame pair outside the joint belt.

## What closed at pass 267 — the tier ends

Pass 267 delivered all three of the 266 watch items and nothing else
physics, so the Domino tier is **closed whole**: `0x142cadf60`–
`0x142d256xx`, passes 263–267, ~2.3 MB of `.text`.

- **The manifold census closed 6/6.** The watch item `FUN_142d25530`
  resolved as a 141-byte trampoline that seeds a local frame and calls
  `FUN_142d23be0` (22,935 B, the pass's #3 largest) — the
  trimesh-vs-trimesh contact front: the kind dispatch on `+6`
  (face/edge/vertex, the same 1/2/3 grammar as the 266 master), the
  20-vertex reference-body walk with the `movmskps == 0xf` inside
  tests, the `0x101` packed-edge-id staging, and the deep-contact
  vs-mesh fallback `FUN_142d24f70` (up to 32 candidate rows per body,
  the `-NAN` poison on unwritten contact normals).
- **The sweep front helpers read** (T-NEW-266a closed): the
  `func_0x000142d24000+` names resolve to the in-range boolean clip
  tester `FUN_142d24b80` (the `auVar9`-style product-of-signs inside
  tests) and the vertex-in-triangle projector `FUN_142d24da0`, plus
  the segment re-dispatch `FUN_142d245e0` — the three case-3 arms of
  the 266 character-controller master `FUN_142d23be0` shares with
  `FUN_142d236c0`.
- **The tier end boundary is `0x142d256xx`**: the last physics body is
  the sweep/manifold band; the next entry `FUN_142d25790` (at
  `0x142d25790`) is the first of a new tier — a schema-doc engine whose
  member rows carry the `0xd80000000000000` packed-tag namespace of
  pass 195 and whose name hashing is the FNV-1a-32 of the
  `0x142159220` band (see the pass-267 record for that tier's map).

The frame contract closes with the tier: the 263 world/broadphase/GJK
layer feeds the 264 cook products (hull, ragdoll, cloth) to the
per-frame masters — the joint census (264–266), the cloth solver (265),
the jointed-chain XPBD walk and its instance subsystem (265–266), the
Delaunay tier (265–266), the six-body manifold belt (266–267), and the
sweep/character-controller front (266–267) — with the skinned-pose
scatter as the render-side output. No physics content appears after
`0x142d256xx` in the corpus.
