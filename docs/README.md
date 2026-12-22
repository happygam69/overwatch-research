# Findings

This folder is the reader-facing account of what the Overwatch `.text` sweep has found.
It exists because the working files are not written for newcomers: `CODE_MAP.md` is a
300-line index and the pass records under `ranges/` are dense evidence logs, both built to
carry read state from one pass to the next.

These pages are different. They are plain prose, they state conclusions first, they give
the addresses where the conclusion is visible, and they point into the records for the
evidence. They have no line budget because they are not part of the pass loop.

## Read this way

1. [`registry-machine.md`](registry-machine.md) — the startup type/object registry
   (`0x1400fbcb0`–`0x14054ea50`), the first half of the client that was read.
2. [`engine-runtime.md`](engine-runtime.md) — the engine and runtime below the UI
   (`0x14054fea0` onward): app composition, services, containers, match receive, gameplay,
   replay, store, live-ops, and the common idioms that tie them together.
3. [`ui-windows.md`](ui-windows.md) — the UI window engine, the typed row model, the
   screen builder belt, the settings/menu/BattlePass/social screens.
4. [`hero-tier.md`](hero-tier.md) — the hero entity, abilities, stats, hero records,
   hero-select, and team assembly.
5. [`provider-belt.md`](provider-belt.md) — the HUD/UI data-provider belt
   (`0x140ac1e70`–`0x140b478f0`, passes 60–63): the ~560-provider binding layer, its
   services and emit masters, the refresh cascade, and the overhead-UI row engine.
6. [`recorder-tier.md`](recorder-tier.md) — the killcam/highlight video recorder
   control tier (`0x140b47d80`+, pass 64): create/poll/finalize, the job wrapper, the
   playlist arms, and the playback hook; the encoder device band is the open tail.
   *(Closed 2026-12-22 thread audit: T64-1 — the encoder-band vtable is resolved: front = the allocator/dtor belt ({FUN_140548d00, FUN_140591300-330} repeating), +0x88..+0xb0 arms → FUN_1405959b0/14055dfe0/140595990/1405952f0/140595e90/14053a420 (0x14055dfe0/0x140595990 func_0x class — permanent undumped); crossref 142f840f8 = 4 chunks/5 functions/5 hits; the encode/mux verdicts stand as labelled inferences, not an open thread)*
7. [`auth-tier.md`](auth-tier.md) — the Battle.net authentication tower
   (`0x140bc86f0`–`0x140bda720`, pass 67): one 0x768-byte object with a **33-state**
   machine, the per-state timeout table, the web session (headers, cookie, JSON DOM,
   nine parsers), the 8-request HTTP cap, and the LogonComplete error ladder; plus the
   client view/render belt that sits in front of it.
8. [`entity-view-runtime.md`](entity-view-runtime.md) — the entity-view tier
   (`0x140c70370`–`0x140cc20c0`, passes 72–74): the 0x1b70-byte per-entity view
   object, the bit-exact 0x124-B record schema with its width ladders, the 13-slot ×
   6-op modifier machine, the pose rings and interpolator, and the two-sided entity
   fingerprint checksum.
9. [`widget-attach-engine.md`](widget-attach-engine.md) — the widget attach/emit
   engine and the animation blend family (`0x140e61700`–`0x140e87ba0`, pass 88):
   the 0x460-byte attach object with its 0x48-byte descriptor and slot-id
   registry, the nine-slot sub-node attach, the update master, the
   target-selection emit master behind the pass-87 giants, the three-instance
   blend/easing template family, and the keyframe-curve evaluator.
10. [`overhead-markers.md`](overhead-markers.md) — the in-world marker tier
   (`0x140e87e60`–`0x140ed42c0`, passes 89–90): the 45+ marker widget classes with the
   pointer-fold identity check, the five parallel row arrays (0x14a0/0x13c0/0x29b0/0x50/
   0x20) and their grow/append/search lifecycle, the three emit masters that drive the
   pass-88 blend engines, the cubic+quartic solver belt behind them, the client object
   reached through the ledger-36 chain, and the visibility master with its four decoded
   XOR-8 rejection reasons.
