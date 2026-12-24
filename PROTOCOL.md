# Systematic .text read — protocol

Goal: consume the entire decompiled `.text` of `Overwatch_clean.exe` in order, and
leave one detailed record per pass. Nothing skipped, nothing sampled.

## Source

Everything a pass needs is in this repo: `chunks/` (the corpus), `index.json`, `state.json`,
`strpool.tsv` (the decoded string pool, ledger 29), `strings_*.tsv` (address→text→function,
`.rdata` plaintext included), and `image/Overwatch_clean.exe` (the image bytes records
quote — below). The decompiler output (`corpus/b5120..b5167`, 119,757
`.c` files) and `tools/flood_build.py` that repacked them into `chunks/chunk_NNNN.txt` are
provenance only: no script here reads them.

`image/` holds the client image `Overwatch_clean.exe` itself — 65,682,640 B, sha256
`e02f89fd1df5512b…63e5037`, with its section table parsed from the file's own PE headers
by `scripts/img.py`. That identity is the **clean/unpacked** image, the one the corpus was
decompiled from. The retail `Overwatch.exe` (`e4472f75a11f035c…32e49cd5`) is byte-identical
everywhere except `.text`, which is encrypted there (**0** bytes differ outside `.text`'s
raw range; `.text` reads 7.98 bits/byte instead of code) — so the retail exe can be
passed as `OW_IMAGE` for data-section reads only. `img.py` enforces that: `.text` reads
from the retail exe return nothing with a one-line warning, and any third build is
refused outright rather than silently mixed in. All raw-VA reads go straight to the image
(default `image/Overwatch_clean.exe`, `OW_IMAGE` overrides): `python scripts/img.py stats`
prints the identity/section table and `selftest` decodes the strings pass 77 quoted.
Code is still read from the decompiled corpus; the image's `.text` is available for
byte-level re-checks, and `pdata_gaps.py` reads the whole `.pdata` unwind table for its
gap verdicts.

`../../corpus/b5120..b5167` — 119,757 Ghidra `.c` files, one per function, named by entry
address. `../../tools/flood_build.py` repacks them into `chunks/chunk_NNNN.txt`:
function-aligned, ~128 KiB raw each, ordered by entry address.
**The byte-identical one-line `/* WARNING: Removing unreachable block … */` comments
were stripped from the chunk bodies on 2026-11-21** (`../../tools/flood_strip.py`; 668,998
lines / 42.1 MB; per-chunk `raw_bytes`/`dropped_lines` in `index.json`). Chunk names,
boundaries and every code line are unchanged — no read-state was affected.

    files 119757  chunks 2228  raw bytes 325787798  post-strip bytes 283641819

`index.json` → per chunk: byte count, first/last `// <addr>_FUN_<addr>`.
That index is the source of truth for coverage; never count by eye.
`state.json` → machine ledger: `next_chunk`, per-pass entries, cumulative
totals, all registration hashes, `max_text`. Never hand-accumulate numbers.
`scripts/pass_next.py` → range picker: start chunk (or `state.json.next_chunk`) + `--max` KiB
cap (default 1200) → printed chunk range, `.text` range, `pass_measure.py` command, record
path — and writes the same block to `NEXT.txt`, the file `CODE_MAP.md` points at for the
resume range. Regenerate it after every `--update`; `state.json` is only read.
`scripts/gap_report.py` → gap classifier, same chunk range in: every inter-entry gap as
padding (≤16 B) / `size=` (≤1 KiB) / **giant** tail / **offcut** body / **hole**, with byte
totals, so a record quotes it instead of classifying gaps by hand. `--offcuts` sweeps all
chunks for mentions inside each >1 KiB gap and diffs them against every decompiled entry, so
a reference from an unread chunk reclassifies a range-only "hole" as an offcut body. The
`window reach:` line (ledger 53) lists the three entries whose own non-`call` stamps reach
furthest past their `size=` (≥3 stamps, `.text` band only) — the far-window watch list. Read-only.
`scripts/pass_measure.py` → the canonical measurement; its block carries the `largest (text):` /
`corpus max:` lines (declared `(NNNN B)` text size, not `sum_size (binary)`, which sums the binary
`size=` fields) against `state.json.max_text`, and
`--maxscan` ranks the whole corpus and seeds that field, so "is this the corpus maximum" is
quoted, never hand-grepped (ledgers 37/38/47/48). The `max refs:` line is the standing
corpus-wide crossref of the range max. `--json` prints those facts as one canonical object
plus a 16-hex `digest` over the range facts only (`corpus_max` is printed but not hashed, so
the digest survives a later `--maxscan`), so a record can cite the digest instead of pasting
the block. Every printed `zones:` row starts with `id=z<start-address>` (e.g.
`id=z0x14158f4c0`), a stable id derived from that zone's first entry address; cite it
instead of a bare ordinal. `facts()`/`--json` are unchanged (same id = `z` +
`runs[i][0]`), so the digest still verifies. Read-only; `--json` cannot be combined
with `--update`/`--init`. `--update` is forward-only and refuses ranges overlapping
recorded passes or already-counted chunks below `state.json.next_chunk`; `--init A B`
rebuilds the ledger as pass A–B and requires confirmation (`yes` interactively or
`--yes`/`--force`) before wiping an existing pass history.
`scripts/crossref.py <symbol>` → corpus-wide cross-reference: the defining entry, every
function that mentions the symbol with its chunk and hit count, and the compact chunk list;
a short bare hex run (`143b94`) matches as a prefix, so a band is one query. This is the
"grep forward for X" open-thread query (threads 2, 9, 11, 17); `pass_measure.py` runs it for
the range max of every pass (`max refs:`). Read-only.

