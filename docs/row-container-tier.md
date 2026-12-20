# The row/vector container instantiation tier

**Belt: `0x142c3ce20`–`0x142ca1bc0` (chunks 2081–2119, passes 261–262; closure confirmed at pass 263).**
One of the shortest dedicated belts of the read by pass count, and one of the most
mechanically uniform: roughly 1,000 bodies that are the compiled instantiations of
the C++ `std::vector`-family operator surface for the game's own row classes.

## What it is

Every non-trivial row type the game owns — the schema rows of the 95–137 STU tier, the
presence-field rows of 262, the container rows themselves — needed its own compiled
copy of reserve/resize/copy-construct/destroy/assign/equality/`operator=`. MSVC emitted
those instantiations as a contiguous block, and this belt is that block. The passes
that read it did not find a single algorithm novel to the belt; they found one
algorithm instantiated ~150 times with different constants.

The one law, from pass 261, that every body obeys:

- a three-branch size dispatch — shrink with destroy-tail, grow-in-capacity with
  fill/move, realloc with the 1.5× growth rule `newcap = (cap>>1 & 0x3fffffffffffffff) + cap`
  (floor `newCount`);
- the 3-qword header `[begin, size, cap|sign]`, capacity sign-bit flag;
- the allocator pair `func_0x000141bb6660(bytes, align)` / `func_0x000141b328e0` (free);
- the UCRT pair `FUN_142efe2b0` (memcpy) / `FUN_142efe950` (memset) for the POD tails;
- GUID-row variants re-poison the moved-from rows with the `_DAT_144188150/58/54/5c`
  seed family (later + `_DAT_1441880e8`) and the `&DAT_142f7aa00` string poison —
  the same row-identity law the schema tier established at 95–137.

Pass 261 read the reserve/resize/copy-ctor/dtor/SSO half; pass 262 the
`operator==` deep-equal cascade, the per-row default-init/reset wave, the POD resize
primitives (u16/u32/u64/0x10-stride), the uninit-copy/destroy pairs, and the generic
`operator=` masters, closing at `FUN_142ca1bc0` — the last container-instantiation
body, whose own resize (`FUN_142c9c670`) was the 261 range max's resize master.

## How it closes

Pass 262 left the closure conditional: "no container bodies in 2120+ ⇒ closed". Pass
263 read chunks 2120–2126 and found none — the next code after `FUN_142ca1bc0` is the
game's locale/message-format belt and then the `"dm"` physics engine. The tier is
therefore closed whole: two passes, belt `0x142c3ce20`–`0x142ca1bc0`, zero holes,
zero registration calls, canary ×0 (261) / ×14 (262, all pb bodies at the belt's edge).

## Why it matters to the map

Two crossings: the belt answers 260's `25x209`-stub question (those stubs forward
into this machinery, not into curl), and the belt is the operator-surface completion
of the generated-code era — the 104–106 class-vtable library, 261's copy half, and
262's compare/assign half together cover every operator the schema rows use.

## Evidence homes

- Pass 261 record `ranges/0x142c3ce20-0x142c72410.md` — the copy/resize/dtor half,
  the three-branch law, the stride census.
- Pass 262 record `ranges/0x142c72570-0x142ca4880.md` — the equality cascade, the
  reset wave, the POD primitives, the closure boundary `FUN_142ca1bc0`.
- Pass 263 record `ranges/0x142ca4a20-0x142cca460.md` — the no-container-bodies
  confirmation (zone 1 onward) and the formal closure.
