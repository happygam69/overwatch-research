#!/usr/bin/env python3
"""Group_20 entities, part A: the Domino physics engine continuation and
closure (passes 264-267) -- new components under INV-0842 plus the tier's own
continues and the far-band re-identifications its records make."""
from g20_common import DOMINO, occ, entity, continue_with

# ---------------------------------------------------------------- new entities

entity(
    'Domino cook/hull tail (cook-time 64-bin SAH BVH builder, mass-properties, contact kernels, 264)',
    'component',
    ['the cook/hull tail (pass 264 zone 1)',
     'the 64-bin BVH builder FUN_142ccb1b0',
     'the scaled trimesh clone FUN_142ccbd60 (inlined UCRT memcpy)'],
    'The Domino cook-tail zone read whole at pass 264: the 0x50-stride triangle-cluster BVH refit FUN_142ccad80, the power-of-two pool alloc law FUN_142ccb060, the 64-bin SAH BVH builder FUN_142ccb1b0 (longest-axis split, 0x1b0-B bin array, SAH best-split scan, partition swap), the scaled trimesh clone FUN_142ccbd60 whose giant body is the fully-inlined UCRT memcpy, the cook dtor pair, the segment-vs-swept-OBB / point-to-capsule kernels, the capsule/sphere mass-properties builders over the _DAT_14349ac30..6c inertia tables, the capsule/sphere-vs-plane contact rows, the OBB/edge-chain/edge-quad AABB builders, and the segment-vs-swept-triangle contacts with the GJK fallback into 263\u2019s FUN_142cc9460.',
    'evidence',
    DOMINO,
    [occ(264, '0x142ccad80\u20130x142ccdf40',
         'Zone 1 \u2014 the cook/hull tail: "BVH refit FUN_142ccad80; pool law FUN_142ccb060; 64-bin SAH BVH builder FUN_142ccb1b0; scaled trimesh clone FUN_142ccbd60 (inlined UCRT memcpy, the window-reach entry); cook dtors; segment-vs-OBB; point-capsule; capsule/sphere mass-properties + finaliser; capsule/sphere-vs-plane contacts; AABB builders; segment-vs-triangle (+GJK fallback) and its quad twin". The joint forecast item of 263 read whole.')])

entity(
    'Domino heightfield collision subsystem (descriptor, cell fetches, Amanatides-Woo grid-walk sweep, 264)',
    'component',
    ['the heightfield subsystem (pass 264 zone 2 head)',
     'the heightfield descriptor builder FUN_142ccf330',
     'the cell\u2192tri/cell\u2192quad fetch with the diagonal-flip grammar',
     'the Amanatides-Woo grid-walk sweep master FUN_142cd0ae0'],
    'The heightfield collision subsystem read at pass 264: the segment/swept-sphere/capsule-vs-heightfield kernels, the shared 3\u00d73 covariance\u2192inertia finaliser, the heightfield descriptor builder (samples stride 8, min/max cell AABB prepass), the heightfield OBB, the cell\u2192triangle and cell\u2192quad fetches with the material-callback + diagonal-flip grammar (row byte 7: parity flip / fixed / hole), the quad-row append + the heightfield AABB range query, the segment-vs-cell pair builder, the Amanatides-Woo grid-walk sweep master (callers=0, the query entry), and the clipped-volume centroid kernel with the 1/6, 1/24, 1/60 tetra-moment families.',
    'evidence',
    DOMINO,
    [occ(264, '0x142cce430\u20130x142cd0ae0',
         'The heightfield bodies of zone 2: "segment-vs-HF FUN_142cce430; swept-sphere-vs-HF FUN_142cce830; capsule-vs-HF FUN_142cced90; HF descriptor FUN_142ccf330; HF OBB; cell\u2192tri FUN_142ccf540 + cell\u2192quad FUN_142ccf820 (the material-callback + diagonal-flip grammar); quad append; range query; segment-vs-cell; grid-walk sweep master FUN_142cd0ae0 (callers=0, the query entry)".')])

entity(
    'Domino convex-vs-trimesh narrowphase quartet (divergence-theorem mass properties, manifold master, 264)',
    'component',
    ['the convex/trimesh narrowphase quartet (pass 264 zone 2 tail)',
     'the divergence-theorem volume/mass-properties FUN_142cd1ee0',
     'the triangle-clipped contact manifold master FUN_142cd2870'],
    'The convex-vs-trimesh narrowphase quartet closing the heightfield zone at pass 264: FUN_142cd1ee0 the divergence-theorem volume/mass-properties over the hull\u2019s edge graph (the 1/6, 1/24, 1/60 constants), FUN_142cd1bb0 the deepest-point/segment-vs-hull (per-pair calls into 263\u2019s GJK), FUN_142cd26e0 the min-plane-distance support scan, and FUN_142cd2870 the triangle-clipped contact manifold master with the clipped-volume centroid per triangle \u2014 the solver-side sibling of the explosion/lift volume machinery.',
    'evidence',
    DOMINO,
    [occ(264, '0x142cd17a0\u20130x142cd2870',
         'Zone 2 tail: "clipped-volume centroid kernel FUN_142cd17a0 (callers=1) \u2026 then the convex-vs-trimesh narrowphase quartet FUN_142cd1bb0/1ee0/26e0/2870 (the manifold master, last entry)".')])

