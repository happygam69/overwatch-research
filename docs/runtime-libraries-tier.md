# Runtime libraries: the allocator, the compression codecs, the logger — pass 208–212 tier

This page covers the third-party runtime-library stratum the sweep entered after the
protobuf runtime closed at pass 208, spanning `0x142454060`–`0x142521b30`
(chunks 1722–1760). Before this band, the client's own engine code dominated every tier;
here the binary turns into a shelf of embedded libraries with the symbols stripped, so
every identification below is by structural evidence: magic constants, header grammars,
and the few strings the builds left in. The evidence and the addresses live in
`ranges/0x14244cb20-0x142477070.md` (pass 208) and `ranges/0x142477770-0x1424a1630.md`
(pass 209); those records are the source for every claim here.

## The decompression belt (`0x142454060`–`0x142477070`, opened at pass 208)

After the protobuf text-format and `dynamic_message` tails ended, the sweep landed in a
multi-member stream decompression engine: a frame scheduler (`FUN_142455660`, 26,446 B)
that splits an input stream into members, a 4-case member dispatch (`FUN_142454e20`)
whose cases 4–7 select whole codec families, and a 64-bit bit-reader (`FUN_142464340`)
that became the most-called function of the range (×119). Around it sat five XXH64
implementations with the algorithm's five published primes as literals, an FSE table
builder containing the published spread formula `(t>>1)+(t>>3)+3` verbatim, and a
66,534-byte LZ sequence decoder (`FUN_14245f4d0`).

The member families carry tags checked as `0xFD2FB522..26` (u32 forms of the signed
prints `-0x2d04ad{a..e}`) and a three-member head family `0xEC30A437/35/36`
(`-0x13cf5bc{9,a,b}`), each selecting an alphabet-table set. Pass 209 resolved the
case-7 family: it is **zstd**. The streaming decompressor `FUN_142478e30` runs the
published state machine, and `FUN_14247ac70` parses the published frame header — the
magic bound `0xfd2fb527` (which rejects the legacy v0.1–v0.7 formats exactly as the
reference does), the skippable-member mask `0x184d2a50|0xf`, single/2/4/8-byte
descriptor field widths, the window-log exponent `(*(byte*)(p+5)>>3)+10`, the
content-checksum bit, and the dictionary-ID field. The Huffman layers are complete on
both sides: `FUN_142478630`/`FUN_1424787a0` build the one-byte-symbol and
two-byte-symbol decode tables (with the 0xf2 direct mode and the `0x100` default-weight
page at `0x143aab300`), `FUN_142477970`/`FUN_142478030` are their 4-lane decoders, and
`FUN_14247b030`/`FUN_14247b2d0` are the compressor's buildCTable and 4-stream bit
writer — so the client embeds zstd whole, not just the decompressor. The three
`-0x13cf5bc{x}` heads are the ZSTD dictionary-table tags: `FUN_14247ae20` loads
prebuilt entropy tables from a dictionary blob into the frame state. Cases 5 and 6
(the `-0x2d04ad{a,b}` DEFLATE-family members with their 3-lane inflate cores and the
`0x2492492492492493` division-by-3 reciprocals) remain open; their container identity
is the outstanding thread.
*(Still open 2026-12-22 thread audit: T-208 remainder — the codec-B/C identity "stays as the 208 record left it" (pass-210 record ranges/0x1424a16e0-0x1424c9100.md); no later pass named the -0x2d04ad{a,b} DEFLATE-family container)*

Why the client carries this belt is answered two tiers later: the Battle.net
telemetry/patching clients of passes 204–205 consume exactly these codecs, and the
TACT/CASC content tier (below) reads encoding files whose payload blocks are compressed
by them.

## mimalloc (`0x14247be10`–`0x1424897b0`, identified at pass 209)

The pass-208 record read the band after the codec tail as a thread-caching arena
allocator from its shapes alone. Pass 209 found the build's strings and settled it:
this is **mimalloc**, Microsoft's general-purpose allocator. The `"mimalloc: error: "` /
`"mimalloc: warning: "` prefixes, the `mimalloc_%s` environment-option names read
through a 29-row descriptor table at `0x143aab710`, the `"1;TRUE;YES;ON"` boolean
grammar with K/M/G/T size suffixes, `"process init: 0x%zx\n"`, and the `"heap stats"`
dump (`reserved/committed/reset/purged/touched/segments/-abandoned/-cached/pages/arenas
/-crossover/-rollback/mmaps/commits/resets/purges/threads`) are its published
diagnostic surface, verbatim.

The structural read matches the published layout point for point:

- Segments are found by masking a pointer with `0xfffffffffe000000` (the 512-MB
  alignment) and indexing a header at `seg+0x108+(seg>>0x10)*0x60`.
