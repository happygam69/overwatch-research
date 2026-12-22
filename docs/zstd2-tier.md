# The second zstd instance (compression belt whole)

This page covers the embedded **zstd** compression library that the client links a
second time, read whole over passes **273–275** at `.text`
`0x142e6b9b0`–`0x142ebae20`. The first instance (the decoder and streaming
half, `0x142a02d10`+ region context) belongs to the third-party belt of
passes 244–262; this one is the **full compressor-side library** that the
BNL/Battle.net web tier uses — it is the library the `ZlibChunks` /
`'trg'`-CBC decrypt tiers of pass 175–176 pair with at the protocol level.

## What it is, and how it is identified

The belt is identified on three independent grounds:

1. **Constants.** The frame magic `0xfd2fb528`, the dictionary magic
   `0xEC30A437`, the FSE `TABLESTEP`, the `ZSTD_defaultCParameters` table, the
   `ZSTD_selectBlockCompressor` dispatch table at `0x143612b30`, and — the
   decisive ladder — the **six hash primes** of `hash.h` in compiler-folded
   form, machine-verified in `scripts/verify_275.py`:
   `prime4bytes` (0x9E3779B1), `prime5bytes<<24`, `prime6bytes<<16`,
   `prime7bytes<<8`, `prime8bytes` (all in the lane-prefill switches of the row
   heads), and `prime3bytes<<8 mod 2^32` = the printed `0x35a7bd00` in the
   bt collectors' 3-byte hash.
2. **A library symbol.** The decompiler's library matcher resolves
   **`ZSTD_count_2segments` @ `0x142eb6c30`** ("Library: Visual Studio 2019
   Release") — the only named zstd function in the belt, and the anchor that
   turns the structural identification into a direct one.
3. **Structure.** The strategy ladder is instantiated exactly as upstream:
   fast, doubleFast, greedy, lazy, lazy2, btlazy2, btopt, btultra, btultra2 —
   see below.

## The layout, front to back

- **`0x142e6b9b0`–`0x142e76b20` (pass 273): the frame/entropy front.**
  Frame header magic, block headers, the HUF/FSE entropy encoders, the
  dictionary format, cParams, the multi-width HUF packer
  (`FUN_142e75220`, the sub-stream engine of the 4-stream literal packer).
- **`0x142e76b20`–`0x142e9bee0` (pass 274): the mls kernel grid.** The
  literals/sequence codec front (`HUF_compress4X` shape, `ZSTD_storeSeq`
  layout, `ZSTD_encodeSequences`), the fast/doubleFast/lazy mls grids with
  their two byte-verified dispatch shims, the binary-tree/hash-chain search
  family, and the complete **row matchfinder** (8 rolling-hash lanes
  `ms+0x40`, tagTable `ms+0x38`, the rotated SIMD match-mask).
- **`0x142e9c520`–`0x142ebae20` (pass 275): the strategy layer + tail.**
  The 27-head lazy-family grid, the bt tier, the price machinery, LDM, and
  the serializers.

## The strategy grid (pass 275's result)

The corpus instantiates the lazy family as the full product

    {greedy, lazy, lazy2} × {noDict, dictMatchState, dedicatedDictSearch,
    extDict} × {chain search, row matchfinder}

— 26 bodies — plus the three btlazy2 arms (depth-2 loops over the bt search).
The chain heads dispatch on `minMatch` only and call one of four
mls-specialized hash-chain search triples; the row heads additionally dispatch
on `searchLog` (row width 16/32/64) and inline the five-prime lane prefill.
The dictMode binding of every search set/grid is fixed by which
dispatch-table-column head calls it (the table at `0x143612b30` is
3 rows × 10 columns, byte-verified in pass 274), and the noDict-row column is
independently confirmed by `crossref 0x142e9c520` returning exactly the
greedy/lazy/lazy2 noDict-row heads.

## The bt tier

`ZSTD_insertBt1` (`FUN_142eadf00`) builds the binary tree in the chain table
(two-u32 `{next, base}` rows); `FUN_142eb6ca0` (1,143 B, 13 callers) is the
mls-generic insert-and-walk core; **twelve** `ZSTD_insertBtAndGetAllMatches`
collectors (mls 3/4/5/6 × dictMode noDict/extDict/dMS) are selected through
the function-pointer table of `FUN_142eb8410` (`(minMatch−3) + dictMode*4`).
The **btopt** (`FUN_142eb4b20`, 31,223 B) and **btultra**
(`FUN_142eb5920`, 43,322 B) cores run the price DP over the optState at
`ms+0xb8` — litLength/matchLength/offcode frequency tables, the `0x40000000`
price sentinel, the LL/ML bits-and-delta tables at `0x143613d50/cf0` — with
the price tables re-scaled per block by `FUN_142eb7330` (`ZSTD_rescaleFreqs`)
and updated per sequence by `FUN_142eb8570`. btultra2 is the table entry that
first compresses a prefix chunk at btultra quality and rolls the window
forward before the main body.

## The matchState layout, corrected

Pass 274 mapped the matchState by use; pass 275 corrected and completed it.
The cParams block is embedded at `ms+0x100`: `+0x100 windowLog, +0x104
chainLog, +0x108 hashLog, +0x10c searchLog, +0x110 minMatch, +0x114
targetLength, +0x118 strategy`. The 274 reading of `+0x114` as a "0..3
dictMode selector" was wrong — the bt collectors use it as the 0xfff-capped
match-length cap (targetLength), and `ZSTD_compressBlock_internal`
(`FUN_142eb8800`) switches on `+0x118` as the strategy. Everything else of
274's map (window at `+0xf8`, tagTable/offsets/lanes, nextToUpdate at
`+0x2c`) stands.

## The rest of the tail

Long-distance matching (the gear-hash seed table `0x143613e20`, XXH64 seeds,
1-MiB chunking with the large-window rebase heuristic), the literal/sequence
block writers with the 4-KiB/16-KiB/256-KiB raw-block classes,
`ZSTD_compressSequences` (`FUN_142eba170`) with the repcode state at
`cctx+0x15f0`, and `ZSTD_estimateBlockSize` (`FUN_142ebaa80`) for the
block-splitting heuristic. The belt's last entry is `FUN_142ebaa80`; the MSVC
CRT tail begins at `0x142ebae20`.

## Why the client carries two zstds

The first instance ships with the download/patching stack (TACT/CASC, where
zstd is the container codec). This second instance is statically linked into
the BNL web tier's object files (its neighbours are the BNL checkout browser
client and the Battle.net.client protobuf tier of pass 273), and the
compression front-end that consumes it — the `BlizzardBrowser` service
launch and the `"BNL_Browser"` client of pass 275 — is the in-game store /
checkout UI. Its consumers, the `ZlibChunks`/`'trg'` decrypt tiers of passes
175–176, are the CDN-side counterpart.

Evidence homes: `ranges/0x142e698a0-0x142e75220.md` (pass 273, opening),
`ranges/0x142e76b20-0x142e9bee0.md` (pass 274, kernel grid + primes),
`ranges/0x142e9c520-0x142ec9600.md` (pass 275, strategy layer + closure);
machine checks: `scripts/verify_275.py`.