`scripts/pass_index.py <first> <last>` → the six blocks above in **one read-only
run**: measure, gap report, XOR-8 strscan + tally, vtable census, `d4f70` argument
families, and the explicit `crossref 0x<range max>` block. Every section is byte-identical to
the standalone script it replaces and carries that script's `== … ==` banner
(`fam_scan`'s and the vt census's banners are their own — the old fam copies printed only
the body), so a record quotes a section exactly as if it had run that script alone. The measure
block and the crossref section share **one** corpus scan of the range max, so
`max refs:` cannot drift from the crossref. `--only measure,gap,strscan,vt,fam,crossref`
selects sections; `--gap-offcuts`, `--gap-check` and `--inplace` add the optional
variants. `scripts/fam_scan.py <first> <last>` is the parameterized replacement
for the per-pass `fam_<first>_<last>.py` copies, whose only difference was
`CHUNKS = range(...)` (one copy still carried the previous pass's name in its
docstring). Read-only: `--update` stays a separate `pass_measure.py` call.
`scripts/vt_census.py <first> <last>` → the pass's `PTR_tls_callback_0_143xxxxx` bands (Ghidra's
name for vtables, a symbol artefact) with **ctor/dtor pairing**: one line per band with the
functions that stamp it into an object (corpus-wide, with store offset and allocator size),
the deleting destructor found in the vt's own slot table (image bytes via `img.py`, with its
free size), and the slot/code counts. `+1` look-ahead chunk like `strscan --x8`; `--json` for
the same rows machine-readable. This is the census for passes where strscan is blind —
pass 136's chunk 1153 (the pass's biggest) has **0** XOR-8 rows but 74 vt refs in 49 bands:
the dtor/factory half of the object model is still mappable. Read-only.
`scripts/dumpva.py <addr> [n]` → raw image bytes at a VA: qwords with `.text`/string
resolution, or `--bytes` for a hex dump. The data-table half of a thread query (row stride,
fields, pointer vs code). Reads `image/` when the image is not reachable; an absent range
prints the `img.py export` command that would add it.
`scripts/fnread.py <addr>` → one corpus body by entry address: header (`size=`, callers,
lines/bytes) + body, `--stats` for the header only, `--stamps` for its address lines. The
body half of a thread query; a missing file means no decompiled body for that entry.
`scripts/pdata_gaps.py <gap_start> <gap_end>` (or `--range LO HI`) → re-checks a >1 KiB
gap against the image: gap-byte composition (int3/nop/zero), `.pdata` unwind records that
cover it, and whether the gap is a body tail/funclet of a function already read or a
stub table. `gap_report.py` says "hole" from corpus text alone; this says whether the
bytes are actually missing code. Ledger 75.

(Not to be confused with `../flood.py` — the byte-budget corpus streamer with
`../flood_cursor.txt`, a separate mechanism.)

## Pass

One pass = the chunk range printed by `python scripts/pass_next.py` (fills chunks up to a
`--max` KiB cap, default 1200; post-strip chunks run ~5.6–590 KB, so the count varies). Trust
the script, not a remembered chunk count. You have a
1 million-token context in total for the whole session.

0. **Before the pass**, read `CODE_MAP.md` in full, plus the most recent record in
   `ranges/`. Update both after the pass. `SYNTHESIS.md` (corrections ledger + cumulative
   synthesis) is read at milestones and on demand, the same contract as `docs/` — do not
   read it before an ordinary pass, and do not copy it back into `CODE_MAP.md`.
1. Read every chunk in the printed range completely (or stop at a stated boundary and say so).
2. Run `python scripts/pass_index.py <first> <last>` from this repo root — one read-only
   invocation prints the six index blocks below (measure, gaps, XOR-8 strscan + tally,
   vtable census, `d4f70` families, range-max crossref), each byte-identical to its standalone script;
   the standalone commands in the "Scripts" section above remain the definition of a
   block and the way to spot-check it. Read the measure output alongside the chunks —
   it is the index to what was read (headline numbers, class and zone skeleton,
   registration/decrypt censuses, record-hash matches, the range's largest bodies against
   the corpus maximum), never a substitute for reading. For the record's gap
   caveat run `python scripts/gap_report.py <first> <last>`; add `--offcuts` when a gap could
   be an offcut body rather than a hole (it sees chunks outside the range). For the pass's
   decoded XOR-8 UI names run `python scripts/strscan.py --x8 <first> <last>`; it scans one
   chunk past `last` (`+ look-ahead`), so rows tagged `chunk_<last+1>` belong to the next pass.
   For the corpus-wide string map (decoded pool pages, plaintext `.rdata` rows, inline
   literals; address + reference function), run `python scripts/strindex.py`, then query its
   TSVs with `--find`/`--addr`/`--func`/`--chunk`.
   A `corpus max: NEW …` line is a claim, not a result: read the block's `max refs:` line
   (or run `scripts/crossref.py <addr>`) — no other function naming it means a single entry,
   any other function means check for an overlapping window (ledger 47).
