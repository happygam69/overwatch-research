#!/usr/bin/env python3
"""update_codemap_248_final.py — final trim to reach the <=45 KB budget.

Cuts the section-B recap to its pointer form, trims the files-table and header
notes, and tightens the ten longest conventions rows. Facts and pointers are
kept; wording is compressed.
"""
import sys

MAP = "CODE_MAP.md"

REPLACEMENTS = [
    ("**Read in full before every pass; update after every pass. Hard budget:",
     "**Read in full before every pass; update after every pass. Hard budget: ≤150 lines AND ≤45 KB** (re-tightened 2026-12-15 + 2026-12-18; audit history in `CODE_MAP_ARCHIVE.md`). Cumulative numbers come from `state.json` — never hand-add. The corrections ledger lives in `SYNTHESIS.md` (read at milestones and on demand; stable citation ids). Long-form archive: `CODE_MAP_ARCHIVE.md`; reader-facing prose: `docs/`."),
    ("| `scripts/pass_measure.py` / `scripts/pass_index.py` / `scripts/fam_scan.py`",
     "| `scripts/pass_measure.py` / `scripts/pass_index.py` / `scripts/fam_scan.py` / `scripts/vt_census.py` / `ranges/*.md` | canonical per-pass measurement (quoted verbatim or `--json` digest) / **one read-only run: measure + gaps + strscan + vt census + fam + crossref** (byte-identical sections) / parameterized fam scan / `PTR_tls_callback_0_` bands + ctor/dtor pairing / per-pass records — the evidence base and the home of all per-pass narrative |"),
    ("| Name-window triple-mix = module-name registry (42",
     "| Name-window triple-mix = module-name registry (42; reclassified 92) | hash of a module-relative return address → lower-bound search; every site is a caller — ledger 105 | `0x14082f100` |"),
    ("| JSON DOM + writers (43) / UI screen tier (43–48)",
     "| JSON DOM + writers (43) / UI screen tier (43–48) | node ctors/readers/writers mapped; screen ctor/reconcile template; carousel/roster — `docs/ui-windows.md` + pass-43..48 records | `0x14084f530` |"),
    ("| Settings backend / JS bridge (49) / video-graphics apply (147)",
     "| Settings backend / JS bridge (49) / video-graphics apply (147) | video settings state machine; 16-method JS bridge; the quality-preset + GPU-vendor/VRAM auto-config masters — pass-49/147 records | `0x14094f840` |"),
    ("| Widget class library + playback (53) / [VC] voice client",
     "| Widget class library + playback (53) / [VC] voice client + end-of-round + URL router (58) | 44 classes; draw trampoline; playback cmds; `overwatch://` grammar — pass-53/58 records | `0x1409fc290` |"),
    ("| Marker/segment runtime (54–55)",
     "| Marker/segment runtime (54–55) | segment giant cascade; FourCC bitstream sample tags; reason catalogues — `docs/overhead-markers.md` + pass-54/55 records | `0x140a0e700` |"),
    ("| HUD/UI data-provider belt (60–63)",
     "| HUD/UI data-provider belt (60–63) | 5-param providers → typed emits; iterator protocol; row engine — `docs/provider-belt.md` + pass-60..63 records | `0x140ac1e70` |"),
    ("| World-side overhead-row engine + 'HCet' VM (65)",
     "| World-side overhead-row engine + 'HCet' VM (65) | 0x90-B nameplate / 0x50-B health rows; 'HCet' float4 VM — ledger 83 + pass-65 record | `0x140b8e8b0` |"),
    ("| Schema builder APIs + descriptor layout (97/98)",
     "| Schema builder APIs + descriptor layout (97/98) | generation 0 lacks the later half; rows insertion-sorted by offset; enum builder grammar — pass-97/98 records | `0x140fcd1c0` |"),
    ("| Generated class-vtable library (104+)",
     "| Generated class-vtable library (104+) | 35-B ctor stubs + factory twins; per-generation vtable bands; callers=0 = forward consumers — pass-104..106 records | `0x14116eaa0` |"),
    ("| **244–248** |",
     "| **244–248** | `1996`–`2028` | `0x142a02d10`–`0x142ad96b0` | 3,366 | 5 records — **the McDSP Limiter + the Dolby Atmos renderer `DolbyAtmosPlugin_v114` v1.1.4 whole (244–247; the belt closes `0x142a02d10`–`0x142aae580`)**: the 12/17-channel bed, the `dvlim`/FFT/object-audio DSP core, the post-DSP consumer belt, the parameter/config-page tier **+ the Enlighten SDK 3.10.r.0 `_blizzard` solve core opens @`0x142aae5f0` (T-247-1)**: the GeoArray tier, the GEIW/GEOSC/GESH/GESG/GERD/GEVS datablock grammar, the SH solver twins (~119 KB each), the octree + named task tier (247), then **the solve runtime whole (248: `ranges/0x142ac25a0-0x142ad96b0.md`)**: the named `GetProbeInterpolants`/`IsProbeCulled`/`SolveProbeTaskL1/L2` API, the four L1/L2 plain+temporal solvers, the input-lighting decoders, the nine per-output-format cube-map gather+mip giants (~572 KB; `1426c3bcc x200`; range max `FUN_142ad7740` 89,447 B); `canary x16→x17`; 99.4%/105.2% fills, 0 holes (11th/12th consecutive); 111th–115th passes |"),
    ("| **total** |",
     "| **total** | **2,228 indices, `0000`–`2028`** | `0x140001000`–`0x142ad96b0`** | **109,662** | machine-verified (`state.json` after pass 248): Σ `size=` 38,527,332; classes reg 7,956 / wrapper 1,978 / builder 1,723 / sorted 2,549 / atexit 2,498 / record 326 / other 92,632; 7,956 registration calls (7,952 ciphertext + 4 plaintext); `d4f30` **13,135** / `d4f70` **10,798** / `d4fb0` **8,233** / `c2d70` **7,952** / `c2d50` 326 / `c7880` **3,995** / `atexit` **4,244**; records 326. 27–136 consumer; 137 closes the schema belt; 138–228 pure runtime; 229–231 = jemalloc + FreeType + HB 1.3.1 whole; 232–236 = NGX + the Wwise FX tier whole (236 MILESTONE: the command ring); 237–241 = the HIRC + render-core + criterion/device + sink/codec tiers; 242–243 = 5 plugins + the Vorbis decoder + FutzBox; **244–248 = the Atmos plugin whole + the Enlighten solve core (opens `0x142aae5f0`; 248 = the solve runtime + the cube-map giants)**; ahead (past `0x142ad96b0`): the Enlighten serialisation tier (T-247-1's remainder: `FUN_142ae97f0`, `FUN_142ae9ab0`, the `func_0x000142b18*` helpers) + the still-unplaced FT cache/base tail (T-231). |"),
    ("### B. Current tier (",
     "### B. Current tier (**the post-Oodle belt — the Enlighten solve core, open: the serialisation tier; `.text` `0x142aae5f0`+, chunks 2018+**; the 229–243 belt history = rows 49–62 above). 244–247 = the **Dolby Atmos plugin whole**; 247–248 = **the Enlighten 3.10.r.0 `_blizzard` belt**: the datablock grammar + SH solver twins + octree + task tier (247), then the solve runtime whole (248 — the named `GetProbeInterpolants`/`IsProbeCulled`/`SolveProbeTaskL1/L2` API, the four L1/L2 plain+temporal solvers, the input-lighting decoders, the nine per-output-format cube-map gather+mip giants; `canary x17`, `1426c3bcc x200`; 105.2% fill, 0 holes = the 12th consecutive clean report). Watch (**T-247-1; the next passes reach it**): the serialisation/decode tier ahead — `FUN_142ae97f0` (the range-max dispatcher), `FUN_142ae9ab0` (the group gather ×5 @248), `FUN_142aefe10/aeda380/aeda90`, the `func_0x000142b18*` helpers + `FUN_142b19790` — and the still-unplaced **FT cache/base tail + `FT_Library_Version` string (T-231)**. New idioms from 248 (full set + 247's carried set in the 248 record): the `IProbeSetManager` vt slots (0x10/0x50/0x58), the GESH probe-row + cluster-layout laws, the half-float `*0x2000` decode, the RGB9E5 encode/decode pair, the `(1−x)/x` tonemap, the cube-map gather template + ¼-weight mip chain, the exp-falloff weight law, the per-pixel `_Init_thread_epoch` guard."),
]


def main():
    with open(MAP, encoding="utf-8") as f:
        lines = f.read().splitlines()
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
    print(f"lines {len(lines)} (cap 150); bytes -> {len(out.encode())} (budget <= 45000)")
    if len(lines) > 150:
        print("OVER LINE BUDGET")
        sys.exit(1)


if __name__ == "__main__":
    main()
