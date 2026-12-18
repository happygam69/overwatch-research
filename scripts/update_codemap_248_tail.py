#!/usr/bin/env python3
"""update_codemap_248_tail.py — last 0.5 KB trim of the 234-238 coverage rows."""
import sys

MAP = "CODE_MAP.md"

REPLACEMENTS = [
    ("| **234–235** |",
     "| **234–235** | `1920`–`1935` | `0x14286da30`–`0x1428c1e10` | 762 | 2 records — 234: **the plugin FX tier CLOSED (T-233, 20/20 AkFDNReverb arms)**, the dlmalloc-shaped allocator opens @`0x142876c80` (T-234-1; its `func_0x000142877740`-quad = the SoundEngine heap), the SoundEngine core opens @`0x14287b860` (T-234-2: the device/event list, the SoundEngineObject vt band, the RTPC curve core `FUN_142885730`, the music-transition `FUN_142895e80`), the cleanest gap report of the read; 235: **the Ogg/Opus/Vorbis source-codec belt whole (T-NEW-235 CLOSED: `'OggS'`/`'OpusHead'`/`'OpusTags'`, RFC-6716 TOC, range max `FUN_1428a5030` 46,544 B = the SILK+CELT dispatcher)** + AkParametricEQ/AkPeakLimiter/AkPitchShifter whole + AkRoomVerb opens @`0x1428bff10` (T-235-1); 98.3% = 2nd-densest fill; 100th–101st passes |"),
    ("| **236** |",
     "| **236** | `1936`–`1943` | `0x1428c2fc0`–`0x1428ef410` | 515 | `ranges/0x1428c2fc0-0x1428ef410.md` — **MILESTONE: AkRoomVerb whole (T-235-1 CLOSED) = the FX tier closed for good (14 families + FFT + source codecs)**; AkSilenceSource/AkSineTone, the WASAPI device layer (CoCreateInstance GUIDs, 0x214-stride rows, the `g_pAKPluginList` loader, the licence GUID), **`AK::SoundEngine::Init`/`Term` + the 13-singleton bootstrap**, the AkSound/AkAudioNode runtime (the 0x7018-B node pool, virtual voices, the bus-chain mask grammar), **the CAkAudioMgr command ring whole** (the named `PerformPrologue/BeginPerform/EndPerform…` tasks + range max `FUN_1428eb170` 80,596 B = the command interpreter, ids 0–0x3e, the `(company·0x1000+plugin)·0x10+type` packing); 0 holes (3rd consecutive); 102nd pass |"),
    ("| **237–238** |",
     "| **237–238** | `1944`–`1958` | `0x1428ef620`–`0x1429425c0` | 921 | 2 records — 237: **the HIRC node/bank/prepare data tier's first two-thirds (T-236-1)**: the \"AudioMgr\" JobMgr (4 workers + 0x20000-B MPMC rings + the 4096×0x38 handle table), the `.bnk` parser whole (BKHD/DIDX/DATA/HIRC/STMG/STID/PLAT/INIT/ENVS), the HIRC dispatcher `FUN_142fcc40` + the 14 per-type loaders, the RTPC/prepare registry, the RIFF/WAVE streaming tier; 238: **the CAkLEngine render core whole (T-237-1)**: the device thread `FUN_14291a3a0`, the JobMgr pipelines, the `\"AK::EventManager\"`/`\"AK::BankManager\"` bootstraps, the dry/wet mix master `FUN_142924240`, **the VBAP/conversion-matrix engine** (the quoted `AkVBAP.h`/`AkConversionTable.h` SDK paths; range max `FUN_142930180` 89,422 B), the SpatialAudio registry `0x142936xxx`, the WAVE/cue writer, the music-segment/playlist state machine; 0 holes (5th consecutive, 96.0%); 103rd–104th passes |"),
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
    if len(out.encode()) > 45000 or len(lines) > 150:
        print("STILL OVER BUDGET")
        sys.exit(1)


if __name__ == "__main__":
    main()
