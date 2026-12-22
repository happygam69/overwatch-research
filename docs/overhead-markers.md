# The in-world marker tier — nameplates, markers and their client object

Pass 89 opened this tier and pass 90 closed it; together they cover
`0x140e87e60`–`0x140ed42c0` (chunks `0782`–`0799`). This is the code that draws the
things attached to a *thing in the world* — a hero's nameplate, a ping marker, an objective
icon, a damage number — rather than to a panel on the screen. It is the world-side
sibling of [`provider-belt.md`](provider-belt.md): same DOM contract, different data
source and a different provider signature.

## The shape of it

A marker is a **widget class** (45+ of them) plus a **row object** that the class owns.
The class is built the way every widget class in this client is built: `FUN_141baff30(size,0)`,
a per-class offset table at `p[1] = &DAT_14313xxxx`, a base ctor from the pass-53/87/88
library (`FUN_14214b540` / `FUN_14214b670` / `FUN_140eaca70` / `FUN_140eacaf0`), and then
two vtable installs, because these classes are multiple-inheritance with two no-op
`PTR_FUN_143048228` slots. Pass 90 read ~46 of them at `0x140ead780`–`0x140eb2be0` and
`0x140ec0090`–`0x140ec8110`, plus 58 bare 8-byte singletons; the class pages form a band
`0x1431306a8`–`0x1431370d8`.

The class sizes are the tell for what a marker *is*: `0x1d0`, `0x1d8`, `0x1e0`, `0x1e8`,
`0x1f0`, `0x1f8`, `0x200`, `0x208`, `0x218`, `0x220`, `0x2d0`, `0x348`, `0x4b0`. The base
is 0x1d0 and everything above it is payload. A class is identified not by RTTI but by a
**pointer-fold identity check** — `nibble-fold(ptr)`, then
`(((u8)(f>>0x38) | ((u32)(f>>0x20) & 0xff0000)>>8) + 1) & 0xfff` compared against a
per-class constant (`0x15d` for the marker class, `0x6c` for the u32-list class) — seen
at six sites in pass 89.

## The five row arrays

Under the widgets sit five parallel growable arrays, distinguished only by stride:
**0x14a0**, **0x13c0**, **0x29b0**, **0x50** and **0x20**. They all use the same
`{ptr, count, cap|0x80000000}` trio as the rest of the client, and they all have the same
five-function lifecycle, read in full at pass 90:

| stride | grow | append | search + compact | row dtor |
|---|---|---|---|---|
| 0x14a0 | `FUN_140eb8780` | `FUN_140eb1790` | `FUN_140eb1e00` | `FUN_140ead780` |
| 0x13c0 | `FUN_140eb89f0` | `FUN_140eb19d0` | `FUN_140ebf3a0` | `FUN_140ead7f0` |
| 0x29b0 | `FUN_140eb8c60` | `FUN_140eb1b60` | `FUN_140eb2030` | `FUN_140ead860` |
| 0x50 | `FUN_140eb8460` | — | — | — |
| 0x20 | `FUN_140eb8610` | — | — | — |

The append functions also mint a **row serial from one shared counter**
(`*piVar1 = iVar+1` into `row+0x11` / `+0x13` / `+0x19`) and stamp three zeroed flags at
fixed per-stride offsets. The search functions scan the array backwards and, on a hit,
shift every higher row down by one stride and destroy the tail — a stable delete that
preserves order, because these arrays are drawn in order.

The **0x50-B overlay row** is the one the HUD actually sees: `{vec4 pos@+0x00,
vec4@+0x10, vec4@+0x20, vec4@+0x30, float@+0x34, float@+0x38, float@+0x3c,
byte@+0x4d, byte@+0x4e, byte@+0x4f}` with a `u8` at `+0x38`. Pass 89 found it as the
64,136-B `FUN_140ea00f0`; pass 90 found its twin and its grow, and both agree on the
layout.

## The value block and the emit masters

Every marker caches its last computed value in a **0x1d0-byte block plus an 8-float
tail**, and the block has a fixed four-function kit: copy `FUN_140eabbe0`, assign
`FUN_140eabc80`, equality `FUN_140e88cf0`, destroy `FUN_140e86b60`. The emit masters
(`FUN_140eb3b50` for 0x14a0 rows, `FUN_140eb4260` for 0x13c0, `FUN_140eb4840` for 0x29b0)
run one script:

