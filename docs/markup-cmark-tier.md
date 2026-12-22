# The cmark markup engine (closed whole at pass 272)

**Conclusion first.** The "formatted-text/markup document engine" that opened at
pass 271 (`0x142e14f50`) is **cmark — the C reference implementation of
CommonMark — with an embedded utf8proc**, spanning `0x142e14f50`–`0x142e2c020`
(passes 271–272). The client embeds it to turn Markdown text into a node tree
and then into rendered text. Around it, the same band carries the machinery
that draws that text: a 2D vector tessellator built on **mapbox earcut**
(pass 272, `"earcut Node pool"`), a texture-format registry, and a
screenshot-to-PNG pipeline.

## How the identification was pinned (evidence)

The engine never says "cmark" in a version string, but it says it three other
ways, all in the pass-272 range (`chunks/chunk_2188.txt`/`2189.txt`):

1. **The `[cmark]`-prefixed abort strings**, in the strbuf and allocator
   wrappers:
   - `"[cmark] cmark_strbuf_grow requests buffer with size > %d, aborting\n"`
     in `FUN_142e17eb0` (chunk 2188);
   - `"[cmark] calloc returned null pointer, aborting\n"` in `FUN_142e18380`;
   - `"[cmark] realloc returned null pointer, aborting\n"` in `FUN_142e183c0`.
2. **The complete cmark API surface, in native order.** The 16-bucket
   reference map with its `hash = hash*0x1003f + c` label hash and 0x38-byte
   `{next, label, url, title, hash}` rows; the 0x88-byte `cmark_node` with
   kind u16 at `+0x5c` and flags at `+0x5e`; `parse_list_marker`
   (`FUN_142e17b00`: bullet `*`/`+`/`-`, ordered `n.`/`n)`, the digit fold
   `n = n*10 + c`); the code-span parser `FUN_142e29810` with its
   1001-entry backtick index ring, newline→space rule and the
   leading+trailing-space strip; `process_emphasis` (`FUN_142e2b2f0`) with
   the openers_bottom buckets and the `useCount % 3` rule;
   `handle_close_bracket` (`FUN_142e29b30`) with its bracket stack; the
   HTML5 entity table binary search (`FUN_142e2ba20` over
   `PTR_s_AElig_143601fb0`, the classic "Æ"-first table, with the
   "gnapprox" pivot probe); `handle_pointy_brace` (`FUN_142e2a4b0`) with its
   email/URI/html-tag scanners; and the smart-punctuation extension
   (curly quotes, en/em dashes, ellipsis) that cmark enables with `--smart`.
3. **The node-kind grammar read at pass 271 is cmark's containment law
   verbatim**: node kinds 1–20 (DOCUMENT=1 … IMAGE=20); the adoption rule
   "kinds 1/2/4 take blocks 1..0xa, kind 3 takes only kind 4, kinds
   7/8/9/0x10–0x14 take inlines 0xb..0x14" is exactly
   `cmark_node_can_contain`.

The version is not visible in-range; the Unicode tables (Adlam, Warang Citi,
Old Hungarian, Deseret present) are Unicode-9-era, so a cmark 0.29.x-era
build is the inference.

## The four pieces of the belt

**The renderer (pass 271, `0x142e14f50`–`0x142e16340`).** The node-tree
cleanup with typed child release; the sibling-adoption API; the consecutive
text-merge; the tab-metrics scanner and \r\n-aware line feeder; the block
renderer with its kind dispatch; the block walker; the indent writer; the
line-wrap master `FUN_142e15f20`; and the document flush master
`FUN_142e16340`.

**The parser core (pass 272, chunk 2188).** The parser/subject constructor
`FUN_142e16480` (0x80-B parser, 0x100-B line buffer); the per-kind add_line
dispatch `FUN_142e16560` (kinds 3/5/6/8/9 — the list-item close, the code
block append with dedent + unescape, the html line append, the paragraph
hard-break law, the heading trailing-`#` trim); the node constructor
`FUN_142e168f0`; and `open_new_blocks` `FUN_142e16970` — the `>` blockquote
open, indented code, list markers, thematic breaks (the
`0x20000000000009 >> (c-0x2a)` char-class mask), setext/ATX headings, the
html-block dispatch and the fenced-code fence-char match.