entity(
    'Domino convex-hull shape runtime and packed-handle API (fixture create chain, transform refilter, 264)',
    'component',
    ['the convex-hull shape runtime + the handle API (pass 264 zone 3)',
     'the transform-refilter master FUN_142cd4610',
     'the packed-handle API wrappers decoding 263\u2019s obfuscated world-slot table',
     'the chain/rope relaxer FUN_142cd5e90'],
    'The convex-hull shape runtime read at pass 264: the edge/face frame builder, the convex-shape descriptor builder (vertices/planes/face-edge arrays, volume \u00b7\u00b3 scaling), hull AABBs, the supporting-plane/support-vertex/material-probe queries, segment-vs-hull with the GJK fallback, the fixture create/destroy chain into 263\u2019s pools (the create master, the pair refresh, the packed (worldId<<48)|(gen<<32)|index handles), the body-transform refilter master, the triangle-vs-OBB SAT (15 axes) and OBB rotate, and the Gauss-Seidel chain/rope relaxer FUN_142cd5e90 \u2014 the rope/verlet core behind the cloth tier.',
    'evidence',
    DOMINO,
    [occ(264, '0x142cd2e10\u20130x142cd5e90',
         'Zone 3 \u2014 the convex-hull shape runtime + the handle API: "edge-frame builder; descriptor ctor/dtor; AABB; support; material probe; segment-vs-hull (+GJK fallback); fixture create/destroy; transform-refilter master FUN_142cd4610 + write-back; packed-handle API; edge-chain AABB; degeneracy; triangle-vs-OBB SAT; OBB rotate; chain/rope relaxer FUN_142cd5e90 (last entry)".')])

entity(
    'Domino XPBD position-based constraint-kernel core (rope/edge relaxers, 4-vertex quartet, distance kernel, 264)',
    'construct',
    ['the XPBD-shaped position-based core (pass 264 threading)',
     'the 4-vertex bend/distance constraint quartet FUN_142ce4c10/53f0/5a40',
     'the edge/distance kernel FUN_142ce6300'],
    'The tier\u2019s cross-cutting numeric-kernel family named by the 264 record\u2019s threading section: the chain/rope relaxer FUN_142cd5e90, the post-solve edge relax FUN_142ce1f20 and the 4-vertex constraint quartet (2-armed/3-armed/cross-armed XPBD variants with the compliance \u03bb subtraction, rcpps/rsqrtps mass sums and the lambda clamp) plus the edge/distance kernel \u2014 "an XPBD-shaped position-based core \u2026 one numeric kernel family instantiated per constraint type", the same family idiom the 234-243 Wwise-band solvers showed for audio.',
    'evidence',
    DOMINO,
    [occ(264, '0x142cd5e90\u20130x142ce67a0',
         'Threading: "The FUN_142cd5e90 chain/rope relaxer + the FUN_142ce1f20 edge relax + the quartet kernels form an XPBD-shaped position-based core \u2014 the same family idiom as the 234-243 Wwise-band solvers was for audio: one numeric kernel family instantiated per constraint type"; the top-targets line names the quartet (FUN_142ce6300 \u00d77, FUN_142ce53f0 \u00d77, FUN_142ce4c10 \u00d76, FUN_142ce5a40 \u00d76).')])

