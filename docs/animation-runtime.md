# The animation runtime tier

This page covers `0x141b1e2d0`–`0x141bafdc0` (passes 147–150, chunks
1237–1269): the client's model/animation content and runtime — everything
between the navigation-mesh pipeline that closed at pass 147 and the engine
bootstrap that opens at `0x141bafe70`. The tier is now **closed**: its last
body is the animation allocator dtor `FUN_141bafdc0`, and the bodies after it
are TLS callbacks, the central heap, the manager table, and WinMain.

The tier has two halves. The **content half** (passes 147–148) loads and
installs animation assets. The **runtime half** (passes 149–150) composes
poses every frame. They share one pipeline, and the pass records carry the
evidence: [`ranges/0x141adf950-0x141b0c520.md`](../ranges/0x141adf950-0x141b0c520.md),
[`ranges/0x141b0caa0-0x141b37970.md`](../ranges/0x141b0caa0-0x141b37970.md),
[`ranges/0x141b37e10-0x141b65690.md`](../ranges/0x141b37e10-0x141b65690.md),
[`ranges/0x141b66060-0x141b8dcb0.md`](../ranges/0x141b66060-0x141b8dcb0.md),
and [`ranges/0x141b8ddb0-0x141bb67d0.md`](../ranges/0x141b8ddb0-0x141bb67d0.md).

## Conclusions first

1. **One pose pipeline, four controller instantiations.** Every frame, a
   controller walks its slots, decodes keyframes into a pose buffer, blends
   with weighted quaternion arithmetic, applies IK/aim, renormalises, and
   writes per-bone rows through the same helpers: the pose-buffer getter
   `FUN_141b81240`, the lazy sub-buffer getters `FUN_141b81150/811a0/811f0`,
   the weighted blend `FUN_141b73750`, the normalise master `FUN_141b82d70`,
   and the per-bone writer `FUN_141b65340`. The four instantiations are the
   16-layer/8-LOD controller (0xc80 B, pass 149), the two-slot pair
   controller (0x340 B), the 0xf0-stride row drivers (pass 150's
   `FUN_141ba0510/0a20/1810`), and this pass's **layer-object family**
   (4-slot `FUN_141b91290`, joint-object `FUN_141b98a10`, layer-object
   `FUN_141ba2600`).
2. **Three small virtual machines run the tier.** The 28-opcode keyframe
   event VM `FUN_141b6b2d0` (pass 149) decodes packed pose streams; the
   15-op SIMD float-array kernel library `FUN_141b6d910`–`FUN_141b6fac0`
   is the pose-math vocabulary; and the **24-condition layer-object VM**
   `FUN_141bada10` (pass 150, `0x141b6acc8`-adjacent) gates every layer
   blend on a recursive AND/OR condition tree read from the content doc.
3. **The content grammar is guid-tagged and FNV-dirty-tracked.** Layer
   objects install from a 10-guid-kind doc grammar
   (`FUN_141ba3990`, guids `0x143c75110`–`0x143c75f20`); the aim/joint
   objects use a 12-candidate impact-record scan over the `0xa88` table;
   every object folds `0x811c9dc5`/`0x1000193` FNV-1a-32 hashes over its
   doc ids as a cheap "did anything change" gate — the same grammar the
   keyed-set delta-sync engine (passes 138–144) uses for its version
   checksums, re-instantiated as per-object dirty bits.
4. **The anti-tamper gate family owns the cold blocks.** The
   `(ret^0xeb)`-family and the 64-bit
   `0x4d79452d486f9431`-family gates wrap the async-install heads
   (`FUN_141b698e0`, `FUN_141ba6890`) and the frame tick's per-manager
   update; the 60-entry manager table `DAT_1439aeea0` is dereferenced
   through an obfuscated arithmetic chain
   (`+0xb2485ad1cf871d2c ^ 0x89d3e0b8c0994abf + 0x820b88e340ab6eb0`).