11. [`animation-runtime.md`](animation-runtime.md) — the animation runtime tier
   (`0x141b1e2d0`–`0x141bafdc0`, passes 147–150, **closed** at pass 150): the
   model/asset content belt, the anim cvar and skeleton config, the FourCC
   model-chunk loaders and serialiser, the four controller instantiations of
   one pose pipeline, the three small virtual machines (28-opcode keyframe
   event VM, 15-op SIMD pose kernel, 24-condition layer-object VM), the
   guid-tagged doc grammars with FNV dirty-tracking, and the anti-tamper-gated
   async-install heads.

12. [`imgui-plot-tier.md`](imgui-plot-tier.md) — the embedded Dear ImGui / ImPlot
    tier (`0x141c91a60`–`0x141ce19e0`, passes 155–157; the ImGui core closed at 156 and the Tables tail at 157):
    the frame loop, the widget API with `InputTextEx`, the `ImDrawList`
    tessellation core, the embedded ProggyClean.ttf + vendored stb_truetype,
    and the ImPlot colormap registry that opens the plot tier.

13. [`primdraw-tier.md`](primdraw-tier.md) — the PrimDraw / uber-shader
    debug-draw tier (`0x141e2d260`–`0x141e40c10`, pass 166, **closed**):
    the 'UBER_SHADER_DEBUG_SHAPE' technique and its sibling at slot
    `0xe1000000000000c`, the thirteen-step procedural shape library (box,
    sphere, dome, capsule, octahedron, 128-segment rings), the per-type
    'PrimDraw Instance'/'PrimDraw Inst VB' instance rings with their
    sort/upload/draw cycle, the three duplicated stereo-aware draw masters
    with frustum culling, the material-key binding table, the MSAA/resource
    band, and the camera family that feeds it all.

14. [`enlighten-upscaler-runtime.md`](enlighten-upscaler-runtime.md) — the
    Enlighten radiosity and temporal-upscaler tier (opened at pass 162,
    **closed** at pass 170, `0x141ec1870`–`0x141eec250`): the 'CPU Update
    Manager' solve worker and its 'SHProxyVolume' named material, the
    influence-grid query, the versioned core-data format with its
    'LAMP'/'LPRO'/'LSVL' blocks and half-float/nibble-codec SH
    coefficients, the probe-atlas packer and SH transfer builder, the
    embedded Dear ImGui debug visualisation (pool row 'ImGuiShader') with
    its own DX11 state machine, the twenty-query statistics one-shot, and
    the two upscaler layers — the in-house seven-pipeline compute upscaler
    with its 26-entry RT mip table, and the four vendor APIs (NVIDIA NGX
    DLSS, Streamline SL, Intel XeSS, AMD FSR) behind cvar ids 3/6/4/7.
    The **vendor solve core** (a second, separately compiled Enlighten
    instance — the `enlightensdk-3.10.r.0_blizzard` tree) is also on this
    page: opened at pass 247 after the Atmos plugin, **closed whole at pass
    251** (`0x142aae5f0`–`0x142b1a5e0`) — the GEIW/GEOSC/GESH/GESG/GERD/GEVS
    datablock grammar, the SH solver twins, the named task family, the hlrt
    object model and update pipeline, and the GeoCore/GeoBase root band
    (the GeoCore heap pair, the IFF/GeoVariant/GeoRGBXTexture serialisation
    kit, the RB-tree kit, the two avalanche hash families).

15. [`mediaplayer-tier.md`](mediaplayer-tier.md) — the teMoviePlayer
    media/codec tier and the model-instance draw belt (opened at pass 171,
    **closed** at pass 172, `0x141f15320`–`0x141f43ab0`): the `0x144`
    stream-checksum gate with its CRC64 `0x14328d4b0` table and the
    anti-tamper ladder that wraps it, the media-open master with its 200-OK
    test and 48-kHz stereo split, the per-eye camera-lerp tables, the
    0xb8-B tier-registry boot, the four-lambda SIMD skinning master, the
    22,642-B AVX row-copy with its CPU dispatch, the
    `render.OcclusionQueryMinDist` cvar pair, and the range-max pose/skin
    gather master `FUN_141f43ab0`.