entity(
    'Domino joint solve belt (9-type joint census, joint-edge pool, tenth family, 264-266)',
    'component',
    ['the joint solve belt (pass 264 zone 4)',
     'the joint create master FUN_142cd8b60 (the 9-case census)',
     'the 9+1-type joint census CLOSED (266)',
     'the pulley/gear-style two-anchor distance body FUN_142d0a4c0'],
    'The joint machinery of the Domino tier, its census opened at 264 and closed at 266: the create master FUN_142cd8b60\u2019s 9-case switch over the per-type pools at world +0x3a8..+0x468 (strides 0x60/0x110/4/0x120/0x1d0/0x2e0/0x310/0x180/0x200) + the 0xe0 joint-edge pool at +0x390 (263\u2019s ten-stride forecast answered), the destroy twin, the solve-init dispatch, the murmur-avalanche edge-adjacency cook, the cluster-hull/cylinder/box-lattice builders; then the per-type solve bodies \u2014 types 1-5 read at 265 (the fixed/distance, hinge-axis, prismatic/slider, soft-constraint \u03b3/bias and 6-DOF/motor bodies) and types 6-9 + the tenth two-anchor distance family read at 266, the census closing 9/9 dispatched + the extra family.',
    'evidence',
    DOMINO,
    [occ(264, '0x142cd68b0\u20130x142cdbb10',
         'Zone 4 \u2014 the joint solve belt: "introsort; heapsort; divergence mass-properties; pool law; box-lattice; cylinder builder; dtors (the edge-adjacency cook with 263\u2019s murmur avalanche); cluster-hull cook; pool law \u00d73; joint create master FUN_142cd8b60 (the 9-type census); joint destroy; solve-init dispatch; type-9 setter \u2026 (last entry)". The 263 ten-stride forecast answered: nine pools + the 0xe0 joint-edge pool.'),
     occ(266, '0x142d04f00\u20130x142d0d670',
         'The census closes: "The 264 nine-type census is now 9/9 dispatched + 1 extra family \u2014 CLOSED": bodies 6-8 (FUN_142d04f00/68a0/7170/8360), type-9 (FUN_142d09c50), the tenth pulley/gear-style two-anchor distance body FUN_142d0a4c0 (54,065 B, the pass\u2019s #3) + its solve FUN_142d0b9d0, and the type-3 init FUN_142d0d670 (the 264 func_0x000142d0d620 name resolved).')])

entity(
    'Domino ragdoll/linked-body solver (element solver FUN_142cdbf60, pose consumers, 264-266)',
    'component',
    ['the ragdoll/linked-body solver (pass 264 zones 5-6)',
     'the ragdoll element solver FUN_142cdbf60 103,656 B (the 264 range max, single-entry)',
     'the skinned-pose scatter FUN_142d11840 + the skin-graph builder FUN_142d11c70'],
    'The ragdoll tier read at 264-266: the ragdoll element solver FUN_142cdbf60 (103,656 B, the 264 range max, single-entry \u2014 the J\u00b7M\u207b\u00b9\u00b7J\u1d40 solve with limit cones, quaternion outer-product frames, impulse writes and the child-chain re-solve), the ragdoll ctor/element add/sort+BFS build/per-frame pose builder, the iterate-and-solve master calling 263\u2019s world-step entries, the wind/velocity/drag kernels, the transform-propagation + cloth-skinning bridge; at 266 the pose consumers land (the pose solve/init/step/limit bodies, the skinned-pose scatter FUN_142d11840 with the quaternion bind-pose blend + 16-bit skin-index walk into the render pose rows, and the skin-graph builder FUN_142d11c70 with the DFS connected-component reorder) \u2014 the physics half of the "Enable domino procedural animation" cvar partnership.',
    'evidence',
    DOMINO,
    [occ(264, '0x142cdbf60\u20130x142ce0540',
         'Zones 5-6: "the ragdoll/linked-body solver: FUN_142cdbf60 103,656 B (range max, single-entry); awake probes; cull re-check; ragdoll ctor; element add; sort+BFS build; per-frame pose; handle collector \u2026 the ragdoll runtime + the cloth master: \u2026 iterate-and-solve FUN_142cdfc50 (calls 263\u2019s world step entries); lazy solve; wind/velocity; transform-propagation + skin FUN_142ce0540".'),
     occ(266, '0x142d0df80\u20130x142d12060',
         'Zone 3 \u2014 the ragdoll pose consumers + the skin graph + the sort kit: "the pose solve pair FUN_142d0df80/0ea30; the pose init FUN_142d0f070; the pose-step FUN_142d10100; the pose-limit FUN_142d11430; the skinned-pose scatter FUN_142d11840 \u2026 the skin-graph builder FUN_142d11c70 \u2026 + the DFS FUN_142d11e20 (a connected-component reordering of the skin graph)". The ragdoll\u2192animation handoff write side.')])