- Blocks carry a bitfield at `+0xe`: in-use, has-local-freelist, and a page-queue
  state machine whose four states are exchanged with CAS loops over a `&3` tag and a
  `|2` fence — the MI_DELAYED protocol.
- Small/aligned/large paths split at the `0x1000000` large-object crossover; pages
  refill from free lists per size class (the `0x4f0` bucket array, block sizes
  resolved through `0x14346f1c0`).
- The OS layer handles 0x400/0x80000/0x2000000/0x1000000 alignment tiers,
  `VirtualAlloc2FromApp`/`NtAllocateVirtualMemoryEx` huge 1-GB pages under
  `SeLockMemoryPrivilege`, NUMA node sets, and a `"corrupted thread-free list\n"`
  guard.
- The random module seeds per-thread heap layout from `BCryptGenRandom` with a
  ChaCha20-shaped block cipher fallback (`FUN_142484950`/`FUN_1424849f0`: 16-word
  state, ten double rounds of the `0x10/0xc/0x8/0x7` quarter-rotations, word 12 as
  counter) and an xorshift64* stream (`0x88d8e4836109d035`).
- One registration matters for the ledger: `atexit(FUN_142482d30)` installs the
  process-done hook — this is the single non-schema `atexit` the measure counts in
  this part of the sweep, and the stats dumpers `FUN_142487d40`/`FUN_142489750` answer
  it.

Every earlier pass's allocator calls — the `func_0x000141b1ab00`/`func_0x000140578190`
pair that the corrections ledger has carried since ledger 13 — land here. The
allocator is a library copy inside the client, not the CRT heap: the passes from 138
onward that measured `other`-class runtime code were measuring, in part, allocations
that route through this band.

## The logging facade (`0x14248a360`+, opened at pass 209)

Immediately after the allocator the sweep hit a small engine-side logging facade: a
level enum 0–5 whose names print as `"level=NOISE"` through `"level=FATAL"` (and the
bracket forms `" [INFO]"` used in the formatted line), a `"|subsystem=" filter grammar
with the default subsystem `"global"`, per-sink callbacks registered in a
0x28-stride table, and three built-in 0x1010-byte ring captures that keep the last
4 KB of every message per level band. The emit masters `FUN_14248aa40` and
`FUN_14248ad50` are each called from 135 sites in the range — the logging calls the
rest of the client makes are mostly these two.

The level enum is engine-wide, not the allocator's: mimalloc's copy consumes the same
enum through its own prefix (inference from the cross-usage; both writers read the
same level table). This is the tier that the `"read_file.*"` and `"download.requests.*"`
strings of the next band report through.

## The TACT/CASC content client (`0x14248b8d0`–`0x1424a1630`, opened at pass 209)

The pass closes inside a content-addressing client that the earlier passes had only
glimpsed: passes 204–205 found a `"Blizzard Entertainment"` registry probe; passes
175–176 read the four-backend TACT/CASC/HTTP/hotfix mount and the `'trg'` CNG-CBC decrypt
ladder. Here the file-side machinery is read whole for the first time.

- **File-IO host**: a 0x1188-byte host object (`FUN_14248d170`/`FUN_14248d420`) owning
  a path cache, a backend vtable (the seven thin forwarders at `0x14248b8d0`),
  a worker-thread pool (`FUN_142492be0`), and a 0x20000-byte block pool whose pages
  carry `0xdeadbeef`/`0xbaadf00d`/`0x600df00d` guard markers.
- **Async queues**: reads and writes are requested through row constructors that
  install a completion callback, run by a `+0x50` state machine
  (`FUN_142494320`) with states 4/6/8/9/0xb/0xd/0xe/0x10/0x11, and drained by
  `FUN_1424947e0`; writes multiplex across nine sub-queues.
- **Encoding files**: the reader parses a 22-byte `'EN'` header (version byte, two
  column widths, two `<<10` page sizes, index counts), then dispatches block ids
  1..9 to per-id table builders, building 0x80-byte entry rows `{key[16], value[16],
  size, name}` and spec rows of measured stride `len1+6+(len2+len3+10)*n`
  (`FUN_14249e6c0`). The parse master `FUN_14249e840` validates the file with two
  16-byte digests and checks its magic string through a pointer whose target page is
  image-gated in this snapshot (open thread: `img.py export 0x143472218`).
  *(Closed 2026-12-22 thread audit: dumpva.py 0x143472218 → pointer 0x1430a4624 → the 2-byte page "PA" (inside the NI/NL/NO/NZ/OM/PA/PE… 4-byte-stride run); the "EN"-class guess is dead — the checked magic is "PA" (inference: format tag, not a locale))*
- **Repair and download**: corrupt blocks are re-read and verified through a
  sort (an introsort port with a median-of-9 pivot and an explicit block-priority
  ladder `1/8/7/2/10/6/5/9/3`), failures log the verbatim `"read_file.decode.
  corrupt"`/`"read_file.repair.start"` pages, not-resident files go through
  `"read_file.not_resident.patch"`, and the HTTP download side issues requests from
  a `0x800`-byte URL buffer with the `"download.requests.issued"`/`".failed"` counters
  and a four-arm config-source vtable set (`"config_read.invalid_config.download"`).

