# The widget attach/emit engine and the animation blend family

This page is the reader account of the `0x140e61700`–`0x140e87ba0` band
(chunks 0774–0781, pass 88), where the construct that passes 85–87 called
the **widget attach/emit master** finally has its real body, plus the
animation-blend subsystem that was hiding behind it. The evidence base is
the pass-88 record [`ranges/0x140e61700-0x140e87ba0.md`](../ranges/0x140e61700-0x140e87ba0.md);
the prediction and the window hosts are in
[`ranges/0x140e3d190-0x140e60740.md`](../ranges/0x140e3d190-0x140e60740.md)
(pass 87).

## What the engine is

Overhead UI widgets — health bars, nameplates, anchor icons, the little
markers that follow entities around the screen — need to be *attached* to
world entities and kept up to date. That is what this subsystem does: it
resolves an entity, reads a template's property nodes, binds sub-widgets to
per-slot nodes, solves the widget's screen transform, and emits the result
into the DOM-side value tree. It is the last layer of the provider belt
(passes 60–63 read the binding layer; passes 85–87 read its support
library; this pass reads the engine itself).

The pass-87 record saw only window hosts: three "giants"
(`FUN_140e421f0` 95,842 B, `FUN_140e4e390` 88,206 B, `FUN_140e60740`
65,374 B of decompiled text) that re-emit the same construct. Pass 88
shows the re-emitted head is real: `FUN_140e6ab80` (43,715 B, the range
maximum) is named by exactly those two of the three hosts — the standard
overlapping-window pattern, not a missing function.

## The object model

Everything hangs off one **0x460-byte attach object** (constructor
`FUN_140e636d0`, factory `FUN_140e642c0`, destructor pair
`FUN_140e63f10`/`FUN_140e63f70`; vtables `PTR_FUN_14305a7b8` →
`PTR_FUN_14312e6f0`). Its layout, as the ctors, readers and resets show it:

- `+0x1f0` and `+0x230`: two 4×3 basis matrices, seeded from
  `DAT_14328cdc0..cdf8` (identity-ish rows in `.data`).
- `+0x270..+0x28c`: two more 4-float rows (`DAT_14328cd40`,
  `DAT_14328cde0`).
- `+0x290`: the **0x48-byte attach descriptor** — the packed description of
  *what to attach to*: two handles, two floats with sign-bit semantics, a
  tag value, a computed float, a vec4, a clamp-16 field, and eight bool
  gates. It is built from the template row by `FUN_140e69200`, committed
  into the object by the attach-finish `FUN_140e6f9f0`, and cleared by
  `FUN_140e711c0`.
- `+0x2e0/+0x2e4`: ids; `+0x2ec`: the attach state (−1 = detached).
- `+0x310`: the **slot-id registry** (defined by `FUN_140e64110`): a u16
  count, a 16-bit enable mask, and up to sixteen 8-byte rows
  `{u32 id, u16 val}` starting at `+0x37c`. This is the "+0x378 16-entry
  dedup array" of the pass-87 schema — it deduplicates *which ids get a
  sub-widget*.
- `+0x374`: the last-refresh timestamp; `+0x378` region doubles as the
  registry header.
- `+0x400..+0x41b`: the value block — fade base, scale, angle, inverse
  distance, and the eight byte gates the update master sets from template
  properties.
- `+0x41c`: a 16-byte per-slot index array, 0xff = unset (0x10 max).
- `+0x42c/+0x42e`: u16 counters; `+0x436/+0x437/+0x438`: attach gates;
  `+0x440`: last-time.

A family of smaller classes rides along (constructors
`FUN_140e638e0`–`FUN_140e63e40`, sizes 0x1d8–0x530), a 0x23f0-byte
animation sub-object (freed by `FUN_140e80f40`), and a row array with
**0x2bd0-byte stride** (destructor `FUN_140e869a0`).

## The lifecycle, end to end

1. **Bind.** `FUN_140e66db0` parses the template DOM and mints nine
   property nodes (0x38-stride mints via `FUN_142153ab0`), deduplicating
   against existing children.
2. **Update.** `FUN_140e654c0` (31,886 B) is the master: it resolves the
   entity (the attach-object resolver `FUN_140e645e0`, 21 callers — the
   session-chain bucket table or a fnptr path), builds the 0x48-byte
   descriptor, tries the attach (`FUN_140e6a280` → attach-finish
   `FUN_140e6f9f0`), reads the nine property nodes into the value-block
   gates, requests the occlusion/attach state (`FUN_140e64440`), and
   emits the nine slots.
3. **Emit.** The 9-slot sub-emitter `FUN_140e71080` mints a sub-node keyed
   by the slot id and attaches it with `FUN_14214f6b0(obj, node, &out,
   slot)`; slots 3 and 4 go through `FUN_14214f540`; ids registered in the
   slot-id registry get *their* slot (9 + registry index), emitted as
   `id | 0x880000000000000` by the 10-case slot emitter `FUN_140e647c0`
   (cases 0–8: world position, screen position, angle, attach gates, basis
   rows, row transforms).
4. **Solve the transform.** The pose solver `FUN_140e700f0` resets the
   matrices from `.data`, runs the multi-anchor transform
   `FUN_140d2d8e0` over the stored descriptor, clamps two reads, and
   builds the look-at with `FUN_140679440`.