**The Unicode layer (pass 272, chunk 2188).** `FUN_142e18870` (131,105 B of
decompiled text — one of the largest single bodies of the whole read) is the
embedded **utf8proc case-fold master**: a generated ~2,000-arm switch that
maps every cased codepoint to its lowercase fold, after validating the UTF-8
(the 256-entry length table at `0x143600c70`; the U+FFFD replacement string;
overlong/surrogate/range rejection). Multi-character folds are handled
natively — the ff/fi/fl/ffi/ffl ligatures, the Armenian ech-yiwn ligatures,
the Greek polytonic iota-subscript folds — and every arm emits through
`FUN_142e21b70` = `utf8proc_encode_char`, called 1,345 times in this one
pass (the range's most-called function).

**The inlines parser and scanners (pass 272, chunk 2189).** The inlines
driver `FUN_142e29240`; the reference-definition parser
`FUN_142e293d0`; `handle_delim` `FUN_142e2a100` with its left/right-flanking
test `FUN_142e2b780`; the emphasis pairer `FUN_142e28dd0`; the entity
scanner `FUN_142e2baf0` and `unescape_html` `FUN_142e2bd10`; and the
scanner body band `0x142e22520`–`0x142e28dd0` (a 26,710-byte offcut span
with no decompiled entries) reached through the NUL-terminating trampoline
`FUN_142e22520`.

## A correction to the pass-271 record

Pass 271 read the line-wrap master's five far-window stamps
(`LAB_142e250e0/256a0/25990/25c60/25eb0`) as a "style-renderer band … kind-6
style ids 1..5". Pass 272 read the band those labels live in: they are
**cmark's inline scanner bodies** (the pass's `window reach:` line resolves
the same way — `open_new_blocks` stamping five scanner LABs), and "kind 6"
is cmark's HTML_BLOCK node type. The identification of the belt as cmark
makes the original reading untenable; the pass-272 record and the
SYNTHESIS.md ledger entry 130 carry the correction.

## What sits around the belt (all pass 272)

Immediately after cmark ends at `0x142e2c020`, the same band continues with
the drawing side:

- **A typed-array accessor band** (`0x142e2c060+`): virtual getters over
  member arrays keyed by a type hash, an SSE quad/AABB transform-and-emit
  master (`FUN_142e2d040`) that draws through the pass-188 debug-draw API
  (`FUN_142cbb720`).
- **The texture-format registry** (`0x142e2dc70`–`0x142e32120`): a
  512-entry master format table plus ~120 more descriptor rows — channel
  bit-depth pairs like (5,5)(6,0), (1,1), (4,4) — every row sealed with an
  FNV-1a-32 hash, built by the 149,816-B static constructor
  `FUN_142e32120`. This is a DXGI_FORMAT-shaped enumeration, consumed by the
  surface/mip size calculators (`FUN_142e37070` and kin) and the device
  render-format tables, including the `0xe100000000000XXX` slot selector
  that pass 160 first sighted as a cvar namespace.
- **The screenshot-to-PNG pipeline**: the PNG writer `FUN_142e39ee0`
  (`\x89PNG`, IHDR/IDAT/IEND, CRC32), a zlib deflate encoder, a serpentine
  error-diffusion dithering pass, an aspect-fit region layout with an
  800×600 special case, and a name-keyed weak-ref image cache.
- **The vector tessellator = mapbox earcut** (`0x142e416b0`–`0x142e468a0`):
  the `"earcut Node pool"` memory tag, the node pool, the shoelace winding,
  the z-order Morton curve, the isEar/isValidDiagonal/splitPolygon grammar
  — hosted by a path engine with a six-command interpreter (line/quad/
  cubic curves), an adaptive recursive bezier flattener, and a miter-join
  stroke tessellator. This is the machinery that turns the text and shapes
  the markup engine produces into triangles.
- **The Enlighten `EEDC` container loader** (`0x142e46a70`+, open): the
  "EEDC" magic, zlib-inflated, with a ~50-FourCC element table unpacked by
  the 71,117-B `FUN_142e4a780` — the runtime data-container half of the
  Enlighten belt that passes 247–251 read the solve core of.
- **The AWS S3 client configuration** (`0x142e47c40`+, open): the
  aws-cpp-sdk S3Client key set (`access_key`/`secret_key`/`region`/
  `bucket`/`endpoint`/`virtual_addressing`/`use_ssl`), an XOR-8-obfuscated
  credentials blob, and two deliberately junk-injected decode loops that
  Ghidra cannot fully disassemble.

The cmark engine itself is closed; the texture-format/image tier, the EEDC
loader and the S3 client remain open ahead of the cursor (pass 272 end:
`0x142e4a780`).
*(Still open 2026-12-22 thread audit: split verdict — the EEDC loader read at pass 273 (the runtime-object master builder FUN_142e4d920, ranges/0x142e4cc60-0x142e75220.md); the S3 builders and the Contentful response side remain OPEN (pass-275 record) and are CODE_MAP §B residual data-side threads)*

## Where the evidence lives

- Pass 271 record: `ranges/0x142de65a0-0x142e16340.md` (the renderer half,
  the node-kind grammar, the wrap master).
- Pass 272 record: `ranges/0x142e16440-0x142e4a780.md` (the parser core, the
  utf8proc giant, the inlines half, the scanner band, the identification and
  the correction).
- Corrections ledger entry 130: `SYNTHESIS.md`.