entity(
    'Domino cloth/soft-body solver (opens @0x142ce0740, closes whole 264-265)',
    'component',
    ['the cloth/soft-body solver (opens @0x142ce0740, 264)',
     'the cloth iterate master FUN_142ce2510 64,153 B',
     'the cloth frame commit master FUN_142ce8870 79,815 B (the 265 range max)',
     'the cloth-vs-world collision master FUN_142ce67a0 93,524 B'],
    'The cloth solver read whole across 264-265 (T-NEW-264 CLOSED): the single-arena build master FUN_142ce0740 (0x1b0 joint rows, 0x90 skin/collision rows, 0x30 state rows), the iterate master FUN_142ce2510 (64,153 B \u2014 the substep loop with warm-start, the constraint-group build, the quartet/edge/pin/bend solves, the convergence check), the collision master FUN_142ce67a0 (93,524 B \u2014 the 4-vertex accumulation loop, the capsule/sphere/plane rows), the tri/quad-vs-cloth narrowphase, the kinematic-restore and blend-shape kernels; at 265 the commit master FUN_142ce8870 (79,815 B, the 265 range max, single-entry \u2014 the full per-frame pipeline), the constraint-group build master, the pin/tether apply kernel, the rest-pose normal recompute + world commit, and the factory pair FUN_142cec0d0/140 bracketing the belt (build @2132 head \u2192 factory @2135 head).',
    'evidence',
    DOMINO,
    [occ(264, '0x142ce0740\u20130x142ce67a0',
         'Zones 6-7: "the cloth/soft-body solver (0x142ce2170\u20130x142ce67a0, OPEN at range end)": the build master FUN_142ce0740, the iterate master FUN_142ce2510 64,153 B, the 4-vertex constraint quartet, the edge/distance kernel, the cloth-vs-world collision master FUN_142ce67a0 93,524 B. "The cloth/soft-body solver: OPENS @0x142ce0740".'),
     occ(265, '0x142ce82e0\u20130x142cec140',
         'T-NEW-264 CLOSED: "the cloth tier CLOSES whole here (build 2132 head \u2192 factory 2135 head; every body in between read)": the pin/tether-apply kernel FUN_142ce82e0, the cloth frame commit master FUN_142ce8870 79,815 B (range max, single-entry), the rest-pose normal recompute + world commit FUN_142cea7a0, the constraint-group build master FUN_142ceb9c0, the create/destroy API pair FUN_142cec0d0/140 \u2014 the cloth tier\u2019s factory boundary.')])

entity(
    'Domino constrained-triangulation / Delaunay tier (exact predicates, Bowyer-Watson + divide-and-conquer, 6-case driver, 265-266)',
    'component',
    ['the Delaunay/triangulation tier (265-266)',
     'the edge-event/vertex-insertion solver FUN_142d13410 69,215 B (the 266 range max)',
     'the Delaunay solver driver FUN_142d19ce0 (T-NEW-265a CLOSED)',
     'the constrained-triangulation master FUN_142cf23c0'],
    'The computational-geometry tier read whole across 265-266 (T-NEW-265a CLOSED): the exact-integer orientation predicates (Shewchuk-style, 128/256-bit arithmetic), the float\u2194fixed lattice converters, the polygon-triangulation input builder, the two private sort kits, the 16-class small-object pool + the spill-latch arena, the Bowyer-Watson cavity insertion FUN_142ceeee0, the divide-and-conquer hull merge FUN_142cef7f0 (Guibas-Stolfi shape), the constraint edge tree with the Quad-Edge splice, the clip master FUN_142cf1160, the extrusion helper, the 6-case constrained-triangulation driver FUN_142cf23c0, the broadphase patch kit; at 266 the core lands \u2014 the solver driver FUN_142d19ce0 (build \u2192 the edge-event solver FUN_142d13410 69,215 B run to exhaustion \u2192 degeneracy check \u2192 compact \u2192 classify \u2192 stitch \u2192 export), the edge-tree insert/unlink family, the edge-flip legality test, the red-black rotations, the three free-list pools, and the tls_callback_0-gated debug asserts.',
    'evidence',
    DOMINO,
    [occ(265, '0x142cec2e0\u20130x142cf23c0',
         'The tier\u2019s front half: "the cloth runtime tail + the Delaunay tier head (0x142ceb9c0\u20130x142ceffd0) \u2026 the exact-integer predicates \u2026 the small-object pool FUN_142cede40 \u2026 the arena family \u2026 the Bowyer-Watson cavity insert FUN_142ceeee0; the divide-and-conquer hull merge FUN_142cef7f0" + "the triangulation driver tier (0x142cf01b0\u20130x142cf3f80): \u2026 the constrained-triangulation master FUN_142cf23c0 (the 6-case driver)".'),
     occ(266, '0x142d12350\u20130x142d19ce0',
         'T-NEW-265a CLOSED: "the constrained-Delaunay tier closes whole here": the sort kit FUN_142d12350/12490, the free-list pools, the incircle/classification pass, the constraint-stitch pass, "the edge-event/vertex-insertion solver FUN_142d13410 69,215 B (THE RANGE MAX, named \u00d72 by the driver \u2014 the ledger-48 two-namer case, a driver/engine pair, NOT a window)", the compaction, the red-black rotations, "the triangulation build master FUN_142d16a30", and "the Delaunay solver driver FUN_142d19ce0 \u2026 the whole pipeline in one body".')])

