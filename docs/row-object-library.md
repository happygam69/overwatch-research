# The kind-id row-object library (open)

This page tracks the band that opens where the `CustomGame.pb.cc`
protobuf tier ends: **pass 268**, `.text` `0x142d5a1b0` onward (read
through `0x142d7b660`, continuing). The evidence base is the pass-268
record (`ranges/0x142d50600-0x142d7b660.md`); this page will grow as
further passes extend the tier.

## What it is

A **polymorphic row-object library**: every object is a row allocated
from a per-family **object pool**, stamped with a generated vtable, and
addressed by a 16-bit **kind id**. Sixteen kind-id families are read so
far — roughly 250 distinct ids:

| family base | ids | pool row size | vtables |
|---|---|---|---|
| `0x54c4` | 6 | 0xb0–0xd8 | `PTR_FUN_1435f27c0..2860` |
| `0x5460` | 42 | 0x78–0x1f0 | `PTR_FUN_1435f28e0..2e20` |
| `0x56b8` | 35 | 0x78–0x108 | `PTR_FUN_1435f2e80..32e0` |
| `0xeb28` | 18 | 0x98 | `PTR_FUN_1435f3340..3560` |
| `0xe6dc` | 12 | 0xe8 | `PTR_FUN_1435f35e0..3760` |
| `0x9fc4` | 16 | 0x4a0 | `PTR_FUN_1435f37c0..39a0` |
| `0x5b04` | 33 | 0x960 | `PTR_FUN_1435f3a20..3e40` |
| `24000` | 29 | 0x460 | `PTR_FUN_1435f3ec0..4240` |
| `0x9efc` | 13 | 0x160 | `PTR_FUN_1435f42c0..4440` |
| `0x9f60` | 15 | 0x498 | `PTR_FUN_1435f44c0..4680` |
| `0xcb84` | 11 | 0xb8 | `PTR_FUN_1435f4700..4840` |
| `0xff78` | 12 | 0x88 | `PTR_FUN_1435f48c0..4a20` |
| `27000` | 13 | 0x218 | `PTR_FUN_1435f4aa0..4c20` |
| `0x1004` | 7 | 0xc8 | `PTR_FUN_1435f4ca0..4d60` |
| `0xac44` | 21 | 0xc0 | `PTR_FUN_1435f4de0..5060` |
| `0x98bc` | 5 | 0x98 | `PTR_FUN_1435f50e0..5160` |

Every family is the same five-piece kit:

1. a **pool host** — a small object whose `+0x10` member is the pool and
   `+0xa8` the lock, initialised by `func_0x0001426940c0(host+2, cookie,
   rowsize, 1, 0x80, 8)` (the `0x142694` band, still ahead of the
   *(Closed 2026-12-22 thread audit: read at pass 221 — record ranges/0x142671260-0x14269ebf0.md covers the 0x142694 band (26 in-record mentions; the pool-host/clock belt incl. FUN_1426949e0))*
   cursor);
2. a **kind dispatcher** `(host, ushort kind_id)` — a switch over the
   family's ids; each arm runs the `func_0x000142dfc730()` guard check,
   stamps the vtable, writes field defaults (a 16-byte guid pair from
   `_DAT_144188150..15c` or `_DAT_1442a31d0..1dc`, SSO strings with the
   `0x800000000000000f` size cap, sub-objects), stamps a sub-kind
   number at `+0xb`, and links the row into its host with
   `func_0x000142dfc830(row, host)`;
3. a **copy dispatcher** `(host, source)` — the same switch keyed by
   `FUN_142dfc900(source)` (the source row's kind-id normalizer), each
   arm copying the kind's fields from the source row;
4. **per-kind clone masters** `(row)` — if the row's `+0x70` owner slot
   is set, clone dispatches through the owner's vtable slot `+0x48`;
   otherwise `FUN_141baff30(rowsize, 0)` + vtable + copy;
5. the **row dtors** (`func_0x000141baff90(ptr, rowsize)`) and
   **row containers** — vector kits at strides 0x10/0x20/0x28/0x30/0x40/
   0x48/0x1b8 with the 1.5× growth law and per-stride copy/assign
   functions in the `0x142c5x`/`0x142c6x`/`0x142c8x` bands.

The rows are the settings/hero/ability data model of the `Worker
\2_25_0_1` game core (inference from placement: the library sits
immediately after the CustomGame settings tier — the doc engine of pass
267, the protobuf tier of 267–268 — and its row payloads carry the same
guid/SSO shapes). Its support bands are all behind the cursor: the
`0x142694` pool API, the `0x142dfc` guard/copy/normalizer helpers, and
the row-copy functions.

## Read state

Read through `0x142d7b660` (pass 268, chunks 2156–2163). The tier
continues: the 0x1b0-row family's host `FUN_142d7b5f0` and its ctor
`FUN_142d7b660` (five SSO strings + a guid pair + array members) are the
last bodies read; the family's dispatcher is ahead in chunk 2164. The
pass-268 record carries the full zone map with addresses.
