# The embedded Dear ImGui / ImPlot tier

Addresses `0x141c91a60`–`0x141ce19e0` (passes 155–157; the ImGui core closed at
pass 156, ImPlot opened there, and the ImGui Tables tail `0x141cda3e0`–`0x141ce19e0`
closes in pass 157). Evidence lives in
[`ranges/0x141c76b30-0x141ca1d10.md`](../ranges/0x141c76b30-0x141ca1d10.md) and
[`ranges/0x141ca2330-0x141cd4020.md`](../ranges/0x141ca2330-0x141cd4020.md).

## What the game embeds

The client ships the **Dear ImGui** immediate-mode GUI library — the docking
branch — and a second library on top of it, **ImPlot**, for plotting. Both are
compiled in with their symbols stripped, so their identification rests on
in-code plaintext strings and structural idioms rather than names (ledger 115).

The whole stack, with its boundaries:

| band | contents |
|---|---|
| `0x141c91a60`–`0x141c94410` | context/style/window ctors, `ImGui::Begin` |
| `0x141c96f60`–`0x141ca1d10` | docking (dock nodes, tab bars, `imgui.ini` DockNode lines) |
| `0x141ca2330`–`0x141cb8c90` | the frame loop (NewFrame/EndFrame/Render), the widget API, `InputTextEx` |
| `0x141cbb6f0`–`0x141cc6850` | `ImDrawList` (tessellation, clip stack, draw commands) |
| `0x141ccc3f0`–`0x141cd2ab0` | vendored **stb_truetype** (font parse, glyph shape, rasterizer, packer) |
| `0x141cd2bc0`– | **ImPlot** (context, style, colormap registry; the `0x141cda3e0`–`0x141ce19e0` sub-band is the ImGui Tables tail, pass 157) — open |

The engine's console (pass 155) is drawn through this stack: the console
window, its `InputTextMultiline` prompt and its toolbar are ordinary ImGui
widgets calling into the bodies above.

## The frame loop

Three bodies close the loop. `FUN_141ca7e70` (**NewFrame**, 27,460 B) is a
21-step preamble: input edge-latching, key-magnitude/repeat echo, hover
pre-passes, nav-window transitions, focus restore, shortcut routing, resize
direction decode, drag-drop target search, and the window swap. `FUN_141caa4c0`
(**EndFrame**, 21.5 KB) is the seven-pass teardown: ini load on first frame,
hovered-window GC, settings GC, call-tagged window passes through a 12-slot
backend calltable, popup auto-close, nav modifiers. `FUN_141cac2d0`
(**Render**) resolves each window's `##Background`/`##Foreground` draw lists
and concatenates them.

## The draw list

`ImDrawList` is mapped end to end (record 156, zone 6–7): vertices are 20 B
(pos.xy, uv.xy, col), indices 4 B; `PrimReserve` (`FUN_141cc8a20`) advances
the vertex/index cursors; draw commands are 0x38-B rows merged on identical
user callbacks. `AddPolyline` (`FUN_141cc28e0`) and `AddConvexPolyFilled`
(`FUN_141cc3c00`) carry both the non-AA strip/fan forms and the anti-aliased
tessellation with per-vertex normals. Text rendering (`FUN_141cc9c80`) emits
six indices per glyph quad through the font's texture.

## Fonts: an embedded TTF and stb_truetype

The default font is **ProggyClean.ttf, embedded in the executable as a
~0x2570-B base-85 blob** (`FUN_141cc3160` decodes it with a 5-byte-stride
base-85 alphabet; the `"ProggyClean.ttf, %dpx"` name string is in-body).
The blob is handed to a vendored **stb_truetype**: `FUN_141cccd00` is
`stbtt_InitFont` (10 sfnt table tags at `&DAT_143294838..870`),
`FUN_141cd00e0` is the glyph-shape decoder with its full TrueType opcode
table, `FUN_141ccfc40` is the scanline rasterizer (0x6408-B active-edge pool),
and `FUN_141cd1820/1a50` is the skyline rectangle packer that builds the
atlas.

## ImPlot

At `0x141cd2bc0` the idiom changes: a 0x740-B context created by
`FUN_141cd37c0`, zeroed and registered as the global `_DAT_14418bf68` — the
twin of ImGui's own `_DAT_14418bf30`. Its style defaults (`FUN_141cd3010`)
and a registry of **16 named colormaps** (`FUN_141cd3870`) follow: the
plaintext names "Pastel", "Paired", "Viridis", "Plasma", "Twilight",
"Spectral" and "Greys" appear in the body — matplotlib's named colormap set,
which is ImPlot's `AddColormap` catalogue. The plot API (axes, series, ticks)
sits ahead of the cursor.
*(Closed 2026-12-22 thread audit: read at pass 157 — the record names the ImPlot core among the pass's read belts (ranges/0x141dbeef0-0x141de50d0.md); CODE_MAP row 151–161: the Dear ImGui tier CLOSED at 155–157)*

## Why it is here

The console and error-report subsystem (pass 155) needs a UI at a layer below
the game's own UI stack, available before the render device is up. ImGui is
the standard choice for that niche; the plot library presumably serves the
same tool surfaces (performance readouts — the adjacent engine band registers
`OSDirect.*` and `JeMalloc.*` memory metrics).