entity(
    'Domino dmHullBuilder convex-decomposition hull builder (QuickHull-with-clusters, 265)',
    'component',
    ['the convex-decomposition hull builder (pass 265 zones 5-6)',
     'the dmHullBuilder proper FUN_142cfef20 (the five "Domino Warning" literals)',
     'the initial-simplex builder FUN_142d00520',
     'the 2D hull builder FUN_142d01fa0'],
    'The tier\u2019s third cook subsystem, read whole at 265 and the source of the engine\u2019s name: the QuickHull core (the 6-extreme-point initial simplex FUN_142d00520 with its four coincident/coplanar warnings, the eye-priority heap, the conflict-set partition, the horizon merge, the face-plane recompute, the volume/inertia over the face fans with the 1/6-family constants) plus the cluster layer FUN_142cfef20 \u2014 the dmHullBuilder proper \u2014 with the 2D projection, per-cluster normal/offset loops, the \u22654-cluster guard and the relative-error metric checks, and the 2D hull builder FUN_142d01fa0; five plaintext "Domino Warning: dmHullBuilder \u2026" literals @0x1435ed510-0x1435ed628 name the engine outright.',
    'evidence',
    DOMINO,
    [occ(265, '0x142cfcfc0\u20130x142d01fa0',
         'Zones 5-6: "the hull-builder tier \u2026 the warning printer FUN_142cfea40 (the \u0022Domino Warning\u0022 emitter); the hull front-end; the hull init FUN_142cfec00; the clustered build FUN_142cfef20 (the dmHullBuilder proper \u2014 4 of the 5 warnings); the hull metric/finish FUN_142cff840 \u2026 the initial simplex FUN_142d00520 \u2026 the joint type-1 init FUN_142d02710 \u2026 the 2D hull builder FUN_142d01fa0 (the cluster projection hull)".')])

entity(
    'Domino soft-body #2 / jointed-chain instance tier (XPBD-with-contact tick, manifold belt, 265-266)',
    'component',
    ['the soft-body #2 instance tier (opens @0x142cf35a0, 265)',
     'the soft-body tick master FUN_142cf3f80 (the XPBD-with-contact iteration)',
     'the joint-solve walk master FUN_142d1a220 57,105 B'],
    'The soft-body #2 / jointed-chain instance tier opened at 265 and completed at 266: the 0x1c0-B node-row ctor (the static/dynamic kind dispatch via 263\u2019s world-body create pair), the contact collector, the XPBD-with-contact tick master FUN_142cf3f80 (the 200-cap/4-iteration convergence pair), the XPBD per-substep solve FUN_142cf5020, the instance API front-ends + the 0x590-B factory pair, the support-function dispatch master (the GJK support half), the manifold-init family, the contact-pair batch submit (the 0x110-B staging rows), the transform batch FUN_142cf81d0 37,727 B, the publish master, the clip trio + the clipped-polygon reduce master, the contact-solve master with the LOCK-guarded stats, the GJK sweep query, the manifold dispatch and the candidate AABB build; at 266 the instance subsystem completes (the init FUN_142d1a090 sizing the arena rows, the free, the joint-solve walk master FUN_142d1a220 57,105 B with the per-skin-vertex XPBD solve, the contact apply, the warm start).',
    'evidence',
    DOMINO,
    [occ(265, '0x142cf35a0\u20130x142cfcba0',
         'Zone 3-4: "the soft-body instance ctor FUN_142cf35a0 \u2026 the soft-body tick master FUN_142cf3f80" + "the soft-body instance support belt (0x142cf4d80-0x142cfcba0)": the XPBD constraint solve, the factory pair, the support dispatch, the manifold-init family, the pair batch submit, the transform batch, the publish master, the clip trio, the reduce master, the contact-solve master, the GJK sweep query, the manifold dispatch, the candidate AABB build.'),
     occ(266, '0x142d1a090\u20130x142d1bec0',
         'Zone 5 tail: "the instance init FUN_142d1a090 \u2026 the free FUN_142d1a1b0 \u2026 the joint-solve walk master FUN_142d1a220 57,105 B (the pass\u2019s #2) \u2026 the contact apply FUN_142d1b8e0 + the warm-start FUN_142d1bec0. The soft-body #2 / jointed-chain instance subsystem completes".')])

