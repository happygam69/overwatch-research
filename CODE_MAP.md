# CODE_MAP — cumulative map of the systematic `.text` read
**Read in full before every pass; update after every pass. Hard budget: ≤150 lines AND ≤45 KB** (re-tightened 2026-12-02 from 194 KB: per-pass narrative, per-pass "adds" rules, strscan ratios and per-thread history now live ONLY in `ranges/*.md` — the map keeps one line per pass/tier plus the active thread lists; full audit of the move in `CODE_MAP_ARCHIVE.md` §Thread audit 2026-12-02). Cumulative numbers come from `state.json` — never hand-add. The corrections ledger lives in `SYNTHESIS.md` (read at milestones and on demand; ledger numbers are stable citation ids). Long-form archive: `CODE_MAP_ARCHIVE.md`; reader-facing prose: `docs/` (+ `docs/cumulative-synthesis.md`).
## Files
| file | role |
|---|---|
| `chunks/chunk_NNNN.txt` | corpus, address order; unreachable-block warnings stripped 2026-11-21 (counts in `index.json`) |
| `index.json` / `state.json` | per-chunk bytes/first/last (coverage truth) / machine ledger: next_chunk, passes, totals, reg_hashes, max_text |
| `scripts/pass_next.py` / `NEXT.txt` | resume range from `state.json.next_chunk` + the `--max` cap; `NEXT.txt` is its generated output — never hand-edit |
| `scripts/pass_measure.py` / `ranges/*.md` | canonical per-pass measurement (quoted verbatim or `--json` digest; `max refs:` = auto-crossref of the range max) / per-pass records — the evidence base AND the home of all per-pass narrative |
| `scripts/gap_report.py` | per-range gap classes (`giant`/`offcut`/`hole`; `--offcuts` = corpus sweep) + `window reach:` far-window watch list (ledger 53) |
| `scripts/dumpva.py` / `scripts/fnread.py` / `scripts/pdata_gaps.py` | raw VA dump (qwords + pointer/string resolution) / one corpus body by address / gap-vs-`.pdata` verdict — the thread-closure queries; all three read through `img.py` |
| `image/` + `scripts/img.py` | the image bytes records quote (`pe.json` pins the build; `slices.bin` = zlib windows + the whole `.pdata`): the image when reachable (`OW_IMAGE`), else the slices — keeps `dumpva`/`pdata_gaps` working on a bare clone |
| `strings_*.tsv` / `scripts/strindex.py` | corpus-wide string→address→function index (pool + `.rdata` plaintext + inline literals; `--find`/`--addr`/`--func`/`--chunk`); the `.rdata` table lives only here |
| `SYNTHESIS.md` / `docs/*.md` | corrections ledger (stable ids; cited entries only, rest stubbed to the archive) / reader-facing findings incl. the cumulative synthesis; both no line budget, milestone-and-on-demand only |
## Coverage
**Per-pass narrative, findings detail, hole/offcut tables and strscan ratios live ONLY in the record named in each row.** Four rows are re-reads (13–14, 81, 82, 83) — never re-run a counted range through `--update` (ledger 5); the re-read detail is in their records.
| pass | chunks | `.text` range | functions | record + one-line gist |
|---|---|---|---|---|
| **13–14 (re-read)** | `0100`–`0115` | `0x140262050`–`0x140298a20` | 723 | `ranges/0x140262050-0x140275350.md` + `ranges/0x140275450-0x140298b11.md` — schema tier **generation 0** (the dense registration block, skeleton laws `src = root−0x20`, `seal == [root+8]`); **do not `--update`** |
| 23–63 | `0193`–`0579` | `0x1404192e0`–`0x140b478f0` | 17,592 | rows 23–33 archived; `ranges/0x14069bb80-…` … `ranges/0x1409f4bc0-0x140a0da80.md`; `ranges/0x140a0e700-…` … `ranges/0x140b2b800-0x140b478f0.md` (57 query-only) |
| 64–80 | `0580`–`0720` | `0x140b47d80`–`0x140d84290` | 4,835 | `ranges/0x140b47d80-…` … `ranges/0x140d67af0-0x140d84290.md` (incl. the entity-view band 69–74, `docs/entity-view-runtime.md`) |
| 81–84 | `0721`–`0747` | `0x140d844a0`–`0x140de7050` | 522 | `ranges/0x140d844a0-0x140d9c1f0.md` + `…0x140d9c280-0x140db10d0.md` + `…0x140db2e30-0x140dc7700.md` + `ranges/0x140dc7ce0-0x140de7050.md` — entity-front/world-anchor stratum, the angular-interval visibility compiler, per-target scorer, weapon/probe service belt; rows 81/82/83 re-read in full 2026-12-04 (detail in the records); **do not `--update` row 83** |
| 85–88 | `0748`–`0781` | `0x140de7350`–`0x140e87ba0` | 1,689 | `ranges/0x140de7350-…` … `ranges/0x140e61700-0x140e87ba0.md` (88 = widget attach/emit engine CLOSED) |
| 89–92 | `0782`–`0808` | `0x140e87e60`–`0x140f147b0` | 1,474 | `ranges/0x140e87e60-…` … `ranges/0x140efa660-0x140f147b0.md` (overhead-marker tier, solver belt, object cache, movement/collision, AABB BVH, path emitters) |
| **93–95** | `0816`–`0837` | `0x140f17280`–`0x140f88dc0` | 1,828 | `ranges/0x140f17280-0x140f3a330.md` + `ranges/0x140f3a480-0x140f5daf0.md` + `ranges/0x140f5db80-0x140f88dc0.md` — ProTelemetry/Bleep protobuf tier CLOSED (65 classes / 44 units, pb 2.6.1); `.owreplay` `'prp'` v11 container tier; **STU schema descriptor tier opens** |
| 96–101 | `0838`–`0884` | `0x140f89220`–`0x1410fc870` | 3,885 | `ranges/0x140f89220-0x140fc7240.md` … `ranges/0x1410c0670-0x1410fc870.md` — schema-tier generation-1 core (container/record library, reflection walker, 98 descriptors/registrars, consumer + producer halves, ~120 default-value ctors); T95-5/T96-2 CLOSED, schema API **forward @1596–1599** |
| **102** | `0885`–`0892` | `0x1410fcd40`–`0x1411377c0` | 798 | `ranges/0x1410fcd40-0x1411377c0.md` — 91 descriptors / 413 rows; fifth root `&DAT_143e45e10`; STU unlock/store schema |
| **103** | `0893`–`0899` | `0x141137800`–`0x14116e3e0` | 623 | `ranges/0x141137800-0x14116e3e0.md` — entity/hardpoint/targeting generation; parents = engine-core bases registered at chunks 0048–0050 |
| 104–108 | `0900`–`0937` | `0x14116eaa0`–`0x14125d370` | 5,877 | `ranges/0x14116eaa0-0x1411b6bf0.md` … `ranges/0x141226320-0x14125d370.md` — enum half; generated class-vtable library (861 stubs / 764 factories, 58 % stub-table gaps); descriptor BSS `0x143d2fd20`–`0x143d7ab60`; content generation 2; `STUCriteriaType` 36-value enum; byte-lane FNV-1a pair |
| **109** | `0938`–`0945` | `0x14125d650`–`0x1412a4230` | 683 | `ranges/0x14125d650-0x1412a4230.md` — library consumer half; generic-instantiation belt; container library #1 |
| **110** | `0946`–`0953` | `0x1412a4260`–`0x1412e0300` | 922 | `ranges/0x1412a4260-0x1412e0300.md` — consumer band over the `0x143e32f90`–`0x143e45cb0` shared BSS parents |
| **111** | `0954`–`0961` | `0x1412e04d0`–`0x14131c6a0` | 779 | `ranges/0x1412e04d0-0x14131c6a0.md` — registrar-giant band; T110-2 CLOSED (`&DAT_142f7aa00` = null type-object sentinel) |
| **112** | `0962`–`0969` | `0x14131d670`–`0x14135a770` | 645 | `ranges/0x14131d670-0x14135a770.md` — hero-ability view-model generation; first out-of-line container library |
| **113** | `0970`–`0977` | `0x14135a810`–`0x14139a5d0` | 477 | `ranges/0x14135a810-0x14139a5d0.md` — flat-record generation (170 records, the tier's widest); shared root `&DAT_143e99d90` |
| **114** | `0978`–`0985` | `0x14139a8a0`–`0x1413d3250` | 722 | `ranges/0x14139a8a0-0x1413d3250.md` — 26 enum builders; container library master half read (T112-2 CLOSED) |
| **115** | `0986`–`0992` | `0x1413d3380`–`0x14140e3b0` | 609 | `ranges/0x1413d3380-0x14140e3b0.md` — registrar-giant generation; `d4f30` flag family widens (T115-1) |
| **116** | `0993`–`0999` | `0x14140f2b0`–`0x14144cca0` | 353 | `ranges/0x14140f2b0-0x14144cca0.md` — enum-giant 184,668 B (`STULogicalButton`); widget-container belt |
| **117** | `1000`–`1007` | `0x14144d460`–`0x14148e6a0` | 601 | `ranges/0x14144d460-0x14148e6a0.md` — STUTexture-family registrar giant generation |
| **118** | `1008`–`1014` | `0x14148f6d0`–`0x1414d8db0` | 464 | `ranges/0x14148f6d0-0x1414d8db0.md` — STUTexture 2nd wind + lifecycle belt; the "enum wave ends" call REFUTED |
| **119** | `1015`–`1022` | `0x1414d8e40`–`0x141517240` | 596 | `ranges/0x1414d8e40-0x141517240.md` — record grammar #5 (uniform-array); two-bitset widget family; enum wave full width |
| **120** | `1023`–`1029` | `0x1415175e0`–`0x141555470` | 448 | `ranges/0x1415175e0-0x141555470.md` — enum giants 274,807 B (285 values) + 138,602 B; 2nd far-BSS parent `&DAT_1441e22d0` |
| **121** | `1030`–`1037` | `0x141556510`–`0x14158f130` | 864 | `ranges/0x141556510-0x14158f130.md` — widget-runtime + view-model container belt (36 strides `0x50`–`0x608`) |
| **122** | `1038`–`1045` | `0x14158f4c0`–`0x1415cc8e0` | 323 | `ranges/0x14158f4c0-0x1415cc8e0.md` — owner-inline generation #7 (sole parent `&DAT_1441e22d0`); `d4f70` 6th arg = count\|flags bitfield (T122-2) |
| **123** | `1046`–`1053` | `0x1415cca40`–`0x141603b80` | 355 | `ranges/0x1415cca40-0x141603b80.md` — enum-giant band (105,039 B / 108 values); wrapper belt end-to-end (T122-1 CLOSED) |
| **124** | `1054`–`1061` | `0x141603c40`–`0x141632bd0` | 764 | `ranges/0x141603c40-0x141632bd0.md` — wrapper belt COMPLETE; generation #8; first descriptor-driven default-apply `FUN_141624ab0` |
| **125** | `1062`–`1069` | `0x141633110`–`0x1416763f0` | 949 | `ranges/0x141633110-0x1416763f0.md` — enum wave (`STURankedTier` named); default-apply family (T124-2 CLOSED) |
| **126** | `1070`–`1077` | `0x141676b80`–`0x1416b4710` | 553 | `ranges/0x141676b80-0x1416b4710.md` — Wwise sound-bank + stats + statescript graph schemas; 10 named enums |
| **127** | `1078`–`1085` | `0x1416b49e0`–`0x1416f4e40` | 688 | `ranges/0x1416b49e0-0x1416f4e40.md` — statescript registrar belt (`d4f70` ×800, then a record high) |
| **128** | `1086`–`1093` | `0x1416f4e80`–`0x141736a30` | 623 | `ranges/0x1416f4e80-0x141736a30.md` — statescript widest (204 records, `d4f70` ×909); far-BSS parent band `0x144005xxx`–`0x14402bxxx` |
| **129** | `1094`–`1101` | `0x1417370e0`–`0x14176e370` | 1,088 | `ranges/0x1417370e0-0x14176e370.md` — statescript belt; T128-2 ANSWERED (old-band `cd360` registrars @0177–0182) |
| **130** | `1102`–`1109` | `0x14176ebf0`–`0x1417b0150` | 825 | `ranges/0x14176ebf0-0x1417b0150.md` — statescript/schema belt: T129-1 look-ahead read (range max `FUN_141770cc0` 26,031 B / 0x28 rows); `d4f70` ×697 (new record); out-of-line container library (array + Hash-C index + FNV-1a-64 chain); `MRECmpImpl` = the tier's first RTTI-named class |
| **131** | `1110`–`1117` | `0x1417b01d0`–`0x1417ed3b0` | 753 | `ranges/0x1417b01d0-0x1417ed3b0.md` — T130-1 CLOSED (`FUN_1417b1710` grow master + the 111 pages); container libraries #3/#4/#5 (0x40/0x18/8-B + 0x20-B + 0xb0-B rows); the w=8/4/0 width family opens; the `PTR_LAB_` slot family; parents climb to `&DAT_144073920`+ |
| **132** | `1118`–`1125` | `0x1417ee480`–`0x14182c5f0` | 740 | `ranges/0x1417ee480-0x14182c5f0.md` — T131-2 CLOSED (library-#5 grow master `FUN_141805a50` + resize twin `FUN_141800cf0`, callers @1116); the parentless row-descriptor roots (container rows are schema-described; STUIdentifier + new owner `STU_51BAFC27` at offset 0); doubly-nested two-stage accessor chains; w=8 wave #2 (`&DAT_1441e1bb0` only, 4-byte tails); new 6th-arg forms `0x4000000` ×10 + count-4 ×2 |
| **133** | `1126`–`1133` | `0x14182c8c0`–`0x141867760` | 1,221 | `ranges/0x14182c8c0-0x141867760.md` — registrar half thins (`d4f70` ×276); 3 new named owners `STUStat`/`STUVoiceLineSet`/`STUVoiceLine`; the def-ahead grow/move chain CLOSED (9 row-width families); 11-value enumtype twins |
| **134** | `1134`–`1141` | `0x1418679a0`–`0x14189d820` | 1,237 | `ranges/0x1418679a0-0x14189d820.md` — weapon/trace-schema giant generation (`FUN_141896780` 64 rows / `FUN_14189b910` 52 / `FUN_141893320` 34); `d4f70` ×516; 6th-arg family widens (`1/2/4/0x20`); byte-stride `d4f30` runs; named owner `STUEntityDefinition` via new `d5040` builder |
| **135** | `1142`–`1149` | `0x14189e000`–`0x1418ddba0` | 498 | `ranges/0x14189e000-0x1418ddba0.md` — named-owner record belt (13 new owner types: `STUHero`/`STUSkin`/`STUCelebration`/`STUUnlock`/`STULoadout`/`STUModel`/…; 377 named strscan rows — the tier's largest); T134-1 CLOSED (`d5040` 4th arg = owner hash, one member of an 8-strong owner-getter family); w=0/8 uniform-array widths; 6 new container row-width families (0x18/0x30/0x38/0x48/0x78/0x2b0 — the 0x2b0 = 19-sub-object composite w/ nested 12-elem arrays); `FUN_1418d46c0` = the ledger-36 tag **FNV-1a-64 generator** + `FUN_1418d4380` inserter; 2nd/3rd RTTI-named classes (`WaiterThread` beside `MRECmpImpl`); `FUN_1418db9e0`/`FUN_1418ddba0` call 37 distinct type-singleton accessors each |
| **total** | **1150 indices, `0000`–`1149`** | `0x140001000`–`0x1418ddba0` | **70,146** | machine-verified (`state.json` after pass 135): files 70,146, Σ `size=` 21,163,213; classes reg 7,956 / wrapper 1,978 / builder 1,723 / sorted 2,495 / atexit 2,405 / record 326 / other 53,263; 7,956 registration calls = 7,952 ciphertext + 4 plaintext (7,955 distinct; one plaintext hash ×2 — Corrections 16); `d4f30` **12,544** / `d4f70` **10,755** / `d4fb0` **8,117** / `c2d70` **7,837** / `c2d50` 326 / `c7880` **3,845** / `atexit` **3,937**; records 326. Passes 27–135 = consumer only. |
## Cross-cutting conventions (one line each; full detail in the named record / docs page)
| convention | rule — detail home | first seen |
|---|---|---|
| TLS guard + 181-B descriptor | magic-static epoch pattern, ×2,451 — pass-1..15 records | `0x140001000` |
| Registry primitives | XOR-40/XOR-8 decryptors; `{id,hash}` ×326; builder row layout; canary `d4f30/d4f70`; type-singleton `c7880` — `docs/registry-machine.md` | `0x1400fbf70` |
| Layer-4 rows | catch descriptor 181-B ×272; struct schema `{&name,off,size}` — pass-28 record | `0x1404f8720` |
| Masked ptr + sig scan | overlapping-instruction dispatchers; patch record `0x143b79640` — pass-29 record | `0x14053f9a0` |
| App object + settings | app `_DAT_143b7f410`, ~150 children; XOR-8 settings — pass-30 record | `0x140554220` |
| Logger/hash/handles | hash A/B/C; 0xfff-bucket table; generational 0x2000-slot table — pass-31 record | `0x1405601c0` |
| Containers | allocator `func_0x141c23490` / free `func_0x000140578190`; hash-D ×5 (ledger 32/40) — pass-31 record | `0x140558120` |
| Hotfix/components/spatial | 0x30-B hotfix record → SHA-256 — pass-28/31 records | `0x14056cd40` |
| Cvar/HUD/bitstream | cvar registrar 3-copy; replay = bitstream — pass-32/45 records | `0x140596b00` |
| Hash C + dispatchers | `h=(k*0x200000+~k)…& (cap-1)` — pass-32 record | `0x140599970` |
| Net/cipher/JSON (32) | 0x22-bit header; cipher `FUN_142454xxx`; JSON `FUN_140673120` — pass-32 record | `0x140654c50` |
| Entity/VFX/widgets + replay (33–34) | demo magic `0x7495174655b5d763` — pass-33/34 records | `0x140687fe0` |
| Party/store + telemetry/voice (35–36) | — pass-35/36 records | `0x1406c7b50` |
| Map/live-ops/UI + party client (37–39) | 12-state load machine; spawn solver; slot engine — pass-37..39 records | `0x1407691f0` |
| Event post (40) | app-service event bus, ids 0x22–0x54; 57: 68-row event→locale catalogue `0x143851c90` — pass-40/57 records | `0x1407d06a0` |
| Retire idiom + widget factory + entity root (41) | retire guard + create-stub pair + entity-root hash chain — pass-41 record | `0x1407fd0a0` |
| Name-window triple-mix = module-name registry (42; reclassified 92) | hash of a module-relative return address → lower-bound search; every "name-window" site is a caller — ledger 105 | `0x14082f100` |
| List API `0x1421exxx` (42→49) | the UI row model, ~60 members (ledger 58) — `docs/ui-windows.md` | `0x1408493b0` |
| JSON DOM + writers (43) / UI screen tier (43–48) | node ctors/readers/writers fully mapped; screen ctor/reconcile template; settings def belt; carousel/roster — pass-43 record; `docs/ui-windows.md` + pass-43..48 records | `0x14084f530` |
| Settings backend / JS bridge (49) | video settings state machine; 16-method JS bridge; camera chains — pass-49 record | `0x14094f840` |
| Store/loadout tier (50) | `StoreSystem_C` + loadout engine — `docs/engine-runtime.md` + pass-50 record | `0x14097f810` |
| Widget tier + gate-service map (51) | widget observers/value classes/screen stack; gate svc map — `docs/widget-attach-engine.md` + pass-51 record | `0x1409ab8e0` |
| Script/expression language (56) | 0x58-B AST nodes, interner, operator ladder, `CustomRestrictedWords.bin` — pass-56/57 records | `0x140a59460` |
| Marker/segment runtime (54–55) | segment giant cascade; FourCC bitstream sample tags; reason catalogues — `docs/overhead-markers.md` + pass-54/55 records | `0x140a0e700` |
| Widget class library + playback (53) / [VC] voice client + end-of-round + URL router (58) | 44 classes; draw trampoline; playback cmds; request rows; observer fan-out; `overwatch://` grammar — pass-53/58 records | `0x1409fc290` |
| Client view/camera engine (59/60) | view cache; 0x5a0-B camera object; pose-eval twins; math kit — pass-59/60 records | `0x140aa7f70` |
| HUD/UI data-provider belt (60–63) | 5-param providers → typed emits; iterator protocol; row engine — `docs/provider-belt.md` + pass-60..63 records | `0x140ac1e70` |
| World-side overhead-row engine + 'HCet' VM (65) | 0x90-B nameplate / 0x50-B health rows; 'HCet' float4 VM — ledger 83 + pass-65 record | `0x140b8e8b0` |
| Overhead-marker widget tier (89) | pointer-fold identity check; session-chain buckets; 0x50-B overlay row — `docs/overhead-markers.md` | `0x140e87e60` |
| AABB interval BVH + element-list + path emitters (92) | node layout; bit-trie; 5 window hosts of one trail/beam generator — pass-92 record | `0x140efa80` |
| Entity-view state fence + attach machine (91) | one sub-object per state bit; 26-arm kind factory; attach ladder — `docs/entity-view-runtime.md` | `0x140ed4df0` |
| ProTelemetry/Bleep protobuf tier (93) | generated pb 2.6.1 message API shapes — pass-93/94 records | `0x140f1f2c0` |
| Move/collision runtime + reason catalogue (91) | 4 region families; masters; reason pages `0x1438828d8–b1f` — pass-91 record | `0x140ee6580` |
| Object cache / handle tier (91) | TLS-slot-tagged refcount; three chained maps; clock-eviction cache — pass-91 record | `0x140ed85d0` |
| DOM provider belt + math belt (90) | ledger-36 chain inside-out; cubic/quartic solvers; path-evaluator twins — pass-90 record | `0x140ead780` |
| Replay (`.owreplay`) container tier (95) | `'prp'` v11 0x318-B document; six streams; zlib→DOM — pass-95 record | `0x140f74450` |
| Generated data-schema (STU) descriptor tier (95) | `d4f30/d4f70/d4fb0/c7860/c78c0/cdb90` API; XOR-8 name pages decode to `'Unknown'`; `FUN_140f80f80` = the corpus's most-referenced entry — pass-95 record | `0x140f7ade0` |
| Schema runtime (96–99) | 5th arg = record offset; type = parameterless singleton or `d56e0` node; descriptor `{+0x20 parent,+0x28 rows,+0x98 count}`; `+0x48` construct-at-address; default-ctor belt + chain walk — pass-96..99 records | `0x140f89220` |
| Schema builder APIs + descriptor layout (97/98) | generation 0 lacks the later half; rows insertion-sorted by offset; parent forest; enum builder grammar — pass-97/98 records | `0x140fcd1c0` |
| Scalar-record generation + enum wave (102) | flat records over `&DAT_143cfa130`; hash-set/visitor pair; five roots — pass-102 record | `0x141122ad0` |
| Type-node + engine-core parents (103) | page-resident `{payload,vt}` nodes; engine-core bases at chunks 0048–0050 — pass-103 record | `0x14114d8a0` |
| Generated class-vtable library (104+) | 35-B ctor stubs + factory twins; per-generation vtable bands; callers=0 = forward consumers — pass-104..106 records | `0x14116eaa0` |
## Reading rules (persistent laws; per-pass "adds" live in the records)
- **Numbers**: quote `pass_measure.py` verbatim or cite its `--json` digest (ledger 56); cumulative totals from `state.json` only; `size=` is not coverage (ledger 30); zones print only runs ≥3.
- **Windows**: `chunk_bytes/size= > 20` ⇒ window chunk (ledger 47); giant duplicates = one cascade (ledgers 39/49/57); raw-header hosts — check `size=` and `index.json` raw/dropped before discounting (ledgers 78/79); far-window stamps are unread-region pointers, never coverage; `window reach:` = the ledger-53 watch list.
- **Holes**: a ≥1-KiB hole is a Ghidra entry artifact until `pdata_gaps.py` says otherwise (ledger 75); a hole's start address names the entry *before* the span; quote hole bytes as "no entry", never "unread code".
- **Fabrications**: never add `0x826eb8xx`, `0xca334801`, `0x826eb8xx`-class constants or offcut-call addresses to a band table (ledgers 20/66/67/87); `func_0x…` = code ahead of the cursor or no body in the dump — never "missing"; `PTR_tls_callback_0_` = a Ghidra symbol artefact; `STU_<HEX>` = an own-hash spelled out, carrying no information.
- **Schema tier** (95–129): a 180–390-B `TLS-guard → vt store → atexit → 1421c7880` body is a **type-singleton accessor** (printed arg = register noise; may be two-stage); `c2d70`'s 1st arg is a per-TU **scratch slot**; every row-type builder's 1st arg is the **element/struct size**, its 4th the owner hash; `d4f70`'s 6th arg = **count**, 8th = **width\|flags** (`0/1/2/4/8` counts, `0x10/0x20/0x40` flags — resolved at 135); enum ordinals are **not injective**; `roots:` prints **row bases** for parentless records — read the parent off `desc+0x20`; parents/roots can live in **any BSS band incl. past `0x14400000`** (`dumpva` refuses = BSS); a container library may be **out-of-line** (wrapper ≠ body); old-tier vtables reappear as row vtables; `&DAT_142f7aa00` = the null type-object sentinel; the `-0x5dd7888a`→0 adapter arm is the universal "unhandled field → zero" sentinel; the `0xc88…`-class two-qword tags are **FNV-1a-64 name digests** (generator `FUN_1418d46c0`, pass 135).
- **Strings**: `strscan` under-reports mixed XOR-8 catalogues and shows schema pages as `'Unknown'` — always pair with `strindex.py` (per-pass ratios live in the records).
- **Claims**: every fact is evidence or labelled inference; zone boundaries get an address; a `corpus max: NEW` line is a claim until `max refs:` shows no second namer (ledger 48).
## Open threads
**Rebuilt at the 2026-12-02 slimming** (345 ids audited). Full per-thread definitions and cheapest queries live in the pass records — each record opens/closes its own `T<pass>-x`. This section carries only the three lists that matter per pass.
### A. Far-band watch list — targets in unread chunks; closure = the cursor reaches them
| thread | target (chunk) | subject |
|---|---|---|
| T95-5 = T96-6 = T97-2 = T98-1 | schema API `0x1421c1ca0`–`0x1421d88c0` (**1596–1599**) | the whole builder/finish/enum/type-getter API — read the four chunks as one unit; also closes T96-3/T99-7/T101-6/T101-7/T103-7/T104-3/T104-5/T105-3/T106-5/T115-1/T116-1/T121-2/T122-5 |
| T103-1 | 4th builder `0x1421cd360` (**1597**) | the accessor/property registrar (defs `FUN_140185fb0`/`FUN_1401892e0` @0048–0050 already read) |
| T58-1 | `0x1422b2e60` (**1637**) | console driver / `0x1422a/b` message library (T58-5) |
| T68-5 | `0x142364xxx`/`0x142365xxx` (**1680**) | metric subsystem (registration/gauge/intrusive list) |
| T93-5 | `0x1423fb…`–`0x1423ff…` (**1704–1705**) | protobuf 2.6.1 runtime |
| T32 (T32–34) | far windows `0x142045667` (**1503**) / `0x14213f7df` (**1573**) + serializer `0x142388ab0` (**1687**) | the machinery bodies; the rest are `func_0x…` |
| T44-2/T49-2/T49-3/T49-5 | hashes `0x142697480`/`0x142159220` (**1530s–1560s**) | writer def regions |
| T46-6 | `0x14214dc60` (**1560s**) | widget tag |
| T50/T51 + T50-3 | render-math `0x142069a20`–`bc4` (**1516**) + `0x1420d0xxx`; CDN host `0x141bbbd70` | render tier + CDN |
| T60-1 | `0x141941500` (**~1310**) | array-iterator protocol's DOM consumer |
| T62-1 | `0x1421571e0` (**~1560**) | the row engine's DOM sink (`0xd800…` namespaces) |
| T64-5 | `0x141c24170` | FNV-1a anti-tamper gate globals |
| T66-1 | `0x141c232f0` | `0x1441bace0` dispatch-array writer |
| T69-2 | `0x142dfc…`/`0x142e0…` (**2183**) | Jam library (no corpus body?) |
| T80-3 | `0x141baff30` | the factory allocator's own region |
| T81-8/T91-4 | sweep API `0x141af0070`/`141adca30`/`141add2d0`/`141b15ca0`+ | sweep-triangle API + 0x560-B object |
| T89-3 | curve store `0x141c57650/70` | `DAT_14415fbe0` int/float-key fillers |
| T95-4 | `0x14213f510` | replay-document registry `_DAT_143c396e0` |
| T95-8 | `0x142389a60` (**1687**) | `FUN_140f79350`'s sink + `*err=9` space |
| T102-8 | `0x141b425d0` | the ctor wave's second call |
| T103-9 | `0x14190dd40` (**~1300**) | forward type provider |
| T105-6 | `0x141bb8e80`/`0x141bba6a0` | type-node slot map + 0x20-B string ctor |
| T122-4 | `0x141baff30`/`0x141bb8e80` users | the 9th-arg `0x80` d4f70 rows (4 sightings) |
| UI tier | material `0x142cb4c20` (**2122**, body absent, 9 consumers); `0x140c6` input; `0x1409b` appliers | carried from the UI passes |
### B. Current tier (statescript/schema belt) — live watch items; definitions + cheapest queries in the named record
- **T135-1/2, T134-1 CLOSED (d5040 4th arg = owner hash; the 8-member owner-getter family `eaf40`/`111080`/`f7b6f0`/`140f94900`/`1c7660`/`d5f90`/`d6080`/`d6170`), T134-3 answered (the "count|flags" 6th/8th args are two fields: 6th = count `0/4/2/1/0x10000000`, 8th = width\|flags `2/4/0/8/1/0x10/0x20/0x40` — w=0/8 = uniform-array rows ×35 in the two 49/48-row closers), T133-2 advanced (0x2b0-family roots `&DAT_14410f1e0`/`&DAT_14410ef20` are shared-BSS parents), T132-2 advanced (owner pool 19+ named members; `STU_51BAFC27` still unseen), T130-2 advanced (`FUN_1418d4380` = the hash-chain inserter beside `FUN_1405d8900`)** — `ranges/0x14189e000-0x1418ddba0.md` (pass 135 = the named-owner record belt: 13 new owner types, 377 named strscan rows; the ledger-36 tag **FNV-1a-64 generator `FUN_1418d46c0`** + 5 tag classes `0xc88…`/`0xd80…`/`0x400…`/`0x690…`/`0x400…`; **6 new container row-width families** 0x18/0x30/0x38/0x48/0x78/0x2b0 — the 0x2b0-B row is a 19-sub-object composite with two nested 12-element 0x80-stride arrays (`FUN_1418d9b00`); 13 two-stage accessor-getter families (`c7880` ×121); 2nd/3rd RTTI-named classes `WaiterThread`/`MRECmpImpl` ×12 dtors; `FUN_1418db9e0`/`FUN_1418ddba0` call **37 distinct type-singleton accessors each**; 7-lane byte-stride `d4f30` tail @0x298–0x2a2; enumtype ordinals now include powers-of-two (bit-flags) and non-zero-first forms).
- **T134-1..3 (T134-1 CLOSED at 135; T134-3 answered at 135), T133-1 (no re-sight), T133-2 advanced, T132-2 (owner pool now 6: +`STUEntityDefinition` via new `d5040` builder), T131-1 narrowed, T130-2 extended** — `ranges/0x1418679a0-0x14189d820.md` (pass 134 = the weapon/trace-schema giant generation: `d4f70` ×516, range max 64 rows; **byte-stride `d4f30` runs** — 4–8 one-byte rows per giant, the `m_filter` grammar; the ledger-36 tags written **as defaults**; container push family +8 row widths + two-stage accessor getters + a **`PTR_LAB_…` second slot table**; third walk root `&DAT_143eb6aa0`).
- **T132-1..3, T131-1/4/5 advanced, T130-2 remainder, T129-x remainder** — `ranges/0x1417ee480-0x14182c5f0.md` (T131-2 CLOSED at 132: library-#5 grow master + resize twin read in-range, callers @1116; the **parentless row-descriptor roots** — owner rows (`STUIdentifier` def @0837, `STU_51BAFC27`) sit at offset 0; doubly-nested two-stage accessor chains; w=8 wave #2 (`&DAT_1441e1bb0` only, 4-byte tails); 6th-arg `0x4000000` ×10 + count-4 ×2; the `0xaf00000000000a6` tag).
- **T124-1** (generation #8 continuation), **T122-2** (resolved at 135: 6th arg = count, 8th = width\|flags), **T120-2/3**, **T118-3/4**, **T115-1**, **T114-1**, **T108-1/3/4/5** — definitions in their pass records; every one is checked against each new pass's measure block. **Keep checking**: T126-2, T112-1, T117-1, T118-1, T116-2, T108-2, T110-2/T105-2/T96-4 (`&DAT_142f7aa00` sentinel family), T103-9.
### C. Closed / dormant rolls (one line each; reopen only on a re-sighting)
- **Closed in records, was still listed open (dropped 2026-12-02)**: T44-1 (pass 88), T69-3 reader half (92; writer half = T89-2, list A), T81-1/2, T82-1/2 (83), T100-7 (101), T103-6 negative (103), T124-2 (125), T128-5 half (129). Already-marked-closed: 39 ids (T20, T54-1/3, T55-2/3, T56-1/2, T60-2, T61-2, T63-1, T65-7, T67-2/8, T86-3, T87-4/5, T89-1, T90-1/4/5/8, T92-1/7, T93-1, T95-1/5/6, T96-6, T97-1/2, T98-1/2/4, T111-2, T119-3, T122-1, T123-3, T127-4, T128-1/2).
- **Dormant (closed from the per-pass loop 2026-12-02)**: 110 ids whose every .text target is behind the cursor and whose last record mention carried no new evidence for ≥20 passes — T14-3/6/7, T47-1, T51-6, T52-1/4/6, T53-1..8, T54-2/5, T55-1, T59-1..4, T60-3/4, T61-1, T62-2, T63-2/3, T64-2/3/4/6, T65-3..6, T66-2/3/5, T67-1/3..7/9/10, T68-1..4/6/7, T69-1/3..8, T70-1..7, T81-3..7/9, T82-3/4, T87-1/2/3/6, T89-2, T90-2/3/6/7, T91-1..3/5..8, T92-2..6/8, T93-2/3/4/6/7/8, T94-1..5, T95-2/3/7, T96-1/2/4/5/7, T97-3..6, T98-3/5/6/8, T99-1/2/8, T100-1..6, T101-1..5, T102-1..8, T103-2/4/8/10, T104-1/2/4/6..8, T105-1/2/4/5/7/8, T106-1..4/6..8, T109-1..6, T110-1/3/4, T115-2/3, T116-3, T118-2, T119-1/2, T120-1, T121-3, T122-3, T123-2/4/5, T124-3/4, T125-x, T128-3 remainder — **the full audit table (last record + status wording per id) is `CODE_MAP_ARCHIVE.md` §Thread audit (2026-12-02)**; each id's definition + cheapest query stays in its pass record.
- **Standing non-thread notes**: no un-accounted holes (ledger 75); `0x142f0…`–`0x142f2b…` thunks absent (atexit bands are `.pdata`-covered); XOR-8 keys are per-record salt; `0x8784b4333a5802xx` = the ledger-36 chain, no separate table.
## Next pass
`NEXT.txt` (generated; never hand-edit): chunks `1150`–`1157`, `.text` `0x1418df4c0`–`0x141920bd0`, record `ranges/0x1418df4c0-0x141920bd0.md` — the statescript/schema belt continues (the pass-135 closer `FUN_1418ddba0`'s 48-row `m_DBID`/`m_uuid`/`m_string` band runs on over the `&DAT_14410ef20`-class shared-BSS parents; **strscan look-ahead ×79 rows wait in chunk 1150**; T135-1's owner-getter family — check whether the `FUN_1421c5xxx`/`6xxx`/`7xxx` accessor fan-in of the two 49/48-row closers recurs, and T135-2's 7-lane byte-stride tail — re-run the width/count family by editing `CHUNKS` in `fam_1142_1149.py` to `range(1150, 1158)`). A re-read never `--update`s (ledger 5) — the pass-13/14 and 81/82/83 rows above are already counted.