1. read the cached handle (`param_5+1`) or fetch one with `FUN_140e96a60`;
2. bail if the handle's high half is zero;
3. resolve the row by walking the widget's ancestor chain (`FUN_140eb5c60` / `60e0` /
   `5ea0`), which is a dedup-guarded loop over the `+0xea8` / `+0xec0` / `+0x1920`
   dispatch slot;
4. compare the row's `+0x3b8/+0x3c0/+0x3b0` block against the cached copy;
5. build a scoped property handle (`FUN_142178e30`) and fetch with `FUN_141b4f750`;
6. pack into the 0x1d0-B block;
7. dispatch on `FUN_140e95410(param_1+2)` ∈ {0,1,2} into a per-state **fnptr triple**, and
   that triple is the pass-88 blend/easing engine (`FUN_140e8f6d0/810/770`, `FUN_140e910f0/
   1170/11f0`, `FUN_140e91e20/1e70/1ec0`). The marker tier does not have its own
   interpolator; it *is* a client of the animation tier.

This is worth stating plainly because it is the structural fact of the tier: **markers do
not animate themselves.** They compute a value, then hand it to the pass-88 blend engines
with a state code.

## The math it needed

Two pieces underneath were new to the map when pass 90 read them:

- A **general cubic and quartic solver**. `FUN_140ebe3c0` solves `ax³+bx²+cx+d` by
  Cardano with a trigonometric branch (`FUN_1426cea00` is the cube root,
  `_DAT_14305ad70` = 1/3, `FUN_1426e0f18` = acos, `FUN_1426cd3d0` = cos,
  `_DAT_14311e020` = 2π/3, `_DAT_142f882d8` = 1/4), returns 1–3 roots and
  selection-sorts them ascending. `FUN_140ebe900` is Ferrari's quartic on top of it.
- A **ray-vs-shaped-volume intersection** (`FUN_140ebd9e0`, 16,314 B) that feeds those
  solvers the shape's quadratic and then refines each positive root against a radius
  function. Its shape coefficients `_DAT_142f844e0..ec` are the same taper family named
  in pass 81/83.

The **quaternion → 3×4 matrix** expansion (`FUN_140eb9a20` / `9c20`) is also here, and it
finally explains the second XOR-float table: `_DAT_143a1aa10..3c` are per-term sign masks
and `_DAT_14328cdc0..cdec` are the basis add rows.

## The client object behind it

Everything the markers ask about the world goes through one accessor, `FUN_140ec68a0`,
and this is the interesting part: it is the **inside half of the ledger-36 chain**.

```
x = *(u64*)(entity + 0x160)
h = ((x + 0x3fa981c8e7192fa6) >> 0x1f | (x + …) << 0x21) ^ 0x8784b4333a580288
obj = *(u64*)( (h >> 0x29 | h << 0x17) + 0x37a9e6a2eedd5214 + selector_byte * 8 )
```

`0x8784b4333a5802xx` appears at 3,112 corpus sites, and until now every sighting was a
*resolve* with no way to see what was resolved. Here it is: the chain hashes the entity and
indexes a 256-slot **service table** by a per-callsite selector byte fetched from a getter
(`func_0x140c973e0` and seven twins: `140c3b5b0`, `140c48190`, `140c4c730`, `140c6a940`,
`140c89960`, `140be27d0`, `1407de320`). Each callee owns its own selector, so the byte is a
**service id**, not a protocol tag.

The object it returns is walked by a linked-list pair — `(**obj)(obj)` for the first
child, `(**(obj+8))(obj)` for the next — and its nodes carry
`{+0x210/+0x214/+0x218 world position, +0x228 id, +0x220 filter bits,
+0x234/+0x235/+0x237 three class flags, +0x298 quaternion}`. Fourteen resolvers in pass 90
are just different queries over that list:

