# The embedded SQLite belt — passes 213–219

This page covers the whole embedded SQLite stratum of the client, the largest single
third-party body in the image after the engine itself: roughly `0x14252b230`–`0x142620146`
of `.text`, read across seven passes (213–219). The evidence and the per-pass detail live
in `ranges/0x142521c70-0x14254daf0.md` through `ranges/0x14261f3a0-0x142646a00.md`;
those records are the source for every claim here.

## What it is, and how it was identified

The client embeds the **SQLite amalgamation ("…alt1" build tag on every error path),
version 3.45.2**, compiled into the binary with symbols stripped. The identification is
structural, and it is unusually strong because the amalgamation carries its version
number, its collation names, its error strings, and its file-format magic as literals:
the version integer `0x1e212` (its `= 3.45.2` gloss in the pass-213 record is arithmetically broken — `0x1e212` is 123,410 while 3.45.2's SQLITE_VERSION_NUMBER is 3,045,002; the 3.45.2 identity rests on the error strings and keyword count), the `"SQLite format 3\0"` header magic at
`0x14347a820`, the `"BINARY"/"NOCASE"/"RTRIM"` collation set, the `"etilqs_"` temp-file
prefix, the pager journal magic, the 100-ns Julian epoch bias, and the 146-keyword
packed table of `sqlite3GetToken` — quoted in the pass-214 record (the other literals in the pass-213 record). The belt is
self-contained: no registration calls, no XOR-8 pages, no schema-tier artifacts from
`0x14261f3a0` onward — six clean gap reports in the seven passes 213–219 (pass 217 carries one ledger-75 hole; pass 219's report is the belt's 13th clean one overall), which is
why the whole stratum reads as one library island between the TACT/CASC container belt
below it and the LZ4/DirectX tier above it.

## Layout

The linker did not preserve amalgamation order, so the belt arrived in a shuffled but
readable sequence. In the order the sweep met it:

- **AIO + zlib + SQLite open (213)**: the async-IO "AIO Thread" wrapper, then the
  client's **zlib 1.2.x** (inflate with the 32-state machine, deflate with the full
  strategy set, Adler-32 and slicing-by-4 CRC-32), then `sqlite3_open` (the 0x310-B
  connection, the `file:`/`vfs=`/`cache=` URI parser) and the os_win VFS (the 89-row
  Win32 syscall table, the `"etilqs_"` temp names, the SHM locking masks).
- **The write/compiler half (214)**: btree insert/delete, pcache1, the twelve static
  mutexes, tokenize.c, the DDL builders, bitvec, expr.c, the ~60 func.c built-ins
  including the LIKE matcher, and **json.c whole** (the recursive parser, the JSON
  path engine, RFC-7396 patch, the json_each/json_tree vtabs).
- **Select/VDBE/pragma/vtab/FTS3-read/RTREE+GEOPOLY/FTS5 head (215)**: the select
  emitter, the 84-KB PRAGMA dispatcher, the VDBE op-emission family, the FTS3 read
  half, the RTREE + GEOPOLY extension with the shoelace formula, and FTS5's opening.
- **FTS5 core (216)**: the config grammar, the lemon parser tables, the inverted
  index with the v5 marker, segment merge/promotion, the tokenizers (unicode61,
  porter, trigram), bm25 with a SIMD kernel, and the fts5_api XOR-4 init.
- **VDBE interpreter + parser + planner + WAL + ALTER + trigger/FK (217)**: the
  biggest single body of the belt — `sqlite3VdbeExec` `FUN_1425cc1d0` (162,283 B,
  ~125 opcodes) — plus the lemon reduce engine, the query planner, the WAL subsystem
  with its header magic, and the ALTER table machinery.
- **WHERE/window/update/date/sorter/FTS3-write/vacuum/upsert + wherecode/whereexpr
  (218)**: the WHERE code generator `sqlite3WhereCodeOneLoopStart` (61,194 B), the
  full window-function engine, date.c with the Julian-day ladder, the PMA sorter with
  its worker threads (bodies landing in 219), the whole FTS3 write half with the
  39-statement segdir belt, vacuum.c, upsert.c, and both where*.c files.
- **The tail (219)**: the upsert analysis trio (`sqlite3UpsertAnalyzeTarget`,
  `UpsertDoUpdate`, `UpsertNew`), util.c's thread wrapper pair
  (`sqlite3ThreadCreate/ThreadWait` over `_beginthreadex`), the fts3_unicode2
  fold/isalnum pair, and the belt ends at `FUN_142620070`. There is **no
  `sqlite3_complete` body in the image at all** — the only reference to the
  complete.c-class "incomplete input" string is the lemon Parse driver at
  `FUN_1425E56A0`, read at pass 217; the amalgamation linked only the entry points
  the client actually calls.

## What the client uses it for

That last point is the open question. Across seven passes, **no client-side
`.db` open, no `CREATE VIRTUAL TABLE`, and no direct SQL text beyond the library's
own internal statements was seen** — the belt's only callers found so far are the
TACT/CASC container band (passes 209–212) with which it interleaves. The plausible
homes (a content cache, a telemetry queue, a replay store) remain unconfirmed; the
cheapest next query is a corpus-wide cross-reference of `sqlite3_open` once the
surrounding tiers are read.
*(Still open 2026-12-22 thread audit: no client-side open ever sighted — crossref.py sqlite3_open = 0 chunks (no plaintext name in the corpus; the belt's sqlite3_open is FUN_14252b230, its only caller the in-belt FUN_14252e7d0); the consumer question stays open with the read complete)*

## The two LZ4 copies

One structural surprise sits just past the belt's end: a **second complete LZ4
instance** at `0x1426201d0`–`0x14262b980`, distinct from the copy the TACT/CASC
BLTE codec band already carries. The second copy includes the whole high-compression
tier — the hash-chain core `FUN_142622680` (163,526 B of corpus text, the largest
body the sweep met after the VDBE interpreter), its clean-dict twin, the optimal
parser with its price/trace table, and a full wrapper set. Its presence is hard
evidence that at least two subsystems linked the library statically; which engine
subsystem pulls this copy is an open thread with a one-query answer
(cross-reference the block decoder's callers).
*(Closed 2026-12-22 thread audit: crossref.py 0x1426201d0 (the block decoder) = 2 chunks / 3 functions — FUN_1424d7470 (chunk 1747, the TACT/CASC BLTE codec band) plus the in-belt twins; the second LZ4 copy serves the TACT/CASC container tier — ranges/0x14261f3a0-0x142646a00.md)*

The tier that follows — the `pm_dxgi` / `pm_api` / `pm_dx12` graphics platform
(`0x14262c7b0`+) — is described in the pass records and will get its own page when
it closes.
