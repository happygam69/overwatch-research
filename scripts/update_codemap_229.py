#!/usr/bin/env python3
"""Pass-229 CODE_MAP.md update: rewrite section B (current tier) and the NEXT.txt pointer line.

Section B moves from 'the jemalloc tier, open' (T-228) to 'the FreeType tier, open' (T-229):
the jemalloc 5.2.0 belt closed whole this pass; FreeType opened at 0x1427b9fc0.
The carried thread lists are preserved verbatim (only the tier paragraph is rewritten).
"""
import re, sys

path = "CODE_MAP.md"
lines = open(path, encoding="utf-8").read().split("\n")

NEW_B = (
"### B. Current tier (**the post-Oodle belt — the FreeType font tier, open**): `.text` `0x1427b9fc0`+ (chunks 1886+). "
"229 closed the **embedded jemalloc 5.2.0 belt whole** (`0x1427892b0`–`0x1427b9ee0` — the version node `FUN_1427ad1a0` returns "
'`"5.2.0-0-gb0b3e49a54ec29e32636f4577d9d5a896d67fd20"`; belt = the 228 opener + this pass\'s extent/extents/base/pages/hooks/stats-writer/'
"stats-print-masters/arena-bins-slab-tcache-decay/arena_new/CTL-whole/bitmap+mutex-pool tail; the background-thread tier = the "
'pthread-only stub `FUN_1427acea0` ("option background_thread currently supports pthread only" — disabled on Windows); '
"three-allocator note now complete on the jemalloc side — ledger 120/121, `docs/jemalloc-tier.md`) "
"and opened the **embedded FreeType font library** at `0x1427b9fc0` (T-229): drivers `\"truetype\"`/`\"type1\"`/`\"type42\"`/`\"cff\"` "
"+ the services `\"tt-cmaps\"`/`\"glyph-dict\"`/`\"sfnt-table\"` as live strings; read so far = the resource-fork path set "
"(ftrfork.c: `\"resource.frk/\"`/`\".resource/\"`/`\".AppleDouble/\"`/`\"..namedfork/rsrc\"`), the module/size/slot/face lifecycle "
"(`FUN_1427bcd90` `FT_Open_Face`, `FUN_1427c0d10` `FT_Done_Face`), the glyph loader + the glyphloader, the outline core "
"(`FT_Outline_Decompose` `FUN_1427bd2a0`, embolden/orientation/CBox), the stream frame API, the size-request metrics "
"(`FT_Request_Metrics` `FUN_1427be6f0`, the 5 request types), the PFB/'typ1'/Mac-'sfnt' table loaders, the fixed-point kit "
"(`FT_SqrtFixed` `FUN_1427bfd10`, the `DAT_1434cacf0` atan ladder), the FT_Hash, and the 9-module open walker `FUN_1427c28b0` "
"(the range end — the belt continues). Watch for: the remaining FreeType core (render/FT_List arms), the TrueType/CFF/Type1/psaux "
"drivers, the cache sub-system, the autohinter, the Windows font driver, and the `FT_Library_Version` string (the exact version). "
"Carried: the 226-carried **128-B SIMD checksum identity** (`FUN_14274d9a0`, inference); **T-215/T-214** the `.db`/CREATE VIRTUAL TABLE hunt; "
"then the carried image-gated/far-band set: **T-212 remainder** (`func_0x0001425291a0/29280`, no corpus body), **T-209b** the encoding-file magic (image-gated), "
"**T-208 remainder** codec B/C (cases 5/6, `-0x2d04ad{a..e}`; `func_0x14246d0f0/ac60/bfd0` no body), **T-199** the Valve-DLL identity + the ConnectionService name strings (image-gated), "
"**T-198 carried** the MF band `0x1441f1a60..1b18` + the const bands `0x14342e678..9xx`/`0x143436910..de8` (image-gated), "
"**T-197** the `0x142b1a…` Vivox/VPx SDK belt (chunks 2053+) + the `0x1434b4d18..e68` Vivox property table (image-gated), T194-1 `func_0x000142e5xxxx` factory defs, T193-1 the `_DAT_1441e3e10` filler, "
"the `&DAT_14328d4b0` S-box filler, the `0x1e2421a4798a328` ladder + the in-VM page `0x14328cd50..cd5c` (image-gated), "
"the data-table fillers (`0x143393010`/`0x143393500..53c`/`0x143aa1240`/`0x1433946xx`/`0x143d01xxx`/`0x143d9xxxx`/`0x143281554`/`0x14342e688..`/`0x143aa9e50`/`0x1433a7fa0`/`0x143436910..de8` + the 208–212 filler sets — full enumerations in the 208–213 records' §notes), T177-1, T32 remainder (`0x142045667` @1503 only), `FUN_142b567b0` corpus max @2056, the T164-1→T157-1/T152-1/3/4 carried set; keep checking (vs each pass's measure block): the `&DAT_142f7aa00` sentinel family + the 134→96 dormant id set (pass-81 archive audit)"
)

NEW_NEXT = (
"`NEXT.txt` (generated; never hand-edit): chunks `1888`–`1895`, `.text` `0x1427c2b60`–`0x1427efb80`, record `ranges/0x1427c2b60-0x1427efb80.md` — **the FreeType belt continues** (T-229): the core continuation past `0x1427c28b0` (`FUN_1427c2b60` = the FreeType-face-open fallback is the first entry), the remaining drivers (TrueType/CFF/Type1/psaux), the cache sub-system, the autohinter, the Windows font driver, and the `FT_Library_Version` string for the exact version. In range per the 229 measure: `FUN_1427c2c20`/`FUN_1427c2e00`/`FUN_1427c2f90` (the 229-named face-open/memory/stream helpers ahead). `window reach:` resolved in-range @229 (the tcache event wrappers + the CRT memset AVX dispatch — both known `.text`). Re-run all six blocks with `python scripts/pass_index.py 1888 1895` (read-only). A re-read never `--update`s (ledger 5)."
)

b_idx = next(i for i, l in enumerate(lines) if l.startswith("### B. Current tier"))
n_idx = next(i for i, l in enumerate(lines) if l.startswith("`NEXT.txt` (generated"))
lines[b_idx] = NEW_B
lines[n_idx] = NEW_NEXT

out = "\n".join(lines)
open(path, "w", encoding="utf-8").write(out)
n = out.count("\n") + (0 if out.endswith("\n") else 1)
print(f"section B at line {b_idx+1}, NEXT line at {n_idx+1}; file now {n} lines, {len(out.encode('utf-8'))} bytes")
assert n <= 150 and len(out.encode('utf-8')) <= 45*1024, "budget exceeded!"