- nearest by squared distance (`FUN_140ece850`, the pass's 70,362-B range max),
- nearest with a caller-supplied match predicate (`FUN_140ecce60`),
- occluded path length along a 2N-segment polyline (`FUN_140ed26b0`, with the
  `FUN_1420328c0` visibility oracle at each sample),
- segment-vs-sphere (`FUN_140ed15e0`), AABB (`FUN_140ed1840`), point-vs-sphere
  (`FUN_140ed19f0`), object-vs-object (`FUN_140ed1dd0`),
- cone/frustum projection (`FUN_140ed0110`) and the AABB-clamped variant
  (`FUN_140ed05b0`),
- volume occupancy over four sub-array families (`FUN_140ecdc80`).

Headers are filtered by the same five-bit mask everywhere (`+0x220 & 1` = "alive",
`>> 0x12 & 1` = "targetable", `+0x234/+0x235/+0x237` = three class flags), which is why
the same six-condition predicate appears verbatim in eight functions.

## The visibility master and its four named rejections

`FUN_140ed42c0` (52,373 B) decides whether a marker group is visible. It computes a
candidate limit from the object's `+0x1c` state, evaluates the `+0x420/+0x450/+0x480`
candidate arrays, intersects their ids, and writes `{visible@+0x4b0, ids@+0x4b8,
count@+0x4c0}` plus a change notification.

Four rejection paths log a reason, and the four reason strings are the only decoded
XOR-8 pages in the whole pass:

| address | string | rejection |
|---|---|---|
| `0x1438829f8` | `"couldn't find wall"` | the occluder probe failed |
| `0x143882a18` | `'no valid profile'` | no profile/config row |
| `0x143882a38` | `'No throttle'` | the rate limiter says skip |
| `0x143882a50` | `'Moving backwards'` | the entity is behind the camera |

They are decoded by a **decode-once page** idiom: `{u32 len|done<<24, u8 key, char[]}`,
`payload[i] ^= key[i & 7]` on first use, then the high byte of the length is set. That is
why they are not initialiser constants — and why `strscan.py` finds them in the body
rather than in an init function.

## What is still open

- The **selector-byte table** behind `func_0x140c973e0` (T90-1) — eight getters, ~200
  in-range call sites, no definition in the corpus.
  *(Closed 2026-12-22 thread audit: T90-1 answered on shape — crossref.py 140c973e0 = 10 chunks / 37 functions / 46 hits, a per-callsite selector getter used all over the UI/HUD/provider tiers, not a table with one owner — pass-91 record ranges/0x140ed4df0-0x140efa390.md)*
- The nine-member **path-evaluator family** (`FUN_140ec5cc0` … `6020`, `FUN_140ecad00`,
  `FUN_140ecd440`) shares an 8-arm depth switch at `0x140ecb0e0` but its entry point is
  unnamed (T90-3).
  *(Still open 2026-12-22 thread audit: T90-3 dormant — carried with no new evidence through the 2026-12-02 audit, never re-sighted to 276; the bodies are read, the entry point stays unnamed)*
- The four sub-array families in `FUN_140ecdc80` (T90-4) and the `+0x31860` single-byte
  class tag (T90-7).
  *(Closed 2026-12-22 thread audit: T90-4 answered — the four sub-arrays are four independent region/volume candidate families (box/sphere/cone/cylinder predicates by stride), not LOD levels — pass-91 record ranges/0x140ed4df0-0x140efa390.md. T90-7 left dormant, never re-sighted)*
- The `+0x1e10` id→row map still has no writer (T89-2).
*(Still open 2026-12-22 thread audit: T89-2 dormant — read side closed at pass 90, but no writer was sighted anywhere in the completed read; cheapest remaining query: crossref.py 18317a531d116c0c (the bucket-table builder) per the pass-89 record)*

## Evidence

- Pass 89: [`0x140e87e60-0x140ead6e0.md`](../ranges/0x140e87e60-0x140ead6e0.md) — the
  tier opened: 45+ classes, the pointer-fold identity check, the 0x50-B overlay row, the
  two bit codecs, the bit-lot allocator, the class-vtable wave.
- Pass 90: [`0x140ead780-0x140ed42c0.md`](../ranges/0x140ead780-0x140ed42c0.md) — the
  tier closed: the five row arrays and their lifecycle, the three emit masters, the
  cubic/quartic solver belt, the quat→3×4 expansion, the client-object resolvers, the
  visibility master and its four XOR-8 reasons.

Cumulative coverage numbers live in `state.json`; the coverage row in `CODE_MAP.md` is the
index. This page does not repeat them.