3. Write one record: `ranges/<first>-<last>.md`, named by the `.text` addresses covered
   (from the script's `range:` line or `index.json`). **Quote the script output verbatim**
   in the record's headline-numbers section, or cite its `--json` digest
   (`measure digest <16 hex>`) plus fields quoted from the same `--json` run; do not retype
   its numbers.
4. No export step: the image is committed in `image/` and `img.py` reads it directly, so
   every byte a record quotes is readable from the repo alone.
5. Run `python scripts/pass_measure.py <first> <last> --update` to merge the pass into
   `state.json`, then update `CODE_MAP.md`: coverage row, open threads, next-pass watch
   items. A structural change (new ledger entry, revised synthesis) goes in `SYNTHESIS.md`
   instead, and only then. The resume range is
   `NEXT.txt`: regenerate it with `python scripts/pass_next.py` after `--update`, never
   hand-edit it. Cumulative numbers in `CODE_MAP.md` come from `state.json` totals — never
   hand-added.

A pass may read ahead of the census (the script's classes are call-shape heuristics;
novel constructs will land in `other`): anything the script cannot classify must be read
raw and, if it is a new construct, given an address boundary in `CODE_MAP.md`.

## Milestones and findings

The pass loop is optimized for carrying read state, not for explaining the system to a
new reader. `docs/` is the prose companion: one page per subsystem, no line budget,
updated only at **milestone passes** — when a named subsystem closes (for example the
registry machine at pass 27), when a named tier ends (the UI-window engine at pass 38,
the settings/menu/social tier at pass 43), or when the user asks. Do not update `docs/`
on an ordinary pass, and do not read it instead of `CODE_MAP.md` before a pass.

At a milestone, write conclusions with addresses and link the records that carry the
evidence. Keep it plain prose; do not paste measure blocks, do not recompute totals, and
do not turn it into a second pass log. Add a page when a subsystem has no home, and list
it in `docs/README.md`. The findings pages are not part of the `CODE_MAP.md` line budget.

## Recording rules

- Every claimed fact is either **evidence** (visible in the text / measured) or
  **inference** (shape-based guess). Label inferences inline; never build a later
  pass on an unlabelled inference.
- Zone boundaries get an address. If a zone starts at `0x1400ff620`, say so; cite a
  zone by its stable measure id (`z<start-address>`, printed as `id=...` in `zones:`),
  not a bare ordinal, since narrative numbering can differ between records.
- Numbers must be reproducible: either quoted from `scripts/pass_measure.py` output or
  from `index.json`/`state.json`. Records may cite only scripts that exist in the repo,
  and must quote their output rather than paraphrase. No hand-computed cumulative
  arithmetic — that is what produced the earlier 931,009/116,193-class slips.
- Unresolved things are recorded as open threads with the cheapest next query,
  not omitted.

## The most important thing

It's all done to understand the underlying logic and what it does. When others read your
findings they should have a clear view of what the given range contains and what it's for.

## Context budget

Do **not** guess how much context is used — the guess is wrong, usually badly. The number
is reported externally (harness usage counter); ask for it or be told. Planning a pass on
a guessed figure is how a pass gets cut in half.

## Cumulative index

`CODE_MAP.md` (this directory) is the cumulative index; it is kept to a hard ≤150-line
AND ≤45 KB budget: files, coverage, one-line conventions, reading rules, the three
open-thread lists (far-band watch / current tier / closed-dormant rolls), next-pass
instructions. Per-pass narrative, per-pass "adds" rules and strscan ratios live ONLY in
`ranges/`; the 2026-12-02 slimming audit is `CODE_MAP_ARCHIVE.md` §Thread audit.
`SYNTHESIS.md` holds the corrections ledger (cited entries live; uncited ones archived to
`CODE_MAP_ARCHIVE.md` §II) and the tier index; the long-form cumulative synthesis is
`docs/cumulative-synthesis.md`, under the same contract as `docs/` — read at milestones and on demand, never before an ordinary pass —
and its ledger numbers are the stable citation ids records use (`Corrections 47`,
`ledger 75`), so entries are never renumbered. Per-pass narrative, highlights and method
notes live only in `ranges/`. `state.json` is the machine ledger behind every cumulative
number.
The long-form map through pass 15 is preserved in `CODE_MAP_ARCHIVE.md`. The reader-facing
prose findings live in `docs/` and are not part of either budget; see `docs/README.md`.

Corpus: 325,787,798 raw index bytes → 283,641,819 post-strip; `.text` 42,864,695 B;
119,757 functions; 2,228 chunks (`index.json`).