The tags that name the tier are the `"tact."` config-key family written by
`FUN_142490c90`. This is the client half of Blizzard's TACT content-addressing
tracker — the CASC storage front end that the 205 telemetry client and the 175–176
mount/decrypt tiers feed into. Its continuation is the next pass's target
(`0x1424a16e0`+, chunks 1737–1744).

## The storage engine (`0x1424c9200`–`0x1424f48d0`, passes 210–211)

The continuation the pass-209 section pointed at resolved into a two-pass storage
engine. Pass 210 read the download client: the state machine with the `+0x7c8`
block-range queue (`FUN_1424a4880`, 38,609 B), the BLTE/index extraction with the
`'N'`/`'Z'`/`'E'`/`'4'`/`'F'` codec letters and big-endian index v15/16, the
15-column TSV validator (`"mpq"`/`"zlib"`/`"lz4hc"` scheme keywords), the download
groups, the bsdiff patch tier (`"patch_file.bsdiff.insufficient_memory"`), the
host scheduler, and the libcurl multi engine.

Pass 211 read the storage side: the `.build.info`/VFS manifest readers
(`FUN_1424ccc00`, 36,647 B, the single-entry range max of the whole band), the
encoding-file/archive/local-file objects, the BLTE codec tier with LZ4, zlib, and
Salsa20 identified, the `"ZBSDIFF1"` zlib-compressed bsdiff variant, the curl
multi-socket pump with a loopback socket pair, the download-stream MD5 verify
state, and the 0xc58-byte CASC file-API host under the `"Battle.net Armadillo"`
data directory. The three container types read at pass 211 are named by their
own telemetry tags: `"hard_link_container"`, `"residency_container"`, and
`"dynamic_container"`.

## The compaction/key-state tier (`0x1424f4b30`–`0x142521b30`, pass 212)

The last tier of the stack is the dynamic container's own maintenance machinery:
compaction, residency accounting, and per-key state tracking. Evidence:
`ranges/0x1424f4b30-0x142521b30.md`.

- **Record geometries**: the container keeps four row geometries — a 0x9-page
  (0x12-byte records, 0x200-byte pages), a 0x13-page (0x18-byte records), a
  0x19-page (0x21-byte records, 0x400-byte pages), and a 0x14-record (5-byte-key
  rows) — each with its own merge sort: `FUN_1424fdf70`, `FUN_14251d160`,
  `FUN_14251ff30`, and the 0x50-row pair `FUN_1425053c0`/`FUN_142515600`
  (18,241 B, the range max, a merge/heap sort over shared-pointer rows whose
  move constructor `FUN_142507040` became the most-shared utility of the pass,
  ×76).
- **Compaction**: the driver `FUN_1425075b0` walks the container's row pool,
  sorts by last-access time (`+0x40`), relocates live rows, and drains the
  truncated tail; its telemetry namespace is `"dynamic.compaction.*"` (the
  estimate counters, `"free_space_cache.*"`, and the error pages), and its
  estimate report is `FUN_142518280`.
- **Key state**: a 7-case update VM (`FUN_142520590`/`FUN_1425214f0`) maintains
  per-key residency with add/remove deltas of `0x40000000`/`-0x40000000`,
  tagging `"dynamic_container.key_state.*"`.
- **Shared memory**: the local-file band opens `"Global\\"` mapping objects
  (SDDL `L"D:(A;;GA;;;WD)(A;;GA;;;AN)S:(ML;;NW;;;ME)"`), with a `.lock`
  sidecar file and a 5-second/100-ms retry loop
  (`"dynamic_container.shmem_ctrl.bind.retry_succeeded"`).
- **Checksums**: three families, all read as bodies this pass — the golden-ratio
  combine `0x9e3779b9` over the standing fmix64 double-mix
  (`FUN_14251c3b0/c470/c4f0`), a 32-bit xxhash-style ladder
  (`-0x7a143595`/`-0x3d4d51cb`, `FUN_142517620`), and a 6-round ARX/rotate
  file-lock checksum seeded `0x21524111` (`FUN_142512c60`, ×19).
- **SEH**: in-page errors during container reads are retried twice and logged
  through `"dynamic_container.structured_exception.in_page_error.*"`.

With this the TACT/CASC stack is whole: file-IO host (pass 209) → download
client (210) → storage engine (211) → compaction/key-state (212). The next
band continues at `0x142521c70` with the zlib import family itself (the
`0x14252xxxx` band and the `0x142526xxx` deflate group read so far only as
callees).
