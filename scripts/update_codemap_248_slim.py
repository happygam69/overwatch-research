#!/usr/bin/env python3
"""update_codemap_248_slim.py — second slimming pass: the conventions rows 111-119,
the reading-rule details, and the section B/C rolls down to gist form.

Every address, name, ledger id and record/docs pointer is kept; narrative
clauses move to the named records (the map's own law). Line count <= 150,
target <= 45 KB.
"""
import sys

MAP = "CODE_MAP.md"

REPLACEMENTS = [
    ("| **237–238** |",
     "| **237–238** | `1944`–`1958` | `0x1428ef620`–`0x1429425c0` | 921 | 2 records — 237: **the HIRC node/bank/prepare data tier's first two-thirds (T-236-1)**: the \"AudioMgr\" JobMgr (4 workers + 0x20000-B MPMC rings + the 4096×0x38 handle table), the `.bnk` parser whole (BKHD/DIDX/DATA/HIRC/STMG/STID/PLAT/INIT/ENVS), the HIRC dispatcher `FUN_142fcc40` + the 14 per-type loaders, the RTPC/prepare registry, the RIFF/WAVE streaming tier; 238: **the CAkLEngine render core whole (T-237-1)**: the device thread `FUN_14291a3a0`, the JobMgr pipelines, `\"AK::EventManager\"`/`\"AK::BankManager\"` bootstraps, the dry/wet mix master `FUN_142924240`, **the VBAP/conversion-matrix engine** (the quoted `AkVBAP.h`/`AkConversionTable.h` SDK paths; range max `FUN_142930180` 89,422 B), the SpatialAudio registry `0x142936xxx`, the WAVE/cue writer, the music-segment/playlist state machine; 0 holes (5th consecutive, 96.0%); 103rd–104th passes |"),
    ("| **244–248** |",
     "| **244–248** | `1996`–`2028` | `0x142a02d10`–`0x142ad96b0` | 3,366 | 5 records — **the McDSP Limiter + the Dolby Atmos renderer `DolbyAtmosPlugin_v114` v1.1.4 whole (244–247; the belt closes `0x142a02d10`–`0x142aae580`)**: the 12/17-channel bed, the `dvlim`/FFT/object-audio DSP core, the post-DSP consumer belt, the parameter/config-page tier **+ the Enlighten SDK 3.10.r.0 `_blizzard` solve core opens @`0x142aae5f0` (T-247-1)**: the GeoArray tier, the GEIW/GEOSC/GESH/GESG/GERD/GEVS datablock grammar, the SH solver twins `FUN_142ab4bf0/6870` (~119 KB each), the octree + named task tier (247), then **the solve runtime whole (248: `ranges/0x142ac25a0-0x142ad96b0.md`)**: the named `GetProbeInterpolants`/`IsProbeCulled`/`SolveProbeTaskL1`/`SolveProbeTaskL2` API, the four L1/L2 plain+temporal solvers, the input-lighting decode family (half-float/RGBE8/RGB9E5/float32), the nine per-output-format cube-map gather+mip giants (~572 KB — the read's largest code family by mass; `1426c3bcc x200`; range max `FUN_142ad7740` 89,447 B); `canary x16→x17`; 99.4%/105.2% fills, 0 holes (11th/12th consecutive); 111th–115th passes |"),
    ("| Voice/sound schema + `teConfigVarValue` + AnimGameData (137)",
     "| Voice/sound schema + `teConfigVarValue` + AnimGameData (137) / animation runtime (147–150, CLOSED) | last schema generation; tagged-union config values w/ bitstream ser/deser; the anim tier: the FourCC content belt (`'LCDM'/'MRCM'/'MSKL'` + 99 `anim.*` pages), 4 controller pose pipelines, the 3 VMs, guid-tagged docs + FNV-1a-32 dirty bits — `docs/animation-runtime.md` + pass-137/147..150 records | `0x141920ca0` |"),
    ("| Engine bootstrap (150) / keyed-set delta-sync",
     "| Engine bootstrap (150) / keyed-set delta-sync (138–144) / sweep+nav+pathfinding (145–147) | bootstrap: central heap + manager table + `tank_*` config + startup/frame-tick/shutdown masters — pass-150 record; delta-sync: per-type upsert/remove-by-64-bit-id over bit-reader `FUN_1406232f0` + hash-C id probe (version = 64-bit content hash) — pass-138..145; sweep/nav: world id tables + SIMD sweeps + A*/Dijkstra + the Recast-shaped 10-phase navmesh — pass-145/146 | `0x141bafe70`, `0x14194ff80`, `0x141ad8540`, `0x141af6a90` |"),
    ("| Platform file-IO/console + embedded Dear ImGui",
     "| Platform file-IO/console + embedded Dear ImGui (155–157) | path normalise master (×51); Win32 error formatter; IOCP 24-case dispatch; the SBA frontend pair (T152-3 CLOSED); **Dear ImGui (docking) CLOSED** (window 0x478-B, the Tables API) — pass-155..157 records | `0x141c76b30` |"),
    ("| Canvas UI + teStoreImageMgr + Enlighten/Geo",
     "| Canvas UI + teStoreImageMgr + Enlighten/Geo + teScreenShot + ImGui platform (162) | canvas 2D context; the encrypted-image CDN store (XOR-16 keys); the Enlighten wrapper (5 Geo hash ladders); the render-command recorder (0x10000-B arena ×58); teScreenShot (BMP + WIC) — pass-162 record | `0x141d95e90` |"),
    ("| Input/window/device (158) / telemetry+render+font",
     "| Input/window/device (158) / telemetry+render+font (159) / post-process+particle (160–161) | two Win32 pump twins + the High Tick Input Thread + the 0x21c8-B window manager + the 0x50038-B device watcher + XInput/RawInput/Razer/IME; statsd/telemetry + libcurl + SigV4 + `teRenderMgr_C` + ADL + font/ICU; SSAO/HBAO cvars + the `0xe100000000000XXX` slot namespace + technique resolver ×328 + the ~60-technique graph — pass-158..161 records | `0x141cf5f40` |"),
    ("| teRenderMgr/device-object + resource-link",
     "| teRenderMgr/device-object + resource-link + shader-registry + PrimDraw + render-manager-middle tiers (165–167) | the 26-page startup checklist; the device-object 9-pool create; resource-link (`'COSP'`/`'LOS'` + zlib); the FNV-1a-64 shader registry; the PrimDraw/uber-shape debug-draw tier + display modes + render-graph + tiled light culling + the render-pass factory — pass-165..167 records | `0x141e013a0` |"),
    ("| Embedded crypto library (222",
     "| Embedded crypto library (222, `.text` CLOSED @`0x1426c4ce0`) | id-dispatched CPU-gated provider belt @`0x1426ac340` (libsodium/wolfCrypt-shaped, inference): SHA/MD5, AES ×5 (incl. AES-NI), GCM, RSA PKCS#1v1.5, DER, ECC, 28-bit-limb bignum (AVX-512/Karatsuba/Montgomery), the `FUN_141c24170` anti-tamper ladder; the `{fmt}` runtime + BC fs + CRT tail — pass-222 record | `0x1426ac340` |"),
    ("| Embedded UCRT belt (223–224",
     "| Embedded UCRT belt (223–224, CLOSED @`0x142704387`) | the MSVC C runtime: the EH core + FMA3-gated libm + the printf/scanf FSMs + strtox + stdio/locale/lowio (`_pioinfo` 0x48-stride) + the winapi-thunk table + `raise`/signal + the big-integer float printer; PDB \"VS 2017/2019\" names ≈90% — pass-223/224 records | `0x1426c5620` |"),
    ("| **Embedded Oodle (OO2) LZ tier",
     "| **Embedded Oodle (OO2) LZ tier (224 T-NEW; CLOSED whole @228, belt `0x1427043e0`–`0x14277af60`)** | Epic's oodle2 core: `OodleLZ_Compress`/`Decompress`/`DecodeSome` + the decoder-vtable ctor (ids 0..0xd, Kraken/Mermaid/Leviathan/Selkie/Hydra), the modern-codec kernel band `0x142710000`–`0x1427313a0`, the emit/codec-belt front `0x142731b60`–`0x142750020` (newLZF/LZB, LRM, rrHuffman, CTMF), the finisher/quantum tail `0x142750730`–`0x14276e2c0` (SuffixTrie2, the offsets/quantized codecs, the quantum tier, the escape-packet trio) — pass-224..227 records | `0x1427043e0` |"),
    ("- **Fabrications**:",
     "- **Fabrications**: never add `0x826eb8xx`-class constants or offcut-call addresses to a band table (ledgers 20/66/67/87); `func_0x…` = code ahead of the cursor or no body — never \"missing\"; `PTR_tls_callback_0_` = a Ghidra artefact; `STU_<HEX>` = an own-hash spelled out, carrying no information."),
    ("- **Schema tier** (95–129):",
     "- **Schema tier** (95–129): a 180–390-B `TLS-guard → vt store → atexit → 1421c7880` body is a **type-singleton accessor** (may be two-stage); `c2d70`'s 1st arg is a per-TU **scratch slot**; every row-type builder's 1st arg = **element/struct size**, 4th = owner hash; `d4f70`'s 6th arg = **count**, 8th = **width|flags** (`0/1/2/4/8` counts, `0x10/0x20/0x40` flags); enum ordinals are **not injective**; `roots:` prints **row bases**; parents/roots can live in **any BSS band incl. past `0x14400000`**; a container library may be **out-of-line**; `&DAT_142f7aa00` = the null type-object sentinel; the `0xc88…` two-qword tags are **FNV-1a-64 name digests** (generator `FUN_1418d46c0`)."),
    ("### B. Current tier (",
     "### B. Current tier (**the post-Oodle belt — the Enlighten solve core, open: the serialisation tier; `.text` `0x142aae5f0`+, chunks 2018+**). Belt state: 229 jemalloc; 230–232 FreeType + HB 1.3.1 + NGX; 232–236 the Wwise FX tier whole (236 MILESTONE: the command ring); 237–241 the HIRC/render-core/criterion/device/sink tiers; 242–243 the plugins + the Vorbis decoder; 244–247 the **Dolby Atmos plugin whole**; 247–248 **the Enlighten 3.10.r.0 `_blizzard` belt**: the datablock grammar + SH solver twins + octree + task tier (247), then the solve runtime whole (248 — the named `GetProbeInterpolants`/`IsProbeCulled`/`SolveProbeTaskL1/L2` API, the four L1/L2 solvers, the input-lighting decoders, the nine per-output-format cube-map gather+mip giants; `canary x17`, `1426c3bcc x200`; 105.2% fill, 0 holes = the 12th consecutive clean report). Watch (**T-247-1; the next passes reach it**): the serialisation/decode tier ahead — `FUN_142ae97f0` (the range-max dispatcher), `FUN_142ae9ab0` (the group gather ×5 @248), `FUN_142aefe10/aeda380/aeda90`, the `func_0x000142b18*` helpers (`func_0x000142b18460/19300/19340`, `FUN_142b19790`, `func_0x000142b18c60` the 16-bit pack) — and the still-unplaced **FT cache/base tail + `FT_Library_Version` string (T-231)** (nothing landed 232–248; past the belt). New idioms from 248: **the `IProbeSetManager` vt slots (0x10 GetProbeInterpolants / 0x50 UpdateProbeBounceBuffer / 0x58 position query)**; **the GESH probe-row layout (`(id+1)*0x10`, 0xffff sentinel, four sub-arrays) + the cluster ptr-array law (element 8/16 B on `+0x1c==1`)**; **the half-float `*0x2000` decode (0x7c00/0x7bff/0x3ff lanes)**; **the RGB9E5 encode/decode pair (`>>0x17&0xff − 0x7e` / `>>0x1b·0x800000 + 0x33800000`)**; **the `(1−x)/x`→rcpps+Newton RGB8 tonemap**; **the 4-tap × 4-accumulator cube-map template + ¼-weight mip chain + `&(n−1)` wrap / `>>log2 n` face split**; **the exp-falloff interpolant weight law**; **the `movmskps` round emulation + `0x6c36000` grid state**; **the per-pixel `_Init_thread_epoch` static guard at ×200**. Carried from 247 (full set in its record): the GeoArray law, the datablock magic grammar, `rcpps`+Newton, the `_DAT_1435bf190/1d0` transform, the `packssdw` clamp pack, the Oodle-heap guard pair, the rdtsc-ms timer, the canary law; the Wwise-tier idiom sets live in the 236–247 records."),
    ("- **Closed in records, was still listed open",
     "- **Closed since the 2026-12-02 audit** (each id's definition + evidence stays in its pass record): T89-3 (154); T58-1/58-5 (197); the 198–200 codec-support + bgs belts; T-201/T-202 + T32's `0x142388ab0` half (202–203); T-203 PCRE2 (204); T-200/T-207/T-209/T-210/T-211 whole (207–212); T-213 + the pm_api/pm_dx12 forward set (219–220); T-230-2 (231); T-233 + the FX tier closed for good (234); T-235-1 + T-235-2 (236); T-239-1/T-240-1 (240); T-241-1 (242); T-242-1 + FutzBox (243); T-243-1 → T-246-1 + the Atmos plugin whole (244–247). The 2026-12-02 already-closed/dormant rolls (39 + 110 ids) are `CODE_MAP_ARCHIVE.md` §Thread audit."),
    ("- **Dormant (closed from the per-pass loop",
     "- **Dormant (closed from the per-pass loop 2026-12-02)**: 110 ids whose every .text target is behind the cursor and whose last record mention carried no new evidence for ≥20 passes — **the full audit table is `CODE_MAP_ARCHIVE.md` §Thread audit (2026-12-02)**; each id's definition + cheapest query stays in its pass record."),
    ("`NEXT.txt` (generated; never hand-edit):",
     "`NEXT.txt` (generated; never hand-edit): chunks `2029`–`2034`, `.text` `0x142adab70`–`0x142af5500`, record `ranges/0x142adab70-0x142af5500.md` — **the Enlighten serialisation/decode tier (T-247-1's remainder)**: the forward set the 248 solve runtime calls into (`FUN_142ae97f0` the range-max dispatcher, `FUN_142ae9ab0` the group gather, `FUN_142aefe10/aeda380/aeda90` the decoders, the `func_0x000142b18*` serialisation helpers, `func_0x000142b18460/19300/19340` + `FUN_142b19790` the GeoArray/QPC family); the **FT cache/base tail / `FT_Library_Version` string (T-231) remain unplaced ahead**. Re-run all six blocks with `python scripts/pass_index.py 2029 2034` (read-only). A re-read never `--update`s (ledger 5)."),
]


def main():
    with open(MAP, encoding="utf-8") as f:
        lines = f.read().splitlines()
    before_bytes = sum(len(l.encode()) for l in lines) + len(lines)
    hit = [False] * len(REPLACEMENTS)
    for i, line in enumerate(lines):
        for j, (anchor, new) in enumerate(REPLACEMENTS):
            if not hit[j] and line.startswith(anchor):
                lines[i] = new
                hit[j] = True
                break
    missed = [REPLACEMENTS[j][0] for j in range(len(REPLACEMENTS)) if not hit[j]]
    if missed:
        print("ANCHORS NOT FOUND:", missed)
        sys.exit(1)
    out = "\n".join(lines) + "\n"
    with open(MAP, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"lines {len(lines)} (cap 150); bytes {before_bytes} -> {len(out.encode())} (budget <= 45000)")
    if len(lines) > 150:
        print("OVER LINE BUDGET")
        sys.exit(1)


if __name__ == "__main__":
    main()
