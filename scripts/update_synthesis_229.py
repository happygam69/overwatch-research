#!/usr/bin/env python3
"""Pass-229 milestone: append ledger 121 to SYNTHESIS.md (after ledger 120)."""
path = "SYNTHESIS.md"
text = open(path, encoding="utf-8").read()
lines = text.split("\n")

ENTRY = (
"121. **Pass-229 corrections (the jemalloc belt closes; version pinned; FreeType opens)** — (a) **the embedded allocator is "
"jemalloc 5.2.0**: the ctl node `FUN_1427ad1a0` returns the version string "
'`"5.2.0-0-gb0b3e49a54ec29e32636f4577d9d5a896d67fd20"` (chunk 1884). The belt\'s final boundary is '
"**`0x1427892b0`–`0x1427b9ee0`** (the 228 opener + this pass's extent/extents/base/pages/hook/stats/arena/bins/tcache/decay/"
"CTL/bitmap tail; the last body `FUN_1427b9ee0` = the 0x100-row mutex-pool init) — **closed whole**, doc "
"`docs/jemalloc-tier.md`. Ledger 120's three-family note is now complete on the jemalloc side; the \"which family serves the "
"game heap\" question stays open. (b) **The 228 watch item \"the background-thread tier\" closes negative on Windows**: "
'`FUN_1427acea0` = "option background_thread currently supports pthread only" — the option parses but the feature is a stub on '
"this platform; not a missing subsystem. (c) **New belt: the embedded FreeType font library opens at `0x1427b9fc0`** (drivers "
"\"truetype\"/\"type1\"/\"type42\"/\"cff\" as live strings; `FT_Open_Face` `FUN_1427bcd90`, the outline core, the stream frame API, "
"the Mac rfork/PFB/'typ1' loaders, FT_Hash; still open at the pass end `0x1427c28b0`) — the rasteriser half of the 159-read "
"\"font/ICU shaping\" belt; the exact FreeType version is not yet visible (ahead of the cursor). (d) The pass's "
"`window reach:` entries resolve in-range: `FUN_1427ab460`+3899 B → the tcache event wrappers (in-belt calls), and "
"`FUN_1427b9e40` (bitmap_init) +7,622,232 B → `0x142efec98` = the CRT memset AVX-dispatch addresses (pass-223/224 `.text`) — "
"a new window class: far-CRT-memset stamps, not unread-region code (ledger 47/53 law note)."
)

idx = next(i for i, l in enumerate(lines) if l.startswith("120. "))
lines.insert(idx + 1, ENTRY)
lines.insert(idx + 2, "")
open(path, "w", encoding="utf-8").write("\n".join(lines))
print(f"ledger 121 inserted after line {idx+1}")