5. **Persist and tear down.** The widget playback state codec
   (`FUN_140e65080` read / `FUN_140e67480` write: a 3-bit value, flag
   bits, an optional u64) serializes state; the reset masters
   (`FUN_140e6ff30`, `FUN_140e666b0`, `FUN_140e711c0`) clear the
   registry, the descriptor and the per-slot array, and swap-remove the
   callback row.

A per-object **event callback** is registered as a `{fn, obj, tag}` triple
at `row+0x910` (`FUN_140c4fc70(row, FUN_140e67320, obj,
0xd80000000009645)`); the handler re-attaches on template events.

## The target-selection emit master

The largest body, `FUN_140e6ab80` (43,715 B), is not a widget updater but
a **chooser**: given a descriptor row and a set of candidate rows, it
scores each candidate by weighted counts of property ids
(`0x25d9`, `0x2593`, `0x34a1`, `0x25dc`, `0x25e6`, `0x25e5`, `0x2994`,
`0x2995`) — counts read through `FUN_14098de10` with caps
0x400/0x100/0x80/0x40/0x80/0x40/0x10, scored by the id-range scorer
`FUN_140e70a00` and the float-range scorer `FUN_140e70b40`, with
tie-break special ids (`0x4e44/0x4e45/0x4e48/0x4e2f/0xbcf6`) and two
small weight tables at `0x143881838`/`0x143881870`. Candidates above the
best score are kept, worse ones dropped (swap-with-last), and the winner's
position plus score are emitted with the `|0x28…` guid namespace
(`0x280000000000205/246/247/248`). This is "which overhead anchor wins"
logic — the same weighted-ring idiom as the pass-39 slot engine and the
pass-62 row engine, in its last and most baroque form. A shorter second
variant is `FUN_140e6cac0` (ids 0x2994/0x2995 only, score `(a+b)*0x40`),
and the ring-anchor pickers `FUN_140e71270` (sphere-margin) /
`FUN_140e71820` (cone-dot) are its geometric cousins.

## The blend/easing template family

Behind the engine, the whole back half of the range
(`0x140e75a30`–`0x140e81450`) is one template instantiated **three
times**. Every body — property blend, position blend, quat slerp, the
composite aim/rotate parents, the "spring" delta emitters — exists in
three copies that differ only in which fnptr family they dispatch
through:

- family A: `FUN_140e8f560/90f70/91b50` (and `8f680/91090`),
- family B: `FUN_140e8f5c0/90fd0/91c40` (and `8f720/91110`),
- family C: `FUN_140e8f620/91030/91d30` (and `8f7c0/91190`),

plus the far-call twins `FUN_140e7fa90`/`FUN_140e7fd40`/`FUN_140e7fff0`
(13-argument spring/delta emitters: rsqrtps Newton over the delta, atan2,
the easing call `FUN_1426cdfc8`, quaternion compose, store at
`+0x248/+0x250/+0x260`) and the curve resolvers
`FUN_140e7e330/7e7e0/7ec90`. The `0x140e8f560`–`0x140e92xxx` band the
window hosts kept pointing at is simply this family's member table.

The keyframe side is a proper evaluator: key rows 0x18-stride at
`obj+0x3d0`, sub-key rows 0x30-stride at `obj+0x3e0`, counts at
`+0x3d8/+0x3d4`; mode 0 indexes **0x470-stride sub-tables at `obj+0x40`**
(0x10-stride inner rows), mode 1 is linear, mode 2 is two-key
interpolation (`FUN_140e7f140/7f390/7f5f0/7f850`). That answers the
pass-87 mystery of the 0x470-stride rows at `+0x420`: they are per-row
sub-keycurve stores.

Finally the `0x140e814a0`–`0x140e87ba0` zone is the family's C++
lifecycle: ~147 copy constructors, assignment operators and destructors
(the new vtable band `0x14312e930–0x14312ea08`, including a symbol the
decompiler actually named `PTR__scalar_deleting_destructor__14312e9a0`),
the recursive destruction cascades (`FUN_140e81740` ×20 call sites is the
top destructor), and the big composite copy masters with three
0x80000002-tagged row blocks each.

## How to read it skeptically

The object layout above is evidence (constructors, resets, and readers all
agree field-for-field), but the *naming* — "attach object", "slot-id
registry", "target-selection" — is inference from shape. The three-pass
arc is worth noticing as method: pass 87 predicted the construct from
three window re-emissions and listed its bodies; pass 88 read them and the
prediction held, including the 9-slot emission, the 16-entry registry and
the value block. The one correction is scope: what pass 87 called "the
widget attach/emit master" turns out to be two things — a widget attach
engine *and* a target-selection/animation-blend library that share the
emit machinery.

Open tails: the instance-member band itself (`0x140e8f560+`) and the
lifecycle far members (`FUN_140e8b390/8ae60/…`) land in the next pass
(chunks 0782–0789); the far-window reach of `FUN_140e6da00` (38 stamps,
19.76 MB to `0x142145a90`, the furthest recorded) points into the
`0x14214xxxx` list/link family.
*(Closed 2026-12-22 thread audit: T88-1 CLOSED at pass 89 — the 0x140e8f560–0x140e92xxx instance-member band read in full (ranges/0x140e87e60-0x140ead6e0.md); the 0x142145a90 list/link family fell inside pass 189's band 0x14213a310–0x142168660)*