entity(
    'Domino manifold per-kind solve bodies and Sutherland-Hodgman clip belt (266-267)',
    'component',
    ['the manifold/clip per-kind belt (266-267)',
     'the shared Sutherland-Hodgman-style polygon clipper FUN_142d1eaf0',
     'the box-vs-triangle-mesh contact master FUN_142d1edd0',
     'the >4-vertex contact reducer FUN_142d21060',
     'the trimesh-vs-trimesh contact front FUN_142d23be0'],
    'The narrowphase half of the instance tier: at 266 the contact/clip belt head (the triangle-vs-sphere front, the plane-vs-box clip kernel with the edge/vertex contact builders, the capsule clip front, the shared Sutherland-Hodgman-style clipper FUN_142d1eaf0 \u00d78 callers, the box-vs-triangle-mesh contact master with its 1/2/3 kind dispatch and the deep-contact fallback, the >4-vertex contact reducer FUN_142d21060) and five of the six FUN_142cfd280-dispatched manifold bodies (sphere-sphere, sphere-vs-static, the segment-segment closest-point core, convex-vs-plane-set, convex-vs-convex with the face/edge arms); at 267 the sixth body lands (the trimesh-vs-trimesh contact front FUN_142d23be0 22,935 B via the FUN_142d25530 trampoline) and the manifold census closes 6/6.',
    'evidence',
    DOMINO,
    [occ(266, '0x142d1c690\u20130x142d236c0',
         'Zones 6-7: "the character controller + the contact/clip belt head \u2026 the capsule-vs-triangle clip front FUN_142d1e9e0; the shared polygon clipper FUN_142d1eaf0 \u2026 the box-vs-triangle-mesh contact master FUN_142d1edd0 \u2026 the >4-vertex contact reducer FUN_142d21060 \u2026 manifold solve body #1 sphere-sphere FUN_142d21a30 \u2026 #5 convex-vs-convex FUN_142d22920 \u2026 the trimesh-vs-trimesh clip front FUN_142d236c0. 5/6 manifold bodies read; FUN_142d25530 ahead".'),
     occ(267, '0x142d23be0\u20130x142d25530',
         'The watch item resolved: "the range\u2019s #3 largest FUN_142d23be0 (22,935 B) is the trimesh-vs-trimesh contact front (the 266 watch item FUN_142d25530 resolved: a 141-B trampoline that seeds the local frame and calls FUN_142d23be0) \u2026 The FUN_142cfd280 manifold census closes 6/6".')])

entity(
    'Domino character-controller sweep (opens @FUN_142d1c790, 266)',
    'component',
    ['the character-controller sweep subsystem (pass 266, inference-labelled)',
     'the sweep master FUN_142d1c790 (the 20\u00d764-iteration move-and-collide loop)'],
    'The kinematic-controller sweep master FUN_142d1c790 read at 266 and its front helpers at 267 (T-NEW-266a closes): the up-to-20-iteration outer loop with the up-to-64-step inner bisection, the LOCK-guarded global iteration counters _DAT_1442a1fe0..1ff0, the sweep-shape setup and the 265 joint-frame pair consumed as the de-penetration passes, the 0/1/2 result codes and the swept-position write-back \u2014 "the iterative move-and-collide loop of a kinematic controller" (the record\u2019s labelled inference: no string names it; the shape is the standard character-controller contract).',
    'mixed',
    DOMINO,
    [occ(266, '0x142d1c790\u20130x142d1c790',
         'Zone 6: "the sweep master FUN_142d1c790 (the LOCK-guarded _DAT_1442a1fe0..1ff0 iteration counters, the 20\u00d764-iteration move-and-collide loop, the FUN_142cf71d0/FUN_142cf6860/FUN_142cf6130 de-penetration calls \u2014 the 265 joint-frame pair\u2019s out-of-belt consumer)" \u2014 "a new subsystem in the belt: the character-controller sweep (inference, strong shape evidence)".'),
     occ(267, '0x142d23be0\u20130x142d28000',
         'The sweep front tail read: "the func_0x000142d24000+ sweep names resolve as the in-range helpers (FUN_142d245e0/d24b80/d24da0)" \u2014 T-NEW-266a closes with the front helpers read inside the manifold-body zone.')])

# ------------------------------------------------------------------- continues

