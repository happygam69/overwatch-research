# The embedded jemalloc 5.2.0 allocator

The client carries a complete third allocator: **jemalloc 5.2.0**, vendored into `.text`
at `0x1427892b0`–`0x1427b9ee0`. This page is the prose account of the whole belt; the
evidence lives in the pass-228 and pass-229 records (`ranges/0x14276f780-0x142793a20.md`,
`ranges/0x142794280-0x1427c28b0.md`).

## What identifies it

The ctl node `FUN_1427ad1a0` (chunk 1884) answers the `version` mallctl with the literal
string `5.2.0-0-gb0b3e49a54ec29e32636f4577d9d5a896d67fd20` — the belt's own version string
(consistent with the upstream 5.2.0 release hash). Around it sit the belt's self-identifying
strings: the `"<jemalloc>: …"` error prefix, `JEMALLOC_CONF`, `___ Begin jemalloc statistics ___`,
the ~25-option conf-parser name set (`narenas`, `percpu_arena`, `dirty_decay_ms`,
`lg_tcache_max`, `oversize_threshold`, …), and the mutex names ("extent_mutex_pool",
"extents", "decay", "tcache_ql", "arena_large", "extent_grow", "extent_avail", "tcaches",
"ctl"). No other belt in the image shares these.

## Where it sits

The belt is the first stratum after the Oodle island (`0x1427043e0`–`0x14277af60`, pass
224–228) and the Sony controller SDK (`0x14277bf90`–`0x142789060`, pass 228). It opened at
`0x1427892b0` (pass 228: the conf parser, the arena chooser, the tcache alloc/dalloc pair,
the rtree, the TSD belt, the mutex kit, the atexit stats printer) and closed at
`0x1427b9ee0` (pass 229: everything else). FreeType follows it from `0x1427b9fc0`.

## The subsystems (with the addresses where each is visible)

- **Thread state and arena choice** (pass 228): the 0x1850/0x1880-B TSD bundles
  (`FUN_14278fe30`/`FUN_142792800`), the 0..6 TSD state ladder, the percpu-arena chooser
  (`FUN_14278cb20`-family, modes 0/1/2/4 incl. the odd-CPU "physical" rule
  `FUN_1427ae740`), the 0x1000-slot arena array `DAT_144278540`.
- **The mutex kit** (228): the 0x50-B `malloc_mutex` (witness, counters
  `+0x28/+0x30/+0x38`, CS `+0x40`), the 213+-caller lock slow path `FUN_142792a70`,
  the debug witness/rank assertions, the **mutex pool** — 0x100 rows × 0x50 B at
  `0x144304260` (name "extent_mutex_pool"), indexed by a MurmurHash3-derived 128→64 mixer
  (`FUN_142799250`, seed `0xd50dcc1b`, final constants `0xffff51afed558cccd` /
  `0xc4ceb9fe1a85ec53`) over the extent address.
- **The extent subsystem** (229, chunk 1880): the default extent-hooks vtable
  `PTR_FUN_1434c5c60` (alloc/dalloc/destroy/commit/decommit/purge_lazy/purge_forced/
  split/merge slots), the registration/deregistration paths with the rtree leaf value
  `(szind << 0x30) | head | extent` and the `0xe8…` interior-page sentinel, try-coalesce
  with the serial-number (e_bits bits 42+) min-merge, extent_grow with the splitmix64
  offset PRNG.
- **The extents size-class machinery** (229): one `extents_t` per state (dirty
  `arena+0x1c58`, muzzy `+0x2fa0`, retained `+0x42e8`): mutex + 200 red-black tree roots
  + a 2-level bitmap + LRU + npages + the delay_coalesce flag; insert/remove with the
  inlined rb ops; best-fit/first-fit/aligned-fit searches over the 200-entry LG-run table
  `DAT_144280b80`; the size-class boot pair `FUN_1427acee0`/`FUN_1427acf40` builds the
  size, sz-index and slab tables.
- **The base allocator** (229): metadata blocks of the arena structures themselves —
  2 MB-aligned OS blocks with a 0x98-B header, a 232-slot tree packer, and the
  metadata-THP modes (`always`/`never`/`default`) with the page-backing decision walker.
