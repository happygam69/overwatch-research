"""Group_14 entity definitions, part C: passes 194-200 + continue directives."""
# noqa
from __future__ import annotations


def build_c(entity, continue_with, occ, chunks):

    # ================= PASS 194 =================
    P = 194
    entity(
        'UI-animation/transform tier and notify-list kernel (pass 194 zone 1)',
        'component',
        ['the UI-animation/transform tier (pass 194 zone 1)',
         'the per-element update master FUN_142215750 + the child-element layout resolver FUN_142216bb0'],
        'The animation/transform belt: the clock resolvers FUN_142214570/0x142214990 (the '
        'movie-clock family pass-193 closed with); the kind-8/kind-0x20 slot setters '
        'FUN_142214820/0x142219360; the 0xc8-slot get-or-create FUN_142215500 (the 0xc8 '
        'layout-box ctor, "the biggest primitive this zone: every zone-1 consumer builds one"); '
        'the 0x90-slot member-map twins FUN_1422156d0..0x142216660 (the 12 new member ids '
        '0x157..0x162); the per-element update master FUN_142215750 (16,525 B — the 0xc8-box '
        'get-or-create, the six-member notify chain into FUN_140c28cb0, the rcpss Newton '
        '_DAT_1433a4bf0 inv-scale pair); the range max FUN_142216bb0 (17,295 B — the child-element '
        'layout resolver: the 3x3 inverse via rcpps/rsqrtps Newton, the ^ _DAT_14328cd50..cd5c '
        'four-lane lane-obfuscation (the NEW 0x14328cd5x XOR key set), the degree-8 polynomial bank '
        '_DAT_142f88c1c..40, the param_2+0x11 kind switch and the +0x5c8 vcalls on the '
        '(_DAT_1439aef88 + 0xb2485ad1cf871d2c ^ 0x89d3e0b8c0994abf) + 0x820b88e340ab6eb0 '
        'obfuscated manager ladder); the notify-list add/iterate pair FUN_142217d40/0x142217db0 '
        '(the packed-handle notify list, "this range\'s most-called construct after '
        'FUN_14224eae0/FUN_1421e5670"); and the notify trio FUN_142218460..0x142218820 (the '
        'DAT_1441e6020 vt dispatch — the notify-list core).',
        'evidence', '0x142214570', '0x142218820', 194, None,
        [occ(P, '0x142214570–0x142218820',
             'Zone 1: "the UI-animation/transform tier: the movie-clock resolver, the 0x90-slot '
             'layout state, and the per-element update master + range max"; the record names the '
             'notify-list law and the DAT_1441e6020 dispatch table.')]
    )

    entity(
        'Grid/range algebra and velocity state tier (pass 194 zone 2)',
        'component',
        ['the grid/range algebra tier + the text/velocity state (pass 194 zone 2)',
         'the grid iteration twins FUN_14221a650/0x14221a8c0 and the range-builder twins FUN_14221ab30/0x14221aea0'],
        'The algebra belt: the velocity window resolver FUN_1422197e0; the selection-change master '
        'FUN_142219e40; the list-family ctors FUN_14221a2c0..0x14221a520 (two more 0x142e5xxxx '
        'classes); the grid iteration twins FUN_14221a650/0x14221a8c0 ("the only difference is which '
        'divisor multiplies which accumulator" — row-major/column-major); the range-builder twins '
        'FUN_14221ab30/0x14221aea0 (the sub-range add/remove pair over one parent range); the '
        'movie frame state pair FUN_14221bf10/0x14221bfa0 (the 0x1000a row + the 0x90 ring — "the '
        'pass-193 movie tier\'s runtime half"); the universal slot-law trio (the '
        'FUN_1421e6350(root,kind) get-or-create + the resolve + the 0xffff-tag LRU release, "read '
        'end-to-end in every variant" of kinds 8/0x10/0x20/0x70/0x90/0xa8/0x158/0x280); the '
        'size-distribution apply FUN_14221ddd0 (the pass-193 0x24-B row grammar producer); and the '
        'float4 window resolver FUN_14221e240 (the pass-193 stategraph VM node grammar read as the '
        'producer).',
        'evidence', '0x1422197e0', '0x14221e240', 194, None,
        [occ(P, '0x1422197e0–0x14221e240',
             'Zone 2: "the grid/range algebra tier + the text/velocity state"; the record reads '
             'the universal slot-law trio end-to-end and the pass-193 node grammar as producer.')]
    )

    entity(
        'Random/interp, bind-expression ops and 0x142e5-class library (pass 194 zones 3-6)',
        'component',
        ['the kind-0x70/0x58/0x68/0x280 slot family + the random/interp tier (pass 194 zone 3)',
         'the bind-expression ops and the 0x142e5-class factory belt (pass 194 zones 3-6)'],
        'The bind/expr tier: the random-layout resolvers FUN_14221e760/0x14221ec90 (the '
        'anti-tamper-gated RNG FUN_142132760 with the three generator keys); the 0x19-kind '
        'text/binding family over the 0x143281554 table (the three class bits 0x20000000/'
        '0x40000000/0x60000000 — the 362-entry id->type table law confirmed); the bind-array '
        'ctor FUN_14221f440; the deferred bind FUN_14221f810 (the nine defer-table row classes); '
        'the bound-value filter FUN_14221fed0 (the NEW packed-tag set '
        '0xdbfffffc00000003/0xcffffffc00000003/0xd7fffffc00000003/0xcbfffffc00000003); the '
        '0x58-slot sphere/ellipse hit window family FUN_1422204a0..0x142220a80; the six '
        'comparison ops FUN_142232be0..0x142232ef0 (the six-lane comparison family, one body per '
        'op); the arith ops FUN_142233120..0x142233e50 (the bind-expression ops with the '
        'exponentiation-by-squaring); the random op FUN_142233e50 (the per-thread RNG 0xe0-stride '
        'TLS table DAT_144180fa0); the three-body-per-op law of the expression tier '
        '(ctor -> op -> commit per operation); the 24-case type switch FUN_1422307a0 (the 17 NEW '
        '.rdata value-type pages 0x143d01xxx/0x143d9xxxx); the 37-strong member-field copy family '
        'FUN_14225b930..0x142260380 (one body per value kind); and the ~30 func_0x000142e5xxxx '
        'one-per-type factories (0x142e51a50..0x142e52880) with the '
        'FUN_14224eae0/ea70/eb10/ebb0 member-object resolve/attach/release quad (the #1 call '
        'target x164).',
        'evidence', '0x14221e320', '0x142236030', 194, None,
        [occ(P, '0x14221e320–0x142223a00', None, 1613, 1613,
             'Zone 3: "the kind-0x70/0x58/0x68/0x280 slot family + the random/interp tier + the '
             'entity-slot text" with the class-bit grammar of the 362-entry table.'),
         occ(P, '0x142223a50–0x142236030', None, 1614, 1616,
             'Zones 4-6: the screen/layout compile tier, the statescript-content tier (the fxhash '
             'event map, the bind ops and the 0x142e5-class library) and the expression/bind-ops '
             'tier; the record reads the 12+ new 0x142e5 classes and the three-body-per-op law.')]
    )

    entity(
        'Page/list machine and six list-rebuild clones (pass 194 zones 4, 7-8)',
        'component',
        ['the page-list machine and the list-machine clones (pass 194 zones 4, 7-8)',
         'the six 8-KB list-rebuild clones (one clone per list index)'],
        'The page/list machinery: the page-list machine FUN_142223ac0..0x142224250 (the per-page row '
        'model with the NEW 0x7fffffff row-sentinel; the page update master FUN_142224250 13,645 B '
        '— "the per-page update pipeline: notify -> state -> store"); the 0x280-slot ctor '
        'FUN_142225c30 (the 0x280-slot float bank 0x43b40000/0x40a00000/0x41200000/0x3dcccccd); '
        'the three 0x280-slot layout/emit clones FUN_142225e50/0x142226e10/0x142227040 (one '
        'cascade per ledgers 39/49/57 — the list/stack layout engine); the row add/remove master '
        'FUN_142227af0 (x29 from 17 sites — the notify primitive of the whole range, the '
        'consolidated stategraph node grammar); the event-id post family FUN_1422283a0..0x142228e30 '
        '(the NEW event-id set 0xf3..0xf9, one id per body); the list add/remove/sync family '
        'FUN_142239120..0x14223c0d0 (the two-bank list machine — "read as the defining bodies of '
        'the 0x1422c9xx-era list belt"); and the six 8-KB list-rebuild clones '
        'FUN_14223c480/0x14223df70/0x14223ec10/0x142241430 + FUN_142237e50/0x14223b560 (the same '
        'two-bank + sort + notify-walk body, differing only in the member-bank offsets 0x14..0x1b '
        '— the six-list page family, one clone per list index).',
        'evidence', '0x142223a50', '0x142242410', 194, None,
        [occ(P, '0x142223a50–0x1422289b0', None, 1614, 1614,
             'Zone 4: "the screen/layout compile tier: the page list, the 0x280-slot, and the four '
             'giant clone family"; the record names the 0x7fffffff row-sentinel and the per-page '
             'update pipeline.'),
         occ(P, '0x142235a90–0x142242410', None, 1617, 1618,
             'Zones 7-8: "the fxhash pending-event map + the list-machine clones + the '
             '0x1422c9xx belt" and "the list-machine close: six giant clones, the sort family, and '
             'the range-end page dtor"; the record states the six clones\' bank-index law.')]
    )

    entity(
        'Member-table/string-hash kit and text-cursor engine (pass 195 zones 1-8)',
        'component',
        ['the member-table/list kit tier (CODE_MAP row 195)',
         'the 0x142255e10 string-hash family and the value-kind copy kit FUN_142256610/0x142256920'],
        'The member-table kit tier: the list-clone/rebuild tier FUN_142242660..0x142248660 (the '
        'row-swap master, the gap-scan renumber master FUN_1422437a0, the 6-arg member-table ctor '
        'clones, the AVX2 popcount tables 0x143339200..280); the element-table refresh masters '
        'FUN_142248cd0/0x14224cc50 (20,030 B — "the element-table/linked-row machine in full"); '
        'the 0x1422e-value-resolve + copy kit (the 37-strong member-field copy family with the '
        '0xffff member-index miss and the 0x1421ef080 slot-cache fallback; the value-kind copy '
        'switch FUN_142256610, the by-address twin FUN_142256920, the kind check FUN_142256e40 '
        'with the NEW type-kit table DAT_144120a00); the page ctor by value-kind master '
        'FUN_142257e00 (30,692 B, the ~100-case kind switch with the per-kind default bank) and '
        'the value-copy master FUN_142259450 (35,378 B — the range max, the copy twin); the '
        'notify/list kernel FUN_14224df30..0x14224e3a0; the packed-handle law '
        'param_4<<0x3f | param_3&0xffffffff | 0x7fffffffff000000 and the row-tag '
        '0xd80000000000000|u32; the 4-tag handle namespace (0/2/3/4 = member/element/epoch/'
        'anim-state) with the 6-arm tag dispatch FUN_142264cd0..0x142264e50; the 8 NEW '
        'vt-dispatch tables DAT_1441e69b0/68c0/6d70/7a90/6e60/6f50/79a0/7b80 (the 0x96-slot '
        '0x1c-stride member-page ops); the widget-tree walk masters FUN_142268880..0x1422696d0 '
        'and the merge-sort family FUN_142269940..0x14226a1c0 (the merge-core twin FUN_142269e30 '
        '22,241 B with the 0x143619480/4c0/508 dispatch tables and the AVX vmovntdq blocks — '
        '"the industrial memmove/merge core with the SSE/AVX lane ladder, the same family as the '
        'corpus max FUN_142b567b0"); the NaN-tolerant float sort FUN_14226a390; and the '
        'text-cursor placement master FUN_14226f7f0 (16,775 B) with its twin FUN_142270620, the '
        'cursor set + clamp FUN_142271380 (the range\'s #5 call target), the text '
        'insert/delete/replace with undo, and the clipboard copy FUN_142270280 (the '
        '0x1439af010-ladder 0x430 slot).',
        'evidence', '0x142242660', '0x1422717d0', 195, None,
        [occ(P, '0x142242660–0x142248660', None, 1619, 1619,
             'Zone 1: "the list-clone/rebuild tier: the FUN_142242660 row-family master, the '
             'create/remove/swap page ops, and the 0x1422e-value-resolve belt" with the AVX2 '
             'popcount family 0x143339200..280 named NEW.'),
         occ(P, '0x1422489c0–0x142254310', None, 1620, 1621,
             'Zones 2-3: the element-table master, the ctor/copy page belt and the '
             'notify/list kernel; the record reads the 0x142255e10 family as defining bodies.'),
         occ(P, '0x1422544f0–0x142260790', None, 1622, 1623,
             'Zones 4-5: the value-copy dispatch quad, the bind-eval page kit, the type kit, and '
             'the 37-strong member-field copy family.'),
         occ(P, '0x142260a40–0x1422668a0', None, 1624, 1624,
             'Zone 6: the 0x1422e-value-copy dispatch + the element-window/anim-page kit; the '
             'record reads the 4-tag handle grammar and the 8 vt-dispatch tables.'),
         occ(P, '0x142266bc0–0x1422717d0', None, 1625, 1626,
             'Zones 7-8: the UI-page state ops, the widget-tree walk masters, the merge-sort '
             'family and the text-cursor engine ("this range\'s structural discovery").')]
    )

    # ================= PASS 196 =================
    P = 196
    entity(
        'Anim-page build/eval engine and dirty-window recompute (pass 196 zone 1)',
        'component',
        ['the anim-page build/eval engine (pass 196 zone 1)',
         'the dirty-window/clip-rect recompute master FUN_142272a00'],
        'The anim-page engine: the row-move master FUN_142271a30; the anim-transition walk '
        'FUN_1422721a0; the dirty-window/clip-rect recompute master FUN_142272a00 (the cached-rect '
        'check, the 3x3 inverse with rcpps + Newton _DAT_1433a4e00..e08, the in-VM XOR keys '
        '^ _DAT_14328cd50..cd5c in defining use, the member-id 0x111 post); the page-build '
        'trampolines FUN_142273b00..0x142273da0; the dirty-flag flush master FUN_142273f20; the '
        'member-eval fan FUN_1422745b0 (the 0x10..0x1c, 0x132, 0x14c, 0x14e member ids); the '
        'anchor/padding layout master FUN_142274a30; the build/teardown resolve master '
        'FUN_142274e00 (20,044 B text); the per-row animation-state eval master FUN_142276210 '
        '(the packed 6-byte dirty-row journal append); the anim-member eval master FUN_142276ee0; '
        'and the 0xd0-map anim attach FUN_142276d60 with the in-place XOR key page 0x143aa96c0 '
        '(the 0x143aa96xx pages "decrypt 8-B row defaults, not strings").',
        'evidence', '0x142271a30', '0x142277640', 196, None,
        [occ(P, '0x142271a30–0x142277640',
             'Zone 1: "the anim-page build/eval/release engine" with the member-eval fan, the '
             'anchor/padding grammar and the in-place XOR-8 key pages quoted.')]
    )

    entity(
        'Value-string/compare/default kit and media-row runtime (pass 196 zone 2)',
        'component',
        ['the value->string/compare/default kit + the media-row runtime (pass 196 zone 2)',
         'the value->string conversion master FUN_142279080 and the packed-handle deref FUN_142278740'],
        'The value kit: the 8 vt-dispatch trampolines FUN_142277c90..0x142277f30 over the NEW '
        'tables DAT_1441e8220..89a0 (the 0x3f-kind event dispatch); the rect/position update '
        'master FUN_142277f60 (x19); the packed-handle value deref FUN_142278740 (x122 — "the '
        'dominant util of the range"; the tag grammar 0 null/1 direct/2 boxed (the NEW vt table '
        'DAT_1441e6460)/3 enum-slot-cache/4 anim-state with the 0x28-case field getter); the '
        '26-case value-kind compare master FUN_142278870 (pass-194\'s "6 comparisons" read as one '
        'body); the 26-case default/alloc master FUN_142278de0 (the magic 0x50bdea801 string-kind '
        'sentinel); the value->string conversion master FUN_142279080 (12,446 B — the owner of '
        'the 11 XOR-8 format pages %g,%g,%g .. X[..] Y[..] Z[..] P[..], the kind 0xc time '
        'base-60 pack, the kind 6 enum via FUN_142e53300); the keyboard-key name master '
        'FUN_142279cd0 ("Ctrl+Alt+Shift+..." grammar); the packed-handle display-name master '
        'FUN_142279e80 (the 0x1439af010 ladder at slot 0x368 — 7th sighting); the string-intern '
        'release master FUN_14227a930 (the size-class tables UNK_1433a49c0/4950); the value-set '
        'dispatch master FUN_14227ad80 (x35); the value-set-with-watch master FUN_14227b080 (the '
        'NEW vt DAT_1441eaef0); and the media-row runtime (the natural-size probe, the handle '
        'set master, the media row copy/update masters FUN_14227c390/0x14227c5c0, the media draw '
        'pair, the FNV-1a-32 dirty check FUN_14227cf60).',
        'evidence', '0x142277800', '0x14227d280', 196, None,
        [occ(P, '0x142277800–0x14227d280',
             'Zone 2: "the value-string/compare/default kit + the media-row runtime"; the record '
             'names FUN_142278740 (x122) "the dominant util of the range" and the 11 format pages.')]
    )

    entity(
        'Text/font/caret engine and media page tier (pass 196 zone 3)',
        'component',
        ['the text/font/caret engine (pass 196 zone 3)',
         'the text draw master FUN_142281ee0 and the caret XY compute FUN_1422828a0'],
        'The text engine: the media-page set master FUN_14227d500 (the five FNV-dirty wrappers); '
        'the movie/sprite frame-row sync master FUN_14227e170 (12,277 B — the diff/sync engine '
        'with the bitset compaction); the Tux scene-object ctor FUN_14227ecc0 (the 0x2ad0 '
        'scene-graph kin, the NEW obfuscated ladder (x^0x6b -> ... ^ 0x6aded6082b3cb0be) + '
        '0x44a13727388cad35); the 9-slice/border layout FUN_14227eea0; the text-page window-map '
        'ctor FUN_14227f320; the sound-page teardown FUN_14227f4d0; the TLS-guard lazy-init row '
        'FUN_142280450 (the range\'s one 1426c3bcc call); the anim-state refcount pair '
        'FUN_142280f80/0xfc0; the enum-unwrap FUN_1422812c0 (x58); the string-cache lookup master '
        'FUN_1422813b0 (the magic 0x50eaa64d1 miss sentinel); the text scroll/auto-fit masters '
        'FUN_1422819a0/0x1cc0; the text draw master FUN_142281ee0 (6,409 B — the 0x270 mode '
        'byte, the 0x18-member 0x80-stride font row, the 0x142ca7200/FUN_142ca7950 scanners '
        'sighted as body calls); the member get/set pair FUN_1422823b0/0x1422824b0 (the NEW '
        'member ids 0x47..0x57 incl. the font row 0x51); the caret XY compute FUN_1422828a0; '
        'the SSO buffer set FUN_142282c80; the text-cursor-object ctor FUN_142282dc0; the '
        'widget-id byte-swap fold FUN_142282f60; and the line/column layout twins '
        'FUN_1422834a0/0x142283750.',
        'evidence', '0x14227d430', '0x142283750', 196, None,
        [occ(P, '0x14227d430–0x142283750',
             'Zone 3: "the text/font/caret engine + media page set + sound-page"; the record reads '
             'the 0x142282xxx cursor-accessor family as defining bodies (the pass-195 T-NEW belt '
             'closed).')]
    )

    entity(
        'Text layout/easing/comparator belt and watcher-row family (pass 196 zone 4)',
        'component',
        ['the text layout/easing/comparator belt + the 0x48-row sprite-page family (pass 196 zone 4)',
         'the 12-case easing library FUN_142285c20/c60 and the 12-comparator bank FUN_142288cb0..FUN_142289700'],
        'The layout belt: the layout twins FUN_1422839f0..0x1422848a0 + the measure pair '
        'FUN_1422843e0/0x142284530; the 6-case jumptable family switchD_142285b4b + '
        'FUN_142285b10 (the value-kind default constructors); the 12-case easing library '
        'FUN_142285c20/c60 (the UI animation easing curve set: linear/log/circular/cubic/exp/'
        'pow/quad/quartic/quintic/inverse); the movie/sprite sub-row ops FUN_1422866f0..0x1422868b0; '
        'the value lerp master FUN_142287080 (the kind-switch: 2/3/0xb 4-lane, 6 float, 8 '
        'int-rounded, 0x10 2-lane, 0x11 3-lane); the text wrap master FUN_142287950 (the '
        'word-wrap law); the member-id set fan FUN_142287be0 (the NEW member ids 0xda..0xe3); the '
        'hash-D key-row ctor family FUN_142288600..0x1422888d0 (the x*0x40000+~x -> 0x15 -> 0x41 '
        'hash + the string-key build — the watcher-row family); the 12-comparator bank '
        'FUN_142288cb0..0x142289700 + the comparator resolver FUN_1422897e0 (the 12-comparator '
        'bank: byte/short/int/uint/float/string/64-bit/packet, "one body per value kind, all '
        'read"); the 0x28-row hash-D map family with the NEW global id counter '
        '_DAT_1441f0934; and the page teardown master FUN_14228a1a0.',
        'evidence', '0x1422839f0', '0x14228a1a0', 196, None,
        [occ(P, '0x1422839f0–0x14228a1a0',
             'Zone 4: "the text layout/easing/comparator belt + the 0x48-row sprite-page family + '
             'the watcher-row hash-D family"; the record reads the 12-case easing library and the '
             '12-comparator bank as named kits.')]
    )

    entity(
        'Page/watch engine and settings-broadcast master (pass 196 zone 5)',
        'component',
        ['the page/watch engine + the settings-broadcast master + the Tux sound scene (pass 196 zone 5)',
         'the settings-broadcast master FUN_14228ba40 (24,163 B)'],
        'The page/watch tier: the page ctor master FUN_14228a200; the page rebuild master '
        'FUN_14228a270; the watch-bind master FUN_14228aae0; the event-tag fans '
        'FUN_14228af20/0x14228b180 (the event-id priority law 0x32->6, 0x5e->3, 0x62/0xf5->5, '
        '0x112->2, else 1); the change-post trio FUN_14228b4f0..0x14228b6e0 (the '
        '0xf4ff0000|id tag rows — the old/new 2-box diff post); the Tux sound scene init '
        'FUN_14228b7c0 (the in-place XOR page 0x143aa99d0 -> FUN_14227ecc0 the scene ctor); the '
        'scene-activate master FUN_14228b8b0; the settings-broadcast master FUN_14228ba40 '
        '(24,163 B — "the giant cascade of ~25 change-post blocks over the global config mirror '
        'DAT_1441e45e0..e8 / _DAT_1441e4618..4650 / DAT_1441e45f0..f4 / _DAT_1441e4610, each '
        'with the 0xf4ff0000000000NN tag", the 0x1439af010 ladder at slot 0x4f8 — 8th sighting, '
        'the two NEW ladder bases _DAT_1439af028 and _DAT_1439aef88); the page watch re-bind + '
        'watch-row insert/move/release family FUN_14228d1d0..0x14228f8d0; and the slot-page '
        'allocator FUN_14228e580 (0x7080-B pages = 0x80 header + 0x7000 body, 0x400 slots per '
        'page, the packed slot-id law 0x194/0x195/0x196).',
        'evidence', '0x14228a200', '0x14228fce0', 196, None,
        [occ(P, '0x14228a200–0x14228fce0',
             'Zone 5: "the page/watch engine + the settings-broadcast master + Tux sound '
             'scene"; the record quotes the event-id priority law and the slot-page allocator '
             'sizes.')]
    )

    entity(
        'Element add/remove/sync core and rich-text builder (pass 196 zones 6-8)',
        'component',
        ['the element/page runtime core + the rich-text builder + the row-link master (pass 196 zones 6-8)',
         'the page sync master FUN_142293090 (43,662 B) and the element-row link master FUN_14229f790 (range max)'],
        'The element core: the element-window page ctor FUN_1422900f0; the bit-range popcount '
        'FUN_142290d50 (the AVX2 pmulld tables in defining form); the element add master '
        'FUN_142291f30 (6,939 B — the member-id switch 0x17..0x1e, 0x2a/0xbc, 0xa1, 0xfa/0xfc, '
        '0xfb, 0x10a/0x110, 0x115, the 3-kind selection); the element remove master '
        'FUN_1422926f0 (the hash-A sibling ladder -0xae502812aa7333 * -0x3b314601e57a13ad over '
        'the 0x90-slot map); the page sync master FUN_142293090 (43,662 B — the 3 list walks, '
        'the 8-element gcd-rotate swap, the 0xd0 bitset compaction); the selection sub-masters '
        'FUN_142295b10..0x1422960a0; the 0x41..0x5b member-id apply pair FUN_142296e70/0x1422976e0; '
        'the sprite-row add master FUN_142297150; the big page rebuild master FUN_142297e00 '
        '(19,288 B — the "<fg%s>" sprintf pair, the 0x142e16480/16330/16340/16440/15210 '
        'rich-text family); the rich-text recursive builder FUN_142298bf0 (12,191 B — the '
        'lettered/roman list numbering with the roman ladder &DAT_1433a50e8); the link/URL '
        'builder FUN_142299710 (the "mailto:" check, the color-span law); the member-id get '
        'master FUN_142299d80 (the 0x69..0x99 48-case switch); the hash-A map rebuild master '
        'FUN_14229a7b0; the sprite-page rebuild master FUN_14229bec0 (13,507 B — the two NEW '
        'slot-page sizes 0x6080 and 0x10080); the anim member-id apply master FUN_14229ca80 '
        '(10,302 B); the Tux effects scene init FUN_14229ee40; the element-row teardown master '
        'FUN_14229f310 (9,545 B); and the range max FUN_14229f790 (60,809 B — the element-row '
        'link master: the obfuscated key chain, the 0xf0-B/0x20-B row ctors, the member-id '
        'switch 0x115..0x124, the forward 0x1422a link/anim-row belt and the 0x14248 uri/hash '
        'family — "the master that builds the row link graph").',
        'evidence', '0x1422900f0', '0x14229f790', 196, None,
        [occ(P, '0x1422900f0–0x142295750', None, 1632, 1632,
             'Zone 6: "the element/page runtime core"; the record names the element add/remove '
             'masters and the page sync master FUN_142293090 43,662 B.'),
         occ(P, '0x142295b10–0x14229b480', None, 1633, 1633,
             'Zone 7: "the rich-text/sprite-page build tier + the member-id get master + the '
             'hash-A map rebuild"; the record reads the rich-text family and the roman ladder.'),
         occ(P, '0x14229bb80–0x14229f790', None, 1634, 1634,
             'Zone 8: "the element-row value/link master + Tux effects scene + the range max"; '
             'the record names the row-link master FUN_14229f790 60,809 B and its 33 window-reach '
             'stamps into the next belt.')]
    )

    # ================= PASS 197 =================
    P = 197
    entity(
        'Battle.net voice client (BNL_Voice 4.0.9) runtime',
        'subsystem',
        ['the Battle.net voice client (BNL_Voice 4.0.9) tier (pass 197)',
         'the whole Battle.net voice client (BNL_Voice) runtime (CODE_MAP row 197)'],
        'The whole Battle.net voice client read at pass 197: the link-row application engine '
        '(the two-phase link/teardown walk FUN_14229fdf0, the link-row apply master FUN_1422a2870 '
        '49,568 B, the selection master FUN_1422a22d0, the selection refresh master '
        'FUN_1422a5160, the scroll-into-view master FUN_1422a4980); the 0x14248 structured log '
        'builder (FUN_14248aa40/b010/aed0/ad50/b130 — "every BNL_Voice message is written '
        'through it", refuting the CODE_MAP uri/hash guess); the \'ZlibChunks\' streaming '
        'decompressor (the raw inflate FUN_1422aa8c0 with windowBits 0xf/0x1f, the streaming '
        'decompressor FUN_1422aac60 with the 10 StorageMgr/zlib error pages, the '
        '\'ZlibChunks\' singleton init FUN_1422ab550 with the name page 0x143AA9B00); the '
        'Vivox session/messaging tier (~60 classes: the ctor band FUN_1422ab840..0x1422ad300 '
        'over the vt bands PTR_FUN_1433a53c8..5598 and the event subclasses '
        'PTR_FUN_1433a5720..5ca0; the request/response adapters; the login master FUN_1422b4bd0 '
        'with the JWT voice-token parser FUN_1422b5a30 (base64 + JSON DOM + the "iss" claim '
        'lookup); the Vivox SDK init FUN_1422b6360 (the version check against the 0x1433a6470 '
        'string, the per-allocator pair, the log callback with the SDK->OW severity map); the '
        'request/response pumps FUN_1422b6ab0/0x1422b6970/0x1422b7060/0x1422b8780 (the '
        '~30+~30 message-type demux switches — "the full BNL voice message catalogue"); the '
        'telemetry posts and the protobuf emit master FUN_1422bba10); the protobuf '
        'voice-telemetry generated tier (voice_channel_join/leave/provider_error.pb.cc under the '
        'D:\\Madness\\production\\Worker\\2_25_0_1\\3rdparty\\Battle.net.labs\\voice_client\\'
        '4.0.9\\source\\lib-telemetry\\proto\\ paths); the protected-buffer allocator '
        'FUN_1422bdee0 (144,381 B — the FNV-1a-64 canary over 4 KB of stack, the seed chain '
        '0x8347ca96/0xcb0ef44d/0x7783e5de/0x61d9eb8d/0x3ade3d7b); the TTS logger '
        'FUN_1422ae960 (the Speak successful/failed strings, the 7-value TtsDest enum); and '
        'the anti-tamper DSP trio FUN_1422beb70/0x1422c0b00/0x1422c1650 '
        '(224,636/221,420/149,838 B — the obfuscated voice/video core with the module-range '
        'check _DAT_143b795a0/+8, the return-address-opcode probe, the rdtsc timing checks, '
        'the Vivox session-config ladder with the 12000/16000/20000/24000 Hz sample-rate '
        'selection, the FFT butterflies, the 56-band spectral matrix with the 0x540-stride '
        'VP8/VP9 quant-table copy from 0x143428d30..0x1434292xx, and the polyphase resampler '
        'filter banks; the libvpx VP8/VP9 v1_6_1 encoder init FUN_1422bf740 with the '
        'quality->bitrate curve; the audio AGC/limiter + sample-rate converter '
        'FUN_1422bf3c0; and the Levinson-Durbin LPC analysis master FUN_1422c0160 with the '
        'band-position table builder FUN_1422c0910).',
        'evidence', '0x14229fd70', '0x1422c1650', 197, 'Engine and runtime below the UI',
        [occ(P, '0x14229fd70–0x1422a5160', None, 1635, 1635,
             'Zone 1: "the link-row application engine (the consumer half of pass-196\'s row-link '
             'master FUN_14229f790)" with the selection/scroll masters and the packed 32-bit '
             'widget-id grammar.'),
         occ(P, '0x1422a5e50–0x1422ad260', None, 1636, 1636,
             'Zone 2: "the value/page runtime support + the \'ZlibChunks\' streaming '
             'decompressor + the notification-object class band" (26+ classes).'),
         occ(P, '0x1422ad300–0x1422bb040', None, 1637, 1638,
             'Zones 3-4: "the Battle.net Voice (BNL_Voice) message library: the event-class '
             'vtables, the Vivox request/response adapters, the JWT voice-token parser, and the '
             'SDK lifecycle" with the full message catalogue.'),
         occ(P, '0x1422bb290–0x1422bdee0', None, 1639, 1639,
             'Zone 5: "the voice-telemetry protobuf generated tier (pb.cc) + the '
             'protected-buffer allocator" with the three pb.cc source paths quoted.'),
         occ(P, '0x1422be2c0–0x1422c1650', None, 1640, 1644,
             'Zones 6-8: "the anti-tamper int3 pads + the obfuscated BNL voice/video core trio" '
             '(the three giants "are one library"), the obfuscated audio-analysis core and the '
             'obfuscated session/device/bitrate config master.')]
    )

    entity(
        'Anti-tamper obfuscated-library prologue (module-range check + rdtsc)',
        'construct',
        ['the obfuscated-library prologue (pass 197 zones 6-8)',
         'the module-range anti-tamper check _DAT_143b795a0/+8 and the key ladder '
         'DAT_143847dcb/0x143847d67 + _DAT_143b79598+0x670/0x57f'],
        'The obfuscated bodies\' shared prologue, read as a family this pass: the module-range '
        'anti-tamper check via _DAT_143b795a0/+8 ("if the return address is outside '
        '[base, base+size) -> the int3 ladder"); the return-address-opcode probe '
        '([-5] == 0xe8 call / [-7..-2] & 0x38 == 0x10/0x18 — the RIP-relative operand check); '
        'the key ladder DAT_143847dcb/0x143847d67 + _DAT_143b79598+0x670/0x57f; the rdtsc '
        'timing checks; and the recursive protected call through the protected-buffer allocator '
        'FUN_1422bdee0. Five entry points share it (FUN_1422beb70/0x1422c0b00/0x1422c1650 '
        'this pass; FUN_1422c1ba0/0x1422c2160 the next).',
        'evidence', '0x1422beb70', '0x1422c1650', 197, 'Engine and runtime below the UI',
        [occ(P, '0x1422beb70–0x1422c1650', None, 1640, 1644,
             'The record: "the same anti-tamper prologue (the _DAT_143b795a0/+8 module-range '
             'check, the [-5]==0xe8/RIP-relative opcode probe, the key ladder '
             'DAT_143847dcb/0x143847d67 + _DAT_143b79598+0x670/0x57f, rdtsc)" and the '
             'five-entry-point law.')]
    )

    # ================= PASS 198 =================
    P = 198
    entity(
        'Vivox voice-client DSP stack, readable half (pass 198)',
        'component',
        ['the 0x1422c..0x1422e offcut belt (pass 198, CODE_MAP row 198)',
         'the whole Vivox voice-client DSP stack in readable form (pass 198 reading-state note)'],
        'The readable halves of pass 197\'s obfuscated giants: the fourth and fifth entry '
        'points of the obfuscated session-config library (FUN_1422c1ba0 149,942 B and '
        'FUN_1422c2160 172,883 B — the range max; the 16-B key-page writer FUN_1422c1aa0 for '
        '0x143aa9dd0..9ddf and the streaming XOR-8 decrypt tail rotating DAT_143aa9dd0 every '
        '8 bytes over the 0x1441f1990 session-key loop); the readable session-config ladder '
        'twin FUN_1422c5bc0 (27 KB — the full property-name ladder of the obfuscated masters '
        'as a readable function); the Windows-Media-Foundation video-record container tier '
        '(the container opener FUN_1422c5290 (.webm/.mp4), the H.264 encoder init '
        'FUN_1422c69a0 over the 0x204-stride settings rows (the h264-win32-* name scan, the '
        'ClassFactory activation + the MFTEnumEx-shaped enumeration with the \'H264 Encoder '
        'MFT\' match), the MF.dll loader FUN_1422c8e20 (GetModuleHandle + 16 GetProcAddress '
        'resolutions — MFStartup/MFShutdown/MFCreateAttributes/.../MFCreateSinkWriterFromURL — '
        'cached on the DAT_1441f1a80 singleton, "the whole Windows-Media-Foundation API map of '
        'the game"), the shutdown master FUN_1422c7310, and the \'mdat\' atom scanner '
        'FUN_1422c92f0); the WebM/Matroska container tier (the Matroska open FUN_1422cba00 '
        'with the EBML header parse and the V_VP8/V_VP9/A_VORBIS codec ids, the '
        'Vorbis-in-Matroska parser FUN_1422cd4c0 with the three-block header walk); the '
        'Vorbis codec tier (the encoder-object ctor FUN_1422ce4f0, the Vorbis-sample '
        'flood-fill FUN_1422ce7a0, the bit reader/writer kit FUN_1422cec40..0x1422cfe80, the '
        'floor-0 setup master FUN_1422d0c00, the floor-1 decode FUN_1422d1150, the residue '
        'book lookup FUN_1422d2c40, the 0x460-B residue setup FUN_1422d3240, the floor-1 '
        'final value pass FUN_1422d3470, the Vorbis window init FUN_1422d45d0, the floor-0 '
        'synthesis master FUN_1422d55f0, the Vorbis codebook decoder FUN_1422d6a80/0x1422d6b00 '
        '(the \'BCV\' 0x564342 magic, the huffman sorted-symbol qsort), the Vorbis decode '
        'loops FUN_1422d76a0..0x1422d81b0, the floor-1 curve builder FUN_1422d8ba0, the '
        'stereo/multi-point coupling kernel FUN_1422dc080, the MDCT filter-bank master '
        'FUN_1422dcab0 (55,797 B — the 0x540-stride filter-tap copy, the window-shape pass, '
        'the 0x38-point MDCT with the AVX2 vpsllvd CPUID >= 5 path), the split-radix FFT '
        'family FUN_1422de020..0x1422ec90 and the FFT master FUN_1422e1510 (38,774 B — the '
        '0x1422e1418 shared tail "read this pass"), the IMDCT post-scale FUN_1422def70, the '
        'FFT twiddle/table init FUN_1422df390 with the auto-radix chooser FUN_1422e3290, the '
        'floor-1 -> curve output FUN_1422df6a0, and the 0x108-B zero-fill CPUID dispatcher '
        'FUN_1422dffd0); and the VP8 mode-analysis tier (the VP8 decoder-object ctor '
        'FUN_1422cccc0 and the encoder-object ctor FUN_1422cddf0 (the libvpx 1.6.1 string '
        'pair), the VP8 loop-filter pass FUN_1422e36c0, the Levinson-Durbin/autocorrelation '
        'solve FUN_1422e39a0, the VP8 DCT/Wiener filter setup FUN_1422e4160..0x1422e4830, '
        'the VP8 intra-prediction mode tier FUN_1422e4b70..0x1422e6cc0 (the 0x528-B '
        'mode-likelihood build, the segment stats, the 2-var linear fit FUN_1422e5ec0 and the '
        'segment-merge + mode-choose master FUN_1422e6cc0 — the range\'s last entry)).',
        'evidence', '0x1422c17e0', '0x1422e6cc0', 198, 'Engine and runtime below the UI',
        [occ(P, '0x1422c17e0–0x1422c2720', None, 1645, 1647,
             'Zones 1-2: "the int3 pad, the key-page writer, and the fourth obfuscated entry '
             'point" + "FUN_1422c2160 + the Windows Media Foundation video-record tier"; the '
             'record names the MF.dll loader\'s 16 procs and the five-entry-point law.'),
         occ(P, '0x1422c2e30–0x1422d06b0', None, 1646, 1650,
             'Zone 3: "the WebM/Matroska + Vorbis header tier + the VP8 encoder config" with '
             'the codec magics and FourCCs.'),
         occ(P, '0x1422d0950–0x1422e6cc0', None, 1650, 1653,
             'Zones 4-7: the Vorbis floor/residue tier, the MDCT + polyphase resample + FFT '
             'stack, and the VP8 intra-prediction mode tier; the record reads the '
             '0x1422e1418 window-reach target "this pass".')]
    )

    entity(
        'Vorbis/VP8 bit-IO kit (FUN_142e692d0/0x142e69430)',
        'component',
        ['the Vorbis/VP8 bit-IO kit (pass 198 top call targets)',
         'the bit-reader/bit-writer pair FUN_142e692d0/FUN_142e69430'],
        'The codec-support bit-IO pair (the pass\'s top call targets x86/x85): '
        'FUN_142e692d0 the plain bit-reader (param_1-addressed bit-peek) and FUN_142e69430 the '
        'plain bit-writer (8/0x10/0x20 widths) — "NOT obfuscated ... Their address band '
        '(0x142e6...) is the codec-support library, chunks 1654+"; consumed by the Vorbis/VP8 '
        'frame masters of pass 199.',
        'evidence', '0x142e692d0', '0x142e69430', 198, None,
        [occ(P, '0x142e692d0', None, 1645, 1653,
             'The record: "FUN_142e692d0/142e69430 are NOT obfuscated — they are the plain '
             'bit-reader/bit-writer of the Vorbis/VP8 tier (x86/x85 the top call targets)".')]
    )

    # ================= PASS 199 =================
    P = 199
    entity(
        'Vorbis encode/decode frame masters and obfuscated lazy DLL loader (pass 199 zone 1)',
        'component',
        ['the Vorbis codec tail + the obfuscated loader (pass 199 zone 1)',
         'the Vorbis encode-frame master FUN_1422e9690 and the obfuscated lazy DLL loader FUN_1422ead00'],
        'The codec tail: the s15 audio-frame interpolator FUN_1422e72b0 (pmulld 4-lane SIMD); '
        'the VP8 segment-overlap test FUN_1422e74f0 (the 198 T-NEW target read — the integer '
        'Bresenham error walk); the residue decode cascade FUN_1422e7d80..0x1422e8a70 (the SEH '
        'funclet frames); the VQ best-codevector search FUN_1422e8dd0 (10,902 B); the Vorbis '
        'encode-frame master FUN_1422e9690 (25,889 B — per-channel forward transform, spectral '
        'filter, IMDCT post-scale, floor encode, residue pass, the segment-merge/mode-choose, '
        'the 6-weight inter-channel interpolation FUN_1422e72b0 with the '
        '2/4/7/9/11/13-sixteenths blend ladder); the decode-frame master FUN_1422ea440 '
        '(11,421 B — the inverse); the Lagrange-product floor-0 curve generator FUN_1422eaa70 '
        '(the 198 T-NEW target read); and the obfuscated lazy DLL loader FUN_1422ead00 '
        '(50,359 B — the range max: rdtsc + 0x2a738407 ladder prologue, the two in-place '
        'XOR-8 page decodes (keys 0x143aaa280/0x143aaa298 — the 198 look-ahead pages), '
        'LoadLibraryA-shaped _DAT_142f2d6a8, then 16 GetProcAddress resolutions into the NEW '
        'slot band 0x1441f1b30..0x1441f1bc0, each name string XOR-8\'d in place from pages '
        '0x143aaa2d0..0x143aaa5f4).',
        'evidence', '0x1422e72b0', '0x1422ead00', 199, None,
        [occ(P, '0x1422e72b0–0x1422ead00', None, 1654, 1654,
             'Zone 1: "the Vorbis codec tail + the obfuscated loader"; the record names both '
             '198 T-NEW targets read and the 16-proc lazy loader.')]
    )

    entity(
        'Valve/Steam presence check (obfuscated, 2.5.4.10 + Valve Corp.)',
        'component',
        ['the Valve/Steam presence check (pass 199 zone 2)',
         'the obfuscated FUN_1422eb930 with the version/company match strings'],
        'The obfuscated presence check FUN_1422eb930 (17,594 B, obfuscated): the GUID-seeded '
        'table walk over func_0x000142c08e06/0e0c/0e12 (the forward module-registry trio), the '
        'version-resource query, and the XOR-8 pages 0x143AA620/638/650 decoding to '
        '2.5.4.10 x2 and Valve Corp. — "the literal version/company match string of a Valve '
        'DLL (identity of the DLL itself stays image-gated)" — plus the JSON-DOM trio '
        'func_0x00014269d520/FUN_14269d380/0x14269d450.',
        'evidence', '0x1422eb930', '0x1422eb930', 199, 'Engine and runtime below the UI',
        [occ(P, '0x1422eb930', None, 1655, 1655,
             'Zone 2: "FUN_1422eb930 (17,594 B, size 169, obfuscated) — the Valve/Steam presence '
             'check: ... pages 0x143aaa620/638/650 decode to 2.5.4.10 x2 and Valve Corp.".')]
    )

    entity(
        'Battle.net store-catalog web-service client (pass 199 zone 2)',
        'component',
        ['the Battle.net store-catalog web-service client (pass 199 zone 2)',
         'the 0x118-B product-row parser/serializer pair FUN_1422eda80/0x1422eddf0'],
        'The store-catalog web client FUN_1422ec180..0x1422f1fa0: the catalog query builder '
        'FUN_1422ec4c0 (paginationToken/externalPlatformId/productIds/currencyCodes/'
        'modifiedSinceFilterMs/gameServiceRegionId/storeId/paginationSize/locale/'
        'requestChildProducts); the URL-string builders + request launchers; the 0x118-B '
        'product-row parser/serializer pair FUN_1422eda80/0x1422eddf0 (the field belt '
        'localization/serviceItemId/storeSetting/productId/virtualCurrencyGrants/'
        'productBundles/licenses/productTypeAttributes/name/typeId/'
        'externalPlatformSetting/prices/activeSale/productAvailabilities); the catalog '
        'response parsers (childProducts/error/products/metaData); the purchase request row '
        '(pointOfSaleId/quantity/.../quoteToken/gameServiceRegionId/externalTransactionId/'
        'sessionId/titleSegment/currencyCode/productClaimsToken); the product-collection rows; '
        'the error-category decoders FUN_1422f94d0 (RETRYABLE_FAILURE/NON_RETRYABLE_FAILURE) '
        'and FUN_1422f7ed0 (IN_PROGRESS/SUCCESS/FAILED); and the typed JSON reader/writer kit '
        'FUN_1422f3eb0..0x1422f4250 (the node type tags at +0xe).',
        'evidence', '0x1422ec180', '0x1422f1fa0', 199, None,
        [occ(P, '0x1422ec180–0x1422f1fa0', None, 1655, 1656,
             'Zone 2: "the Battle.net store-catalog web-service client" with the full '
             'field-name belts quoted.')]
    )

    entity(
        'Battle.net Identity GUID and system-report builder (pass 199 zone 3)',
        'component',
        ['the system-report builder + the Battle.net Identity GUID (pass 199 zone 3)',
         'the Battle.net Identity GUID FUN_1422fbd80 and the hardware-string join FUN_1422fae40'],
        'The system-report belt: the 22-field hardware-string join FUN_1422fae40 (8,752 B over '
        'PTR_DAT_143aaa670); the UTF-8<->UTF-16 file-IO helper FUN_1422fa9f0; the intern-map '
        'insert FUN_1422fe8d0 (rehash 0.75); the URL ${token} substitution FUN_1422fea30; the '
        'device-token hash check FUN_1422ff5a0 (the MD5/SHA-family 0x20-B digest vs the 32-B '
        'device id); the bgs JSON field-emit family FUN_1422ff910..0x1422fff60 (x166); the '
        'system-report builder FUN_1422fb5e0 (5,140 B — CPUID with the GenuineIntel/'
        'AuthenticAMD strcmps, RtlGetVersion via GetModuleHandleW(L"ntdll.dll"), '
        'GetFileVersionInfo-shaped query, display/mem metrics, the %d.%d.%d.%d %s OS string); '
        'and the Battle.net Identity GUID FUN_1422fbd80 (the registry key '
        'L"Software\\\\Blizzard Entertainment\\\\Battle.net\\\\Identity" value "Identity" '
        '(0x40 B, REG_BINARY 3), on miss LoadLibraryA("advapi32.dll") -> '
        'GetProcAddress("SystemFunction036") = RtlGenRandom (fallback CoCreateGuid-shaped), '
        'RegCreateKeyExW/RegSetValueExW store).',
        'evidence', '0x1422fa9f0', '0x1422fff60', 199, 'Engine and runtime below the UI',
        [occ(P, '0x1422f2080–0x1422fff60', None, 1656, 1657,
             'Zone 3: "store rows + system report + the bgs core opens"; the record reads the '
             'system-report builder and the Battle.net Identity GUID with the registry-key '
             'literal.')]
    )

    entity(
        'Embedded Battle.net client SDK (bgs_low, rpc, websocket, ssl, metering)',
        'subsystem',
        ['the embedded Battle.net client SDK (pass 199, CODE_MAP row 199)',
         'the bgs_low/rpc::Connection/rpc::ConnectionManager/rpc::WebsocketRPCFrameTransport/rpc::RPCMetering/ssl::Module tier'],
        'The embedded Battle.net client SDK read at pass 199 under the PDB root '
        'D:\\Madness\\production\\Worker\\2_25_0_1\\3rdparty\\Battle.net.client\\src\\low\\ '
        '(nine .cpp files read): bgs_low.cpp (the 0xe8-B connection-object family, the '
        'internal connection dispatcher FUN_1423015e0 with the bgs RPC header-type magic '
        '0x6544699100000001/05/80000003/04, the bgs_low CreateConnection FUN_142300570, the '
        'bgs Init FUN_142301b10 with the _DAT_1441f1bd8 singleton); rpc_connection.cpp (the '
        '0x1e0-B rpc::Connection ctor FUN_1423065f0 with the fmix64 observer maps, the '
        'SendRequest validator FUN_1423071e0 with the header-flag grammar, '
        'DecodeResponseMessage FUN_142308d60, the connection pump FUN_14230a140, the '
        'SendRequest master FUN_14230b030 8,394 B with the metering queue); '
        'rpc_connection_manager.cpp (the manager singleton _DAT_1441f1c60, CreateConnection/'
        'DestroyConnection, the connection-map teardown); websocket_rpc_frame_transport.cpp '
        '(the 0x118-B websocket connection FUN_142311e40 with the subprotocol '
        '"v1.rpc.battle.net" + the 0x19-qword filter rows, OnReadComplete FUN_142312000 with '
        'the 2-byte frame length prefix, the red-black-tree timeout queue FUN_142313030..'
        '0x14213ef0 with the 0x48-B nodes); cross_ssl_filter.cpp/ssl_system.cpp (the '
        'ssl-session create FUN_142303e80, the ssl write/read stream adapter '
        'FUN_142311510..0x142311630, the ssl-handshake info pump FUN_142311240); '
        'rpc_metering.cpp (the metering charge FUN_1423146d0 10,105 B — the token-bucket law '
        'tokens += rate * dt with the bucket cap _DAT_142f85108); and '
        'rpc_metering_config.cpp (the metering-config parser FUN_142319640 15,702 B — the '
        'per-service +0x60 / per-method +0x88 fmix64 maps); plus the websocket connect master '
        'FUN_142317f00 (21,186 B — the HTTP upgrade request build with the Authorization '
        'header "Basic " + base64 via FUN_142694f20, the 15 s/60 s timeouts, the 0x68-B '
        'header rows); the log-record init/emit pair FUN_14230c250/0x14230c390 (x52 each — '
        "the record {id,name,timestamp,severity,file,line,thread}); the metering row hash "
        'FUN_14230f910 (boost-style combine, seed 0x9e3779b9); the version-string setters '
        '("3.26.14.bcd44d8336" and "9.8.0"); the event-dump formatter FUN_142316a70 (the '
        'severity letters NDIWEF); and the fmix64 hash law (the murmur3-64 finalizer = the '
        '-0xae502812aa7333/-0x3b314601e57a13ad pair) powering every bgs map — "a fifth hash '
        'family beside A/B/C/D and the FNV-1a-64 of pass 135".',
        'evidence', '0x1422f8f90', '0x14231a0b0', 199, 'Engine and runtime below the UI',
        [occ(P, '0x1422f8f90–0x142300e50', None, 1657, 1657,
             'Zone 4: "the bgs_low core + ssl" with the bgs RPC header-type magic and the '
             'fmix64 pending-map law.'),
         occ(P, '0x142300e70–0x14230e1f0', None, 1658, 1659,
             'Zones 5-6: "the bgs_low/ssl/rpc bodies" and "the rpc::Connection + '
             'rpc::ConnectionManager whole" with the per-file method-name strings quoted.'),
         occ(P, '0x14230e3f0–0x1423141f0', None, 1660, 1661,
             'Zone 7: "the manager tail + websocket transport + timeouts" with the '
             'v1.rpc.battle.net subprotocol and the red-black-tree timeout queue.'),
         occ(P, '0x1423143f0–0x14231a0b0', None, 1661, 1661,
             'Zone 8: "the RPC metering + the websocket connect master" with the '
             'token-bucket law and the Authorization Basic law.')]
    )

    # ================= PASS 200 =================
    P = 200
    entity(
        'bgs_low network/socket runtime (winsock + SSL cert verification)',
        'component',
        ['the bgs_low network/socket runtime (pass 200 zone 1)',
         'the winsock family/protocol mappers and the SSL cert-chain verifier'],
        'The network runtime: the fmix64 hash-map get-or-create pair FUN_14231a270/0x14231a760 '
        '(the metering-config service-method lookup map); the winsock error-code -> string '
        'formatters FUN_14231a910/0x14231aa30; BGSNetAddressFamilyToWinsock '
        'FUN_14231aad0 and BGSNetProtocolTypeToWinsock FUN_14231b000 (the AF_*/socket-type '
        'tables, "unsupported_address_family_found"/"unsupported_protocol_type_found"); the '
        'socket close kit FUN_14231b570 (the non-blocking ioctl FIONBIO); the '
        'connect-complete FUN_14231b8d0 (WSAPoll-shaped poll + the WSA error map); the IPv6 '
        'sockaddr -> string FUN_14231ba20 (InetNtopW-shaped, strips the ::ffff: IPv4-mapped '
        'prefix); the WSAStartup once-guard FUN_14231bb80 and the WSACleanup '
        'FUN_14231be00 (the 199 T-NEW target read); the connect state machine '
        'FUN_14231c010 (0/1/2/3, the 0x100000-stack async-read thread launcher); the receive '
        'pump FUN_14231c430 (retry x3); the SSL-session filter kit FUN_14231c910..0x14231eb20 '
        '(the OpenSSL-style get_peer_certificate walk FUN_14231eda0, the SAN/IP wildcard '
        'hostname matcher FUN_14231d110, the cert-chain verifier FUN_14231e2d0 with the '
        'X509_cmp_time-shaped check, the encrypted read/write adapters with the 0x100-B '
        'ring-buffer granularity); and the lazy-init default-instance accessors '
        'FUN_14231fc70..0x14231fd50.',
        'evidence', '0x14231a270', '0x14231fd50', 200,
        'Embedded Battle.net client SDK (bgs_low, rpc, websocket, ssl, metering)',
        [occ(P, '0x14231a270–0x14231fd50', None, 1662, 1663,
             'Zone 1: "the bgs_low network/socket runtime + attribute_types.pb.cc" with the '
             'family/protocol mapper method names and the SSL event strings '
             'no_peer_certificate_for_ssl_connection/no_ssl_common_name_for_certificate.')]
    )

    entity(
        'Battle.net client protobuf generated message belt (8 .pb.cc files)',
        'library',
        ['the protobuf-generated message belt of the Battle.net client SDK (pass 200)',
         'the attribute_types/game_account_handle/presence_types/entity_types/'
         'content_handle_types/profanity_filter_config/rpc_types_2/connection_service .pb.cc band'],
        'The generated protobuf belt of the Battle.net client SDK (8 literal file names under '
        'D:\\Madness\\production\\Worker\\2_25_0_1\\3rdparty\\Battle.net.client\\src\\low\\pb\\client\\): '
        'attribute_types.pb.cc (the attribute-value parse/serialize masters, the '
        'file-level registration master FUN_142321190 with the proto path '
        'bgs/low/pb/client/api/common/v2/attribute_types.proto); game_account_handle.pb.cc; '
        'presence_types.pb.cc (the 4-field presence-rich message family, the 9 lazy-init '
        'instance getter stubs); entity_types.pb.cc (the entity-id parse masters with the '
        'region-tag grammar); content_handle_types.pb.cc (the 0x30-B content-handle message '
        'family); profanity_filter_config.pb.cc (the word-list parse master); rpc_types_2.pb.cc '
        '(the mega-band: the 0xd8-B rpc-header message family with 22 fields — the '
        'MergeFromCodedStream master FUN_1423304c0 30,132 B single-entry (the range max), '
        'the serialize master FUN_142331f30 12,570 B, the unknown-field-aware wire serializer '
        'FUN_142331890, the 22-field byte-size master FUN_14232db50, the MergeFrom master '
        'FUN_14232f120 11,660 B); and connection_service.pb.cc (the parse masters with the '
        '3 repeated sub-message lists, the packed-varint parse, the file-level registration '
        'master FUN_14233a2e0 7,103 B with 12 default-instance allocations). The belt follows '
        'the protobuf-2.6.1 codegen shapes the read knows from passes 93-95: the '
        'default-instance + descriptor-pool + AddDescriptors triplet per file, the '
        '0x1e9bf1/0x1e9bf0 literal, and the parse/serialize/byte-size/merge/clear quintet per '
        'message; the scalar-deleting-destructor chain PTR_FUN_143146be0 -> '
        'PTR_FUN_1431428e8; the .pb.cc dtor vtables at 0x14343d568-0x14343fd78 (~40 '
        'distinct vtables); the BSS default-instance bands 0x1441f1cc8..0x1441f2230; and '
        'the type-hash pool insert at _DAT_1441f4098 + 0x40 (fmix64).',
        'evidence', '0x14231fdc0', '0x14233a2e0', 200,
        'Embedded Battle.net client SDK (bgs_low, rpc, websocket, ssl, metering)',
        [occ(P, '0x14231fdc0–0x142323b40', None, 1663, 1664,
             'Zones 1-2: attribute_types/game_account_handle/presence halves with the proto '
             'registration paths and the AddDescriptors run-once FUN_142321730.'),
         occ(P, '0x142323c50–0x14232b140', None, 1664, 1666,
             'Zones 3-4: presence_types/entity_types + content_handle_types/'
             'profanity_filter_config.pb.cc with the word-list parse master.'),
         occ(P, '0x14232b1e0–0x142332910', None, 1666, 1667,
             'Zones 5-6: the rpc_types_2.pb.cc mega-band (the 22-field 0xd8-B rpc-header '
             'family, the range max FUN_1423304c0 single-entry).'),
         occ(P, '0x142332d30–0x14233a2e0', None, 1667, 1669,
             'Zones 7-8: the rpc_types registration + connection_service.pb.cc (the '
             'file-level registration master FUN_14233a2e0 at the range end).')]
    )

    # ================= CROSS-GROUP CONTINUES =================

    # INV-0010 XOR name-page mechanism: the group's decoded XOR-8 page runs
    continue_with('INV-0010', [
        occ(189, '0x143aa1c40–0x143aa1ca8',
            'The pass decodes 2 XOR-8 pages (both string payloads through the standing in-place '
            '(&DAT_page)[i] ^= (&DAT_key)[i&7] idiom): 0x143AA1C40 the runaway-script page and '
            '0x143AA1CA0 the logging-runaway page, both belonging to FUN_142141a60; the record '
            'also names the new page families 0x143aa1ce0/1ce8/1cec, 0x143aa1d60..1d6c, '
            '0x143aa1de0..1de4, 0x143aa1e10..1e1c, 0x143aa1e50..1e5c and 0x143aa1bf0..1bfc.'),
        occ(190, '0x143aa26d0–0x143aa4040',
            'The record\'s 18 in-range/look-ahead XOR-8 pages: the logical-button pages '
            '0x143AA26D0/2748/2760 (m_instanceID/m_timestamp/Logical Button fields, true/false), '
            'the interpolator-schema error family 0x143aa2960..0x143aa2c30, the No Device pages '
            '0x143aa2d50..80, the Unknown pages, the sound.mute family 0x143aa37f8..0x143aa3848 '
            'and the Sound/Mastering_Suite_Sharesets/2D pages 0x143aa3ac0..0x143aa3e48.'),
        occ(191, '0x143aa38e0–0x143aa58c0',
            'The record\'s 63 in-range XOR-8 pages of the WWise tier: the four WWise file-type '
            'names (SOUNDBANK/VOICEWEMFILE/SOUNDWEMFILE/VOICETEXT), the WWise init errors, the 15 '
            'speaker configs (auto..surround), the nine speaker share-sets '
            '(HomeCinema/TV/Headphones/Soundbar/Handheld/NightMode/StudioReference/'
            'Non_Spatial/System), the RTPC/SoundSwitch/SoundState errors, the look-ahead '
            'STU pages 0x143AA51F0/5200/58C0.'),
        occ(192, '0x143aa6d28–0x143aa8830',
            'The loader error set 0x143AA7FE0..8830 (~45 pages, mostly Unknown + the four named '
            'errors Loaded version/Data had no objects/Failed to create immutable STU) plus the '
            'teString pool-pair pages 0x143AA6D28/6D40/7920 and the registry page 0x143AA8570.'),
        occ(196, '0x143aa96c0–0x143aa9a70',
            'The five in-place key pages 0x143aa96c0/0x143aa96d8/0x143aa9928/0x143aa99d0/'
            '0x143aa9a70 (the two 0x143aa96xx pages decrypt 8-B row defaults, not strings) + '
            'the 11 format pages 0x143aa96f8..0x143aa9810 (%g,%g,%g / %g,%g / %u / %llu / '
            '%g,%g,%g,%g / X[..] Y[..] Z[..] P[..] / %i / true / false) + the two scene names '
            'Tux sound scene / Tux effects scene.'),
        occ(197, '0x143aa9b00–0x143aa9c48',
            'The 11 in-place key pages 0x143AA9B00..9C48: the ZlibChunks singleton name page '
            '0x143AA9B00 plus the StorageMgr/zlib error pages (invalid window bits, Read/Write '
            'File Error, %d - %s); two more pages read as bodies (FUN_1422b5a30\'s constant pool '
            'and FUN_1422ae960\'s plain .rdata formats).'),
        occ(199, '0x143aaa280–0x143aaa650',
            'The 198 look-ahead pages landed as the in-place XOR-8 keys of the obfuscated lazy '
            'DLL loader FUN_1422ead00 (0x143AAA280/0x143AAA298), the 16 proc-name pages '
            '0x143aaa2d0..0x143aaa5f4, and the Valve presence check\'s 2.5.4.10 x2 + '
            'Valve Corp. pages 0x143AAA620/638/650.'),
    ])

    # INV-0446 the process-wide memory-manager singleton (the intern/release calls)
    continue_with('INV-0446', [
        occ(189, '0x142167d50', None, 1578, 1579,
            'The 8-B factory registry stamps each FUN_141baff30(8, 0) row through the singleton; '
            'the record\'s call-target spine names FUN_141baff30 x142 "the central alloc (the '
            'fxhash map nodes, event rows, state-row arrays, provider tables)".'),
        occ(196, '0x14227a930', None, 1628, 1628,
            'The string-intern release master FUN_14227a930 releases through the '
            '_DAT_144188200 intern singleton ("the intern singleton _DAT_144188200").'),
    ])

    # INV-0486 dataflow-graph expression evaluator: pass 190's bytecode VM
    continue_with('INV-0486', [
        occ(190, '0x14217f060', None, 1584, 1584,
            'The record: "the range max FUN_14217f060 — the script bytecode VM: ... the value '
            'stack is local_1c8[192] of 0x18-stride slots ... opcode ladder 0x01..0x72" — the '
            'VM opcode groups (constants, host-object walks, rule-set probes, typed predicates, '
            'list construction, resource lookups, binary-op family, scalar lib, vector ops) '
            'read in full; recorded as the statescript-bytecode interpreter of the tier.'),
    ])

    # INV-0062 worker/job thread pools: the movie frame pump worker
    continue_with('INV-0062', [
        occ(190, '0x14218fab0', None, 1585, 1585,
            'The sound tier\'s update core: FUN_14218fab0 = the 0x10000-B worker-thread '
            'trampoline, FUN_141bb7520 = thread create with XOR-8 name page 0x143aa2d44.'),
    ])

    # INV-0462 worker/async/factory runtime tier: the thread-lazy barrier sites
    continue_with('INV-0462', [
        occ(189, '0x14214d970', None, 1575, 1575,
            'The thread-lazy barrier site: FUN_14214d970 carries the guard built on the '
            'thread-lazy _DAT_1441c0bfc barrier (FUN_1426c3bcc + _Init_thread_footer, the '
            'magic-static epoch) — "the sole 1426c3bcc x1 of the calls line" — a new guard '
            'shape in the range.'),
    ])

    # INV-0469 lazy-init barrier: the LOCK-gated 0x400-gate re-sightings
    continue_with('INV-0469', [
        occ(191, '0x14219b090', None, 1588, 1588,
            'The 0x1d90-B world-host factory registered into the +0x15e0 array under the '
            'FUN_141c5c3d0 barrier ("registered ... under the FUN_141c5c3d0 barrier").'),
        occ(193, '0x142207000', None, 1608, 1608,
            'The movie post master FUN_142207000 (the _DAT_1442f3b90 LOCK-guarded 0x400 '
            'barrier — "the pass-154 lazy-init pattern again").'),
        occ(199, '0x142280450', None, 1629, 1629,
            'The TLS-guard lazy-init row FUN_142280450 (the *(int*)(TLS+0x50) < '
            '_DAT_1441e9120 + FUN_1426c3bcc + func_0x000142e52d00 + _Init_thread_footer — '
            'the magic-static pattern in minimal form; the range\'s one 1426c3bcc call).'),
    ])

    # INV-0044 engine and runtime below the UI: the obfuscated ladder family re-keyings
    continue_with('INV-0044', [
        occ(197, '0x1422beb70–0x1422c1650', None, 1640, 1644,
            'The three obfuscated BNL voice/video giants share the anti-tamper prologue: the '
            'module-range check _DAT_143b795a0/+8 (the pass-152 factory-registry key-table '
            'family), the key ladder DAT_143847dcb/0x143847d67 + _DAT_143b79598+0x670/0x57f, '
            'the 0x1e2421a4798a328 -> 0xe1379e3cb308170d ladder + the '
            '0x4d79452d486f9431/0xec99e783d64e4c83/0xcd85133c0ae6db91/DAT_1438480f3 digest '
            'chain ("the same gate the content-tier load masters use (pass-147 record)").'),
        occ(196, '0x14229f790', None, 1634, 1634,
            'The row-link master FUN_14229f790 carries the obfuscated key chain '
            '((rot64 + 0x4d79452d486f9431) ^ *(_DAT_143b79598 + 0x198) ^ 0xec99e783d64e4c83) '
            '+ 0xcd8511... 0xcd85133c0ae6db91 ^ (ulonglong)DAT_1438480f3 — 5 sightings this '
            'pass with the base beside the pass-152 key table.'),
    ])

    # INV-0453 the 60-entry manager table: the two new manager-table addresses
    continue_with('INV-0453', [
        occ(190, '0x1421900b0', None, 1586, 1586,
            'The 0x19a0-B world host factory FUN_1421900b0 stamps the _DAT_1439aeff0 '
            'obfuscated manager-table stamp — "the pass-150 DAT_1439aeea0 60-entry manager '
            'table, here with the 0x89d3e0b8c0994abf XOR form".'),
        occ(191, '0x14219b920', None, 1588, 1588,
            'The ring-slot allocate FUN_14219b920 walks the second obfuscated manager table '
            '_DAT_1439aefe8 ("the second, plain" manager table beside _DAT_1439aeff0).'),
        occ(193, '0x1421f1030', None, 1604, 1604,
            'The entity ctor FUN_1421f1030 carries the new obfuscated manager ladder '
            '(_DAT_1439aef88 + 0xb2485ad1cf871d2c ^ 0x89d3e0b8c0994abf) + 0x820b88e340ab6eb0 '
            'with vcall +0x5c8 — the same family as pass-190\'s FUN_1421f1030 pair.'),
        occ(196, '0x14228ba40', None, 1631, 1631,
            'The settings-broadcast master FUN_14228ba40 carries the 0x1439af010 ladder at '
            'slot 0x4f8 (8th sighting) and the two NEW ladder bases _DAT_1439af028 and '
            '_DAT_1439aef88 (the latter also at slot 0x278).'),
        occ(196, '0x14229e3a0', None, 1634, 1634,
            'The anim-state apply FUN_14229e3a0: the rcpss Newton _DAT_1433a5280 (NEW) with the '
            '^ _DAT_142f817a0 color law; the record\'s T-NEW chain sightings continue through '
            'the link-target masters.'),
    ])

    # INV-0077 group-service chain root: the 0x1439aef88 root re-sightings
    continue_with('INV-0077', [
        occ(193, '0x1421f1030', None, 1604, 1604,
            'The root re-sighting: the entity ctor\'s obfuscated manager ladder reads '
            '(_DAT_1439aef88 + 0xb2485ad1cf871d2c ^ 0x89d3e0b8c0994abf) + 0x820b88e340ab6eb0 '
            'with the +0x5c8 vcall.'),
        occ(194, '0x142216bb0', None, 1611, 1611,
            'The child-element layout resolver FUN_142216bb0 calls the +0x5c8 vcalls on the '
            '(_DAT_1439aef88 + 0xb2485ad1cf871d2c ^ 0x89d3e0b8c0994abf) + 0x820b88e340ab6eb0 '
            'obfuscated manager ladder — the pass-193 FUN_1421f1030 ladder family, third '
            'sighting.'),
    ])

    # INV-0439 CRC-64 T-table content hash (the S-box): consumer #20
    continue_with('INV-0439', [
        occ(192, '0x1421bfcb0', None, 1596, 1596,
            'Consumer #20 read: "FUN_1421bfcb0 (8,243 B) = the &DAT_14328d4b0 S-box '
            'triple-round combine — three chained 8-round S-box walks over (id, id2, id3), then '
            'the type-index mix and the 51-bit payload pack & 0x7fffffffffff ^ ... | '
            '0x8000000000000" (crossref.py 14328d4b0: 20 functions / 2,198 hits corpus-wide).'),
        occ(191, '0x1421b8d90', None, 1594, 1594,
            'The audio-component event-post master FUN_1421b8d90 reads the S-box ladder (the '
            '8-byte-entry table walk over the id) — "the pass-187/190 S-box consumer read here, '
            'the filler still behind the cursor".'),
    ])

    # INV-0399 STU schema-descriptor registrar API: T95-5 CLOSED whole
    continue_with('INV-0399', [
        occ(189, '0x1421ce150', None, 1572, 1572,
            'The T95-5 neighborhood grows in pass 189: the record names FUN_1421ce150 '
            '(FUN_14213bbc0\'s key probe) "a new 0x1421c schema-API-band consumer (T95-5 '
            'neighborhood, like pass 188\'s FUN_1421c36a0)".'),
        occ(192, '0x1421c1ca0–0x1421d88c0', None, 1596, 1599,
            'T95-5 CLOSED: the whole schema API 0x1421c1ca0-0x1421d88c0 read as one unit '
            '(chunks 1596-1599 + the second-store tail): the registration master '
            'FUN_1421c27f0, the store build/compile, the descriptor walk (the RAPS header, '
            'the field cursor), the ser/deser pair, the document codecs (DUTS/RAPS), the type '
            'tables (403-entry), and the two STU stores; the 13 sibling threads close with it '
            '(T96-3/T99-7/T101-6/T101-7/T103-7/T104-3/T104-5/T105-3/T106-5/T115-1/T116-1/'
            'T121-2/T122-5).'),
        occ(191, '0x1421ba910', None, 1594, 1594,
            'The pass-191 provider classes resolve through func_0x0001421b9cb0/FUN_14219bed0 '
            'pointers whose bodies are the schema API 0x1421c1ca0-0x1421d88c0 (T95-5 carried, '
            'confirmed live and immediately next).'),
    ])

    # INV-0057 hash-map family A: the 0x40000/~k ladder re-sightings
    continue_with('INV-0057', [
        occ(191, '0x1421a9960', None, 1591, 1591,
            'The 0xb8-B occlusion-component ctor FUN_1421a9960: the fxhash probe '
            'id*0x40000+~id, *0x15, *0x41 against the +0x1e10-0x1e28 hash table — the '
            'hash-A ladder in the WWise occlusion tier.'),
        occ(192, '0x1421d8000', None, 1599, 1599,
            'The hash-D-variant fxhash row lookup FUN_1421d8000: the *0x40000+~id -> x0x15 -> '
            'x0x41 variant hash (the schema tier\'s id->object map loader).'),
        occ(196, '0x142288600', None, 1630, 1630,
            'The hash-D key-row ctor family FUN_142288600..0x1422888d0 (the x*0x40000+~x -> '
            '0x15 -> 0x41 hash + the string-key build — the watcher-row family).'),
    ])

    # INV-0075 hash-map family C: the k*0x200000+~k ladder (the fxhash event map)
    continue_with('INV-0075', [
        occ(189, '0x14213e3f0', None, 1573, 1573,
            'The fxhash map install master FUN_14213e3f0: the ladder '
            'id*0x200000+~id; (>>0x18^)*0x109; (>>0xe^)*0x15; *-0x7fffffff&(cap-1) — "pass '
            '188\'s FUN_14212fe00 family, now with its install half" — the 0x28-B node map '
            'over the _DAT_1441bfec8 singleton.'),
        occ(192, '0x1421bc930', None, 1595, 1595,
            'The fxhash row register FUN_1421bc930 (id*0x200000+~id -> x0x109 -> x0x15, 0x28-B '
            'rows {next,self,hash,id,payload}) — the schema tier\'s type-row register.'),
        occ(191, '0x1421b2a30', None, 1593, 1593,
            'The fxhash id remove FUN_1421b2a30 (id*0x200000+~id, *0x109, *0x15, *0x80000001 — '
            'the pass-189 pending-map hash, here on the bank tables).'),
        occ(191, '0x1421a9960', None, 1591, 1591,
            'The per-listener id walk of the occlusion ctor carries the fxhash probe '
            'id*0x40000+~id, *0x15, *0x41 (the 0x40000 variant of the family).'),
    ])

    # INV-0229 hash family F: the *0x1001+0x7ed55d16 ladder (the id maps)
    continue_with('INV-0229', [
        occ(189, '0x1421f1210', None, 1578, 1579,
            'The 1001-map probes recur through the tier: the record\'s zone 6 items '
            '(the 0x1001-hash id-map get-or-create quintet FUN_1421f5740..0x1421f5c70 of pass '
            '193 are the producers sighted in pass 189\'s far belt).'),
        occ(193, '0x1421f5740', None, 1605, 1605,
            'The id-map get-or-create quintet FUN_1421f5740..0x1421f5c70: the '
            '*0x1001+0x7ed55d16 hash, the 0x28-row {next,hash,id,payload} layout, the '
            'free-list, the rehash at count==cap — the family-F grammar in full.'),
        occ(197, '0x1422a1ca0', None, 1635, 1635,
            'The *0x1001+0x7ed55d16 hash map remove FUN_1422a1ca0 (pass-181\'s family) + the '
            'FUN_142694180 priority-list free-list insert — the deferred-row free queue.'),
    ])

    # INV-0096 JSON DOM parser: the JWT/store/telemetry consumers
    continue_with('INV-0096', [
        occ(197, '0x1422b5a30', None, 1637, 1637,
            'The JWT voice-token parser FUN_1422b5a30: base64 decode FUN_142694dd0 + JSON DOM '
            'parse FUN_14060dd10 (pass-43\'s DOM) + the "iss" (issuer) claim lookup '
            'FUN_1422b4220(&local_2d8, &DAT_1433a63ac) — the first JWT parser of the read.'),
        occ(199, '0x1422f3eb0', None, 1656, 1656,
            'The store-catalog web client\'s JSON reader/writer kit: the JSON key lookup '
            'FUN_1422f3eb0 with the _DAT_14418a2e8 cache invalidate, the node->SSO string '
            'FUN_1422f3f70, the typed readers/writers with the node type tags at +0xe — the '
            'DOM tier\'s client-side consumers.'),
    ])

    # INV-0388 ProTelemetry/Bleep protobuf message tier: the voice telemetry pb.cc
    continue_with('INV-0388', [
        occ(197, '0x1422bb290', None, 1639, 1639,
            'The voice-telemetry protobuf generated tier (voice_channel_join.pb.cc, '
            'voice_channel_leave.pb.cc, voice_provider_error.pb.cc — the generated trio per '
            'class: the startup guard, the MergeFromCodedStream loops, the '
            'SerializeWithCachedSizes writers, the ByteSizeLong counters) — the pb 2.6.1 '
            'codegen shapes of this tier\'s Battle.net voice instance.'),
    ])

    # INV-0400 protobuf 2.6.1 C++ runtime library: the consumer tier sighted
    continue_with('INV-0400', [
        occ(197, '0x1422bba10', None, 1639, 1639,
            'The telemetry emit master FUN_1422bba10 formats via FUN_1423fbe50 (T93-5\'s '
            'runtime, in use) — the first voice-telemetry consumer of the pb runtime belt.'),
        occ(200, '0x1423fe4c0', None, 1662, 1669,
            'The whole .pb.cc band calls the runtime\'s belt (the read/write varint family, '
            'the string-field get-with-default, the unknown-field serializer/clear, the CHECK '
            'log builders, the descriptor-pool installers FUN_14241e240/2a0, the file-locator '
            'FUN_14240f930, the offset-table FUN_142410850, the proto-path registrar '
            'FUN_14241bf60) — "the read is now inside the consumer tier that sits directly '
            'behind the protobuf runtime defs".'),
    ])

    # INV-0053 Vivox client subsystem: the full client-side implementation
    continue_with('INV-0053', [
        occ(191, '0x1421a83c0', None, 1591, 1591,
            'The Vivox capture ring: the 0x2ee28-B voice-capture object (48 kHz, 2-channel, '
            'the 96,000-sample ring) with the Vivox output-device setup '
            '"Communication"/"Vivox"/"Non_Spatial"/"System".'),
        occ(197, '0x1422b6360', None, 1637, 1637,
            'The Vivox SDK init FUN_1422b6360 (the version check, the per-allocator pair with '
            'the protected heap *(_DAT_1441f1878+0x18), the log callback '
            'PTR_s_VivoxSDK_143aa9d48 with the SDK log-level -> OW severity map) — the '
            'client-side Vivox session/messaging tier of the BNL_Voice runtime.'),
    ])

    # INV-0193 VoiceClient notification layer: the TTS/logger connection
    continue_with('INV-0193', [
        occ(197, '0x1422ae960', None, 1636, 1636,
            'The TTS logger FUN_1422ae960 (the Speak successful/failed format strings, the '
            '7-value TtsDest enum: REMOTE_TRANSMISSION..SCREEN_READER) — "this connects '
            'pass-53\'s [VC] voice client and pass-191\'s Vivox capture ring to their full '
            'client-side implementation".'),
    ])

    # INV-0160 client telemetry / platform-report: the system-report builder
    continue_with('INV-0160', [
        occ(199, '0x1422fb5e0', None, 1656, 1657,
            'The system-report builder FUN_1422fb5e0 (CPUID + GenuineIntel/AuthenticAMD, '
            'RtlGetVersion via ntdll.dll, display/mem metrics, the %d.%d.%d.%d %s OS string) '
            'and the Battle.net Identity GUID FUN_1422fbd80 (the registry key + RtlGenRandom '
            'fallback).'),
    ])

    # INV-0455 Windows system-state block: the hardware report kin
    continue_with('INV-0455', [
        occ(199, '0x1422fae40', None, 1656, 1656,
            'The 22-field hardware-string join FUN_1422fae40 over PTR_DAT_143aaa670 and the '
            'device-token hash check FUN_1422ff5a0 — the BNL client\'s hardware-report half '
            'beside the pass-151/153 inventory tier.'),
    ])

    # INV-0458 Battle.net/BPay/BGS web-service static config: the store-catalog counterpart
    continue_with('INV-0458', [
        occ(199, '0x1422ec180', None, 1655, 1656,
            'The Battle.net store-catalog web-service client FUN_1422ec180..0x1422f1fa0 (the '
            'query builders, the product/purchase/collection row parsers, the error-category '
            'decoders) — the client\'s second Battle.net web-service tier beside the '
            'pass-151/152 static-configuration belt.'),
    ])

    # INV-0311 recorder control tier: the MF video-record container tier
    continue_with('INV-0311', [
        occ(198, '0x1422c5290', None, 1646, 1646,
            'The BNL_Voice video-record path: the container opener FUN_1422c5290 (.webm/.mp4), '
            'the H.264 encoder init over the 0x204-stride settings rows (the h264-win32-* '
            'names — the same cvar family the teMoviePlayer tier used), the MFTEnumEx-shaped '
            'enumeration and the MF.dll loader — "a BNL_Voice feature that pass 197\'s DSP '
            'trio only hinted at".'),
    ])

    # INV-0567 teMoviePlayer media/codec tier: the h264-win32 settings kin
    continue_with('INV-0567', [
        occ(198, '0x1422c69a0', None, 1646, 1646,
            'The H.264 encoder init FUN_1422c69a0 scans the h264-win32-bitrate/profile/level/'
            'adaptive-mode/common-quaility-vs-speed/default-bpicture-count/num-worker-threads/'
            'use-hardware settings names over the 0x204-stride rows — the h264-win32-* cvar '
            'belt of the teMoviePlayer tier in the BNL voice-record path.'),
    ])

    # INV-0182 generational 0x2000-slot handle table: the (idx|gen)<<8|slot law
    continue_with('INV-0182', [
        occ(192, '0x1421dc720', None, 1600, 1600,
            'The object-manager create FUN_1421dc720/0x1421dc7a0 packs the generational handle '
            '(idx | generation) << 8 | slot — the pass-192 generational-handle pack law.'),
        occ(193, '0x142200c10', None, 1606, 1606,
            'The 0x10-B handle alloc FUN_142200c10 (FUN_141baff30(0x10,0) + the generation '
            '(idx|gen)<<8|slot pack — the pass-192 generational handle law in producer form).'),
    ])

    # INV-0517 FNV-1a-64 row-hash family: the sound-object hash generator
    continue_with('INV-0517', [
        occ(191, '0x1421b0de0', None, 1593, 1593,
            'The FNV-1a-64 sound-object hash generator FUN_1421b0de0 (basis '
            '0xcbf29ce484222325, prime 0x100000001b3 per byte, the mixers 0xcaee32a7d4f6a63 '
            'and -0x600553f7a9ca436f) — "the same generator family as pass-135\'s '
            'FUN_1418d46c0"; the schema tier\'s type content-hash FUN_1421d5370 re-uses the '
            'same mixer (pass 192).'),
        occ(197, '0x1422bdee0', None, 1639, 1639,
            'The protected-buffer allocator FUN_1422bdee0 carries the FNV-1a-64 canary over 4 '
            'KB of stack (0xcbf29ce484222325/0x100000001b3) — the canary form of the family.'),
        occ(196, '0x14227cf60', None, 1628, 1628,
            'The FNV-1a-32 dirty check FUN_14227cf60 (inline 0x811c9dc5/0x1000193 over the '
            '8-byte id) — the 32-bit sibling in the media-row runtime.'),
    ])

    # INV-0431 set-version checksum machine: the checksum-kit re-sighting
    continue_with('INV-0431', [
        occ(192, '0x1421d6500', None, 1599, 1599,
            'The checksum kit FUN_1426936b0/840 (the object content-hash — "version = 64-bit '
            'content hash, T138\'s kit in schema use") in the schema serializer tier.'),
    ])

    # INV-0048 anti-tamper constant-compare traps: the literal gate pairs
    continue_with('INV-0048', [
        occ(189, '0x142141a60', None, 1573, 1573,
            'The runaway-script guard\'s literal gate trio: the "0xC22AB54C"/DAT_14339542c + '
            '"0x811C9DC5"/DAT_142f7d234 + "0xE430A66C"/DAT_142f7d244 pair with the '
            'FUN_141c24170 pre-abort assert and the swi(3) abort.'),
        occ(189, '0x14214d970', None, 1575, 1575,
            'The thread-lazy barrier site\'s literal trio: the "0x60B69C9E"/DAT_143395cac + '
            '"0x811C9DC5" + "0xE430A66C" gates beside the standing "0xC22AB54C" trio.'),
        occ(195, '0x142265f90', None, 1624, 1624,
            'The single-slot set with assert FUN_142265f90: the 0x141c24170 assert with the '
            '0x3199BB9B/0x2D534E99/0xE430A66C anti-tamper keys and the swi(3) int3 trap — a '
            'new string-key trio beside the standing family.'),
    ])

    # INV-0071 bitstream codec: the entity-field reader/writer re-sightings
    continue_with('INV-0071', [
        occ(190, '0x14216b8b0', None, 1580, 1580,
            'The bitstream apply pair FUN_14216b8b0/FUN_14216bac0: the writer writes bits '
            '0x273/0x274/0x275/0x270/0x271 + the 32-bit 0x240 field + the 0x26c 10/20-bit '
            'selector over FUN_1406264c0; the reader is the exact inverse over '
            'FUN_1406232f0(param_2, 0x20).'),
        occ(192, '0x1421c3da0', None, 1596, 1596,
            'The bulk byte read/write pair FUN_1421c3da0/0x1421c3e50 over the T138 '
            'bit-reader/writer (FUN_1406232f0/FUN_1406264c0) — the schema serializer\'s bulk '
            'codec.'),
    ])

    # INV-0444 0x20-B SSO string kit: the ubiquitous string tier
    continue_with('INV-0444', [
        occ(189, '0x14213fae0', None, 1573, 1573,
            'The tier\'s string-teardown idiom: the FUN_1405649b0 x98 string-row move with '
            'the local_6c == 5/0xb vs 0xc/0xd release pair — "the tier\'s ubiquitous '
            'string-teardown idiom" (the record\'s call-target spine).'),
        occ(190, '0x14216f760', None, 1581, 1581,
            'The interpreter-driver twins build the 0x10-stride collected-events arrays over '
            'the SSO rows; the record\'s zone 3 heap belt carries the 0x142cb octet members '
            'with the SSO-clone kit.'),
    ])

    # INV-0055 container and allocator library: the allocator pair re-sightings
    continue_with('INV-0055', [
        occ(189, '0x14213bf40', None, 1572, 1572,
            'The int-array append FUN_14213bf40 (the 1.5x grow, FUN_142efe2b0 move, the '
            'func_0x000142cadf00 free) and the doc-row free-list splice '
            'FUN_14213a440 walk the func_0x000141c23490/func_0x000141baff90 allocator pair.'),
        occ(198, '0x1422d1040', None, 1650, 1650,
            'The arena allocator FUN_1422d1040 (x11 — the 0x10-B block list, the '
            'param_2+7&~7 rounding) of the Vorbis codec tier.'),
    ])

    # INV-0489 hash-C 0x40000 variant: covered by family A continue above; skip.

    # INV-0466/INV-0062 already covered. Remaining: INV-0045 (bootstrap zone) not needed.

    # INV-0418 statescript graph schema: the statescript tiers of passes 189-193
    continue_with('INV-0418', [
        occ(189, '0x14213a310', None, 1572, 1579,
            'The statescript-event VM tier (the record\'s own naming: "the '
            '0x14213a..0x14216a statescript-event VM + content-value provider tier") — the '
            'event rows, state rows and provider belt the pass-126/127 graph schema and the '
            'pass-127-129 registrar belt generate.'),
        occ(190, '0x1421687e0', None, 1580, 1586,
            'The statescript-VM + sound + world-tick tier (the record\'s own naming) — the '
            'bytecode interpreter, the event/cond gates and the logical-button providers '
            'over the pass-189 content-value host.'),
    ])

    # INV-0419 statescript node class library: the factory generations re-sighted
    continue_with('INV-0419', [
        occ(189, '0x142166780', None, 1579, 1579,
            'The ~60-entry 8-B factory registry FUN_142166780..0x142167950 (each '
            'FUN_141baff30(8,0) + one PTR_FUN_143395xxx/0x143396xxx/0x143397xxx stamp — the '
            'tier\'s null-object/factory singletons) — the registry-machine-era singleton '
            'pattern in the provider tier.'),
        occ(190, '0x14217b2a0', None, 1581, 1583,
            'The ~30 8-B factories FUN_14217b2a0..0x14217e230 (the per-object-type singleton '
            'factory table at 0x143397xxx..0x14339bxxx) and the ~65 8-B type-factory stamps '
            'FUN_14218a6e0..0x14218bac0 of the audio object-type table — the class-library '
            'generations continuing into the sound tier.'),
    ])

    # INV-0085 dirty-bit API: the change-tracker ctor + dirty-bit machine
    continue_with('INV-0085', [
        occ(192, '0x1421c3b80', None, 1596, 1596,
            'The 0x78-B change-tracker ctor FUN_1421c3b80 (136 callers, vt 0x142F84598, the '
            'bitmask arrays at +0x8/+0x30, the parent chain +0x68) and the dirty-bit machine '
            'FUN_1421c3c00/0x1421c3c90 (88 callers — the single-bit setter walking parents, '
            'the pending-vs-processed pair) — the schema tier\'s dirty-bit protocol.'),
    ])

    # INV-0064 spatial instancing and query tier: the raycast wrapper re-sighting
    continue_with('INV-0064', [
        occ(191, '0x1421aa4d0', None, 1591, 1591,
            'The raycast wrapper FUN_1421aa4d0 (FUN_1420af700 segment-query init, '
            'FUN_1420328c0 the cast, masks 0x30e0/0x40/0x100, type 0x3000000000000 — "the '
            'pass-177 shape-descriptor query API in audio use").'),
    ])

    # INV-0170 UI-window/widget manager tier: the UI value/page engine tier
    continue_with('INV-0170', [
        occ(193, '0x1421f0160', None, 1604, 1604,
            'The 0x0-B entity-view ctor FUN_1421f0160 (the first tier-2 view object with the '
            '0x28-stride rows) — the widget-tier view machinery over the schema value system.'),
        occ(194, '0x142214570', None, 1611, 1618,
            'The member-table/list kit tier (the record\'s own naming, CODE_MAP row 195 '
            'precursor): the UI-animation/transform tier, the page/list machine and the '
            'notify-list kernel — the widget manager\'s runtime belt continuing.'),
        occ(196, '0x142271a30', None, 1627, 1634,
            'The UI value/page engine whole (the record\'s own naming, CODE_MAP row 196): the '
            'anim-page build/eval engine, the value-string/compare/default kit, the '
            'text/font/caret engine, the element add/remove/sync core and the row-link '
            'master — the UI-window tier\'s value-system half.'),
    ])

    # INV-0201 UI screen tier: the screen/layout compile tier
    continue_with('INV-0201', [
        occ(194, '0x142223a50', None, 1614, 1614,
            'The screen/layout compile tier: the page-list machine (the 0x13/0x14/0x15 '
            'three-row member attach, the per-page row model, the page update master '
            'FUN_142224250 13,645 B) — the screen-builder belt\'s page tier.'),
    ])

    # INV-0199 widget resolve/notify family: the notify-list core read as bodies
    continue_with('INV-0199', [
        occ(194, '0x142217d40', None, 1611, 1611,
            'The notify-list add/iterate pair FUN_142217d40/0x142217db0 and the notify trio '
            'FUN_142218460..0x142218820 (the 0x10-stride row list, the DAT_1441e6020 vt '
            'dispatch — "the notify-list core, read as the defining bodies of the '
            '0x14227xxxx-belt callees pass-193 named") — the widget-notify family\'s '
            '0x1421f-0x14225 belt landing in range.'),
        occ(194, '0x142278740', None, 1612, 1618,
            'The 0x14227xxxx/0x14228xxxx listener belt read as bodies (zones 3-8: the '
            'notify-list resolve/filter/post quad and the typed-cell pair '
            'FUN_142278740/0x1422812c0/0x142286c50 etc.) — the far belt T193-4 closed.'),
    ])

    # INV-0325 metric/telemetry channel subsystem: the pb.cc transport re-sighting
    continue_with('INV-0325', [
        occ(199, '0x14230c250', None, 1659, 1659,
            'The log-record init/emit pair FUN_14230c250/0x14230c390 (x52 each — the record '
            '{id,name,timestamp,severity,file,line,thread}, the listener map '
            '_DAT_1441f1c38, the logger counter _DAT_1441f1c40) — the metric/log channel '
            'subsystem of the bgs SDK beside the pass-68/75 tier.'),
    ])

    # INV-0498 font/text-shaping engine: the text-cursor engine
    continue_with('INV-0498', [
        occ(195, '0x14226f7f0', None, 1626, 1626,
            'The text-cursor placement master FUN_14226f7f0 (16,775 B — the 0x28-case op '
            'switch home/end/word-left/word-right/page-up/page-down/char-left/right, the '
            '0x142ca6xxx/0x142ca7xxx text scanner family, the 0x141d31xxx line-width '
            'probes) — "the text-cursor movement engine" over the pass-159 shaping tier\'s '
            'measure family.'),
        occ(196, '0x142281ee0', None, 1629, 1629,
            'The text draw master FUN_142281ee0 (the 0x18-member 0x80-stride font row, the '
            'auto-measure branch with the 0x141d31xxx measure family in defining use, the '
            '0x142ca7200/FUN_142ca7950 scanners as body calls) — the shaping tier\'s '
            'consumer half read as bodies.'),
    ])

    # INV-0476 rich-text markup tag grammar: the rich-text builder
    continue_with('INV-0476', [
        occ(196, '0x142298bf0', None, 1633, 1633,
            'The rich-text recursive builder FUN_142298bf0 (12,191 B — the lettered/roman '
            'list numbering, the link kinds) and the link/URL builder FUN_142299710 (the '
            '"<fg%s>...</fg>" color-span law, the "mailto:" check) — the rich-text builder '
            'over the pass-155/159 markup grammar.'),
    ])

    # INV-0371 easing/interp function library: the 12-case easing library
    continue_with('INV-0371', [
        occ(196, '0x142285c20', None, 1630, 1630,
            'The 12-case easing library FUN_142285c20/c60 (0 linear/cubic, 1 log, 2 circular, '
            '3 cubic, 4/5 exp, 7 pow, 8 quad, 9 quartic, 10 quintic, 0xb inverse — "the UI '
            'animation easing curve set") beside the pass-86 4-arg float curves.'),
    ])

    # INV-0061/INV-0236 RB-trees: the red-black timeout queue
    continue_with('INV-0061', [
        occ(199, '0x142313030', None, 1661, 1661,
            'The timeout queue is a red-black tree (FUN_142313030/13780/141f0/13cc0/13ef0, '
            'the rebalance FUN_14064ed50, the 0x48-B nodes, vtable PTR_FUN_14343ce40) — the '
            'websocket RPC deadline tree beside the pass-28 component-list RB-tree.'),
    ])

    # INV-0484 SBA allocator: the slot-page allocator sizes
    continue_with('INV-0484', [
        occ(196, '0x14228e580', None, 1631, 1631,
            'The slot-page allocator FUN_14228e580 (0x7080-B pages = 0x80 header + 0x7000 '
            'body, 0x400 slots per page, the packed slot-id law 0x194/0x195/0x196) with the '
            'NEW slot-page sizes 0x6080 and 0x10080 of the sprite-page rebuild master — the '
            'page-object kin of the pass-157 SBA (0x8078-B page object).'),
    ])

    # INV-0154 GUID intern/release pool: the handle-walk family
    continue_with('INV-0154', [
        occ(189, '0x1421605a0', None, 1578, 1578,
            'The doc-SSO resolve + doc-list gather FUN_1421605a0: the FUN_141fd3870 handle '
            'resolve + the 0x141b58410/0x141b58bc0 pair (the 0x141b5 doc-walk family) — "the '
            'tier\'s doc-list gather".'),
        occ(196, '0x14227c280', None, 1628, 1628,
            'The media-handle release FUN_14227c280 (FUN_141fd7050 DAT_1441b8130) — the '
            'GUID-release pool in the media-row runtime.'),
    ])

    # INV-0449 engine bootstrap tier: not re-sighted in range (the manager tables
    # go to INV-0453 above). No occurrence.

    # INV-0473 te* utility/telemetry tier: the config-tier consumers
    continue_with('INV-0473', [
        occ(189, '0x14215bcb0', None, 1578, 1578,
            'The config-read probes FUN_14215bcb0/0x14215bd70/0x14215be30 (the 0x141c7 '
            'config family — the 137-caller config read belt) in the provider tier.'),
        occ(190, '0x1421925c0', None, 1586, 1586,
            'The sound.mute master FUN_1421925c0 (the pass-190 sound.* cvar registrar '
            'consumers) — the te* config tier in the WWise belt.'),
    ])

    # INV-0426 teConfigVarValue: the leak dumps
    continue_with('INV-0426', [
        occ(192, '0x1421e1870', None, 1601, 1601,
            'The full session shutdown master FUN_1421e1870 dumps the teConfigVarValue leaks: '
            '"teConfigVarValue s_stringPool leak start" / "string %d: %s" / '
            '"teConfigVarValue s_arrayPool leak start" / "array %d (size: %d)" (a new '
            'named-string family at 0x1441372xx).'),
    ])