continue_with('INV-0842', [
    occ(264, '0x142ccad80\u20130x142ce67a0',
         'The tier continuation: "the \u0022dm\u0022 physics engine continuation: the cook/hull tail is read whole \u2026 then the joint solve belt (the 9-type joint census + the 0xe0 joint-edge pool, answering 263\u2019s ten-stride forecast), the ragdoll/linked-body solver (range max FUN_142cdbf60 103,656 B, single-entry), and the cloth/soft-body solver". The murmur-style edge-hash of 263\u2019s cook master re-sighted ("now a house law of the \u0022dm\u0022 tier"); the XPBD-shaped core; the tier remains open.'),
    occ(265, '0x142ce82e0\u20130x142d042b0',
         'The tier is named: "the \u0022dm\u0022 physics engine gets its name \u2014 \u0022Domino\u0022 \u2014 from five plaintext dmHullBuilder warnings" (0x1435ed510-0x1435ed628; plus PreDominoUpdate/DominoStep/PostDominoUpdate/UpdateDominoBodies/DominoCollisionEffects phase names and the "Enable \u0027Domino\u0027 foot IK" cvar rows). The cloth solver closes whole (T-NEW-264); the Delaunay and hull-builder tiers read; the joint bodies 1-5; the fill is 99.6% \u2014 the read\u2019s densest.'),
    occ(266, '0x142d04f00\u20130x142d236c0',
         'The solver tier completes: the joint census closes 9/9 + the tenth family, the Delaunay tier closes whole (T-NEW-265a), the instance subsystem completes, the manifold belt reads 5/6, and the character-controller sweep opens \u2014 "the tier has now consumed four passes and ~3.4 MB of .text with no end boundary yet".'),
    occ(267, '0x142d23be0\u20130x142d256xx',
         'The Domino tier ENDS: "the Domino physics tier: CLOSED whole 0x142cadf60-0x142d256xx (passes 263-267, ~2.3 MB of .text)": the manifold census closes 6/6 (FUN_142d23be0 the trimesh-vs-trimesh front), the sweep front helpers read (T-NEW-266a closes), and the tier-end boundary is recorded \u2014 "no physics content after 0x142d256xx".'),
])

continue_with('INV-0084', [
    occ(264, '0x142cd68b0\u20130x142cd6c60',
         'The joint belt\u2019s own sort kit: "FUN_142cd68b0 \u2014 introsort (0x10-B rows keyed by +4 float, the FUN_142cd6b10 ninther pivot, >0x200 recursion cut, insertion tail \u2014 the heap+sort skeleton used by the cook and ragdoll sorts). FUN_142cd6c60 \u2014 heapsort variant (callers=0, the belt\u2019s orphan)".'),
    occ(266, '0x142d11fb0\u20130x142d12490',
         'The third sort-kit instance of the engine belt: "a 0x14-stride-row median-of-3 + introsort partition + insertion kit (the third sort-kit instance of the engine belt: the (size>>1)+(size>>2) decay, the 0x28-row small-array cut, the heap fallback FUN_142d12350) \u2026 FUN_142d12490 (the 0x14-row introsort master)".'),
    occ(272, '0x142e3b180\u20130x142e4a1d0',
         'Three more members: "FUN_142e3b180 (size 550) the u32 introsort (median-of-9, insertion < 31)" of the device-format tier, "FUN_142e41ff0 (size 795) the float-keyed introsort over node pointers" of the earcut engine, and "FUN_142e4a1d0 (size 550) another u32 introsort" of the EEDC/S3 zone.'),
])

continue_with('INV-0029', [
    occ(264, '0x142ccad80\u20130x142ce67a0',
         'The pass\u2019s CRT fingerprint: "FUN_142efe2b0 \u00d721 memcpy + FUN_142efe950 \u00d716 memset (the cook/clone copy density)" + canary \u00d726 (FUN_1426c3d40, the /GS epilogue) + "the inlined UCRT memcpy inside FUN_142ccbd60 (window reach +2.3 MB) re-confirms ledger-47/53: the far stamps are CRT dispatch labels, not coverage".'),
    occ(269, '0x142d7b930\u20130x142daf640',
         'The kind-library range\u2019s CRT arms: "FUN_142efe950/FUN_142efe2b0 (memset/memmove thunks)" in the cross-belt re-sights + FUN_141c23430 \u00d730 (the pass-155 memset wrapper, the paged-string-quartet row builder); canary \u00d70 \u2014 "every function in the range uses the func_0x000142dfc730 inlined guard \u2026 so no /GS cookie epilogue appears".'),
    occ(271, '0x142de65a0\u20130x142e16340',
         'Canary \u00d755 \u2014 "the first non-zero canary count since the tier opened at 268: the Jam runtime and pb message functions carry real /GS cookies (_DAT_143ac5f40 ^ stack + FUN_1426c3d40 epilogue, \u00d755 = the #3 call target)" + "FUN_142efe2b0 \u00d748 (memcpy)".'),
    occ(273, '0x142e4cc60\u20130x142e75220',
         'The checkout/zstd belt\u2019s CRT fingerprint: "FUN_142efe2b0 \u00d782 (the memcpy \u2014 the far 0x142efe chunk, also this pass\u2019s #1 call target) and FUN_142efe950 \u00d728 (the memset)" + canary \u00d739 ("the EEDC unpackers, the URL builders, the JSON tier and zstd#2 are all separately compiled units").'),
    occ(276, '0x142efbc00\u20130x142f006e1',
         'The CRT memory/EH kernel read in-range at last: "FUN_142efe2b0 = memcpy (THE RANGE MAX, 21,878 B text, 4,317 callers \u2014 0x20-lane SSE/0x100-lane AVX/AVX-512 vmovntdq kernels + reverse copy + the IMAGE_DOS_HEADER-relative jumptable); FUN_142efe950 memset (1,519 callers, same kernel grammar); memcmp/memchr (the SSE2 mask-bit extractors)" \u2014 the far 0x142efe chunk every window-reach stamp pointed at, read at the final pass.'),
])