16. [`runtime-libraries-tier.md`](runtime-libraries-tier.md) — the embedded
    third-party runtime-library stratum, through the whole TACT/CASC stack
    (`0x142454060`–`0x142521b30`, passes 208–212; the decompression belt opened
    at pass 208, **zstd and mimalloc identified at pass 209**, the storage
    engine closed at 211, the compaction/key-state tier closed at 212):
    the multi-member frame scheduler and
    4-case codec dispatch with the XXH64/FSE/HUF evidence set, the zstd
    streaming decompressor and its dictionary-table tags, the mimalloc
    segment/page/block layout with its option table and stats dump, the
    engine logging facade with the NOISE..FATAL level enum, and the
    TACT/CASC content client's file-IO host, async queues, 'EN' encoding
    files, and repair/download state machines.

17. [`stu-schema-runtime.md`](stu-schema-runtime.md) — the STU /
    structured-data runtime (thread T95-5, open since pass 95, **closed at
    pass 192**, `0x1421bc040`–`0x1421e8f90`): the type-descriptor registry
    with its `'RAPS'` headers and six per-scope fxhash singletons, the two
    STU stores and the registration master `FUN_1421c27f0` 19,981 B, the
    immutable-STU creators with their `&DAT_14328d4b0` S-box handle pack, the
    `teStructuredDataSerializer` ser/deser pair over the bit-stream, the
    `'DUTS'` document load / `Save_InitMemStream` save with its id
    obfuscation and pointer-fixup pass, the game-wide field get/set API
    through `FUN_1422544f0`, the named fields `"mythic_skin_guid"` and
    `"CompilerIDFilter"`, and the 0x3068-B entity/session runtime with its
    generational handles and 13-entry component chain.

18. [`sqlite-belt.md`](sqlite-belt.md) — the embedded SQLite amalgamation
    3.45.2 whole (`0x14252b230`–`0x142620146`, passes 213–219, **closed at
    pass 219**): the version/magic evidence set, the seven-pass layout from
    `sqlite3_open` and the os_win VFS through the VDBE interpreter and the
    lemon parser to the upsert/where/unicode tail, the FTS3/FTS5/RTREE/
    GEOPOLY/JSON1 extension set, the missing `sqlite3_complete` (never
    linked), the open client-consumer question, and the **second LZ4 copy**
    found at the belt's upper edge.
19. [`oodle-lz-tier.md`](oodle-lz-tier.md) — the embedded Oodle (OO2) LZ
    compression tier whole (`0x1427043e0`–`0x14277af60`, passes 224–228,
    **closed at pass 228**; the pass-227 end address was corrected at 228 —
    ledger 119): the public compress/decompress entry points and
    the codec-vtable factory (Kraken/Mermaid/Leviathan/Selkie/Hydra + the
    legacy codecs), the optimal-parse kernels and the six-mode chunk-type
    transform grammar, the quantum sub-codec tier (multiarray decoder,
    interval graders, the entropy-set DP encoder), the 13-variant newlzhc
    decode-parse family and the newlzf escape-packet decode trio, the
    offsets/quantized-offset codec pair, and the five match-finder families
    (7-member CTMF templates, the LRM cascade, the SuffixTrie2 trie, the LZB
    NoSlide matchers) with the rrHuffman build chain beside them.
20. [`controller-input-tier.md`](controller-input-tier.md) — the Sony
    DualShock 4 / DualSense controller HID SDK whole
    (`0x14277bf90`–`0x142789060`, pass 228): the ten 0x2c58-byte device-state
    rows, the 0x40-slot input ring, the three-thread I/O model (hotplug
    watcher, output pump, per-pad readers), the DS4/DualSense/dongle report
    grammars, the lightbar/rumble/adaptive-trigger output grammar, and the
    IMU calibration and quaternion-fusion tail — the `scePad*`-shaped layer
    between the pass-158 XInput belt and the game's input tier.