5. **The tier ends on its own allocator.** `FUN_141bafc70`/`FUN_141bafdc0`
   are the pool-family init/dtor; immediately after, the engine bootstrap
   opens with the central heap `FUN_141baff30` (15,506 callers — the
   game's `operator new`) and the malloc/free installs at
   `0x1441f3188`–`0x1441f3198`.

## The content half (passes 147–148)

Three belts feed the runtime: the **model/asset content-addressing belt**
(`0x141b18d30`–`0x141b1e2d0`, masked-dispatcher load masters, FNV-1a-32
hashes, MODEL/MATERIAL XOR-8 pages, the 142,754-B content-model
materializer `FUN_141b1db50`); the **animation config belt**
(`0x141b1e2d0`–`0x141b299c0`, the 99-page `anim.*` cvar belt
`FUN_141b21600`, the 0x1928-B skeleton `FUN_141b26e30`); and the
**instance/pose half** (pass 148: the 0x260-B model instance, the
0x330-B skeleton-pose evaluator, the 0x23f0-B anim-node graph, the
FourCC model-chunk loaders `FUN_141b5df70/e1e0` — `'LCDM'/'MRCM'/'MSKL'/'MOCL'/'MESD'/'HTLC'/'MSTU'` — with the serialiser
`FUN_141b883a0` and the runtime doc layouts at `FUN_141b88cb0/88f10/894d0`).

## The runtime half (passes 149–150)

Pass 149 read the blend/pose-math belt: the per-bone pose-writer callers,
the SIMD kernel library, the weighted-pose state block, the 16-layer
controller, the 0xd70-B anim-set component, and the model-chunk backend.
Pass 150 read the last belt — the **UI-animation/aim/joint/layer family**:

- The UI-animation object tail (`FUN_141b8ddb0`–`FUN_141b8f9c0`): the
  stop/apply/param chain, the candidate scan over the impact records, the
  keyframe lane evaluator with its binary search.
- The aim/joint objects (`FUN_141b91290`–`FUN_141b9bf50`): the 4-layer
  weight state machine, the 0x2b8-B joint object and its 35,528-B tick
  `FUN_141b98a10`, the triangle-containment target test
  `FUN_141bab220/600`.
- The layer objects (`FUN_141ba1bd0`–`FUN_141baa8b0`): the 10-guid-kind
  doc grammar `FUN_141ba3990` (35,342 B), the 10-kind blend master
  `FUN_141ba2600` (46,501 B, pass 150's range max; the tier's largest body is `FUN_141b73750` at 53,926 B), the 0x58-B
  layer-row family with its critically-damped spring
  (`FUN_141baa8b0`, the `0x143286020/0x143286028` pair).
- The condition VM (`FUN_141bada10`, 14,055 B): the 24-condition dispatch
  with the recursive AND/OR walk `FUN_141bae570` and the doc-tree
  visitors `FUN_141ba8560`–`FUN_141ba8c80`.

## What the runtime looks like at a glance

A frame's animation work, bottom-up: the async-install heads (behind the
anti-tamper gates) install stream objects; the frame tick advances clip
time and evaluates keyframe lanes; the controllers gather candidate
doc-layers (the FNV gates skip unchanged work); the kernels blend quat/
scale/trans rows with mask words (`*(ulonglong*)(mask + (i>>6)*8) >> (i&0x3f) & 1`);
the condition VM decides which layers contribute; IK/aim and the
joint-object tick override specific bones; the normalise master cleans
the quat rows; the per-bone writer lands the pose.

## Evidence and confidence

The conclusions above are evidence unless labelled. The "four
instantiations" framing is inference from shared call targets — the
shared helpers are evidence, the count is a reading. The tier boundary
(`0x141bafdc0`) is evidence: the last animation body is the allocator
dtor, and the next entries are TLS callbacks and the central heap. The
measure blocks and cumulative totals live in `state.json` (74,371 files,
23,984,371 B of declared `size=`, 55.95 % of `.text` after pass 150); the
per-pass evidence is in the records linked above.
