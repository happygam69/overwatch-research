"""Group_14 entity definitions, part A: pass 189 (the statescript-event VM +
content-value provider tier, 0x14213a310-0x142168660)."""
# noqa
from __future__ import annotations


def build_a(entity, continue_with, occ, chunks):
    P = 189

    # ---- pass 189 new entities, address order ----
    entity(
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        'subsystem',
        ['the 0x14213a..0x14216a statescript-event VM + content-value provider tier (pass 189 naming)',
         'the statescript-event VM + content-value provider tier (CODE_MAP row 189)'],
        'The belt that turns pass 188\'s effect/audio requests into behavioural state, plus the provider '
        'registry the 0x14193/0x141940 belt reads: (a) the 0x14213a..0x14213e doc-row destroy/rebuild tail '
        '(the pass-188 FUN_14212fe00 far-call targets FUN_14213ce50/FUN_14213d0b0 are 23.8-KB twin masters '
        'that flush the request queues into the 0xb0-stride row tables and rebuild the doc-list arrays), '
        '(b) the fxhash pending-event map + event-queue tier (the 0x28-B fxhash-node map with its '
        'upsert/lookup cluster, the 0x3b8-B context, the 10-case dispatch, the 397-caller 0x1d0-B '
        'state-row ctor, the 0xbd0-B host, the frame-tick masters and the runaway-script guard), '
        '(c) the state-row library + resolver VM (the 0x48-B state rows, the 0x118-B state context, '
        'the 0x50/0x60 doc-SSO pairs, the bit-reader/writer, the 107-caller resolver VM and the 0x15-band '
        'deep-eval/weighted-pick giants), and (d) the content-value provider registry (~120 five-arg stubs '
        'over the 0x142178/0x142179 resolvers + the ~60-entry 8-B factory registry).',
        'evidence', '0x14213a310', '0x142168660', 189, None,
        [occ(P, '0x14213a310–0x142168660',
             'Zone 0 naming: "This range is the 0x14213a..0x14216a statescript-event VM + content-value '
             'provider tier — the belt that turns pass 188\'s effect/audio requests into behavioural state, '
             'plus the provider registry the 0x14193/0x141940 belt reads", with the four sub-belts (a)-(d) '
             'itemised; every row is "a statescript/hero-event or content-value row consumed by the '
             '0x14215/0x14216 provider belt of this very range and the 0x14217..0x14216a evaluator '
             'families behind the cursor".')]
    )

    entity(
        'Destroy/rebuild twin masters and doc-row belt (FUN_14213ce50/0x14213d0b0)',
        'component',
        ['the 0x14213ce50/0x14213d0b0 destroy/rebuild twin masters (pass 189 zone 1)',
         'the 0x14214 rebuild belt bodies pass 188\'s FUN_142139a70 named'],
        'The pass-188 record\'s FUN_14212fe00 far-call targets read whole: the 23,837-B FUN_14213ce50 '
        '(567x window) and the 23,408-B FUN_14213d0b0 (7.5x window) share one grammar — the 0x1d0-arena '
        'lock (FUN_142139a70 prologue), the free-list splice, the 0x114 flush into the +0xb0 0xb0-stride '
        'rows, the 0x124 flush into the +0xc8 0x100-stride rows with the quat bands, the else-arm release '
        'and the 0x148 queue clear. Around them: the doc-row install/emit master FUN_14213a510 (13,016 B, '
        'the 0x1e2421a4798a328 fold head), its twin FUN_14213acf0, the 0x240-B UI-object view install '
        'master FUN_14213c440, the doc-row free-list splice FUN_14213a440, the 4-list gather '
        'FUN_14213dd80 and the track-table ctor FUN_14213e190 (the pass-187 look-ahead vt '
        '0x1431F98E0\'s home).',
        'evidence', '0x14213a310', '0x14213e190', 189,
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        [occ(P, '0x14213a310–0x14213e190',
             'Zone 1: "the destroy/rebuild twins + the track-table ctor + the fxhash map"; the record '
             'declares the two masters "the 0x14214 rebuild belt bodies pass 188\'s FUN_142139a70 named — '
             'read" and FUN_14213e190 "the pass-187 look-ahead vt 0x1431F98E0\'s ctor body — T184-2\'s '
             'track-table family now has its head read".')]
    )

    entity(
        'Fxhash pending-event map and event-queue tier (singleton _DAT_1441bfec8)',
        'component',
        ['the fxhash pending-event map + event-queue tier (pass 189 zone 2)',
         'the 0x28-B fxhash-node map with its upsert/lookup cluster'],
        'The event half of the VM: the 0x28-B fxhash-node map (ladder id*0x200000+~id -> (>>0x18^)*0x109 '
        '-> (>>0xe^)*0x15 -> *-0x7fffffff&(cap-1), rehash at 1/4 load, 0x3fdc cap ceiling) with the '
        'install master FUN_14213e3f0, the lookup-with-parent-chain FUN_14213e940, the row fetch '
        'FUN_14213ebe0, the lookup-with-virtual-out FUN_14213ec90 and the singleton ctor/dtor '
        'FUN_14213ee20/FUN_14213eae0 (_DAT_1441bfec8); the 0x3b8-B context ctor FUN_14213fae0 '
        '(vt 0x143395218) with its BSS gate belt; the event-list read/write pair FUN_14213ef50/'
        'FUN_14213f360 over the 0x14238 serializer belt; the 10-case event dispatch FUN_142140d20; the '
        'frame-tick masters FUN_142141460/FUN_1421420b0; the event-queue insert family '
        'FUN_142142630/0x142142790/0x1421428c0/0x1421429b0; and the runaway-script guard FUN_142141a60.',
        'evidence', '0x14213e3a0', '0x142143cf0', 189,
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        [occ(P, '0x14213e3a0–0x142143cf0',
             'Zone 2: "the fxhash event map + the 0x3b8-B context + the 10-case dispatch"; the record '
             'items the fxhash ladder "id*0x200000+~id; (>>0x18^)*0x109; (>>0xe^)*0x15; *-0x7fffffff&'
             '(cap-1) (pass 188\'s FUN_14212fe00 family, now with its install half)".')]
    )

    entity(
        'Runaway-script guard (FUN_142141a60 watchdog)',
        'component',
        ['the runaway-script guard (pass 189)',
         'the tier\'s watchdog FUN_142141a60'],
        'The tier\'s watchdog: when the frame-tick loop\'s per-instance counter iVar8 reaches '
        '_DAT_1439c51d0 (20,000), the guard decodes the two XOR-8 pages 0x143AA1C40/0x143AA1CA0 '
        '("Runaway script - Too many statescript events this instance update: 0x%016llX" and '
        '"****** Logging runaway script 0x%016llx ******"), logs through the standing '
        '(code**)(*(param_1[7]+0x38)+0x238) sink, sets the 0x10000 abort bit, calls the (vt+0x170) '
        'fatal virtual and aborts via swi(3) — the FUN_141c24170 pre-abort assert with the '
        '0x811C9DC5/0xE430A66C literal gate pair; the DAT_1439c51d0 threshold and DAT_1439c5200 '
        'config-row globals.',
        'evidence', '0x142141a60', '0x142141a60', 189,
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        [occ(P, '0x142141a60', None, 1573, 1573,
             '"FUN_142141a60 (4,457 B): the runaway-script guard ... the tier\'s watchdog; the '
             'DAT_1439c51d0 threshold and DAT_1439c5200 are config-row globals"; both decoded pages '
             'belong to it ("the strscan rows").')]
    )

    entity(
        'Frame-tick engine and state-row library (0x142143f00-0x14214fa30)',
        'component',
        ['the state-row library + resolver VM (pass 189 zones 3-4)',
         'the frame-tick engine + the 0x48-B state rows (pass 189 zone 4)'],
        'The tick/state half: the lazy-gate tier with the 0xbd0-B host ctor FUN_142146ce0 '
        '(vt 0x1433954b0) and the frame-tick install master FUN_1421449b0; the 0x1d8-B state-row ctor '
        'FUN_14214b540 (397 callers — "the zone\'s #1 caller body", the pass-188 FUN_1420f9a80 family\'s '
        'request half, layout tables DAT_143395a80/0x143395c48) with its 0x1f8-B twin FUN_14214b670 '
        'and the 130-caller dtor FUN_14214b800; the state-row activate/rebuild/retire/re-arm family '
        'FUN_14214c520/0x14214cb30/0x14214cd80/0x14214cf30; the queue-insert family '
        'FUN_14214d110..0x14214d620; the observer attach FUN_14214f030 (86 callers); the 68-caller '
        'row attach head FUN_14214b4d0; the tick clock FUN_142149d90 (the +0x920 frame quantum and '
        '+0x490 clock as the tier\'s frame base); and the +0xb90 deep-ask FUN_14214d970 (the range\'s '
        'sole thread-lazy 1426c3bcc barrier site).',
        'evidence', '0x142143f00', '0x14214fa30', 189,
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        [occ(P, '0x142143f00–0x14214fa30',
             'Zones 3-4: "the lazy-gate tier + the 0xbd0-B host" and "the frame-tick engine + the '
             '0x48-B state rows"; the record names FUN_14214b540 "the 397-caller 0x1d0-B state-row ctor" '
             'and the "(vt+0x120)/(vt+0x150)/(vt+0x200) virtual trio is the tier\'s install protocol".')]
    )

    entity(
        'Bit-reader/writer pair over FUN_1406232f0 (T138 reader, in situ)',
        'component',
        ['the bit-reader/writer over FUN_1406232f0 (pass 189 zone 5)',
         'the 2-bit-header bit-reader family FUN_142150020/0x142150150'],
        'The tier\'s bit-IO: the bit-reader FUN_142150020 (2-bit header + 4/8/0x10/0x20 width classes, '
        'the >>6 64-bit page swap, "FUN_1406232f0(param_1, uVar5) read (T138\'s reader, in situ)") with '
        'the typed 4-bit variant FUN_142150150, and the bit-writer family FUN_142150300/0x142150400/'
        '0x1421505c0 (the <0x100 -> 4; <0x10000 -> 8; else 0x10 width pick, the FUN_1406264c0 write, '
        'the pass-188 arena grammar).',
        'evidence', '0x142150020', '0x1421505c0', 189,
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        [occ(P, '0x142150020–0x1421505c0',
             'Zone 5: "the bit-reader/writer + the value resolvers"; the record cites T138\'s reader '
             'FUN_1406232f0 and the writer FUN_1406264c0 by name in the reader/writer bodies.')]
    )

    entity(
        'Observer notify fan-out protocol (FUN_142150aa0 and family)',
        'component',
        ['the observer notify fan-out protocol (pass 189 zone 5)',
         'the tier\'s observer fan-out protocol'],
        'The tier\'s observer machinery: the observer notify master FUN_142150aa0 (140 callers — "the '
        'zone\'s #1 caller body"; the param_2+0x68/0x70/0x78 install, the param_4+8 index walk, the '
        'per-observer FUN_142150d60 call, the close), the indexed twin FUN_142150c00, the observer call '
        'FUN_142150d60 (the +0x18 doc row, the <1000 counter gate, the state install/cache read pair) '
        'and the detach FUN_142150f70.',
        'evidence', '0x142150aa0', '0x142150f70', 189,
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        [occ(P, '0x142150aa0–0x142150f70',
             'Zone 5: FUN_142150aa0 (1,877 B, callers=140) "the observer notify ... the tier\'s observer '
             'fan-out protocol" with the per-observer call and detach bodies itemised.')]
    )

    entity(
        'Doc-SSO pair walk and typed evaluators (0x142156010-0x142159ff0)',
        'component',
        ['the resolvers + the typed evaluators (pass 189 zone 6)',
         'the doc-SSO walk family FUN_142156010/0x1421565e0/0x142156a90'],
        'The value-walk half: the doc-SSO walk family FUN_142156010/0x1421565e0 (0x34-keyed)/'
        '0x142156a90 (0x16-keyed) with the 0x118-B state context init FUN_142157100 and the '
        '0x16-keyed table resolve FUN_1421540e0 (the ((key&0xf)+1)*0x20 table, the +0x4a0..0x4a8/+0x4c0 '
        '16-slot per-instance state cache, +0x230 its gate); the doc-value call/read family '
        'FUN_142151020/0x1421511c0/0x142151b90; the doc-pair build/resolve family '
        'FUN_142153ab0/0x142157bf0/0x142157da0 (the 0x9c/+0xa0 window pair); the 0x1000-keyed '
        'multi-read family FUN_142159230/0x142159690/0x142159970/0x142159c50/0x142159ff0/0x14215a420/'
        '0x14215a850; and the spherical reads FUN_142159b90/0x142159ed0/0x14215a320 (the new Newton '
        'band 0x143396210..230 beside the standing 0x143395090..0ac).',
        'evidence', '0x142156010', '0x14215a850', 189,
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        [occ(P, '0x142154ad0–0x14215a850',
             'Zone 6: "the resolvers + the typed evaluators"; the record items the three doc-SSO walks '
             '(the zone\'s #1 caller bodies by counts), the 0x118-B state context ("the tier\'s eval '
             'scratch") and the 0x1000-keyed multi-read family.')]
    )

    entity(
        'Deep-eval giants and weighted-pick masters (0x14215ace0-0x14215dbf0)',
        'component',
        ['the 0x15-band deep-eval/weighted-pick giants (pass 189 zone 7)',
         'the deep-eval state machine FUN_142153bf0 and its typed twin FUN_1421587d0'],
        'The evaluator giants: the deep-eval state machine FUN_142153bf0 (7,222 B, 79x window, the '
        'window-reach leader) and its typed twin FUN_1421587d0 (6,961 B, 11 callers); the range max '
        'FUN_14215ace0 (24,284 B, single-entry — "a genuine self-contained deep-eval provider, not an '
        'overlapping-window artefact"); the weighted-pick master FUN_14215cdf0 (the '
        'FUN_14099ea20 RNG, the 0x3f800000 default); the dedupe master FUN_14215d4a0 (the '
        '0xc8800000000023b key band and the 0x23b-type ladder); the weighted-permute master '
        'FUN_14215dbf0 (22,913 B, the new 4-entry offset band _DAT_143114880..8c); the config-read '
        'probes FUN_14215bcb0/0x14215bd70/0x14215be30 (the 0x141c7 config family); the basis-transform '
        'read FUN_14215bef0; the 0xd8-keyed color read FUN_14215c120; and the 0x179b0/0x1795b0 '
        'far-belt probes FUN_14215aba0..0x14215bb70.',
        'evidence', '0x142153bf0', '0x14215dbf0', 189,
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        [occ(P, '0x142153bf0', None, 1576, 1577,
             'Zone 5/6: FUN_142153bf0 "the deep-eval state machine" (the window-reach leader) and '
             'FUN_1421587d0 "the typed deep-eval state machine" (its typed twin).'),
         occ(P, '0x14215aba0–0x14215dbf0',
             'Zone 7: "the deep-eval giants"; the record names the range max FUN_14215ace0 24,284 B '
             'single-entry, the weighted-pick/dedupe/weighted-permute masters and the four '
             'config/basis/color readers.')]
    )

    entity(
        'Content-value provider registry and 8-B factory band (0x1421615d0-0x142167950)',
        'component',
        ['the content-value provider registry (pass 189 zone 8)',
         'the ~120 five-arg provider stubs + the ~60-entry 8-B factory registry'],
        'The provider half: ~120 five-arg stubs over the FUN_142178/0x142179 resolvers (the lerp/clamp/'
        'rand-range/constant/color/basis/quat/dual-quat readers of zone 8 — FUN_142161dc0 through '
        'FUN_142165680) plus the ~60-entry 8-B factory registry FUN_142166780..0x142167950 (each '
        'FUN_141baff30(8,0) + one PTR_FUN_143395xxx/0x143396xxx/0x143397xxx stamp — the tier\'s '
        'null-object/factory singletons over the 0x143395d08..0x1433977d8 band); the resolver VM '
        'FUN_142167d50/0x142167c50 (107+102 callers — "the tier\'s eval head") with the init pair '
        'FUN_142169720/0x1421696b0 read in use; the two merge sorts FUN_142165680 (0x18-stride, '
        '16,286 B) and FUN_142166170 (0x40-stride); the resolver close FUN_142166610 (104 callers) '
        'and the 0x1000-keyed mean/sum read FUN_142164d30.',
        'evidence', '0x1421615d0', '0x142167bf0', 189,
        'Statescript-event VM and content-value provider tier (0x14213a..0x14216a)',
        [occ(P, '0x1421615d0–0x142167bf0',
             'Zone 8: "the content-value providers + the 8-B factory registry + the resolver VM"; the '
             'record counts "~120 five-arg stubs" and "the ~60-entry 8-B factory registry '
             '(FUN_142166780..0x142167950)", and calls the resolver VM "the tier\'s eval head".')]
    )