continue_with('INV-0282', [
    occ(264, '0x142ccad80\u20130x142ce67a0',
         'The pow scale chain of the mass-properties: "FUN_1426cea00 \u00d77 pow (the mass-properties r\u00b3/r\u2075 scale chain)" in the top-call-targets line; cross-belt re-sights name it "FUN_1426cea00 (pow, the 190-era math kit)".'),
])

continue_with('INV-0446', [
    occ(264, '0x142cdfb60\u20130x142cdfb60',
         'The ragdoll heap: "FUN_142cdfb60 also has the _DAT_1442a0160 custom-allocator hook + _DAT_144188200 fallback free \u2014 the ragdoll heap seen at 263".'),
    occ(265, '0x142cee360\u20130x142cee360',
         'The Delaunay tier\u2019s compiler: "the custom-allocator hook at the end (_DAT_1442a0160 or _DAT_144188200 free) \u2014 the same allocator pair as 264\u2019s ragdoll heap" in FUN_142cee360.'),
    occ(266, '0x142d128c0\u20130x142d128c0',
         'The solver\u2019s arena-free front: "FUN_142d128c0 (263 B, callers=1) \u2014 the arena-free front (the _DAT_1442a0160/_DAT_144188200 pair)"; the same free pair closes the skin-graph builder FUN_142d11c70.'),
    occ(269, '0x144188200\u20130x144188200',
         'T-NEW-269a opened: "the 0x1f8-row dtor FUN_142da21b0 releases row members through this global host\u2019s vtable slot +0x40" + the 2026-12-22 thread-audit closure (BSS pointer to the process-wide memory-manager singleton, writer FUN_141c6a100, "192 functions, 396 hits", every reader the one (**(code**)(*_DAT_144188200+0x40))(_DAT_144188200,ptr) call).'),
    occ(271, '0x142e064b0\u20130x142e0f7f0',
         'Re-sighted twice in the Jam layer: "FUN_142e064b0 the endpoint shutdown drain (\u2026 the _DAT_144188200 singleton re-sighted (T-NEW-269a): a global object whose vtable slot +0x40 processes the batch)" and "FUN_142e0f7f0 _DAT_144188200 singleton again (slot +0x40 batch)" \u2014 "still unidentified, but now tied to the Jam layer".'),
    occ(272, '0x142e40130\u20130x142e40130',
         'The device-format registration: "FUN_142e40130 \u2026 then calls the _DAT_144188200 singleton vt+0x40 (T-NEW-269a re-sighted: the batch processor receives the sorted format tables)".'),
    occ(273, '0x142e58f10\u20130x142e68cc0',
         'Re-sighted five times: "FUN_142e58f10 the _DAT_144188200 submitter (6 optional 0x50-stride weak-handle slots \u2026 each resolved handle handed to the singleton\u2019s vt+0x40)", FUN_142e5b260, FUN_142e63840, and the rapidjson MemoryPoolAllocator dtors ("every one ending in the _DAT_144188200 vt+0x40 release") \u2014 "its consumer base now includes the checkout browser tier and the rapidjson allocator".'),
    occ(275, '0x142ec4bc0\u20130x142ec4bc0',
         'The tagged-union dtor\u2019s vtable: "FUN_142ec4bc0 (the _DAT_144188200-vtable dtor \u2014 the T-NEW-269a singleton\u2019s table, sighted again)" in the BNL_Browser client tier.'),
    occ(276, '0x142f006f8\u20130x142f2c360',
         'The role is read: "its role is now read \u2014 it is the shared sentinel/allocator vtable (vt+0x40 = the guarded free) that every static dtor in zones 9-10 calls" \u2014 the atexit teardown registrar belt\u2019s ~380 dtors all release through the singleton\u2019s vt+0x40.'),
])

continue_with('INV-0013', [
    occ(268, '0x142d5a1b0\u20130x142d7b660',
         'The magic-static shape of the library tier: "the _Init_thread-era TLS-guard idiom (pass 1) appears here as func_0x000142dfc730() inlined before every vtable stamp \u2014 the library is MSVC magic-static-initializer-shaped (each family\u2019s statics are function-local)".'),
    occ(270, '0x142daff50\u20130x142de6360',
         'The idiom confirmed at scale: "the _Init_thread-era TLS-guard idiom (pass 1) remains the tier\u2019s uniform prologue (func_0x000142dfc730() before every vtable stamp); MSVC magic-static-initializer shape confirmed at 268 holds for all 980 entries".'),
])