- **The Win32 pages layer** (229): the VirtualAlloc/VirtualFree/GetLastError/GetSystemInfo
  thunk set, the 4-KiB page-size gate, map/unmap with the unaligned-retry loop, decommit
  via MEM_DECOMMIT, and the dss probe.
- **The arena core** (229, chunk 1883): `FUN_1427a9640` arena_new — the arena struct is
  `Σ(bin_shards × 0xf0) + 0x65c8` B; nine named mutexes; the bins array `arena+0x6498`;
  the decay pair (dirty `+0x5630`, muzzy `+0x5d08`); `FUN_1427a9b00` arena_malloc
  (bin/tcache/large/aligned dispatch); the large-alloc/dalloc paths with the LRU list at
  `arena+0x1c00`; arena destroy.
- **The bin/slab layer** (229): the 0xf0-B bin_t, the nonfull-slab heap + the head-slab
  fast path, the per-slab region bitmap with the multi-level `bitmap_sfu`
  (`FUN_1427aaca0`) first-free allocator, the nfree field (e_bits bits 26–35), the
  full/nonfull transitions, `FUN_1427a9e20` slab creation (dirty→muzzy→fresh extent
  reuse).
- **The tcache** (229): the 0x18-B tbin rows, the ncached_max table
  (`DAT_144304238` = min(2×nregs, 200); 20 for large), the round-robin flush trigger with
  the lg_fill_div byte, the batch flush pair (small via slab return, large via the arena
  dedup), the per-arena tcache_ql registration, and the global tcaches registry
  (`DAT_144304220`, cap 0xffe, "tcaches" mutex).
- **The decay subsystem** (229): the smoothstep backlog (200 entries), the epoch-based
  purge driver (`FUN_1427a8910`), the dirty→muzzy→retained ladder, the decay-ms clamps
  (−1..`0x10c6f7a0af40`).
- **The CTL (mallctl) tier** (229, chunks 1884–1886): ~215 named-node functions —
  each a read/write pair over one field of the option struct, the current-arena snapshot,
  or the bin_info quartet — plus the core: `FUN_1427b95e0` ctl_lookup (the
  dot-separated name parser), `FUN_1427b98d0` ctl_refresh (the epoch snapshot that merges
  every arena into the global stats), `FUN_1427b8980` ctl_arena_index (the
  `MALLCTL_ARENAS_ALL`/`DESTROYED`/current dispatch).
- **The stats tier** (229, chunks 1881–1882): the writer kit (the vsnprintf-with-callback
  emit, the JSON/text state machine, the column formatters), the four print masters —
  `FUN_1427a3ae0` (the config/opt/arenas catalogue, 44,563 B), `FUN_1427a66f0`
  (stats_print main, merged/destroyed/per-arena), `FUN_1427a1390` (stats_arena),
  `FUN_14279db60`/`FUN_1427a0530`/`FUN_14279f800` (bins/large/extents) — the mutex-stats
  readers with the /1e9 rate magic `0x12e0be826d694b2f`, and the
  `je_malloc_stats_print` entry point `FUN_1427a63a0` with the `J/a/b/d/e/g/l/m/x`
  option parser.
- **The hook module** (229): the 6-row install/invoke/remove table at `0x144280600` —
  the `hook_alloc`/`hook_dalloc` expansion points.
- **What is *not* live on Windows**: the background thread —
  `FUN_1427acea0` refuses it ("option background_thread currently supports pthread
  only"); the option parses but the feature is compiled out.

## Why it matters

The image now carries three allocator families (mimalloc at pass 209, the MSVC CRT heap,
and this jemalloc), and the pass-155 engine band already reads je-malloc *metrics*
(`FUN_141cd91c0`), so the metrics' source is this embed. Which family serves which
subsystem at runtime is still open (the three alloc fronts' call-site census is a
far-band task; see `SYNTHESIS.md` ledger 120/121).
*(Still open 2026-12-22 thread audit: partly answered — pass 236 proved the Wwise runtime carries its own dlmalloc-shaped allocator (the SoundEngine's heap) and ledger 122 counts four families; the mimalloc/jemalloc/CRT call-site census was never run to 276)*