22. [`jemalloc-tier.md`](jemalloc-tier.md) — the embedded **jemalloc 5.2.0**
    allocator whole (`0x1427892b0`–`0x1427b9ee0`, passes 228–229; the version
    string is the ctl node `FUN_1427ad1a0`): the TSD/arena-chooser front, the
    mutex kit + the hashed extent mutex pool, the extent subsystem with the
    rtree leaf encoding, the extents size-class trees/bitmap/LRU, the base
    allocator with metadata THP, the Win32 pages layer, the arena
    bins/slab/tcache/decay machinery, the whole CTL (mallctl) registry +
    core, the stats writer + the four print masters, and the hook module —
    one of the image's three allocator families (mimalloc, CRT, jemalloc).
23. [`libvpx-codec-tier.md`](libvpx-codec-tier.md) — the embedded libvpx
    VP8+VP9 codec belt whole (`0x142b1a900`–`0x142c08dc0`, passes 251–259,
    **closed at pass 259** — the read's longest vendor belt by span): the
    config validators that quote the libvpx string catalogue verbatim, the
    VP9 decoder whole, both encoders and both decoders of the fused build,
    the transform/DSP/loop-filter tiers, the VP8 RD/token/bitstream tier
    with the `0x1435e03f0` zigzag-quant pair table and the `0x142c0xxxx`
    bool-writer band, the belt's own heap gate + rtcd dispatch table +
    error raise, and the boundary hand-off to the AMD AGS/ADL SDK.
24. [`vendor-extension-tier.md`](vendor-extension-tier.md) — the GPU
    vendor-extension tier whole (`0x142c08fc0`–`0x142c10d70`, passes
    259–260, **closed at pass 260**): the AMD AGS/ADL SDK (the 35-name
    `ADL2_*` resolver over `atiadlxx.dll`, `agsInitialize` 18.3.0, the
    19-entry `agsDriverExtensionsDX11_*` family + 7 DX12 wrappers, the
    `AmdDxExtCreate11` capability grid, the 0x624-stride adapter sort,
    the D3DKMT display/connector-type tail, `agsSetDisplayMode`) and the
    Intel INTC driver-extension loader (the ~80 `_INTC_*` export table
    from `igdext64.dll`, the `INTC_ALT_DRIVER_EXTENSIONS_PATH` env var,
    the cfgmgr32 `VEN_/DEV_` driver-store search) — the vendor
    query/extension layer between the codec belts and the read's second
    libcurl instance, which opens at `0x142c10d70`.
25. [`row-container-tier.md`](row-container-tier.md) — the row/vector
26. [`domino-physics-engine.md`](domino-physics-engine.md) — the **Domino** 3D physics engine (**closed whole at pass 267**, `0x142cadf60`–`0x142d256xx`, passes 263–267): **named at pass 265** by its own plaintext `dmHullBuilder` warnings + the `PreDominoUpdate/DominoStep/…` phase names, the cloth/soft-body solver closed whole at pass 265 (XPBD quartet kernels, 79,815-B commit master), the convex-decomposition `dmHullBuilder` whole (265), the constrained-Delaunay tier closed whole at pass 266 (the 69,215-B dual-arm edge-event solver + its driver), the 9-type joint census closed at 266 (plus a tenth two-anchor family), the ragdoll solver whole (264) with its pose consumers read (266), the jointed-chain instance subsystem completed (266), the six-body manifold/clip belt closed 6/6 at 267 (the 22,935-B trimesh-vs-trimesh front), the character-controller sweep front read at 267, and the game-side link to the pass-150 animation runtime through the Domino foot-IK cvar rows.
27. [`customgame-docs-tier.md`](customgame-docs-tier.md) — the schema-doc engine + the Contentful headless-CMS/rank-stat client + the `CustomGame.pb.cc` generated-protobuf tier (**closed whole at pass 268**, `0x142d25790`–`0x142d5a1b0`, passes 267–268): the declarative settings-document engine (kind tags 1/2/3/0xf, FNV-1a-32 member names, the 4-bit-mask backtracking assigner + fixpoint propagator, JSON DOM validation), the Contentful Delivery API client (`'/v3/content_types/%s/entries'`, the MongoDB-style `'$and'`/`'$or'` filter builder, `'api_key'`/`'access_token'`), the competitive-rank service (the rank member namespace, the 0x68-row leaderboard introsort, the Crockford-base32 share-code encoder), and the 2.6.1 protobuf tier pinned by 25 `'D:\Madness\production\Worker\2_25_0_1\game\Core\Utilities\Protobuf\CustomGame.pb.cc'` CHECK strings (24 generated vtables, the 19-ctor arena pool, the 18-field settings parser `FUN_142d4f660` 26,916 B, the `mutable_` accessor band, the descriptor-pool master `FUN_142d58960` + the `'game/Core/Utilities/Protobuf/CustomGame.proto'` registration, the shutdown walker, and both serializer bands read at pass 268).
28. [`row-object-library.md`](row-object-library.md) — the kind-id row-object library (**open**; `0x142d5a1b0`+ from pass 268): a pool-hosted polymorphic row-object system with sixteen kind-id families read so far (~250 ushort type ids like `0x5460`–`0x5489`, `0xac44`–`0xac58`, `0x9f60`–`0x9f6e`), each a per-family object pool + a kind dispatcher (new-by-id) + a copy dispatcher (clone-from-source) + per-kind clone masters, over a vtable band of ~290 tables (`PTR_FUN_1435f2770..53a0`) and 0x10–0x1b8-stride row containers — the runtime object half of the CustomGame settings feature.
29. [`markup-cmark-tier.md`](markup-cmark-tier.md) — the embedded **cmark** CommonMark engine + its Unicode and drawing bed (**closed whole at pass 272**, `0x142e14f50`–`0x142e2c020`, passes 271–272; **named at pass 272** by its `[cmark]` abort strings and its complete API surface): the strbuf/reference-map/parser core, the 131,105-B embedded-utf8proc case-fold giant, the inlines parser with its scanner offcut band, the HTML renderer half read at 271 — plus the pass-272 neighbours: the mapbox **earcut** triangulator + vector-path tessellator (`"earcut Node pool"`, bezier flattening, miter strokes), the 512-entry DXGI-shaped texture-format registry, the PNG-screenshot pipeline (zlib + serpentine dithering), the Enlighten `EEDC` container loader (open), and the AWS S3 client configuration (open).
    container instantiation tier whole (`0x142c3ce20`–`0x142ca1bc0`,
    passes 261–262, **closure confirmed at pass 263**): the ~1,000-body
    compiled `std::vector` operator surface for the game's own row
    classes — the one three-branch reserve/resize/assign law with the
    1.5× growth rule, the 3-qword `[begin, size, cap|sign]` header,
    the GUID re-poison steal paths, the deep-equality cascade, and the
    POD-resize primitives — the operator-surface completion of the
    generated-code era, ending at `FUN_142ca1bc0`.


## Evidence and confidence

- **Evidence** means visible in the decompiled text or measured by a repo script.
- **Inference** means a shape-based reading of the evidence. Inferences are labelled and
  should not be used as premises without checking the cited record.
- The per-pass records are the evidence base. Every page links the records that support
  its statements. `CODE_MAP.md` is the cumulative index; `state.json` is the machine
  ledger behind every cumulative number. The corrections ledger in `SYNTHESIS.md`
  supersedes prose in older records when they disagree (same milestone-only contract as
  these pages).
- Pass records quote `scripts/pass_measure.py` output or its `--json` digest. Do not
  re-type those blocks. If a number is needed, quote the record or `state.json`.

## Scope of this snapshot

These pages were generated after pass 43, which ends at `0x140874660` in chunk `0402`
(chunks `0000`–`0402` inclusive — 403 chunk indices, `0000`–`013` of them read as
pass 1 pre-protocol — 23,415 functions, 6,486,312 B of declared `size=`, or 15.13 % of
`.text`); [`provider-belt.md`](provider-belt.md) was added at pass 63, which ends at
`0x140b478f0` in chunk `0579` (30,327 functions, 25.32 %); [`recorder-tier.md`](recorder-tier.md)
was added at pass 64, which ends at `0x140b7aa80` in chunk `0587` (31,024 functions,
25.91 %). [`entity-view-runtime.md`](entity-view-runtime.md) was added at pass 74, which
ends at `0x140cc20c0` in chunk `0667` (33,838 functions, 28.25 %).
[`animation-runtime.md`](animation-runtime.md) was added at pass 150, which
ends at `0x141bb67d0` in chunk `1269` (74,371 functions, 23,984,371 B of
declared `size=`, 55.95 % of `.text`).
[`widget-attach-engine.md`](widget-attach-engine.md) was added at pass 88, which
ends at `0x140e87ba0` in chunk `0781` (37,373 functions, 27.8 % of `.text` by
declared `size=`). [`enlighten-upscaler-runtime.md`](enlighten-upscaler-runtime.md)
was added at pass 170, which ends at `0x141eec250` in chunk `1429` (1,430 chunk
indices, 80,443 functions, 26,947,547 B of declared `size=`, 62.87 % of `.text`).
[`mediaplayer-tier.md`](mediaplayer-tier.md) was added at pass 172, which ends at
`0x141f43ab0` in chunk `1445` (1,446 chunk indices, 81,112 functions,
27,288,812 B of declared `size=`, 63.66 % of `.text`).
[`stu-schema-runtime.md`](stu-schema-runtime.md) was added at pass 192, which ends at
`0x1421e8f90` in chunk `1602` (1,603 chunk indices, 86,567 functions,
29,742,550 B of declared `size=`, 69.39 % of `.text`).
[`runtime-libraries-tier.md`](runtime-libraries-tier.md) was added at pass 209, which
ends at `0x1424a1630` in chunk `1736` (1,737 chunk indices, 93,714 functions,
32,366,871 B of declared `size=`, 75.51 % of `.text`).
[`oodle-lz-tier.md`](oodle-lz-tier.md) was added at pass 227, which ends at
`0x14276e2c0` in chunk `1871` (1,872 chunk indices, 100,087 functions,
35,153,688 B of declared `size=`, 82.01 % of `.text`).
[`controller-input-tier.md`](controller-input-tier.md) was added at pass 228,
which ends at `0x142793a20` in chunk `1879` (1,880 chunk indices, 100,338
functions, 35,290,787 B of declared `size=`, 82.33 % of `.text`); the same
pass corrected the Oodle tier's end to `0x14277af60` (ledger 119).
[`jemalloc-tier.md`](jemalloc-tier.md) was added at pass 229, which ends at
`0x1427c28b0` in chunk `1887` (1,888 chunk indices, 100,877 functions,
35,471,175 B of declared `size=`, 82.75 % of `.text`); the same pass opened
the embedded FreeType font library at `0x1427b9fc0` (pass-230 scope).
[`wwise-audio-tier.md`](wwise-audio-tier.md) was added at pass 234, which ends at
`0x1428978e0` in chunk `1927` (1,928 chunk indices, 102,892 functions,
36,286,258 B of declared `size=`); the same pass closed the Wwise 2022.1 SoundEngine
plugin FX tier whole and opened the SoundEngine core and its allocator.
The engine-runtime stratum is still open; the registry machine, the
STU/schema runtime, the Oodle LZ tier, the controller input tier, the
jemalloc allocator tier, the Wwise plugin FX tier, and the libvpx codec
belt are closed.
*(Closed 2026-12-22 thread audit: the stratum closed — the read completed at pass 276; .text 0x140001000–0x142f2c360, 2,228/2,228 chunks, 119,757/119,757 functions — CODE_MAP.md §B)*
[`libvpx-codec-tier.md`](libvpx-codec-tier.md) was added at pass 259, which ends at
`0x142c0c4a0` in chunk `2095` (2,096 chunk indices, 111,530 functions,
39,721,698 B of declared `size=`); the same pass closed the libvpx belt whole at
`0x142c08dc0` and opened the AMD AGS/ADL vendor tier at `0x142c08fc0`.
[`vendor-extension-tier.md`](vendor-extension-tier.md) was added at pass 260,
which ends at `0x142c3cbf0` in chunk `2103` (2,104 chunk indices, 112,254
functions, 39,897,707 B of declared `size=`); the same pass closed the
vendor-extension tier whole at `0x142c10d70` and opened the read's second
libcurl instance there (easy/multi handles, cookies, DNS, HTTP, schannel
SSPI TLS, SOCKS — belt open, ahead of the cursor).
*(Closed 2026-12-22 thread audit: resolved at pass 261 — the libcurl #2 surface ends at 260's FUN_142c3c8f0; from 0x142c3ce20 on it is the STU row-container library — "no curl string, CURLOPT ladder, or SSPI call" in the 696 entries — ranges/0x142c3ce20-0x142c72410.md)*

[`domino-physics-engine.md`](domino-physics-engine.md) was added at pass 265, which ends at
`0x142d042b0` in chunk `2140` (2,141 chunk indices, 114,274 functions,
40,642,243 B of declared `size=`); the same pass closed the cloth solver whole,
named the "dm" engine "Domino" from its own warnings, and read the Delaunay tier
and the dmHullBuilder whole in-range. The engine remains open ahead of the cursor.
*(Closed 2026-12-22 thread audit: the Domino tier closed at pass 267 — "the Domino tier ENDS (manifold body #6 + the sweep front read; T-NEW-266a closes)" — ranges/0x142d23be0-0x142d50300.md)*

## When these pages are updated

This is not a per-pass file. It is updated at **milestone passes**:

- when a named subsystem closes (for example, the registry machine at pass 27);
- when a named tier ends (for example, the UI-window engine at pass 38, or the
  settings/menu/social tier at pass 43);
- or when the user asks for a findings update.

At a milestone, fold the new conclusions into the relevant page, add a new page when a
subsystem has no home, and leave the pass narrative in `ranges/`. Do not copy measure
blocks, and do not recompute totals by hand. `PROTOCOL.md` carries the same rule.

Pages may be long. That is deliberate: this is the place where a reader can learn the
system without reconstructing it from abbreviation-heavy records.
- [`wwise-audio-tier.md`](wwise-audio-tier.md) — the embedded Audiokinetic Wwise 2022.1
  SoundEngine: the plugin FX tier (closed whole over passes 232–234 — ten FX families plus
  the mixed-radix FFT/convolution framework), the Wwise-private allocator, and the
  event/music/RTPC core with its curve engine and music-queue transition executor.
- `cumulative-synthesis.md` — long-form per-tier reading map (moved from SYNTHESIS.md at the 2026-12-02 slimming).
- [`zstd2-tier.md`](zstd2-tier.md) — the second embedded zstd instance, the
  full compressor-side library (`0x142e6b9b0`–`0x142ebae20`, closed whole over
  passes 273–275): the frame/entropy front, the mls kernel grid with the six
  hash primes, the complete 27-head strategy grid, the btopt/btultra price DP,
  LDM and the serializers; identified by constants, by the corpus-named
  `ZSTD_count_2segments`, and by structure.

- [`bnl-browser-tier.md`](bnl-browser-tier.md) — the BNL_Browser/BNL_Scene
  out-of-process browser tier (`0x142ec3ba0`–`0x142efb550`, closed whole over
  passes 275–276, **the read's final named tier**): the client marshalling belt
  and `{fn,ctx,dtor}` task queue, the 0x20-row JSON wire grammar, the two
  `"type"`-id dispatchers, the BlizzardBrowser.exe service launch with its
  CefClient-grammar command line, the watchdog state machine with exponential
  backoff, the SDDL-mutex Shmem IPC kernel with its pid-block allocator, and the
  frame-shmem/IME tier; closing with the second CRT tail (memcpy as the
  corpus's most-referenced function) and the atexit teardown registrar belt
  that ends the binary.
