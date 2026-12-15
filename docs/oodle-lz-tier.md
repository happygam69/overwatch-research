# The embedded Oodle (OO2) LZ compression tier

The Oodle (OO2) LZ tier is the decompression/compression library that closes the
third-party stratum of the client. It was opened at pass 224 as a T-NEW thread, read
across passes 224–228, and closed **whole** at pass 228. Its `.text` range is
`0x1427043e0`–`0x14277af60` (chunks 1848–1874), sitting directly above the MSVC UCRT
belt it ships beside (the UCRT belt is `0x1426c5620`–`0x142704387`; the pass-224
record opens the Oodle tier at `0x1427043e0`). (The pass-227 record's end address `0x14276e2c0` was corrected at
pass 228 — see `SYNTHESIS.md` ledger 119: what followed was the TANS/arrays tail, more
Oodle, not the next vendor belt.)

What it is: Epic's **oodle2 core** — the same code family that ships inside Fortnite
and Unreal-based titles — embedded as compiled `.cpp` bodies from a build tree rooted
at `v:\devel\projects\oodle2\core\`. The error strings, assert paths, and profiler
labels all carry that prefix, which is what identifies it beyond inference.

## What it does

Oodle is a general LZ+entropy compressor family. The client embeds the full
compress/decompress stack:

- `OodleLZ_Compress` `FUN_142705bc0` and `OodleLZ_Decompress` `FUN_142706560` —
  the public entry points (pass 224).
- A codec-vtable factory `FUN_14270ec80` that maps codec ids 0..0xd to the codec
  kernels: **Kraken, Mermaid, Leviathan, Selkie, Hydra**, plus the legacy
  LZHLW/LZBLW/LZHW/LZNA (pass 224).
- The optimal-parse kernels for the modern codecs — `kraken_chunk_optimal`
  `FUN_142710000` and `leviathan_chunk_optimal` `FUN_1427228e0` were the two
  largest bodies of pass 225 — and the chunk-type transform grammar with six
  modes 0–5 (pass 225, decode vtables `PTR_FUN_1434b6dc0`/`PTR_FUN_1434bb610`).
- The "quantum" sub-codec tier: the multiarray decoder `FUN_14275b520`, the
  interval-array graders `FUN_14275cd80`/`FUN_14275d400`, and the entropy-set DP
  encoder `FUN_14275e9c0` (10,644 B binary, the largest genuine body of the
  tier tail) — the entropy coding that the modern codecs sit on (pass 227).
- The decode-parse families: 13 newlzhc variants `FUN_142761360..142768b40`
  (1/4/8/16-lane, delta and raw variants of one token grammar over
  `newlzhc_decode_parse_inner/outer.inl`) and the newlzf escape-packet decode
  trio `FUN_14276a2e0/76b8a0/76cba0` (pass 227).
- The offsets side: a bitstream codec pair — decoder `FUN_142754ee0` with its
  two 63-bit MSB-first accumulators and excess stream, encoders
  `FUN_142756580/756960/757120` — plus the 3-bit-lane and 5-bit-lane
  quantized-offset decoders `FUN_1427557e0/5f40/6340` and the FUZZ-side
  quantizer/splitter pair `FUN_1427692a0/769d20` (passes 226–227).
- Legacy codecs: the newLZF codec whole (encoder kernel factory
  `FUN_142732e20`, chunk-loop decoder `FUN_142732880`, optimal parse
  `FUN_14273a500`, emit trio `FUN_14273dc60/73dde0/73d020`, pass 226), the
  LZB codec whole (decoder `FUN_1427401a0` 14,563 B, `Encode_LZB_Chunker`
  `FUN_142744040`, and the three named NoSlide matchers — `lzb_fast.inl`,
  `lzb_fast_normal.inl`, `lzb_vfast.inl`, pass 226).

## The TANS/arrays tail (pass 228)

The tier's last stretch, `0x14276f780`–`0x14277af60`, is the **TANS**
(table-asymmetric-numeral-systems) codec family plus the arrays codecs it shares
tables with — `newlz_arrays_tans.cpp`, `newlz_tans.cpp`, and the TANS arm of
`newlz_arrays_huff.cpp`:

- `oo2::normalize_counts_v6` `FUN_14276fc20` (`rrcompressutil.cpp:0xda`) — the count
  normalizer every TANS/huffman table build goes through, with its two float-heap
  modes and the 0x20-entry `UNK_1434bb920/9a0` tables.
- The TANS header pair: reader `FUN_142779b00` (the `newlz_tans.cpp:0x318–0x4ba`
  error set, the Elias-gamma reads `FUN_1427785c0`, the state-range decode
  `FUN_142777d40`) and emitter `FUN_142779400`.
- The TANS decode-table build `FUN_142778c40` and its huffman sibling
  `FUN_142779000` (the 4-column slot fill); the symbol decode loop
  `FUN_1427748e0`; the 3-lane huffman decoder `FUN_1427729e0`.
- The 3-stream interleaved rANS **encoder** `FUN_142770720` (two 63-bit MSB-first
  accumulators, one stream written forward, the middle stream backward with
  byte-reversal), the encoder trial master `FUN_142772f40` (its 10-arm jumptable at
  `&UNK_142774400` is unrecovered by the decompiler but `.pdata`-covered), and the
  arrays-tans encoder body `FUN_142772120` with its five bit-writers
  `FUN_142778780/890/900/a20/b00`.
- The 16-lane SIMD decode kernel `FUN_14277ac80` and the 16-lane quantized-offset
  decoders `FUN_142775fc0`/`FUN_1427764a0` (the latter a 38,286-B decompiler
  unrolling artefact over a 1,369-B binary body).
- The sub/lamsub array codec pair `FUN_142774e60/142775640` and the off24
  quantized-offset array decoder `FUN_14276f780` (`newlzf_sse4.cpp`).
- The entropy-set management: the cost trio `FUN_142777170/1f0/280`, the lazy-merge
  DP engine `FUN_1427773e0` (over
  `oo2::vector_storage_a<oo2::lazy_merge_candidate>`), the repack wrapper
  `FUN_142777be0`, and the empty-set sweep `FUN_142777c60` — the forward helpers
  the pass-227 record named, all landed here.

## The match-finder families

Five distinct match-finder families are now mapped, which is the interesting
structure of the tier:

1. **CTMF** (context-table match finders) — a 7-member template family
   (`CTMF2<ushort,4,0,4>`, `CTMF2<uint,4,8,8>`, `CTMF<ushort,1,0,4>`,
   `CTMF<ushort,0,0,4>`, `CTMF<uint,4,8,4>` read at 226, plus the `<1,0,4>`/
   `<2,8,4>`/`<2,0,4>`/`<0,0,4>` preloaders at 225) with the two hash-rotate
   constants `-0x30e44323485a9b9d` and `-0x485a9b9d00000000` that appear in
   every member.
2. **LRM** (long-range matcher) — the 8-level cascade from
   `longrangematcher.cpp` with its `0x2c2c57ed` polynomial and `0x24d264a7`
   bloom filter, plus the SIMD parse driver `FUN_14274eca0` (pass 226).
3. **SuffixTrie2** — the trie-based finder from `suffixtrie.cpp` (pass 227):
   a 0x920-byte object with a four-ring slot allocator (ring cookies
   `0x1995`/`0xcca`/`0xff`/`0x248` over `0x28`/`0x50`/`0x400`/`0x1c0`-stride
   slots), the 3,646-B parse core `FUN_1427588a0` with its 1/2/4/8-lane child
   walk, and the `SuffixTrie_CreateMatchFinder` export — the dictionary
   matcher for the largest windows.
4. The three named **LZB NoSlide matchers** with the third Oodle hash family
   (`-0x61c8864f`/`0x5bd1e995`/`0x78dde6c4`, pass 226).
5. **rrHuffman** — not a match finder but the entropy counterpart: the
   build chain `FUN_14274c000` → package-merge `FUN_14274cac0/74c580`,
   canonical assign `FUN_14274cee0`, radix sort `FUN_14274d300` (pass 226).

## The runtime furniture

The tier ships its own support belt: an internal printf/dtoa
(`FUN_142746060..142747060`, distinct from the UCRT printf), a cpuid feature
writer `FUN_142748bc0` that builds the `DAT_14422a990` config word (the FUZZ
bit `& 8` and all the SIMD gates read from it), a job system (`oodlejob.h` —
the `OodleJob` dtor trio, the parallel sub-job compress driver
`FUN_142751860` with its thread runner), an arena allocator
(`rrarenaallocator.h`/`rrScopeArenaAlloc`), and the vector kit
(`rrvector.h`/`rrvector_a.h` makefit/needmakefit pairs).

The `0x143AC6C38` pointer that the vtable census flagged as a look-ahead band
across passes 226–227 resolves to the OodleJob wait/join function pointer —
called inside the parallel compress drivers — not a class vtable; the census
shows 0 constructor sites and 0 paired destructors for it, which is what closed
the question.

## Evidence and confidence

The identity claim (oodle2 core, the codec names, the file paths) is
**evidence**: the assert/error strings name `v:\devel\projects\oodle2\core\`
files throughout (`newlz_arrays.cpp`, `newlz_vtable.cpp`,
`newlz_multiarrays.cpp`, `newlz_offsets.cpp`, `newlzf_escape_packet.inl`,
`newlzhc_decode_parse_inner.inl`, `newlzf_decode_parse_outer.inl`,
`suffixtrie.cpp`, `oodlejob.h`, `rrarenaallocator.h`, `rrvector.h`), and the
profiler label belt (`_DAT_14422a900` — "CreateMatchFinder",
"DeleteMatchFinder", "mf_SimpleBlock", "newlz_compress_vts",
"ST2_LRMJob", "Encode_LZB_Chunker") carries the source names. The one open
identity question is the 128-bit SIMD checksum `FUN_14274d9a0`
(`0xdeadbeef` seed, `0x5768b525` init, rotate set 4/6/8/16/19 with a
47/11/25/16/4 final mix): it matches no family we could verify in-corpus and
stays a labelled inference until a debug print names it.

The records: pass 224 (`ranges/0x1426e932c-0x14270fa20.md` — the tier opens),
225 (the kernel band), 226 (`ranges/0x142731b60-0x142750020.md` — the
emit/codec belt and the mode-name table), 227 (`ranges/0x142750730-0x14276e2c0.md` — the finisher/quantum tail), and 228
(`ranges/0x14276f780-0x142793a20.md` — the TANS/arrays tail that actually closes
the tier, plus the boundary correction).
