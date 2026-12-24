#!/usr/bin/env python3
"""Build inventory_parts/group_13.jsonl from the historical records of group_13.

Group_13 = passes 180-188, ranges 0x142044960-0x142139a70 (9 records).
New entities take INV-0630..INV-0670 in address order at first merge;
cross-group constructs are emitted as {"continue": "INV-NNNN", ...} directives.
Every occurrence quotes/paraphrases its record; address spans use the record's
own forms (en-dash); chunks come from the record's own chunk headings/zone maps.
"""
import json
import os

RECORDS = {
    180: ('ranges/0x142044960-0x14205c300.md', 1503, 1511),
    181: ('ranges/0x14205c910-0x142073d20.md', 1512, 1520),
    182: ('ranges/0x142074c40-0x14208d010.md', 1521, 1527),
    183: ('ranges/0x1420909b0-0x1420a9630.md', 1528, 1534),
    184: ('ranges/0x1420a9e30-0x1420c63b0.md', 1535, 1541),
    185: ('ranges/0x1420c8a50-0x1420e4240.md', 1542, 1548),
    186: ('ranges/0x1420e4aa0-0x1420ec670.md', 1549, 1554),
    187: ('ranges/0x1420ecc30-0x142112480.md', 1555, 1562),
    188: ('ranges/0x1421129b0-0x142139a70.md', 1563, 1571),
}

def rec_rel(p):
    return RECORDS[p][0]

def group_copy(p):
    name = os.path.basename(RECORDS[p][0])
    return 'ranges_groups/group_13/' + name

def chunks(p, lo=None, hi=None):
    first, last = RECORDS[p][1], RECORDS[p][2]
    if lo is not None:
        first = max(first, lo)
    if hi is not None:
        last = min(last, hi)
    return ['chunk_%04d.txt' % n for n in range(first, last + 1)]

def occ(p, span, note, lo=None, hi=None, status='evidence', zone=None):
    return {
        'pass': p,
        'record': rec_rel(p),
        'group_copy': group_copy(p),
        'zone': zone,
        'address_span': span,
        'chunks': chunks(p, lo, hi),
        'note': note,
        'status': status,
    }

ENTITIES = []   # new entities, address order
CONTINUES = []  # continue directives

def entity(name, kind, aliases, summary, confidence, start, end, first_pass,
           parent, occurrences):
    ENTITIES.append({
        'name': name, 'kind': kind, 'aliases': aliases, 'summary': summary,
        'confidence': confidence, 'address_span': {'start': start, 'end': end},
        'first_pass': first_pass, 'parent': parent, 'occurrences': occurrences,
    })

def continue_with(inv, occurrences):
    CONTINUES.append({'continue': inv, 'occurrences': occurrences})

# ---------------------------------------------------------------------------
# Pass 180 — the scene object's shape/collision resource runtime (T179-1)
# ---------------------------------------------------------------------------
entity(
    'Scene shape/collision resource runtime (T179-1: bind tables, shape rows, descriptor compiler)',
    'subsystem',
    ['the 0x1420448c0+ state-apply/registry belt (T179-1, pass 180)',
     'the scene object\'s shape/collision resource runtime (pass 180)'],
    'The third quarter of the pass-177/178/179 scene-object tier, read whole at pass 180 as T179-1: '
    'the bind-table walk and bind-state gate family, the shape-row library with its five row '
    'allocators (0x88/0x90/0x70/0xc0-B rows), the binary shape-descriptor document compiler and its '
    'three later installer twins, the stream-in document-slot sync quadruplet, the LOD/cluster strip '
    'compiler, the setter belt with the plane/radial/cylindrical compilers, and the '
    'descriptor-to-scene tick tail FUN_14205c300 (116,421 B, the range max). The grammar stays the '
    'pass-178/179 scene-object state machine (0x230-bit state word, +0x250 scene-manager slot, '
    '0x420-word dirty flags, +0x1e4 frame stamp, the 0x1e2421a4798a328 manager ladder, '
    'FUN_141ffab90 transform reader, FUN_1420068d0 dirty raise); the belt\'s state-apply master '
    'FUN_1420533f0 (8,952 B, x55 this pass) is the dirty-word engine the 179 install giants called '
    'x78.',
    'evidence', '0x142044960', '0x14205c300', 180,
    'Scene-object/attach runtime tier (scene graph, component lifecycle)',
    [occ(180, '0x142044960–0x14205c300',
         'Zone 0 naming: "This range is the 0x1420448c0+ state-apply/registry belt read whole '
         '(T179-1) — the third quarter of the pass-177/178/179 scene-object tier: not a new sub-step '
         'band but the scene object\'s shape/collision resource runtime": the shape-box install '
         'family (FUN_142054620/142053e90/142053c20/142054100/142054370 — the five row allocators '
         'the 179 install master looped over), the data-driven shape-descriptor compiler '
         'FUN_142056760, the stream-in sync pairs FUN_142057ba0/142057ee0/1420583a0/1420586a0, the '
         'LOD/HLOD strip-miner FUN_14205a7f0, and the descriptor-to-scene tick tail FUN_14205c300, '
         'the range max; T179-1\'s two look-ahead \'Unknown\' pages @FUN_142046d20 open in-range.')])

entity(
    'Bind-table walk and bind-state gate family',
    'component',
    ['the geometry query front + the bind-table walk (pass 180 zone 1)',
     'the bind-state gate FUN_142044960'],
    'The bind-table machinery of the shape/collision belt: the bind-state gate FUN_142044960 (the '
    '+0x50 32-bit state word\'s acquire/promote/back-off spin, then the pass-179 last-address '
    '0x1420448c0 bind-state apply), the geometry query master FUN_142044a00 (54,817 B: the (vt+8) '
    'query gate, the {ptr,count,cap}-strided 0x20/0x28/0x40/0x38-row arrays each with its own '
    'allocator, the 0x143a1aa00..3c XOR-masked quaternion decode), the bind-table sync master '
    'FUN_142044c20 with the _DAT_14419ea98/aa0/ab0 data-driven overlay table walk, the bind-row '
    'retirement master FUN_1420456f0 (the +0x310-rooted bucket-table remove, the '
    '0xc34829642c05f412U^0x74be3133fb86be1d unlock ladder), the 0x140-B bind-owner ctor pair, the '
    'listener-table install and the listener-chain apply, the transform-into-listener, and the '
    'post-install gate FUN_142047580 (the &UNK_142f7aa08-keyed 0xdf/0xd1/0xcf byte-mix gate).',
    'evidence', '0x142044960', '0x142047580', 180,
    'Scene shape/collision resource runtime (T179-1: bind tables, shape rows, descriptor compiler)',
    [occ(180, '0x142044960–0x142047580',
         'Zone 1: the bind-state gate FUN_142044960 (x21 callers, "the pass-178 reader-writer '
         'grammar; the word is 0x400-seeded" then FUN_1420448c0 "the pass-179 last-address read at '
         'last"), the geometry query master FUN_142044a00 (the four-row-array bind-table walk with '
         'the FUN_142054620 per-row spawn), the sync master FUN_142044c20 (the _DAT_14419ea98/'
         '14419eaa0 data-driven overlay table), the bind-row get, the retirement master '
         'FUN_1420456f0, the pool drain, the bind-probe, the 0x140-B bind-owner ctor pair, the '
         'overlay row append, the 0x30-B notify-row factory FUN_142046d20, the listener '
         'install/apply, the transform-into-listener, the 0x140-B owner spawn, the '
         'listener-into-scene, the post-install gate (the &UNK_142f7aa08-keyed byte-mix gate)')])

entity(
    'Shape-row library and five row allocators (0x88/0x90/0x70/0xc0-B rows)',
    'component',
    ['the belt\'s row-library grow master FUN_142053a70 (pass 180 zone 6)',
     'the five row allocators FUN_142054620/142053e90/142053c20/142054100/142054370'],
    'The belt\'s shape-row library: the 0x88-B row append master FUN_142053a70 ("every shape row in '
    'the belt is born here") plus the five row allocators the 179 install master looped over — '
    'FUN_142054620 the 0x40-B sphere rows, FUN_142053e90 the 0x70-B strip rows (105,134 B, the '
    'T179-1 hardpoint-gather family head with the 0xc-strided insertion-sort/median-of-three '
    'cascade), FUN_142053c20 the 0x90-B box rows, FUN_142054100 the 0x70-B convex rows, '
    'FUN_142054370 the 0xc0-B cluster-pair rows (the FUN_142cae540/142cae600 cluster-pair installs) '
    '— each with the FUN_140565db0 pool-install tail and the ^0x143a1aaXX-masked quaternion decode '
    'x3.',
    'evidence', '0x142053a70', '0x142056760', 180,
    'Scene shape/collision resource runtime (T179-1: bind tables, shape rows, descriptor compiler)',
    [occ(180, '0x142053a70–0x142054370',
         'Zone 6: the retire/slot-notify gates, the 0xe0-B owner ctor/dtor/release, the 0x88-B row '
         'append ("the belt\'s row-library grow master"), the attach pair, the 0x90-B row allocator '
         'FUN_142053c20, the strip-row allocator FUN_142053e90 ("T179-1 hardpoint-gather family '
         'head, read whole — the strip-miner cascade, the insertion sort over the strip rows, the '
         'median-of-three split"), the 0x70-B row allocator FUN_142054100, the cluster-pair row '
         'allocator FUN_142054370'),
     occ(180, '0x142054620–0x142054620',
         'Zone 7 head: the 0x40-B row allocator FUN_142054620 (34,543 B, "the small-row install the '
         '179 gather family calls first")'),
     occ(181, '0x142054370–0x142054370',
         'The cluster-pair install re-sighted as a call target: "FUN_142cb3940 x19 the model/shape '
         'sub-object install (the pass-180 FUN_142054370-class far target, in-range again)" and the '
         'FUN_142053c00/142053be0/142054860 attach trio called by the second descriptor installer',
         lo=1512, hi=1513),
     occ(182, '0x142053c20–0x142054370',
         'The fourth descriptor installer re-calls the five row allocators whole: '
         '"FUN_142053c20/142054620/142053e90/142054100/142054370 the five row allocators, '
         'func_0x000142cae540/142cae600 the cluster pair" (FUN_142077580, zone 2)', lo=1522,
         hi=1522)])

entity(
    'Binary shape-descriptor document compiler and installer family (five-row-type grammar)',
    'component',
    ['the binary shape-descriptor document reader FUN_142056760 (pass 180 zone 7)',
     'the descriptor installers FUN_142063390/142073d20/142077580 (passes 181-182)'],
    'The binary shape-descriptor document format and its four installers: the compiler giant '
    'FUN_142056760 (43,880 B, a 323x window — the {ptr,count} 0x20/0x28/0x40/0x38-strided rows read '
    'as the producer half, "the four-row-type descriptor read whole: sphere (0x20), segment (0x28), '
    'box (0x40), convex (0x38)" with the vertex-ring read), the second installer FUN_142063390 '
    '(38,214 B, pass 181), the third FUN_142073d20 (103,240 B, pass 181 — "every descriptor type\'s '
    'third and final reader") and the fourth FUN_142077580 (98,623 B, pass 182, the bone-solve '
    'variant) — all sharing the five strip-table walks with the ^0x143a1aaXX quaternion decode x3, '
    'the rcpps inverse + Newton, the FUN_141c66f30/141c67ba0 emit pair, the FUN_142054370 cluster '
    'install and the drift fold.',
    'evidence', '0x142056760', '0x142077580', 180,
    'Scene shape/collision resource runtime (T179-1: bind tables, shape rows, descriptor compiler)',
    [occ(180, '0x142056760–0x142056760',
         'Zone 7: the 43,880-B descriptor-boot front FUN_142056540 and "the binary '
         'shape-descriptor document compiler" FUN_142056760 ("the four-row-type descriptor read '
         'whole: sphere (0x20), segment (0x28), box (0x40), convex (0x38)", the vertex-ring read, '
         'the movmskps & 7 degenerate test)'),
     occ(181, '0x142063390–0x142063390',
         'Zone 3: "the second shape-descriptor document installer (the FUN_142056760 twin — the '
         '0x2fe1a533 document-tagged grammar)" FUN_142063390 with the four strip-table walks and '
         'the attach trio', lo=1514, hi=1514),
     occ(181, '0x142073d20–0x142073d20',
         'Zone 9: FUN_142073d20 (103,240 B) "the third shape-descriptor document installer + the '
         'resolver trio\'s install arm — the five strip-table walks ... the third sighting of the '
         'descriptor grammar in one pass"', lo=1520, hi=1520),
     occ(182, '0x142077580–0x142077580',
         'Zone 2: FUN_142077580 (98,623 B) "the fourth shape-descriptor document installer (the '
         'FUN_142056760@180/FUN_142063390@181/FUN_142073d20@181 class — the same five-row-type '
         'grammar\'s 4th sighting)" — the quaternion-decode bone-pose solve over the 0x142cb '
         'sub-object API', lo=1522, hi=1522)])

entity(
    'Stream-in document-slot sync quadruplet',
    'component',
    ['the document-slot sync belt (pass 180 zone 8)'],
    'The stream-in sync pairs over the two document slots: FUN_142057ba0/1420586a0 (sync A) and '
    'FUN_142057ee0/1420583a0 (sync B) — the reader-gate pairs, the 0x1ac doc gate, the '
    'func_0x000142128e10(+0x150/+0xb0) stream-in slot install pair, the 0x170..0x180 listener '
    'position read, and the FUN_142019060 apply; plus the notify tail (FUN_142059eb0 '
    'reader-registry install with the PTR_FUN_142f7d4f0-releasing dtor, FUN_14205a0d0 '
    'document-row probe, FUN_14205a690 registry gather) and the document-row hash table '
    'FUN_142059ce0/FUN_14205b7a0 (the 0x28-B + 0xa0-B doc-row hash table "the whole belt walks").',
    'evidence', '0x142057ba0', '0x1420586a0', 180,
    'Scene shape/collision resource runtime (T179-1: bind tables, shape rows, descriptor compiler)',
    [occ(180, '0x142057ba0–0x1420586a0',
         'Zone 8 head: "the document-slot sync A" FUN_142057ba0 ("the stream-in slot install — the '
         'two document slots the sync belt reads" via func_0x000142128e10), "sync B" FUN_142057ee0, '
         'the twins FUN_1420583a0/1420586a0'),
     occ(180, '0x142059eb0–0x14205b7a0',
         'Zone 8 tail: the reader-registry install FUN_142059eb0 (the PTR_FUN_142f7d4f0-releasing '
         'dtor), the document-row probe FUN_14205a0d0, the registry gather FUN_14205a690, and '
         'FUN_14205b7a0 "the document-row table the whole belt walks" (the 0x28-B doc-row hash '
         'table, the FUN_1407b5510 insert, the FUN_142044820/142045310 reader pair from zone 1)')])

entity(
    'LOD/cluster strip compiler (FUN_14205a7f0)',
    'component',
    ['the LOD/cluster strip compiler (pass 180 zone 8)'],
    'The LOD/HLOD strip-miner FUN_14205a7f0 (31,930 B): the FUN_142053e90/142054100 row spawns, the '
    '0x10/0x12/0x14-strided strip tables (the document\'s strip headers), the ^0x143a1aaXX-masked '
    'quaternion decode x3 per strip row, the FUN_142cae540/142cae600 cluster-pair install (the '
    '0x58-stride sub-object — FUN_142054370\'s cluster reader), the FUN_1420013b0 position sync, '
    'the drift fold and the FUN_14202e370 attach.',
    'evidence', '0x14205a7f0', '0x14205a7f0', 180,
    'Scene shape/collision resource runtime (T179-1: bind tables, shape rows, descriptor compiler)',
    [occ(180, '0x14205a7f0–0x14205a7f0',
         'Zone 8: "the LOD/cluster strip compiler" FUN_14205a7f0 — the 0x10/0x12/0x14-strided strip '
         'tables, the cluster-pair installs, the drift fold, the attach')])

entity(
    'Descriptor-to-scene tick tail and state-word apply masters (FUN_14205c300/FUN_14205ae90)',
    'component',
    ['the descriptor-to-scene tick tail FUN_14205c300 (pass 180 zone 9)',
     'the state-word apply master FUN_14205ae90'],
    'The belt\'s consumer half: the range max FUN_14205c300 (116,421 B, a 590x window, single-entry '
    'master with no external callers — the one-consumer frame-tick idiom) reading the '
    'shape-descriptor document header (the 0xd0-strided header: +0x11/0x12 class bytes, the count '
    'u16s, the offset u16s) and dispatching the five row types (box/sphere/strip/convex/cluster), '
    'and the state-word apply master FUN_14205ae90 (79,987 B — the state-word half of the pair, with '
    'the second obfuscated key set: the 0xd6b5dc5b0813de25-keyed ladder and the DAT_143848a46 '
    'tail); plus the notify tail (the update boot FUN_14205bdc0, the tier shutdown/boot pair '
    'FUN_14205c1a0/14205c1d0 with the two registries 0x60/0xb40) and the setter belt with the '
    'plane/radial/cylindrical compilers (FUN_142050600 387x window, FUN_1420514a0, the '
    'FUN_14204d4c0/14204d940/14204dc40 class dispatch, the FUN_142052690 update master — the '
    'shape-descriptor-to-shape-apply dispatch master, the 0x68-B owner\'s vt slot 0).',
    'evidence', '0x14204d4c0', '0x14205c300', 180,
    'Scene shape/collision resource runtime (T179-1: bind tables, shape rows, descriptor compiler)',
    [occ(180, '0x14204d4c0–0x1420533f0',
         'Zones 4-5: the radial/cylindrical/planar shape applies FUN_14204d4c0/14204d940/14204dc40, '
         'the transform apply master FUN_14204e950, the setter quartet and micro-setter quintet, the '
         'transform-chain apply master FUN_14204f000, the plane-basis apply + the plane-box compiler '
         'FUN_142050600 (387x window) + the radial-box compiler FUN_1420514a0, the update master '
         'FUN_142052690 ("the shape-descriptor -> shape-apply dispatch master"), the state-apply '
         'master FUN_1420533f0 ("the belt\'s dirty-word engine, read at last" — the 179 record\'s '
         'x78 top call target, here x55)'),
     occ(180, '0x14205ae90–0x14205c300',
         'Zone 9: the state-word apply master FUN_14205ae90 (79,987 B, "the belt\'s second '
         'obfuscated key set" 0xd6b5dc5b0813de25), the pair field applies, the document-row install '
         'master FUN_14205b7a0, the update boot FUN_14205bdc0, the tier shutdown/boot pair, and the '
         'range max FUN_14205c300 (116,421 B, "the belt\'s producer half ends here: the document '
         'header -> five row types -> shape-box/collision rows")')])

# ---------------------------------------------------------------------------
# Pass 181 — the model-view / render-object scene-attachment tier (T180-1)
# ---------------------------------------------------------------------------
entity(
    'Model-view/render-object scene-attachment tier (T180-1)',
    'subsystem',
    ['the 0x14205c300+ belt (T180-1, pass 181)',
     'the model-view / render-object scene-attachment runtime (pass 181)'],
    'The fourth quarter of the pass-177..180 scene-object tier, read at pass 181 as T180-1\'s first '
    'read: the consumers of pass 180\'s shape/collision producers — the objects that hold the '
    'installed rows (the 0x58-B and 0x2ad0-B owners), the strip sort/gather master, the three '
    'shape-descriptor document installers, the render-object get-or-clone FUN_142062120 (the pass\'s '
    'signature call x14), the audio/sound-event container, the 0x3c-state resource-load machine, the '
    'camera-like 0x2c8-B object family and the hardpoint/attachment resolvers. The grammar stays the '
    'pass-178/179/180 scene-object state machine; new this pass: the third obfuscated manager-ladder '
    'key set (the 0x6c3aa1633857406a-slot family), the fourth manager-table address _DAT_1439af010, '
    'and the FUN_1420720e0 hash-A-variant name-table get-or-create.',
    'evidence', '0x14205c910', '0x142073d20', 181,
    'Scene-object/attach runtime tier (scene graph, component lifecycle)',
    [occ(181, '0x14205c910–0x142073d20',
         'Zone 0 naming: "This range is the 0x14205c300+ belt read whole (T180-1\'s first read) — the '
         'fourth quarter of the pass-177..180 scene-object tier: the model-view / render-object '
         'scene-attachment runtime" (the 0x58-B and 0x2ad0-B owner families, the strip sort/gather '
         'master FUN_14205cc70, the three shape-descriptor document installers, the audio/sound-event '
         'container, the 0x3c-state resource-load machine, the hardpoint/attachment resolvers); the '
         'third obfuscated manager-ladder key set (0x6c3aa1633857406a) and the fourth manager-table '
         'address _DAT_1439af010 first sighted')])

entity(
    'Strip-row sort/gather and transform-decode/emit masters',
    'component',
    ['the strip sort/gather master FUN_14205cc70 (pass 181 zone 1)',
     'the strip-row transform decode + emit master FUN_14205ee60'],
    'The belt\'s draw-batch gather: the 94,334-B strip-row sort/gather master FUN_14205cc70 (the '
    '0xbb5ec8d8c77352cb-keyed per-row header gate, the ^0x143a1aaXX quaternion decode x3 per row, '
    'the 0xc-strided insertion-sort/median-of-three quicksort cascade over the 0x56-B strip rows, the '
    'FUN_141ce8350 LOD probe, the 0xc34829642c05f412U^0x74be3133fb86be1d unlock close — "rows '
    'decoded, sorted, and re-emitted through the FUN_141c67ba0 batch builder") and the 34,807-B '
    'transform decode + emit master FUN_14205ee60 (the -NAN identity fast path, the four-strip-array '
    'walk with 0x24/0x38/0x58/0x38 strides and 0x100/0x200/0x300 tags, the first in-range calls into '
    'the pass-178 hardpoint pair FUN_142018f40/FUN_14200ed00).',
    'evidence', '0x14205cc70', '0x14205ee60', 181,
    'Model-view/render-object scene-attachment tier (T180-1)',
    [occ(181, '0x14205cc70–0x14205cc70',
         'Zone 1: "the strip-row sort/gather master" FUN_14205cc70 (94,334 B, 17x window) — the '
         'per-row header gate, the quaternion decode x3, the 0xc-strided insertion-sort/median-of-three '
         'quicksort cascade, the LOD probe, the FUN_142041b30 sync + unlock close', lo=1512, hi=1512),
     occ(181, '0x14205ee60–0x14205ee60',
         'Zone 2: "the strip-row transform decode + emit master" FUN_14205ee60 — the four-strip-array '
         'walk (0x24/0x38/0x58/0x38 strides, 0x100/0x200/0x300 tags), the FUN_142cb3940 sub-object '
         'installs, "the first in-range calls into the pass-178 FUN_142018f40/FUN_14200ed00 hardpoint '
         'pair"', lo=1513, hi=1513)])

entity(
    '0x90-B render-object get-or-clone and setter belt (FUN_142062120)',
    'component',
    ['the render-object get-or-clone FUN_142062120 (pass 181 zone 3)',
     'the FUN_142062120-routed setter belt'],
    'The tier\'s shared-row master FUN_142062120 (4,354 B, x14 callers — the pass\'s signature call): '
    'the +0x20 slot test / +0x88 closed test, the FUN_141b25490 manager get, the full-row copy '
    '(+0x20..+0x8a — the 0x90-B render-object\'s complete field map, 27 qword/dword stores), the '
    'FUN_141b251d0 old-object release — "every setter in the belt routes its row through this one '
    'body; the row is born, cloned, or returned here" — with its setter decade + the direction/'
    'velocity setters, the 0x90-B render-object ctor FUN_142061c80, the 0x40/0x30-B owner ctor/dtor/'
    'factory set and the notify/register master FUN_142061db0.',
    'evidence', '0x1420601d0', '0x142064330', 181,
    'Model-view/render-object scene-attachment tier (T180-1)',
    [occ(181, '0x1420601d0–0x142064330',
         'Zones 2-3: the setter decade + the direction/velocity setter FUN_1420616a0, the state '
         'clear + manager notify, the 0x90-B render-object ctor FUN_142061c80, the notify/register '
         'master FUN_142061db0, "the 0x90-B render-object get-or-clone" FUN_142062120 ("the pass\'s '
         'signature call" x14, the full-row copy +0x20..+0x8a), the in-place ctor/dtor octet, the '
         'notify-row factory run (ids 0xe-0x17), the velocity/direction setter, the 0xf/0x14-tagged '
         'row spawns, the second installer FUN_142063390\'s boot master FUN_1420636d0, the row '
         'extract + name copy, the id-array append')])

entity(
    'Audio/sound-event container and 0x3c-state load machine',
    'component',
    ['the audio/sound-event container create FUN_142066a20 (pass 181 zone 5)',
     'the 0x3c-state resource-load machine (FUN_142067980/142067ef0)'],
    'The tier\'s streamed audio-event half: the container create FUN_142066a20 (the 0x2000-B row '
    'array, the 0x20-slot id table, the FUN_141fcd900(0x6e00000000000ca, 4) 0x6e-keyed stream open, '
    'the error-path teardown), the container destroy FUN_142066d40 (the third obfuscated manager '
    'ladder dispatch), the 0x3c-state load machine (0=created, 1=opening, 2=loaded, 3=ready, '
    '5=closed) over FUN_142067980 (the 0x40-strided row bank alloc, the stream trio) and '
    'FUN_142067ef0 (the ready machine with the FNV-1a-64 name-digest register FUN_142067cb0), the '
    'stream sub-load master FUN_142068610 (the audio container\'s own shape-rows — the '
    'sphere/box/strip/convex grammar again), and the per-row load-state dispatcher FUN_142068d10.',
    'evidence', '0x142066a20', '0x1420692f0', 181,
    'Model-view/render-object scene-attachment tier (T180-1)',
    [occ(181, '0x142066a20–0x1420692f0',
         'Zone 5: "the audio/sound-event container create" FUN_142066a20 ("a 0x2000-B slot bank over '
         'a 0x6e-keyed stream"), the container destroy FUN_142066d40 (the third obfuscated manager '
         'ladder), the typed-field search/get, the sub-row walk/emit/list build, "the 0x3c-state load '
         'machine" FUN_142067980 (states 0/1/2/3/5), the name-digest row registry FUN_142067cb0 (the '
         '0xcbf29ce484222325-seeded FNV-1a-64), the ready machine FUN_142067ef0, the stream sub-load '
         'master FUN_142068610, the per-row load-state dispatcher FUN_142068d10, the row-retire/keep '
         'walk, and the 0x2c8-B camera-like object ctor head', lo=1516, hi=1516),
     occ(185, '0x14206c1c0–0x14206c1c0',
         'The 0x19a0-B sub-owner of the 0x2ad0-B model-view owner re-sighted: "The 0x19a0-B '
         'sub-object (three containers, each the FUN_142066a20-class audio bank)" (the 0x1420722c0 '
         'zone-8 init block, second sighting of the audio container grammar)', lo=1546, hi=1546)])

entity(
    '0x2ad0-B model-view owner family (draw objects, 0x240-strided row bank)',
    'component',
    ['the 0x2ad0-B model-view owner ctor FUN_14206bcb0 (pass 181 zone 6)',
     'the model-view/camera/audio-owner composite (pass 181)'],
    'The tier\'s central object: the 0x2ad0-B model-view/camera/audio-owner composite — the ctor '
    'FUN_14206bcb0 (the FUN_142069710 0x2c8-B base, the 0x40-entry x 0x20-B row table zero, the '
    '0x2ac4 = 0x3d3020c5 field), the 0x50-B draw-object ctor FUN_14206b770 and the draw-object '
    'spawn/update family, the 0x240-strided row bank with the _DAT_1441880e8 id + +0x23c refcount '
    'and its grow, the row-search/remove trio, the owner dtor pair (the fourth ladder-key table '
    '_DAT_1439af010), the per-frame camera solve FUN_14206db20, the attach/update master '
    'FUN_14206f730 ("the belt\'s entity-attach front door", with the 0x143aa0d60 name table\'s first '
    'in-range register) and the state-mask families FUN_14206f110/142071320 (the 0x230-bit word\'s '
    'mask taxonomy: 0x413bfe01bbf6ff58 reload, 0x1200f0840a2f210 re-compute, 0x282d00800088e50 '
    'notify).',
    'evidence', '0x14206b340', '0x14206f730', 181,
    'Model-view/render-object scene-attachment tier (T180-1)',
    [occ(181, '0x14206b340–0x14206f730',
         'Zone 6: the viewport set, the view transform, the 0x50-B draw-object ctor, "the 0x2ad0-B '
         'model-view owner ctor" FUN_14206bcb0 ("the tier\'s central object: 0x2ad0 B, the '
         'model-view/camera/audio-owner composite"), the row-array dtor quartet, the 0x19a0-B '
         'sub-owner dtor, the 0x2ad0-B owner dtor pair (the fourth ladder-key table _DAT_1439af010), '
         'the row-search trio, the row remove with move-down (0x240 stride), the owner final release, '
         'the owner swap-in master (the 0x240-strided row append), the draw-object spawn/update, the '
         'per-frame camera solve, the row-array frame walk, the state-mask set/test/spawn trio '
         '(0x143390EC0/0x143390F00 vt bands), the state clear FUN_14206f110 (the three sub-mask '
         'families), "the attach/update master" FUN_14206f730 (the 0x143aa0d60 name table\'s first '
         'in-range register)', lo=1517, hi=1517),
     occ(181, '0x142070ab0–0x142070ab0',
         'Zone 7: "the model-view frame-solve cascade" FUN_142070ab0 (140,499 B, the range max, '
         '1254x window) — the 0x90-strided row loop, the frustum cull, the +0x180-slot pose store, '
         'the material-solve cascade (the 0x142071fc0/1420720e0/142028580/142073d20 chain inlined)', lo=1518, hi=1518)])

entity(
    'Hardpoint/attachment resolver belt and typed-id dispatch trio',
    'component',
    ['the typed-slot resolver FUN_1420714b0 (pass 181 zone 8)',
     'the resolver trio FUN_142072fd0/142073680/1420722c0'],
    'The belt\'s typed-id resolver machinery: the typed-slot resolver FUN_1420714b0 (64,251 B — the '
    '0xf0f0f0f0f0f0f0f-keyed row init, the typed-field solve loop and bone-chain walk, the 18-id '
    'switch), its wrapper FUN_142071790, the named-target resolver FUN_142071fc0 (the '
    '0x9c0000000000000|ushort key fold), the resolver trio FUN_142072fd0 (type-0..8, 44,612 B), '
    'FUN_142073680 (type-6 + the 0x20-B row time-keyed resolver cache) and FUN_1420722c0 '
    '(type-9..0x11, 64,232 B), the name-table init/teardown pair FUN_142071b90/142071a30 (the '
    '32-bucket open hash over 0x20-B rows), and the hardpoint/target tick FUN_142070890 (the '
    'pass-178 hardpoint pair dispatch).',
    'evidence', '0x142070c90', '0x142073680', 181,
    'Model-view/render-object scene-attachment tier (T180-1)',
    [occ(181, '0x142070c90–0x142073680',
         'Zone 8: the typed-field apply, the state set FUN_142071320, the slot get-or-create, "the '
         'typed-slot resolver" FUN_1420714b0 (the 18-id switch), the resolver wrapper FUN_142071790, '
         'the name-table teardown/init pair (a 32-bucket open-hash over 0x20-B rows), the '
         'typed-slot resolve + result fold, the named-target resolver, the hash-A-variant name-table '
         'get-or-create FUN_1420720e0, and zone 9: the resolver trio FUN_142072fd0/142073680/1420722c0 '
         '("the belt\'s typed-id dispatch table, 18 ids") + the third document installer '
         'FUN_142073d20', lo=1519, hi=1520),
     occ(183, '0x142071790–0x142071790',
         'The resolvers called in-range: "FUN_142071790\'s row install" inside the attach/load '
         'installer FUN_14209aed0 and the install master FUN_14209b720 (zone 3)', lo=1531, hi=1531)])

entity(
    'Module-name registry name-table get-or-create (FUN_1420720e0)',
    'component',
    ['the hash-A-variant name-table get-or-create FUN_1420720e0 (pass 181 zone 8)',
     'T42\'s name-window key table read as a full get-or-create'],
    'The module-name registry\'s own hash table read whole: FUN_1420720e0 (2,373 B, x12 top call '
    'target) — the _DAT_1441bac3c lock, the k*0x200000+~k -> >>0x18^ *0x109 -> >>0xe^ *0x15 -> '
    '>>0x1c^ *0x80000001 ladder (the pass-145 nav world-id hash as the bucket hash over the '
    '32-slot table), the chain walk, the FUN_141baff30(0x10) row alloc, the func_0x000141fd3950 '
    'registry attach and the FUN_1405d8900(&PTR_PTR_143aa0d60,...) insert — "T42\'s name-window key '
    'table, read as a full get-or-create: the module-name registry\'s own hash table", with the '
    '0x143aa0d60 registry initialized (FUN_142071b90) and torn down (FUN_142071a30) in-range.',
    'evidence', '0x142071b90', '0x1420722c0', 181,
    'Player-name table and window resolver family',
    [occ(181, '0x1420720e0–0x1420720e0',
         'Zone 8: "the hash-A-variant name-table get-or-create" FUN_1420720e0 ("the pass-145 nav '
         'world-id hash, here the bucket hash over the 32-slot table") — "T42\'s name-window key '
         'table, read as a full get-or-create: the module-name registry\'s own hash table"; T42 '
         'triple-anchored (pass-178 FUN_14200ff30, pass-179 FUN_14202a050, this pass\'s '
         'FUN_142065d60 + FUN_1420720e0)', lo=1519, hi=1519),
     occ(181, '0x142065d60–0x142065d60',
         'Zone 4: "the name-window material-solve giant" FUN_142065d60 (53,362 B) — the '
         '_DAT_143b795b0/a0 name-window prologue (the (v^0xeb)+0x2d1d7705 key table, ledger 105/T42, '
         'the third in-range sighting), the FUN_1420720e0 name-table get-or-create x6, the '
         'FUN_140599670 material resolve — "the belt\'s material/name-driven draw-row builder: name '
         '-> table -> material -> draw row"', lo=1515, hi=1515)])

# ---------------------------------------------------------------------------
# Pass 182 — the skeleton-model init / constraint-solve / pose-blend / IK runtime
# ---------------------------------------------------------------------------
entity(
    'Skeleton-model init/constraint-solve/pose-blend/IK runtime (projection sub-belt + frame masters)',
    'subsystem',
    ['the 0x142074c40+ model/animation pose-solve runtime (pass 182)',
     'the skeleton-model runtime (T181-1 + the tier it opens)'],
    'The model-view owner\'s animation half, read at pass 182 after T181-1\'s projection sub-belt: '
    'the projection setters and matrix builders, the attach/load-state installer band (result codes '
    '0/2/3/0xff01), the three row-bank quicksorts (0x60/0x80/0x90-B rows), the model-init master '
    'FUN_142084dc0 (the bone/constraint/target banks and their three bitsets), the per-frame '
    'bone-pose apply with the 8-slot camera spring-damper bank, the pose-blend master FUN_142087120, '
    'the <=8-iteration capsule constraint solver FUN_142084170, the aim/segment solver pair, the '
    'world-bind/inverse-bind belt, and the range max FUN_14208d010 — the full frame-pose build '
    'master (bone table -> attach rows -> constraint solve -> blend -> aim bind, one body). New this '
    'pass: the murmur-style bone-id hash ladder (the belt\'s fourth hash family), the owner-table '
    'fold over 0x18317a531d116c0c/c14, the third manager-table address _DAT_1439aeff0, the slerp '
    'basis bands 0x143110d50..d7c + 0x142f860e0..ec, and the LOD-mode global _DAT_14414e45c '
    '(values 1/2).',
    'evidence', '0x142074c40', '0x14208d010', 182,
    'Scene-object/attach runtime tier (scene graph, component lifecycle)',
    [occ(182, '0x142074c40–0x14208d010',
         'Zone 0 naming: "this pass reads (a) the projection sub-belt ... and (b) the skeleton-model '
         'runtime those cameras view: the attach/load-state installer band (result codes 0/2/3/0xff01), '
         'the three row-bank quicksorts (0x60/0x80/0x90-B rows), the model-init master that builds the '
         'bone/constraint/LOD banks and their three bitsets, the per-frame bone-pose apply with its '
         '8-slot camera spring-damper bank, the pose-blend master, the <=8-iteration capsule '
         'constraint solver, the aim/segment solver pair, and the range max FUN_14208d010 — the full '
         'frame-pose build master"; the 0x90-strided bone bank at +0x58 with +0x88 flag bytes and '
         '+0x74/+0x7c handle pairs is the belt\'s core struct; the murmur-style bone-id hash ladder '
         'and the owner-table fold are the new obfuscated-lookup forms')])

entity(
    'Projection sub-belt (three setters, inverse/forward builders, projection-owner ctor)',
    'component',
    ['the 0x142075xxx projection sub-belt (T181-1, pass 182 zone 1)',
     'the projection-owner ctor FUN_142075d00 (0x1431D60F8/0x1431D6190 vt stamper)'],
    'T181-1 read whole: the projection read FUN_142075440 ((obj+0x40)==2 ? inverse : forward '
    'select), the three projection setters — FUN_1420754a0 (perspective-ortho), FUN_142075550 '
    '(ortho) and FUN_142075630 (aspect-fit perspective, state 1) — the inverse projection matrix '
    'builder FUN_1420758e0 and the forward builder FUN_142075a70 (the standard perspective matrix '
    'with the off-center frustum fields), the retire pair FUN_142075c30/cc0, the projection-owner '
    'ctor FUN_142075d00 (the 0x1431D60F8/0x1431D6190 vt stamper, the schema-era row installs), the '
    'boot wrapper FUN_142079750, and the typed-slot resolve + install FUN_142076270 with the '
    'in-place XOR-8 page 0x143aa0dd0/ddc.',
    'evidence', '0x142075270', '0x142075d00', 182,
    'Skeleton-model init/constraint-solve/pose-blend/IK runtime (projection sub-belt + frame masters)',
    [occ(182, '0x142075270–0x142076270',
         'Zone 1: the camera-object field reset FUN_142075270, the projection read FUN_142075440, '
         '"projection setter #1 (perspective-ortho)" FUN_1420754a0, "#2 (ortho)" FUN_142075550, "#3 '
         '(aspect-fit perspective)" FUN_142075630, the inverse/forward projection matrix builders '
         'FUN_1420758e0/142075a70, the retire pair, "the projection-owner ctor" FUN_142075d00 (the '
         '0x1431D60F8/0x1431D6190 vt stamper — T181-1 CLOSED), the typed-slot resolve + install '
         'FUN_142076270 (the in-place XOR-8 gate at 0x143aa0dd0/ddc), the boot wrapper '
         'FUN_142079750', lo=1521, hi=1521)])

entity(
    'Bone/constraint/target bank model-state builder (FUN_142084dc0 + three bitsets)',
    'component',
    ['THE SKELETON-MODEL INIT MASTER FUN_142084dc0 (pass 182 zone 5)',
     'the bone bank + constraint bank + target bank + three bitsets'],
    'The model\'s whole runtime state built by FUN_142084dc0 (35,951 B): the model-header reads '
    'FUN_140c75730/140c75b20, the bone-table walks, the bone bank init (0x90-stride), the target '
    'bank init (0x80-stride), the two quicksorts with the 0x142089e50/e70/ee0 comparators, and '
    'FUN_140892510 the three bitsets (the dirty/active/visible banks) — plus the row-bank release '
    'and OR-merge bitset FUN_1420808c0, the 8-slot LOD mask claim/release pair, the bone-mask/LOD '
    'rebuild master FUN_14208a140 (the murmur-ladder hash x3, the 0x14-B and 0x12-B hash-row banks), '
    'the owner field-init master FUN_14207f290 (the 16-slot IK-target bank, the 0x3c23d70a LOD '
    'blend weights) and the skeleton AABB.',
    'evidence', '0x14207cd80', '0x142084dc0', 182,
    'Skeleton-model init/constraint-solve/pose-blend/IK runtime (projection sub-belt + frame masters)',
    [occ(182, '0x14207cd80–0x142084dc0',
         'Zones 3-5: the three row-bank quicksorts FUN_14207b6b0/14207cd80/14207e360 (the recursive '
         'child-tree walker + 0x60-row sort, the constraint bank\'s sort, the target bank\'s sort), '
         'the owner field-init master FUN_14207f290 (the 16-slot IK-target bank, the 0xc7efffffe0000000 '
         'far-plane identity rows, the 0x3c23d70a LOD weights x16), the OR-merge bitset FUN_1420808c0, '
         'the per-frame bone-pose apply master FUN_142080bd0 (the 8-slot camera spring-damper bank '
         '+0x6c0..+0x9dc with double timestamps), the blend/apply second half FUN_142081f70, the '
         'closest-point search FUN_142082bb0, the per-bone IK aim apply FUN_142082e80, the 8-slot '
         'pose capture FUN_142083140, the 16-slot IK-target capture FUN_1420834f0, the '
         'skeleton-graph rebuild master FUN_142083d50, the capsule constraint solver FUN_142084170 '
         '(<=8 iterations, Gauss-Seidel-style), the segment closest-point probe FUN_142084430, the '
         'aim-at-target solver FUN_142084760, and "THE SKELETON-MODEL INIT MASTER" FUN_142084dc0 '
         '("(the murmur-ladder bone-id hash) x2 (the bone map + the constraint map), ... FUN_140892510 '
         'the three bitsets (the dirty/active/visible banks) — builds the bone bank, the constraint '
         'bank, the target bank, and the three bitsets — the model\'s whole runtime state")',
         lo=1523, hi=1525),
     occ(182, '0x142086130–0x14208a140',
         'Zone 6: the aim-target bind FUN_142085bf0, the bone-chain reorder FUN_142086130, the model '
         'release head FUN_1420863f0, the 8-slot LOD mask claim/release pair, the bone-to-handle get, '
         'the LOD-mode resolve FUN_142086e80 (the _DAT_14414e45c 1/2 gate), the skeleton AABB, the '
         'pose-bank gather, "the pose-blend master" FUN_142087120 (the two 0x20-strided keyframe '
         'banks, the full quaternion slerp cascade over the 0x143110d50..d7c + 0x142f860e0..ec '
         'basis bands), the multi-space pose apply FUN_142088da0, the LOD select FUN_142089ef0 '
         '(bone ids 3/4/5 — the first explicit well-known bone ids), and the bone-mask/LOD rebuild '
         'master FUN_14208a140 (the murmur ladder x3, FUN_142090e00 the behind-cursor namer)',
         lo=1526, hi=1526)])

# ---------------------------------------------------------------------------
# Pass 183 — the skeleton per-frame tick + LOD/visibility runtime; the 0x1420a
# anim-file/stream sub-belt opens (T182-1 read; T183-1 opens)
# ---------------------------------------------------------------------------
entity(
    'Skeleton-model per-frame tick and LOD/visibility runtime (T182-1)',
    'component',
    ['the 0x142092..0x142099 in-body band of the pass-182 giants (T182-1, pass 183)',
     'the per-frame skeleton tick FUN_142096dd0'],
    'T182-1 read whole as the giants\' own bodies: the frame-pose build master part 2 '
    'FUN_142090e00 (150,256 B, the build-from-scratch path — the bone-table walk, the four '
    'constraint-row forms, the constraint-type solve switch cases 2/3/5/6/7/8/9 read as full '
    'quaternion-cascade arms: taper/two-bone, position-only aim, full IK/lookat, hinge, '
    'twist-chain, spring, socket), the per-frame skeleton tick FUN_142096dd0 (161,911 B, the range '
    'max — change-detect -> solve -> blend -> bind, one body), the re-aim pair '
    'FUN_142090b80/142090be0, the constraint enable/disable FUN_142090c50, the bind/dirty state '
    'master FUN_142097260, the inverse-bind row build master FUN_142098330, the LOD-mask compute '
    'twins FUN_142097dc0/142097e60, the deferred-rebuild coordinator FUN_142095e70, the worker '
    'install master FUN_142096210, the world-row write twins FUN_1420952a0/142095870, and the '
    'commit/apply caller FUN_142096f90; the LOD-mode global _DAT_14414e45c read as a mode gate in '
    '>=8 bodies.',
    'evidence', '0x1420909b0', '0x14209fc90', 183,
    'Skeleton-model init/constraint-solve/pose-blend/IK runtime (projection sub-belt + frame masters)',
    [occ(183, '0x1420909b0–0x14209fc90',
         'Zones 0-3: "T182-1 read whole plus the tier it closes into: the skeleton-model per-frame '
         'tick and its LOD/visibility runtime" — the bone-flag refresh FUN_1420909b0, the '
         'aim/look-at re-aim pair, the constraint enable/disable, "the frame-pose build master, part '
         '2 / the build-from-scratch path" FUN_142090e00 (150,256 B, "the 0x142091..0x14209e-stamped '
         'in-body cascade is the pass-182 window-reach subject — T182-1\'s band, read"), the '
         'constraint-row apply/aim gate/bone-pair row write, the LOD weight master FUN_142094fb0 '
         '(pass-182\'s predicted read head), the world-row write twins, the deferred-rebuild '
         'coordinator, the worker install master, the frame clock FUN_142096c50, "the per-frame '
         'skeleton tick" FUN_142096dd0 (161,911 B, the range max, "the belt\'s tick: change-detect '
         '-> solve -> blend -> bind, one body"), the pose commit, the bind/dirty state master, the '
         'constraint apply, the LOD-mask compute twins, the inverse-bind row build master, the '
         're-aim + reset twins, the constraint release, the bitset grow, the state-apply dispatcher '
         'FUN_142099c10 ("param_2 0 -> clear; 1 -> rebuild; 2 -> the frame master"), the '
         'visibility/LOD recompute, the quaternion short-rotation helper, the introsort core, the '
         'type-object probe, the attach/load installer FUN_14209aed0, and the four-bank ctor '
         'FUN_14209fc90 (cases 0/1/2/4 — the belt\'s standard row-type quartet)')])

entity(
    '0x60-B LOD-row ring and sibling row banks',
    'component',
    ['the 0x60-B LOD-row ring (pass 183 zone 4)',
     'the LOD-chain walker / key-gather master FUN_14209bfa0'],
    'The LOD-chain row machinery: the 0x60-B LOD-row ring (the 0x80-slot ctor FUN_14209a8f0 with '
    'the PTR_FUN_1433910b0 vt, the 0x3160-B object; the row alloc master FUN_14209aad0; the '
    'introsort FUN_14209a5b0 over 0x20-B rows), the LOD-chain walker / key-gather master '
    'FUN_14209bfa0 (64,686 B — the 0x28/0x2c/0x30 three-bank row walk over 0x40/0x50/0x60/0x70 '
    'strides, the per-type apply quartet FUN_142cca320/142cc9ff0/142cc6740/142caf6c0, the '
    '0x3333333333336393-keyed ring write, the 0x80-cap + % 0x3c 60-slot history), the LOD pair '
    'evaluation master FUN_14209c420 (the sort + run-length fold + two-sided blend, the '
    '0x5d7/0x5d8/0x5d9 notify triple), the 0x110-B row copy FUN_14209d3d0, and the '
    'FUN_14209dbc0 install-master twin.',
    'evidence', '0x142099670', '0x14209fc90', 183,
    'Skeleton-model per-frame tick and LOD/visibility runtime (T182-1)',
    [occ(183, '0x142099670–0x14209d3d0',
         'Zone 3-4: the bitset grow FUN_142099670, the bit get, the 0x14-B/0x12-B hash-row realloc '
         '+ chain rebuild FUN_1420997f0 ("the murmur ladder\'s home"), the 0x28-B/0x30-B row grows, '
         'and zone 4: the install master FUN_14209b720 (the owner-table fold + the '
         'FUN_142044960(..., 0x5d7/0x5d8/0x5d9, ...) triple — "the LOD row\'s three fields"), the '
         'four-bank free, the lock-free alloc, "the LOD-chain walker / key-gather master" '
         'FUN_14209bfa0 (64,686 B, the 36-stamp window-reach subject), "the LOD pair evaluation '
         'master" FUN_14209c420, the 0x110-B row copy + bone-pair extract')])

entity(
    'Anim-stream channel state machine and file/stream ring (T183-1)',
    'component',
    ['the 0x1420aa/0x1420ac/0x1420ae read/seek/stream ring family (T183-1, passes 183-184)',
     'the anim-stream channel state machine (0x50-B channel rows, three bit arrays)'],
    'The 0x1420a sub-belt\'s file I/O and channel machinery: the recursive channel set/unset '
    'master FUN_1420a9e30, the set-bit drain FUN_1420aa4d0, the time-based retire sweep '
    'FUN_1420aa6e0, the full reset/stop master FUN_1420aabc0, the tick/update master '
    'FUN_1420aaef0, the loop/preroll condition walker FUN_1420ab3f0, the stream open/init '
    'FUN_1420ab6a0, the channel-bank initializer FUN_1420abaa0, the state-transition apply master '
    'FUN_1420abed0, the seek FUN_1420ac760 (x27 top call target), the wrap/loop advance driver '
    'FUN_1420ac800, the read pipeline FUN_1420ae780 (fade -> matrix -> tick -> LOD -> transition) '
    'and the weight-fade master FUN_1420ae230 — the channel state word +0x28 (bit 0 active, 0x10 '
    'opening, 0x20 stopping, 0x40 hold, 0x100 pending-transition, 0x400 loop, 0x1000 out-of-range, '
    '0x4000 created, 0x8000 capability, mask 0x1088) over the three parallel bit arrays '
    '([+4]/[+6]/[+8], each (count+0x3f)>>6<<3 bytes, indexed (bank<<6)|bit from the row\'s +0x2a), '
    'with the file API quartet FUN_142e410e0/142e40d80/142e40be0/142e40f50 as the behind-cursor '
    'stream layer.',
    'evidence', '0x1420a07a0', '0x1420ae230', 183,
    'Skeleton-model init/constraint-solve/pose-blend/IK runtime (projection sub-belt + frame masters)',
    [occ(183, '0x1420a07a0–0x1420a9630',
         'Zones 6-7: the bank dtor FUN_1420a07a0, the LOD channel solve FUN_1420a0930, the channel '
         'solve with curve tangent FUN_1420a1300 ("the curve sampler: per-channel key interpolation '
         'with tangents"), the iterate+callback master FUN_1420a24a0, the curve-sample master '
         'FUN_1420a39c0, the update/tick master FUN_1420a4bb0, the open/parse master FUN_1420a63a0 '
         '(the file API quartet FUN_142e410e0/40d80/40be0/40f50, the per-channel loader dispatch, '
         'the 0x1441bac.. per-type vt table), the file open + stream read FUN_1420a6820, the read/'
         'seek/stream ring driver FUN_1420a8280, the per-row matrix build master FUN_1420a7b80, the '
         'per-channel sample/compose master FUN_1420a8c80, and the recursive LOD-chain release/'
         'recurse master FUN_1420a9630'),
     occ(184, '0x1420a9e30–0x1420ae230',
         'Zone 1 (T183-1 CLOSED): "the anim-stream channel state machine: FUN_1420aa4d0 the set-bit '
         'drain, FUN_1420ac760 the seek/loop-position setter (x27 top target), FUN_1420aabc0 the '
         'full reset, FUN_1420abed0 the state-transition apply, FUN_1420ac800 the wrap/loop driver, '
         'FUN_1420ae780 the read pipeline (fade->matrix->tick->LOD->transition), plus the whole '
         '0x1420a sub-belt remainder in-range" — the state word +0x28 and the three bit arrays '
         '[+4]/[+6]/[+8] read as the channel grammar (zone 0)', lo=1535, hi=1535)])

entity(
    '0x1441bac.. per-type channel dispatch-table band',
    'construct',
    ['the 0x1441bac... per-type vt table (pass 183 zone 7)',
     'the 0xb8-stride row-type dispatch band (indexed by *(byte*)(row+0x2f))'],
    'The anim belt\'s per-type dispatch-table band at 0x1441bac40..0x1441bace8 (a 0xb8-stride '
    'family parallel to the effect belt\'s 0x1441bd5xx band, indexed '
    '*(byte*)(row+0x2f)*0xb8): the per-type vt slots read in use across the channel belt — '
    '0x1441bac48 (tick), 0x1441bac50 (retire), 0x1441bac70/cf0 (row init/free), 0x1441bac78 '
    '(time-scaled tick), 0x1441bac80 (reset), 0x1441bac88 (gate), 0x1441bac98 (init), '
    '0x1441bacc8 (capability), 0x1441bacd8 (alignment/size query), 0x1441bace0 (per-item vt '
    'sweep), 0x1441bacf0 (type check) — used as dispatch tables, not vtables; the writer is '
    'behind the cursor.',
    'evidence', '0x1441bac40', '0x1441bace8', 183,
    'Anim-stream channel state machine and file/stream ring (T183-1)',
    [occ(183, '0x1420a63a0–0x1420a8980',
         'Zone 7: "the 0x1441bac... per-type vt table (the 0xb8-strided 0x1441bac... table family '
         '— a new table band, *(byte*)(row+0x2f)*0xb8 indexed)" read in the open/parse master '
         'FUN_1420a63a0 and the channel-bank initializer FUN_1420abaa0\'s per-type alignment '
         'query vt 0x1441bacd8'),
     occ(184, '0x1441bac40–0x1441bacf0',
         'The band re-sighted as the channel-belt dispatch set: vt 0x1441bac50 per-row retire '
         '(FUN_1420aa4d0), 0x1441bac78 time-scaled tick, 0x1441bacf0 type check + '
         '0x1441bac40+0x20 the create fn, and the effect belt\'s sibling band 0x1441bd500-'
         '0x1441bd600 ("all indexed type*0xb8 + slot off the channel\'s +0x2f type byte, exactly '
         'the anim belt\'s grammar")', lo=1535, hi=1538)])

# ---------------------------------------------------------------------------
# Pass 184 — the teEffectComponent runtime + the audio/sound-attach runtime
# ---------------------------------------------------------------------------
entity(
    'teEffectComponent runtime tier (spawn, tick, handles, telemetry)',
    'subsystem',
    ['the teEffectComponent runtime (pass 184 zones 3-5)',
     "the teEFFECT_COMPONENT_FLAG_* telemetry pages' owner (pass 184)"],
    'The teEffectComponent runtime read at pass 184: the 0x78-strided channel belt over the '
    '0x1441bd5xx dispatch band (init 0x1441bd550, gate 0x1441bd568, release 0x1441bd5b0, update '
    '0x1441bd5b8, begin 0x1441bd5c0, tick 0x1441bd5c8, state-get 0x1441bd5d0, state-change notify '
    '0x1441bd5a0, row init 0x1441bd5a8, capability 0x1441bd5d8, alignment query 0x1441bd5e8, '
    'init-2 0x1441bd5f8, type-validity 0x1441bd600), the effect-entity spawn master FUN_1420b21a0 '
    'and the spawn evaluator FUN_1420b3eb0, the per-component typed init dispatch '
    'FUN_1420b35a0 (cases 0-0xd, the 0x14210f/0x142110/0x142111 component-init family behind the '
    'cursor), the effect-system init/shutdown pair FUN_1420b5360/1420b5230 (the named system '
    'singleton install FUN_141c4b050(&DAT_1441bd500, ..., 0x21, 200, 0, 0x20)), the '
    '\'Preroll Start/End\' tick master FUN_1420b5580, the \'HandleLoop()\' state master '
    'FUN_1420b7390, the recursive channel set/unset giant FUN_1420ba020, the weighted child '
    'gather FUN_1420b8830/1420b9870 (the FUN_14054ce70(1) RNG + weighted-random pick), and the '
    'named telemetry pages (teEFFECT_COMPONENT_FLAG_ALLOW_SLEEP_ON_BEGIN/END, '
    'HandleComponentDisable(), HandleComponentBegin, HandleLoop(), Preroll Start/End).',
    'evidence', '0x1420b1b80', '0x1420b6950', 184,
    'Engine and runtime below the UI',
    [occ(184, '0x1420b1b80–0x1420b6950',
         'Zone 0 naming: "(b) the teEffectComponent runtime (zone 3\'s 0x78-B channel belt over '
         'the 0x1441bd5xx band, generational handles 0x143aa0efc..f08, sub-components embedded at '
         '+0x50 with state +0x78/type +0x7f, the dataflow evaluator as channel source, the named '
         'telemetry pages)" and zones 3-4: the channel-begin dispatch, the channel open/init '
         'FUN_1420b1d90 (types 1/2/3/4 -> the dataflow evaluator FUN_141ce8350/141ce8a70), the '
         'effect-entity spawn master FUN_1420b21a0, the layout master, the update/state-get/tick '
         'dispatches, the state-change trigger, the deferred-release pool drain, the sub-component '
         'release master (the handle free), the channel release, "the effect-entity spawn '
         'evaluator" FUN_1420b3eb0 (the swi(3) scramble + the 0x1420d family), the channel pose '
         'compose, the effect-system shutdown/init pair, "the \'Preroll Start/End\' '
         'effect-entity tick master" FUN_1420b5580, the sub-step advance, the effect-object '
         'layout calc, and zone 4: the effect-component spawn FUN_1420b6c20, the effect-entity '
         'release, the \'HandleLoop()\' state master FUN_1420b7390, the component-activate sweep, '
         'the awake/retarget apply, "the weighted child gather" FUN_1420b8830 (the '
         'FUN_14054ce70(1) RNG), the key-window select FUN_1420b8cf0 (the two strscan pages), '
         'the 4x4 pose eval, "the recursive child state-change master" FUN_1420b9870, "the '
         'recursive channel set/unset giant" FUN_1420ba020 (the HandleComponentDisable() page), '
         'the state-transition apply, the retire-all sweep, and the effect-entity tick '
         'FUN_1420bb030')])

entity(
    'Generational handle table and 0x1441bd5xx component-table band',
    'construct',
    ['the generational handle table (13-bit index | 12-bit generation, pass 184)',
     'the 0x1441bd500-0x1441bd600 dispatch band + 0x1441bd4e8-0x1441bd4fc pool globals'],
    'The effect belt\'s handle machinery and table band: the generational handle table (13-bit '
    'index | 12-bit generation, (idx*2|gen)<<0xc | rowgen, free-list _DAT_143aa0efc/f0, count '
    '_DAT_143aa0ef8, 0x40 initial rows over _DAT_143aa0f08, gen counter _DAT_143a1b048), the '
    'handle->object resolve FUN_1420b32c0 (the >>0xd index, & 0xfff gen), and the 0x1441bd4e8-'
    '0x1441bd600 band (the deferred-release pool + handle-table globals at 0x1441bd4e8/4ec/4f0/'
    '4f4/4f8/4fc, the intrusive sub-component pool 0x1441bd500 over '
    'func_0x000141c4b270/141c4b290, pool init flags 0x1441bd518, and the 0x1441bd5xx dispatch '
    'slots) — the vt-table band used as dispatch tables, exactly the anim belt\'s 0x1441bac.. '
    'grammar.',
    'evidence', '0x1420b2ce0', '0x1441bd600', 184,
    'teEffectComponent runtime tier (spawn, tick, handles, telemetry)',
    [occ(184, '0x1420b2ce0–0x1420b6c20',
         'The sub-component release master FUN_1420b2ce0\'s "handle free ((+0x5c handle -> the '
         '(handle>>0xd)*0x10 + _DAT_143aa0f08 table, & 0xfff generation match, free-list push, '
         'count decrement)", the handle->object resolve FUN_1420b32c0, the effect-system init '
         'FUN_1420b5360 ("the handle table ctor (0x40 x 0x10 rows, free-list idx<<0x20|next, '
         '_DAT_143aa0ed8 = 0x40-bank, _DAT_143a1b048 gen counter)"), and the vt census note: "the '
         'effect belt\'s NEW band 0x1441bd500-0x1441bd600 ... all indexed type*0xb8 + slot off '
         'the channel\'s +0x2f type byte, exactly the anim belt\'s grammar"; zone 0 names "the '
         'generational handle table (13-bit index | 12-bit generation, (idx*2|gen)<<0xc | rowgen, '
         'free-list _DAT_143aa0efc/f0, count _DAT_143aa0ef8, 0x40 initial rows over '
         '_DAT_143aa0f08, gen counter _DAT_143a1b048)"')])

entity(
    'Target/interaction query belt (notify dispatch, AOE query, beam builder, multi-segment trace)',
    'component',
    ['the target/interaction query belt (pass 184 zone 2)',
     'the per-target interaction solve giant FUN_1420af2d0'],
    'The effect belt\'s target-query machinery: the notify dispatch FUN_1420aee40 (x20 callers — '
    'the want/exclude mask pair, the recursive sibling+child notify, depth-capped 0x100), the '
    'per-target interaction solve giant FUN_1420af2d0 (48,755 B — the observer-list walk, the '
    'rdtsc-gated scramble, the dataflow-eval loop), the target query FUN_1420af7e0 (the sphere '
    'test, returns 2 = no target), the area-of-effect query FUN_1420af990 (the sphere containment '
    '+ the FUN_14209ea70 bridge into the anim-channel gather), the direct-apply row builder and '
    'the area-gather apply FUN_1420aff10 (the FUN_142014880 pass-178 update master over the '
    'resolved region), the beam/taper geometry builder FUN_1420b0430 (the four-corner pyramid '
    'from a segment), the multi-segment trace master FUN_1420b0f40 (the magic trace-row constants '
    '0x30e0/0x3000000000000/0x10a1, the FUN_1420328c0 trace query, the FUN_140599670 hash-C '
    'dispatcher), the view/camera transform apply, and the hash-A get-or-create FUN_1420b1860.',
    'evidence', '0x1420ae600', '0x1420b1860', 184,
    'teEffectComponent runtime tier (spawn, tick, handles, telemetry)',
    [occ(184, '0x1420ae600–0x1420b1860',
         'Zone 2: the fill-with-wrap, the read pipeline FUN_1420ae780, the small vt dtors, the '
         '4-B list append, the 0x18-strided entry map, the notify enqueue, "the notify dispatch" '
         'FUN_1420aee40 (x20 callers), the observe register, the manager-list notify, "the '
         'per-target interaction solve giant" FUN_1420af2d0 (the 22-stamp window-reach subject), '
         'the observer-list gather, the stack-struct build, "the target query" FUN_1420af7e0 '
         '(returns 2 = no target), "the area-of-effect query" FUN_1420af990 (the FUN_14209ea70 '
         'bridge), the recursive sibling notify, the direct-apply row builder, the area-gather '
         'apply (the pass-178 FUN_142014880 over the resolved region), the FUN_1420af990 sibling, '
         '"the beam/taper geometry builder" FUN_1420b0430 (the 4-corner pyramid), the view/camera '
         'transform apply, the obb inverse, the frustum-corner normaliser, the in-place float pair '
         'read, "the multi-segment trace master" FUN_1420b0f40 (the magic trace-row constants), '
         'the deferred release pool, the hash-A get-or-create FUN_1420b1860, the effect-component '
         'count retire, the 0x80-B row pool append')])

entity(
    'Audio/sound-attach runtime (8-bank container, attach masters, constraint-type rows)',
    'component',
    ['the audio/sound-attach runtime (pass 184 zone 6)',
     'the random-draw target attach master FUN_1420c45e0'],
    'The audio/sound-attach half of the effect belt: the per-frame sound/skeleton runtime master '
    'FUN_1420c3080, the random-draw target attach master FUN_1420c45e0 (104,298 B, the range max '
    '— the RNG draw, the 0x38-B model rows, the 0x30-B pair rows with the doc-type switch 0-6, '
    'the 0x78-B attach descriptor FUN_142cc3d90 with +0x31=1.0/+0x36=0.1/+0x37=FLT_MAX, the '
    'constraint-type switch cases 2/3/5/6/7/8/9 — two-bone/direct pair/point/twist/socket/'
    'capsule), its per-target twin FUN_1420c63b0 (84,873 B — "the max does the draw + first '
    'target inline, this does every per-target rebuild"), the audio container release '
    'FUN_1420c2ec0 (the 8 {ptr,count} banks), the full audio-bank release FUN_1420c4120, the '
    '0xd8-bank LOD-weight solver FUN_1420c4db0, the weighted-average pose + per-attach update '
    'FUN_1420c5740, and the per-target application giant FUN_1420bf6e0 (77,790 B — up to 8 '
    'impact/attach rows per target).',
    'evidence', '0x1420c09c0', '0x1420c63b0', 184,
    'teEffectComponent runtime tier (spawn, tick, handles, telemetry)',
    [occ(184, '0x1420c09c0–0x1420c63b0',
         'Zone 6: the sub-step budget calc, the weight-fade twin, the awake-path tick, the '
         'sub-step advance twin, the effect read master FUN_1420c12a0 (x12 top target: fade -> '
         'matrix -> impact gather -> tick -> activate -> transition), the world-pose recompute '
         'master FUN_1420c1360, the 0x142cb position/handle getters, the cone evaluation '
         'FUN_1420c20d0 (the 0x1433914f0..524 Newton band), the attach-create wrappers, the '
         '0x60-B/0x40-B keyframe window pools, the 0xc-stride introsort, the audio container '
         'release FUN_1420c2ec0 (the 8 banks), "the per-frame sound/skeleton runtime master" '
         'FUN_1420c3080, the component detach, "the full audio-bank release" FUN_1420c4120, "the '
         'random-draw target attach master" FUN_1420c45e0 (104,298 B, the range max — the RNG '
         'draw + the constraint-type cases 2/3/5/6/7/8/9), and zone 7: the 0xd8-bank LOD-weight '
         'solver, the bank reset, the dead-row compact, the row lookup (x39-class), "the '
         'weighted-average pose + per-attach update" FUN_1420c5740, "the per-target attach/'
         'rebuild master" FUN_1420c63b0 (84,873 B, the range max\'s twin)'),
     occ(185, '0x1420ca550–0x1420d0d50',
         'The pass-185 continuation: "the per-frame sound/skeleton update master" FUN_1420ca550 '
         '(80,346 B) and its mode-dispatch twins FUN_1420d0ce0/1420d0d50 (80,834/80,784 B — "the '
         '10,000+ shared lines between ca550/d0ce0/d0d50 are the same cascade inlined three '
         'times"), the recursive component-kill master FUN_1420c8a50, the scrambled attach '
         'evaluator FUN_1420c9210 (the 0x675b45d2 fake arena), the model-header row seeder '
         'FUN_1420c9ba0, the batch set/unset master FUN_1420ccf70, the obfuscated-pose apply '
         'master FUN_1420cd210, the countdown retire sweep, the per-frame skinning/LOD pose '
         'master FUN_1420cea00, and the 0x128-B context object ctor FUN_1420d06b0 (the pass-184 '
         'range max\'s namer)', lo=1542, hi=1544)])

# ---------------------------------------------------------------------------
# Pass 185 — the 0x1420d target-eval/weight family + the rig/controller tier
# ---------------------------------------------------------------------------
entity(
    '0x1420d target-eval/weight family and attach-point resolvers (T184-1)',
    'component',
    ['the 0x1420d target-eval family (T184-1, pass 185 zone 4)',
     'the per-target weight/phase eval FUN_1420d6a00'],
    'T184-1 read whole as the skeleton/attachment machinery the effect belt drives: the '
    'inverse-scale cone falloff FUN_1420d01d0, the 12-B-row introsort FUN_1420d2330, the 0xF4-B '
    'controller row ctor FUN_1420d2880 (the four 0x60-strided sub-controller bands at '
    '+0x138/+0x160/+0x188/+0x1b0, the curve reader FUN_141b58560 at +0xa0), the sub-controller '
    'awake signal FUN_1420d4550, the four-band sub-controller gather FUN_1420d4400, the '
    'tick-history append FUN_1420d5770, the per-frame controller tick FUN_1420d5d60 (the '
    'time-queue drain, the sort-key build, the FUN_1420d6e60 per-target eval, the '
    'FUN_1420d6780 sub-controller apply), "the per-target eval (T184-1\'s core member)" '
    'FUN_1420d6a00 (the 0x278 class switch, the two-stage spring, the 0x3a0 master weight), the '
    'target-kill trace FUN_1420d6e60 (the 0x30e0/0x3000000000000/0x10a1 magic row set, the '
    'FUN_1420328c0 trace query), the attach-point resolver FUN_1420d7140 and the evaluator twin '
    'trio FUN_1420d7610/7930/7cb0.',
    'evidence', '0x1420d01d0', '0x1420d7cb0', 185,
    'Skeleton-model init/constraint-solve/pose-blend/IK runtime (projection sub-belt + frame masters)',
    [occ(185, '0x1420d01d0–0x1420d7cb0',
         'Zone 4 (T184-1 CLOSED): "the 0x1420d skeleton/attachment machinery: FUN_1420d6a00 the '
         'per-target weight/phase eval, FUN_1420d6e60 the target-kill trace, FUN_1420d5d60 the '
         'per-frame controller tick, FUN_1420d7140/7610/7930/7cb0 the attach-point resolvers, '
         'FUN_1420d01d0 the cone, FUN_1420d2330 the 12-B-row sort" — plus the typed sub-object '
         'init quintet FUN_1420d3220/3320/3610/36f0/38e0, the position/error eval FUN_1420d3f40, '
         'the four-band target gather FUN_1420d4160, the sub-controller init FUN_1420d49e0, the '
         'per-row param install FUN_1420d5200, the per-row install master FUN_1420d5a70, and the '
         'observer/handle micro-family')])

entity(
    'Rig/controller tier (0x280-B rig object, 0xF4-B controller rows, observer octet)',
    'component',
    ['the rig/controller tier (pass 185 zones 5-7)',
     'the 0x142cec0c0..2d0 observer octet over the 0xd0-strided sub-controller rows'],
    'The rig tier: the 0x280-B rig object (the ctors FUN_1420d9af0/1420e1600 with vt '
    'PTR_FUN_1433916c8, the 7-bank slot layout, the 8-row bitset at +0xc), the 0x0c/0x10-row '
    'intrusive hash maps with free lists over the *0x1001+0x7ed55d16 ladder '
    '(FUN_1420da530/da6a0/da800 get-or-insert, the grow trio FUN_1420e1a30/1c40/1dd0, the '
    'clears, the move/steal pairs), the observer-call pair + fan-out FUN_1420dab00/db080 (the '
    '0x142cec0c0..2d0 observer octet over the 0x88-count 0xd0-strided controller rows), the '
    'double-buffer pose snapshot FUN_1420db280 (the 0xc4-indexed 0xb0 bank pair, the '
    '0x142f8a54c-0x142f84b34 RNG draw), the array apply/half-interpolate pass FUN_1420dbac0, the '
    'rig-install/init master FUN_1420dc8a0 (67,140 B — the 0x60-B rig sub-rows, the 0x30-B chain '
    'rows, the 0xF4-B controller row pack FUN_1420e1740), the rig-release master FUN_1420ddd70, '
    'the bone-space lookup FUN_1420de280 (17,424 B), the frame master FUN_1420df270 (41,137 B), '
    'the LOD state machine FUN_1420e29a0 (the 0x1441bfb70 frame-rate tracker), the per-frame '
    'apply master FUN_1420e2ca0, the 0x2c0-B view ctor FUN_1420e3c70 and the view-state master '
    'FUN_1420e4240.',
    'evidence', '0x1420d2880', '0x1420e4240', 185,
    'Skeleton-model init/constraint-solve/pose-blend/IK runtime (projection sub-belt + frame masters)',
    [occ(185, '0x1420d80c0–0x1420e4240',
         'Zones 5-7: the per-row class dispatch FUN_1420d80c0, the row-pool grows, the fixed-step '
         'advance + curve apply/eval, the clear trios, the move/steal pairs, "the 0x280-B rig '
         'ctor" FUN_1420d9af0, the row appends, the impact-row gather FUN_1420da390, "the '
         '*0x1001+0x7ed55d16 hash get-or-insert" twin trio FUN_1420da530/da6a0/da800, the '
         'observer-call walk + fan-out FUN_1420da960/daa80/dab00, the second observer form, "the '
         'double-buffer pose snapshot" FUN_1420db280, the three map clears, "the array apply/'
         'half-interpolate pass" FUN_1420dbac0, "the rig-install/init master" FUN_1420dc8a0 '
         '(67,140 B), the rig-release master, the count accumulators, the index resolve, "the '
         'bone-space lookup" FUN_1420de280 (17,424 B window), the observer-call gather, the rig '
         'doc-walk install FUN_1420dece0 (the 0x10224155b/c/d key trio), the frame master '
         'FUN_1420df270 (the EFLAGS-image scramble), the normalise/apply pass, the LOD/awake '
         'eval, the per-row applies, the hash-map remove pair, "the 0x2c0-B view ctor" '
         'FUN_1420e3c70, the view transform apply, the near/far eval, and "the view-state '
         'master" FUN_1420e4240 (the range close)'),
     occ(186, '0x1420e4aa0–0x1420e4d90',
         'Zone 1 head: the 0x2c0-B view object\'s field-reset FUN_1420e4aa0 ("+0x264=2.0 FOV '
         'default ... +0x56~=0.4"), the aim-delta accumulator FUN_1420e4b70 (the wheel/axis '
         'cases, the +0x290 sensitivity-delta store), and the per-frame camera lerp/orbit '
         'FUN_1420e4d90 — the pass-185 view object\'s runtime half', lo=1549, hi=1549)])

# ---------------------------------------------------------------------------
# Pass 186 — the request-executor belt (five giants, T185-1)
# ---------------------------------------------------------------------------
entity(
    'Request-executor belt (five giants, adapters, S-box cascade, 17-group schema walk)',
    'subsystem',
    ['the 0x1420e5xxx request/adapter belt + the executor giants (T185-1, pass 186)',
     'the five-giant request-executor family FUN_1420e5ed0/6120/6230/ea5c0/ec670'],
    'The per-frame "request" machinery (animation/camera/aim update tickets) dispatched against '
    'the 0x142018 install band: the five-giant executor family FUN_1420e5ed0 (193,624 B, '
    'single-entry master)/FUN_1420e6120/1420e6230/1420ea5c0/1420ec670 — one cascade inlined five '
    'times, sharing the five-arm mode switch (modes 1/3/8/16/4 + the default two-way doc apply), '
    'the mode-4 S-box cascade over &DAT_14328d4b0 (256x8-qword table, ~64 rounds per block, the '
    '4-byte emit), and the 17-group schema walk closing every giant (the 0x11 outer loop over '
    '0x18-strided rows calling func_0x0001421c78a0 + FUN_1421cd8a0 — the T95-5 schema API\'s '
    'first in-range consumers); plus the adapter belt (the 0x20/0x28/0x30/0x50/0x78/0xa8/0xb8-B '
    'request objects over vts 0x143391930/970/9b0/9f0/a30/a70/ab0/af0/b30, the doc-pair resolver '
    'FUN_1420e5120, the result-row ctors FUN_1420e5d50/5920/94c0/ea150/ea390, the bone/camera '
    'solve FUN_1420eaef0 with the 0x143a1aa10..3c obfuscated-axis quaternion band, the pose '
    'solve master FUN_1420e81c0, the aim/visibility request master FUN_1420ebb40, and the '
    '0x28-B event-result pair over vt 0x14333bbc8).',
    'evidence', '0x1420e4aa0', '0x1420ec670', 186,
    'Engine and runtime below the UI',
    [occ(186, '0x1420e4aa0–0x1420ec670',
         'Zone 0 naming: "the 0x1420e5xxx request/adapter belt and the executor giants behind it '
         '— the machinery that dispatches per-frame \'requests\' (animation/camera/aim update '
         'tickets) against the 0x142018 install band read at pass 178/185"; zone 2: "one cascade '
         'inlined five times" (the five-arm mode switch, "the mode-4 S-box cascade" over '
         '&DAT_14328d4b0, "the 17-group schema walk" calling func_0x0001421c78a0 + '
         'FUN_1421cd8a0 — "the first in-range callers of the T95-5 schema API"); zone 3: the '
         'adapter belt ("every member is the same shape: a per-request struct at '
         'param_1+0x10..0xb4"); zone 4: the result-gather + the standalone mode arms '
         '(FUN_1420e94c0/9990/ea150/ea390 — "the shared-code proof that the giant windows are '
         'the same arms inlined"); zone 5: the attach gather FUN_1420eab30, "the bone/camera '
         'solve" FUN_1420eaef0, the doc-trio apply, the event-result wrapper, "the aim/'
         'visibility request master" FUN_1420ebb40 (the 11-byte type key + the 0x1420ed640 far '
         'call), the giant-flank doc walker, and the fifth giant FUN_1420ec670 (the range close, '
         'the 0x1b8-linked 0x18-row retire tail)'),
     occ(187, '0x1420ecc30–0x1420ef7d0',
         'Zone 1 (T186-1\'s band): "the aim/vis chain-walk master" FUN_1420ecc30 (18,231 B), the '
         'doc-field pair picker, the axis transform + sphere sweep resolve, "the aim/vis '
         'type-tag walker" FUN_1420ed640 (the 0x14193 three-tier dispatch '
         'FUN_14193e5c0/14193ef80/14193f510 — T186-1 CLOSED), "the view-aim transform master" '
         'FUN_1420ed780 (30,619 B), the parent-space observer apply FUN_1420ee5b0, the tagged '
         'doc row gather FUN_1420ee8d0, "the view-slot install master" FUN_1420eeb60 (15,672 B), '
         'the per-frame look-weight solve, the sensitivity-delta smoother, the doc-conditional '
         'apply fork, the visibility resolve, the 0xb0-B observer build, the view rescale + '
         'orbit, the parent-transform sample, the 0x2c0-B view field-reset, the view input '
         'accumulate, the per-frame sensitivity/lerp apply, the axis-scale reader trio, and the '
         'cylinder/slab sweep evaluator FUN_1420f08d0', lo=1555, hi=1556)])

# ---------------------------------------------------------------------------
# Pass 187 — aim/camera/constraint belt, quadtree/track tier, glyph
# tessellation, RNG/pose scatter
# ---------------------------------------------------------------------------
entity(
    'Aim/camera/constraint and shape-test belt (cylinder/slab/sphere/capsule, widget animators)',
    'component',
    ['the 0x1420f14b0..0x1420f85d0 aim/camera/constraint belt (pass 187 zones 2-3)',
     'the shape-test family FUN_1420f14b0..0x1420f2200'],
    'The aim/camera/constraint machinery: the shape-test family — the slab/AABB span test '
    'FUN_1420f14b0, the sphere-cap test FUN_1420f1650, the two-plane clamp test, the capsule '
    'gather, the AABB min/max box test, the infinite-cylinder test, the polygon-edge distance '
    'test, the box-corners transform test — the track-row copy master FUN_1420f22d0, the '
    'track-table install FUN_1420f2510, the keyed-track install FUN_1420f2760, the rig-tag '
    'gather master FUN_1420f2b80, the cone gather FUN_1420f10e0, the widget animator tier (the '
    '0x2c0-B view-lerp install FUN_1420f4dc0, the view-chain resolve FUN_1420f5140, the mode '
    'pair FUN_1420f5910/6860, the ribbon/edge follower FUN_1420f6ae0, the table-driven material '
    'tracker FUN_1420f7300, the 0x1a0-B material install, the weight-spline resolve '
    'FUN_1420f7e80, the 0x180-B dual-slot install), and the bone-pose two-layer solver '
    'FUN_1420f85d0 (34,464 B) + the row apply master FUN_1420f8a60 with the 0x143392540..5c '
    'rsqrtps Newton band.',
    'evidence', '0x1420f08d0', '0x1420f8a60', 187,
    'Skeleton-model init/constraint-solve/pose-blend/IK runtime (projection sub-belt + frame masters)',
    [occ(187, '0x1420f08d0–0x1420f8a60',
         'Zones 2-3: the cone gather FUN_1420f10e0, the slab/AABB span test, the sphere-cap '
         'test, the two-plane clamp test, the capsule gather, the AABB min/max box test, the '
         'infinite-cylinder test, "the polygon-edge distance test" (the per-edge projection '
         't=clamp(dot/len^2), the cross-sign side test), the box-corners transform test, the '
         'track-row copy master, the sub-copy variant, the track-table install, the keyed-track '
         'install, the doc-id compare, "the rig-tag gather master" FUN_1420f2b80, and zone 3: '
         'the 0x2c0-B view-lerp install, the view-chain resolve (the byte-swizzle id decode), '
         'the mode-0/1 view apply, the 0x380-B row install, the multi-row path resolve, the '
         'mode-2 path apply, "the ribbon/edge follower" FUN_1420f6ae0 (13,498 B), the 0x1a0-B '
         'material install, "the table-driven material tracker" FUN_1420f7300, the mode-2 row '
         'apply, the weight-spline resolve, the 0x180-B dual-slot install, the mode re-arm, '
         '"the bone-pose two-layer solver" FUN_1420f85d0 (the 0x142108xxx cold-code arms), and '
         '"the row apply master" FUN_1420f8a60')])

entity(
    'Quadtree and track-table tier (build/refit/walks, track-curve evaluator, 0x1d8-B container)',
    'component',
    ['the quad-tree builder FUN_142102d20 + refit/walks (pass 187 zones 5-6)',
     'the 0x1d8-B track-table container FUN_1420f9a80 (vt 0x1431f98e0)'],
    'The tracking tier: the quadtree family — the quad-tree build/split master FUN_142102d20 '
    '(4-way split at >=32 rows, depth-capped 0x10, the ThreadLocalStoragePointer worker fetch), '
    'the 0x920-B node pool FUN_1421028f0 (the +0x11c freelist, the 3-bit version '
    'DAT_1441bfc69), the split gate FUN_142103340 (merge at <8), the refit master FUN_142103460 '
    '(the 0x14306f0d0..dc skin margin), the three walks FUN_1421010c0/142101fb0/1421016d0 '
    '(traversal, ray-query, cull), the row insert/move/retire trio and the observer gather '
    'FUN_1421038e0 — plus the track-table tier: the 0x1d8-B track-table container '
    'FUN_1420f9a80 (vt 0x1431f98e0, the 0x11x2-qword row block), the slot reset, the '
    '0x60-tag row re-probe FUN_1420f9410, the track-curve evaluator FUN_14210a800 (32,408 B — '
    'the 0x2a-tagged key walk with mode-1/2/4 record arms), the key-pair overlap test '
    'FUN_14210bac0, the camera-OBB extract FUN_142106c20, the scene-proxy build master '
    'FUN_142107ae0 (23,384 B), the render-proxy gather master FUN_142109130 (27,372 B), and '
    'the track-table apply master FUN_14212fe00 (pass 188, the 17-slot loop).',
    'evidence', '0x1420f9410', '0x142103460', 187,
    'Engine and runtime below the UI',
    [occ(187, '0x1420f9410–0x1420f9c40',
         'Zone 4: the 0x60-tag row re-probe, the 0x10-B row release pair, the 0x1d8-B '
         'track-table dtor (the 0x11-slot loop, the vt census\'s 0x1431f98e0 object), the 0x140 '
         'slot reset, the 0x1d8-B track-table ctor, and "the S-box digest master" '
         'FUN_1420f9c40 (70,498 B, the 17-group schema walk — T95-5\'s second in-range '
         'consumer)'),
     occ(187, '0x142101050–0x142103460',
         'Zones 5-6: the row-link install, "the quadtree traversal" FUN_1421010c0 (the '
         'alStack_240[65] stack, the movmskps reject mask), the quadtree node dtor, the row '
         'insert head, the node retire, "the quadtree cull walk" FUN_1421016d0 (the '
         '0x1433926e0..ec Newton band, the corner-row fan), the row retire, the count resize, '
         'the quadtree install, "the ray-query walk" FUN_142101fb0, the refit head, the row '
         'move + refit, the tag re-copy, the row tag build, "the row insert" FUN_142102630, the '
         'node pick, "the 0x920-B node pool" FUN_1421028f0, the node merge, "the quad-tree '
         'build/split master" FUN_142102d20, "the split gate" FUN_142103340, "the refit '
         'master" FUN_142103460, and zone 6: the observer gather, the 0x80-block allocator '
         '(the buddy/interval allocator), the page rotate, the block coalesce/alloc, the '
         '0x310-B install, the 0x28-B watcher build, the generational-slot resolve, the 0x100-'
         'slot map init FUN_142105d10, the track table evaluate FUN_142106340, "the camera-OBB '
         'extract" FUN_142106c20, "the scene-proxy build master" FUN_142107ae0, and the proxy '
         'sweep FUN_1421088e0 (the 0x143a1aa10..3c 4-row variant band)'),
     occ(187, '0x14210a800–0x14210bac0',
         'Zone 7: "the render-proxy gather master" FUN_142109130 (27,372 B, the 0x142131680 '
         'proxy probe family), "the track-curve evaluator" FUN_14210a800 (32,408 B, the '
         '0x2a-tagged key walk, mode-1/2/4 arms), and the key-pair overlap test FUN_14210bac0',
         lo=1561, hi=1561),
     occ(188, '0x14212fb90–0x14212fe00',
         'Zone 7 (pass 188): the track-table apply master FUN_14212fe00 (the four virtual map '
         'clears, the 17-slot 0x11 loop, the fxhash-style hash, the FUN_14213e190 far call, the '
         'FUN_1420fd010 digest-store "read here as the table version"), the vt-row append '
         'FUN_14212fb90 (the 0x1431F9658 band), and the track-table type probes — "pass 187\'s '
         '0x1d8-B object, next sight" in the look-ahead census', lo=1569, hi=1569)])

entity(
    'Glyph/quad tessellation and font-atlas masters',
    'component',
    ['the glyph/quad tessellation master FUN_1420f30c0 (pass 187 zone 2)',
     'the font/glyph atlas tessellator FUN_14210c450'],
    'The glyph tessellation pair: the range max FUN_1420f30c0 (92,900 B, a 14x window, '
    'single-entry master — the glyph/quad tessellation master with the '
    '0x14414e264-7U&0xfffffff7 shader-model switch, the 0x7f007f7f/0xfe7f7f00 colour quads, the '
    '0x1090001/0x1040009/0x10c0010/0xc0010/0x1130001 vertex-decl ladder, the 6-index quad strip, '
    'the FUN_14210c220 glyph-metric advance per cell, the FUN_141b52ca0 decl-obj build) and its '
    'sibling the font/glyph atlas tessellator FUN_14210c450 (26,994 B — the glyph-metric index '
    'build FUN_14210c040, the 0xc/0x10 row-pair swap, the same decl ladder and colour quads, '
    'the 18-field copy close — "one cascade per ledgers 39/49/57"), plus the glyph-metric '
    'advance FUN_14210c220 (the 0xe-strided row table + the 0xc-strided kerning pair) and the '
    'font draw install FUN_14210d610 (the schema-API call chain '
    'FUN_1421cd960/0x1421cdfd0/0x1421c30b0/0x1421c3160 — T95-5\'s third in-range consumer).',
    'evidence', '0x1420f30c0', '0x14210d610', 187,
    'Engine and runtime below the UI',
    [occ(187, '0x1420f30c0–0x1420f30c0',
         'Zone 2 close: "the glyph/quad tessellation master" FUN_1420f30c0 (92,900 B, the range '
         'max — the mode gate, the register-window cascade, the shader-model switch, the colour '
         'quads, the vertex-decl ladder, the 6-index quad strip, the glyph-metric advance, the '
         'decl-obj build, the 18-float field fan close)'),
     occ(187, '0x14210c040–0x14210d610',
         'Zone 7: "the glyph-metric index build" FUN_14210c040 (the func_0x000141bb7cb0 hash, '
         'the FUN_141c78c60 metric read), "the glyph-metric advance" FUN_14210c220 (the '
         'binary-search over the 0xe-strided row table + the 0xc-strided kerning pair), "the '
         'font/glyph atlas tessellator" FUN_14210c450 (26,994 B — "the FUN_1420f30c0 grammar, '
         'the range max\'s sibling master"), and "the font draw install" FUN_14210d610 (the '
         'schema-API call chain — T95-5\'s third in-range consumer sight)', lo=1561, hi=1561)])

entity(
    'RNG/pose scatter belt (triangle wave, weighted pick, rejection-sampled pose)',
    'component',
    ['the RNG/pose close FUN_142111430..FUN_142112480 (pass 187 zone 8)',
     'the rejection-sampled pose generator FUN_142111480'],
    'The range-closing RNG/pose machinery: the doc-bone gather FUN_14210eaf0, the triangle-wave '
    'generator FUN_14210ee40 (the phase helper of the whole RNG belt), the curve-follow apply '
    'FUN_14210f030, the axis-pair apply FUN_14210f2c0 (the RNG pop, the uVar1 % 6 six-case axis '
    'switch), the parented transform apply FUN_14210f5f0 (the FUN_141e86490 RNG draw, the '
    'four-mode switch), the segment-pair apply FUN_14210fc90, the cylindrical scatter apply '
    'FUN_1421100d0 (the 0x14311e034 base, the triangle wave), the spherical scatter apply '
    'FUN_1421105b0, the 1-D band apply FUN_142110970, the weighted-pick apply FUN_142110ad0 '
    '(12,288 B — the 0x143393500..53c pick table, the fixed-point 16.16 unpack, the '
    'FUN_141e86490 RNG draw), the 4-row sample apply, the corner-pick apply, the RNG pop/row '
    'read helpers, "the random-pose solve" FUN_142111480 (11,272 B — the 0x16-try loop, the '
    'rejection-sampled pose generator with the Heron close), the segment-sample apply '
    'FUN_142111b00, the scatter distributor FUN_142111fa0 (the float-tagged id cases '
    '0x5a6/0x181/0x182/0x48d/0x613/0x65c), and the param distributor FUN_142112480 (the range '
    'close, the same id set as the doc-slot switch).',
    'evidence', '0x14210dac0', '0x142112480', 187,
    'Engine and runtime below the UI',
    [occ(187, '0x14210dac0–0x142112480',
         'Zone 8: the crc4 wrapper + "the track-value merge + CRC" FUN_14210dae0 (the '
         '&DAT_143393010 CRC-32 close), the 0x20-row ordered insert, the row-id gather, the row '
         'retire by name, the row weight upsert, the name-gated upsert head, the doc-bone '
         'gather FUN_14210eaf0, "the triangle-wave generator" FUN_14210ee40, the curve-follow '
         'apply, the axis-pair apply, "the parented transform apply" FUN_14210f5f0, the '
         'segment-pair apply, "the cylindrical scatter apply" FUN_1421100d0, "the spherical '
         'scatter apply" FUN_1421105b0, the 1-D band apply, "the weighted-pick apply" '
         'FUN_142110ad0 (the 0x143393500..53c pick table), the 4-row sample apply, the '
         'corner-pick apply, the RNG helpers, "the random-pose solve" FUN_142111480 ("the '
         'rejection-sampled pose generator"), the segment-sample apply, "the scatter '
         'distributor" FUN_142111fa0, and "the param distributor" FUN_142112480 (the range '
         'close, param_3 ids 0x181/0x182/0x48d/0x5a6/0x613/0x65c)'),
     occ(188, '0x142132760–0x142132760',
         'The "mod 6 RNG pick" FUN_142132760 (the (vt+0x20) pop, the &DAT_143394d90/d98 '
         '6-entry float-pair pick table) read at pass 188 as the 6-slab occlusion pick — the '
         'RNG belt\'s consumer', lo=1570, hi=1570)])

entity(
    'Track-value tier (merge + CRC-32, 0x143393010/0x143393500 tables)',
    'component',
    ['the track-value tier (pass 187 zone 8)',
     'the 0x143393010 CRC-32 table + 0x143393500..53c pick table family'],
    'The track-value row machinery and its data tables: the track-value merge + CRC master '
    'FUN_14210dae0 (the 12-key walk, the upsert/remove split on the weight, the CRC-32 close '
    'over &DAT_143393010 — the standard 0x104-entry table with the >>8 ^ table[byte^crc] '
    'ladder), the 0x20-row ordered insert FUN_14210df80, the row retire by name '
    'FUN_14210e4d0, the row weight upsert FUN_14210e6e0, the name-gated upsert head '
    'FUN_14210e8b0 (the third obfuscated page at 0x143aa1240), the row-id gather '
    'FUN_14210e3f0, and the pick table 0x143393500..53c (the bit-extract ladder — a '
    'fixed-point 16.16 unpack beside the CRC set); the fillers are behind the cursor.',
    'evidence', '0x14210dae0', '0x14210e9f0', 187,
    'Quadtree and track-table tier (build/refit/walks, track-curve evaluator, 0x1d8-B container)',
    [occ(187, '0x14210dae0–0x14210e9f0',
         'Zone 8 head: "the track-value merge + CRC" FUN_14210dae0 (the upsert/remove split, '
         '"the CRC-32 close over &DAT_143393010 (the standard 0x104-entry table ... a second '
         '0x143393xxx table beside the 0x143393500 set of FUN_142110ad0)"), the 0x20-row '
         'ordered insert, the move copy, the row swap, the id-probe + name-probe compare stubs, '
         'the row-id gather, the row retire by name, the row weight upsert, the name-gated '
         'upsert head (a third obfuscated page at 0x143aa1240), and the id+param probe walk')])

# ---------------------------------------------------------------------------
# Pass 188 — the effect/spawn + result-row + component-dispatch + quadtree-host
# + HUD/audio-actor/UI-object tier
# ---------------------------------------------------------------------------
entity(
    'Effect/spawn, result-row and component-dispatch tier (0x14211-0x14213)',
    'subsystem',
    ['the effect/spawn + result-row + component-table + quadtree-host + UI/HUD-object tier (pass 188)',
     'the 0x142112..0x142114 ctor band + the request-row build belt (pass 188)'],
    'The machinery that turns pass 186/187\'s "requests" into installed runtime rows and then '
    'retires them: the 0x142112..0x142114 ctor band (the six pass-187 look-ahead vts — the '
    '0x100-B doc-row ctors FUN_1421129b0/142112e30, the 0x60-B color rows FUN_1421132b0/'
    '1421134c0, the 0x28-B value-reset events FUN_1421136e0/1421137c0 — the track-key vs '
    'entity-row resolver halves), the effect-request install master FUN_142113950 and the '
    'range max FUN_142115260 (the effect/view install master, 44,217 B), the request-row build '
    'belt (the ctor-helpers func_0x0001420e5190..0x1420e53a0 at 0x80-stride, the charge/spend '
    'idiom, the three spawn masters), the doc-value event family + the 0x14212 result rows '
    '(T177-1 partial), the 0xb8-stride component-vtable dispatch tables, the sound-actor '
    'hash-map library, the 0x300-B quadtree host, and the HUD/audio-actor/UI-object tier.',
    'evidence', '0x1421129b0', '0x142139a70', 188,
    'Engine and runtime below the UI',
    [occ(188, '0x1421129b0–0x142139a70',
         'Zone 0 naming: "the effect/spawn + result-row + component-dispatch + quadtree-host + '
         'UI/HUD-object tier — the machinery that turns pass 186/187\'s \'requests\' into '
         'installed runtime rows and then retires them": (a) the 0x142112..0x142114 ctor band '
         '(the six look-ahead vts of pass 187 plus the effect-request install master '
         'FUN_142113950 and the in-place 0x90-B view-follow FUN_142114800), (b) the request-row '
         'build belt, (c) the doc-value event family + result rows + the &DAT_1441bace0 '
         '0xb8-stride component-vtable dispatch table, (d) the sound-actor + hash-map library '
         '+ quadtree-host tier, (e) the HUD/camera/input + audio-actor + UI-object tier')])

entity(
    'Request-row build belt (ctor-helpers, charge/spend idiom, spawn masters)',
    'component',
    ['the request-row build belt (pass 188 zones 2-3)',
     'the size-strided ctor-helper family 0x1420e5190+n*0x80'],
    'The request-row machinery: the ctor-helper family func_0x0001420e5190/0x1420e5210/'
    '0x1420e5290/0x1420e5310/0x1420e53a0 (a size-strided helper family at '
    '0x1420e5190+n*0x80: 0x80/0x80/0x90/0xb0/0xb0-B rows), the 0xa8-B attach row '
    'FUN_142116630, the aim/effect-frame row build FUN_142116f20, the type-1/type-2 pairs, the '
    'duration/ammo-check row FUN_142118500 (the spend idiom "*param_2 -= fVar29"), the id-pair '
    'event + spawn/attach row builder FUN_142118770/142118bc0, the doc-slot probes, the effect '
    'spawn master FUN_142119610, the dual-doc compare + attach fork FUN_142119850, the '
    'charge/spend 0x60-B row FUN_142119f00 ("*pfVar13 += param_3 charge accumulate ... the '
    'spend idiom"), the 0x80-B charge/spend pairs, the doc-compare value install, the '
    '0x90-B row spawn FUN_14211b650, the type-1/4 spawn master FUN_14211c2d0, the follow-on '
    'transform install FUN_14211c6f0, and the spawn masters FUN_14211cc30/14211d130.',
    'evidence', '0x142116630', '0x14211d8f0', 188,
    'Effect/spawn, result-row and component-dispatch tier (0x14211-0x14213)',
    [occ(188, '0x142116630–0x14211d8f0',
         'Zones 2-3: the 0xa8-B attach row FUN_142116630 ("the fork target of the range max"), '
         'the 0x90-B view-follow alloc ctor, the effect-clear event FUN_142116c50, "the '
         'aim/effect-frame row build" FUN_142116f20 (the in-place ~0x230-B row, the '
         '0x143393830..85c Newton band), the type-1 pair, the type-2 pair, "the duration/'
         'ammo-check row" FUN_142118500 (the spend idiom), "the id-pair event" '
         'FUN_142118770, "the spawn/attach row builder" FUN_142118bc0, the doc-slot probes, '
         '"the effect spawn master" FUN_142119610 (the 0x143394ea0..ebc Newton band), "the '
         'dual-doc compare + attach fork" FUN_142119850, "the charge/spend 0x60-B row" '
         'FUN_142119f00 ("*pfVar13 += param_3 charge accumulate ... if (*pfVar13 < '
         '_DAT_142f7aae4/rate) return; *pfVar13 -= ... spend idiom"), the 0x80-B charge/spend '
         'pairs, the doc-compare value install, the four vt-dispatch stubs (the component-table '
         'slot bodies), "the 0x90-B row spawn (register-window cascade)" FUN_14211b650, "the '
         'type-1/4 spawn master" FUN_14211c2d0 (the embedded growable ptr-array), "the '
         'follow-on transform install" FUN_14211c6f0, "the spawn master (register-window twin)" '
         'FUN_14211cc30, "the third spawn master" FUN_14211d130 (the &DAT_1441bace0 0xb8-stride '
         'virtual-call table walk), the small event row FUN_14211d730, and "the doc-value event '
         'row" FUN_14211d8f0')])

entity(
    'Doc-value event family and 0x14212 result rows (T177-1 partial)',
    'component',
    ['the doc-value event family (pass 188 zones 4-5)',
     'the T177-1 0x14212 result-row pair FUN_142122560/1226e0 (vt 0x143391A70)'],
    'The doc-value event rows and the T177-1 result rows: the 0x48-B event family over vts '
    '0x143391CF0/0x143391D30 (FUN_14211d8f0/14211dce0/14211e0d0/14211e400/14211e730/14211ecd0 — '
    'the dual-doc variants), the 0x68-B doc-value rows over vt 0x143391E30 '
    '(FUN_14211f2c0/14211faf0/14211fea0, the 0x118 doc-type check with the byte-swizzle id '
    'decode), the 7-slot short-array ctor FUN_14211f930, the audio-event pair FUN_142120a10 '
    '(vts 0x143391E70/0x143391EB0), the audio-event variant pick FUN_142120ea0 (the T32 far '
    'window 0x14213f7df resolved as its own register-window cascade), the camera-track pick '
    'twins FUN_142121190/1421214d0 (the +0x2a60..0x2a88 camera doc fields, the 17th Newton band '
    '_DAT_143393e20), the camera write pair, and the T177-1 result rows — the 0x38-B pair '
    'FUN_142122560/1226e0 (vt 0x143391A70, the func_0x000142122900 value fetch + one id-array) '
    'and the 0x40-B quads FUN_142122200/1421223b0 (vt 0x143393F20) with their four driver '
    'stubs and four immediate-mode variants, plus the doc-probe helpers '
    'FUN_142121d80/142121fc0, the 0xa8-B attach-row pair FUN_142123410/142123750, the '
    'scale-clamp apply pair, and the track-value hold pair.',
    'evidence', '0x14211dce0', '0x142123c00', 188,
    'Effect/spawn, result-row and component-dispatch tier (0x14211-0x14213)',
    [occ(188, '0x14211dce0–0x142123c00',
         'Zones 4-5: the doc-value event family (the 0x48-B rows over vts 0x143391D30/CF0, the '
         '0x68-B rows over vt 0x143391E30 — "the 0x118 doc-type check (the 0xfff-mask decode == '
         '0x118 — the tag family of the byte-swizzle id)"), the 7-slot short-array ctor, the '
         '0x68-B row + 0x18-B event, "the dual-doc 0x68-B row pair" FUN_14211fea0, the vt stubs, '
         '"the 0x18/0x28-B audio-event pair" FUN_142120a10, "the audio-event variant pick" '
         'FUN_142120ea0 ("the 0x14213f737..792 stamps — the cascade arms at 0x14213f are this '
         'function\'s own" — T32\'s first far window resolved), "the camera-track pick twins" '
         'FUN_142121190/1421214d0 (the new _DAT_143393e20 Newton constant — a 17th band), the '
         'camera write pair, the dispatch-table walk head, the doc-probe helpers, the 0x40-B '
         'result rows FUN_142122200/1421223b0, "the T177-1 0x14212 result-row pair read" '
         'FUN_142122560/1226e0, the four driver stubs, the four immediate-mode variants, the '
         '0xa8-B attach-row pair, the scale-clamp apply pair, the release forward, and the '
         'track-value hold pair ("pass 187\'s track-value dtor family")')])

entity(
    '0xb8-stride component-vtable dispatch tables (DAT_1441bace0 installer family)',
    'construct',
    ['the &DAT_1441bace0 component-vtable dispatch table (pass 188 zone 5)',
     'the 13 installer siblings FUN_142124060..FUN_142127f60'],
    'The teEffectComponent component-dispatch table family: the 0xb8-stride component-vtable '
    'dispatch table &DAT_1441bace0 (indexed *(byte*)(row+0x2f)*0xb8 — read in use in the third '
    'spawn master FUN_14211d130 and the walk head FUN_142121c10) with its installer family — '
    'FUN_142124060 (&DAT_1441bace0, id 0x2f), FUN_1421249e0 (&DAT_1441bc568, 0x23), '
    'FUN_142124db0 (&DAT_1441bc9b8, 0x29), FUN_1421252d0 (&DAT_1441bbcc8, 0x17), '
    'FUN_1421254a0 (&DAT_1441bc790, 0x26), FUN_1421255c0 (&DAT_1441bd030, 0x32), '
    'FUN_142125ef0 (&DAT_1441bb200, 8 slots), FUN_142126340 (&DAT_1441bbc10, 0x16, '
    'DAT_14414e464-gated), FUN_142126970 (&DAT_1441bcb28, 0x2b), FUN_1421274f0 '
    '(&DAT_1441bc620, 0x24), FUN_142127da0 (&DAT_1441bcd50, 0x2e), FUN_142127f60 '
    '(&DAT_1441bb090, id 6) — "all FUN_141c23430(&local_c8, 0xb8) + '
    'func_0x000141c232f0(&DAT_1441bxxx, ..., 0xb8)"; the runtime half (the stubs '
    'FUN_14211b3e0..0x14211b450, FUN_14211cbf0, FUN_142120530, FUN_142120980) is the '
    '0x14210f/142110/142111 component-init family\'s first visible member set (T184-2).',
    'evidence', '0x142124060', '0x142127f60', 188,
    'Effect/spawn, result-row and component-dispatch tier (0x14211-0x14213)',
    [occ(188, '0x142124060–0x142127f60',
         'Zone 5: "the first 0xb8-stride table installer" FUN_142124060 ("the &DAT_1441bace0 '
         'component-vtable registration (id 0x2f)"), the table body FUN_1421240e0, the '
         'weighted-pick walk FUN_142124330 (the _DAT_143394080 Newton constant), "the '
         'weighted-pick install row" FUN_142124520 (vt 0x1433940A0, the 0x143a1aa10..3c '
         '16-entry quat-xor band), the \'\x04\'-tag state install, the render-string emit '
         'FUN_142125340 (the 0x143aa1a70/aa0 render cvar/telemetry strings), the 8-slot '
         'installer FUN_142125ef0, "the effect-request spawn master" FUN_142125610, the '
         '10-slot installer (&DAT_1441bbc10, id 0x16), the camera-state read, the installer '
         '&DAT_1441bcb28 (id 0x2b), "the &DAT_1441bace0 walk + position-sample append" '
         'FUN_142126a10, and the walk + probe FUN_142124f80 (the "0xC22AB54C" literal + the '
         '0x143aa1bb0/1bb8/1bbc error-path page)')])

entity(
    'Sound-actor and intrusive hash-map library (0x143394620 byte-table hash)',
    'component',
    ['the sound-actor intrusive hash-map library (pass 188 zones 6-7)',
     'the &DAT_143394620 byte-table hash pair FUN_14212b260/14212b340'],
    'The sound-actor\'s hash machinery: the &DAT_143394620 byte-table hash pair '
    'FUN_14212b260/14212b340 (a new 256x4-byte data table, byte-wise lookups with >>8 ^ chains '
    '— "a CRC32-like custom hash over {+0x30/+0x20/short} / {doc, int, short} keys"), the '
    'hash-map pair build FUN_14212ae90 (two 0x28-B map objects with vt PTR_FUN_143394a20, the '
    'FUN_140621560 hash-map init, the FUN_1407b5700 intrusive insert), the intrusive hash-map '
    'library FUN_14212bed0/14212c1a0/14212c5b0/14212cc70/14212cd90/14212ce20/14212cfc0 '
    '(remove/rekey/clear/insert/rehash over the byte-table hash, the aligned node alloc, the '
    '_DAT_142f86098 load-factor rehash), the any-visible probe, the map->array flatten, the '
    'row packer FUN_14212b960 (the FUN_142041b30 name resolver with the '
    '0xc34829642c05f412^0x74be3133fb86be1d fold pair), the doc-list gather FUN_14212aa40, and '
    'the 0x40-B/0x20-B row move/copy family.',
    'evidence', '0x14212aa40', '0x14212d3e0', 188,
    'Effect/spawn, result-row and component-dispatch tier (0x14211-0x14213)',
    [occ(188, '0x14212aa40–0x14212d3e0',
         'Zones 6-7: "the doc-list gather" FUN_14212aa40, "the hash-map pair build" '
         'FUN_14212ae90, the any-visible probe, "the &DAT_143394620 byte-table hash pair" '
         'FUN_14212b260/14212b340 ("a new 256x4-byte data table at 0x143394620"), the map '
         'clear/free/dtor trio, the map->array flatten, "the row packer" FUN_14212b960, and '
         '"the sound-actor intrusive hash-map library" FUN_14212bed0/14212c1a0/14212c5b0/'
         '14212cc70/14212cd90/14212ce20/14212cfc0 ("remove/rekey/clear/insert/rehash over the '
         'FUN_14212b260 hash")')])

entity(
    '0x300-B quadtree-host object and 6-thread job dispatcher',
    'component',
    ['the 0x300-B quadtree-host object (pass 188 zone 7)',
     'the 6-thread job dispatcher FUN_14212e5b0'],
    'The quadtree host: the 0x300-B object ctor/dtor pair FUN_14212d170/14212ec20 (vt '
    'PTR_FUN_143394a40, 6 quadtree roots at +0x20/+0x70/+0xc0/+0x110/+0x160/+0x1b0 via '
    'func_0x000142101000, the 0xd0-B slot-table install at +0x2c0, the 0x7f7fffff/0xff7fffff '
    'AABB defaults) — "pass 187\'s quadtree build family (FUN_142102d20 etc.) is this object\'s '
    'per-root machinery" — with the 6-root walk/install/refit/cull/LOD walk family '
    '(FUN_14212d4f0/14212d620/14212d730/14212d7f0/14212db80/14212df90/14212e000/14212e070), '
    'the 6-thread job dispatcher FUN_14212e5b0 (the 0x143aa1b00/1b18 job-lambda name pages, '
    'the func_0x000141c24990 job-lambda allocator, the FUN_141c68c10 job-queue submit), the '
    'job closure body FUN_14212ebb0 (the frame-time pair _DAT_1441407f0*_DAT_142f84ce8), the '
    'flush FUN_14212ee00, and the per-root update FUN_14212f060 (the quadtree-refit consumer '
    'named at pass 187 — calling FUN_142103340/142103460 per root).',
    'evidence', '0x14212d170', '0x14212f060', 188,
    'Effect/spawn, result-row and component-dispatch tier (0x14211-0x14213)',
    [occ(188, '0x14212d170–0x14212f060',
         'Zone 7: "the 0x300-B quadtree-host object ctor/dtor pair" FUN_14212d170/14212ec20 '
         '("6 quadtree roots at +0x20/+0x70/+0xc0/+0x110/+0x160/+0x1b0 ... pass 187\'s quadtree '
         'build family (FUN_142102d20 etc.) is this object\'s per-root machinery"), the row '
         'install, the 6-root walk, the 6-root install, the AABB refit, the 6-root cull walk, '
         'the retire, the per-root walk, the 6-root LOD walk (the doubling backoff), "the '
         '6-thread job dispatcher" FUN_14212e5b0 ("the 0x143aa1b00/1b18 page decodes ... the '
         'job-lambda allocator ... the job-queue submit" — the 6-thread quadtree job '
         'dispatcher), "the job closure body" FUN_14212ebb0, the flush FUN_14212ee00, and "the '
         'per-root update (T184-2\'s quadtree-refit consumer)" FUN_14212f060')])

entity(
    'HUD/camera/input, audio-actor and UI-object tier (0x300-B HUD, 0xf0-B actor, 0x240-B UI)',
    'component',
    ['the HUD/camera/input + audio-actor + UI-object tier (pass 188 zones 7-9)',
     'the three pick masters FUN_142136800/142137480/142139a70'],
    'The tier\'s object zoo: the axis integrate + doc-type probe triple, the 6-slab '
    'occlusion/LOD pick master FUN_142131970 (22,802 B — the &DAT_143394d90/d98 6-entry '
    'float-pair RNG pick table), the timer/dose row family, the PreventSleep counter pair '
    'FUN_132132b00/bf0 (the named logging sink func_0x000140c60560("%s - Increase/'
    'DecreasePreventSleep %s -> %d")), the 0xf0-B audio-actor object family (ctor/dtor '
    'FUN_142132f20/142132fe0, vt PTR_FUN_143394ed0/0x143394fb0 — the attach install, the '
    'distance-gated attach, the attach + install cascade FUN_1421332a0, the child release, '
    'the init, the AABB gather, the nearest-child walk, the 12-matrix build, the audio-actor '
    'install master FUN_1421347b0 and the destroy/rebuild master FUN_142135030), the 0x300-B '
    'HUD/camera object (ctor/dtor FUN_142130a60/142130b60, vt PTR_FUN_143394b40 — the '
    'input-event master pair FUN_142130c10/142131100 with the button-quad ids 0x41/0x44/0x45/'
    '0x51/0x53/0x57 and the bool lanes 0x93/0x96/0xad/0xb0), the 0x240-B UI object (ctor/dtor '
    'FUN_142135c10/142135e30, vt PTR_FUN_1433950b8 — the 0xb0-B free-list row pools, the '
    'release-all FUN_1421384e0, the full init FUN_142138ce0), and the three pick masters '
    'FUN_142136800 (nearest-row, the 0x143395090..0ac Newton band)/FUN_142137480 (two-arm '
    'pick)/FUN_142139a70 (the 0xb0-row retire/rebuild master, the range close).',
    'evidence', '0x1421303f0', '0x142139a70', 188,
    'Effect/spawn, result-row and component-dispatch tier (0x14211-0x14213)',
    [occ(188, '0x1421303f0–0x142139a70',
         'Zones 7-9: the LOCK-gated wrappers, the 0x38-B object ctor/dtor, the row-walk with '
         'callback (the 0x142054 belt row-fetch by name), "the 0x300-B HUD/camera object '
         'ctor/dtor" FUN_142130a60/142130b60, "the input-event master pair" '
         'FUN_142130c10/142131100 (the switch ids 0x41/0x44/0x45/0x51/0x53/0x57 + 0x93/0x96/'
         '0xad/0xb0 + 0x120/0x121/0x13b/0x13c, the new _DAT_143394c70..c7c scale table), the '
         'axis integrate, the doc-type probe triple, the 0x30-B pair, "the 6-slab occlusion/'
         'LOD pick master" FUN_142131970 (the &DAT_143394d90/d98 6-entry float-pair RNG pick '
         'table), "the mod 6 RNG pick" FUN_142132760, the timer/dose row family, "the '
         'PreventSleep counter pair" FUN_132132b00/bf0, "the sound-row 20-field clamp copy" '
         'FUN_142132cf0, "the 0xf0-B audio-actor object ctor/dtor pair" FUN_142132f20/'
         '142132fe0, the attach install, the distance-gated attach, "the attach + install '
         'cascade" FUN_1421332a0, the child release, the init, "the AABB gather" '
         'FUN_1421337e0 (the _UNK_143110d50..5c ^ param_3 xor-transform rows), the '
         'nearest-child walk, the first/last child pick, "the 12-matrix build" '
         'FUN_142133da0, the row copy with probes, "the audio-actor install master" '
         'FUN_1421347b0, the audio set apply, "the audio-actor destroy/rebuild master" '
         'FUN_142135030, and zone 9: "the 0x240-B UI-object ctor/dtor" FUN_142135c10/'
         '142135e30 (the 9 handle-pair slots, the doc/queue sub-objects), the 0x60-B/0x100-B '
         'row-array appends, "the 0xb0-B free-list row pools", the UI attach, "the '
         'nearest-row pick master" FUN_142136800 (the new 0x143395090..0ac Newton band, the '
         'FUN_1426ce1e4 spherical resolve), "the doc-id variant pick" FUN_1421370c0, "the '
         'two-arm pick master" FUN_142137480 (the EFLAGS-image scramble), "the mesh/vertex '
         'build" FUN_142137f20, "the 0x240-B UI-object release-all" FUN_1421384e0 (the '
         '1373-B hole = its own funclet cascade), the three pool ctors, "the 0x240-B UI-object '
         'full init" FUN_142138ce0 (the 0x18-B config rows), "the ribbon/quad geometry '
         'builder" FUN_142139080 (the xor-transformed identity rows), and "the 0xb0-row '
         'retire/rebuild master" FUN_142139a70 (the range close, the 0x14214 rebuild belt '
         'behind the cursor)')])

entity(
    'fxhash-style 17-slot track hash ((x^x>>18)*0x109 ladder)',
    'construct',
    ['the fxhash-style multiplier hash (pass 188)',
     'the third named hash family beside the *0x1001 set and the &DAT_143394620 table hash'],
    'The third named hash family of the group_13 belt: FUN_14212fe00\'s 17-slot loop uses '
    '(x ^ x>>0x18) * 0x109; (h ^ h>>0xe) * 0x15; * -0x7fffffff & (cap-1) — an fxhash-style '
    'multiplier hash over the track-table slots, "the third named hash family beside the '
    '*0x1001+0x7ed55d16 set and the &DAT_143394620 table hash".',
    'evidence', '0x14212fe00', '0x14212fe00', 188,
    'Container and allocator library',
    [occ(188, '0x14212fe00–0x14212fe00',
         'Zone 7: "NEW hash family: FUN_14212fe00\'s 17-slot loop uses (x ^ x>>0x18) * 0x109; '
         '(h ^ h>>0xe) * 0x15; * -0x7fffffff & (cap-1) (an fxhash-style multiplier) — the third '
         'named hash family beside the *0x1001+0x7ed55d16 set and the &DAT_143394620 table '
         'hash"', lo=1569, hi=1569)])

# ---------------------------------------------------------------------------
# Continue directives — cross-group constructs sighted in passes 180-188
# ---------------------------------------------------------------------------
continue_with('INV-0010', [
    occ(180, '0x143aa07f8–0x143aa0980',
        'Fourteen XOR-8 pages, all \'Unknown\' runtime-name strings — "every page is a '
        'notify-row factory name register of the pass-178/179/180 FUN_141c4b050(&DAT_143aa0xxx, '
        '0x14, <alloc-size>, 0, ...) class — the worker/observer tag registry" with the seven '
        'factory functions FUN_142046d20/14204d390/142054880/142058b40/142059190/1420596f0/'
        '14205c1d0 (owner sizes 0x140/0x68/0xe0/0x2e30/0xa0/0x130 + the 0x60/0xb40 tier-boot '
        'pair); "T179-1\'s two look-ahead pages, in-range"', lo=1503, hi=1511),
    occ(181, '0x143aa09b0–0x143aa0c30',
        'Twenty-six pages, all \'Unknown\': the thirteen factory functions FUN_142060b10..'
        '142066500 with the +1 id byte running 0xb-0x19 (continuing the pass-180 run\'s 0x0-0xa) '
        '— "the belt\'s observer/notify-row registry continues behind the cursor (the pass-180 '
        '0x143aa09xx pair run extends to 0x143aa0c30 here, ids 0xb-0x19 = thirteen more owner '
        'classes)"', lo=1512, hi=1516),
    occ(182, '0x143aa0dd0–0x143aa0ddc',
        'The 14th sighting, in-place without a pool row: "FUN_142076270 (zone 1) carries an '
        'in-place XOR-8 decode gate over the page 0x143aa0dd0/0x143aa0ddc (DAT_143aa0ddb as the '
        'decoded-flag byte and &DAT_143aa0dd0[(uint)i & 7] as the 8-byte key ... the same '
        'per-record-salt family as the pass-178/179 0x143aa0xxx pages, here without a pool row '
        'so strscan cannot see it)"', lo=1521, hi=1521),
    occ(183, '0x143aa0df8–0x143aa0e9c',
        'The 15th-20th sightings, all in-place/strscan-blind: the byte-identical worker-submit '
        'quintet FUN_14209d850/14209d900/14209d9b0/14209da60/14209db10 over five consecutive '
        'key/page pairs 0x143aa0df8-e04 .. 0x143aa0e58-e64 plus FUN_1420a7b00 over '
        '0x143aa0e90/e9c feeding FUN_141c2de70\'s singleton install', lo=1528, hi=1534),
    occ(184, '0x143aa0ea8–0x143aa120c',
        'The run\'s densest: the 10 named strscan pages (the teEFFECT_COMPONENT_FLAG_* and '
        'Preroll/HandleLoop telemetry installs — "function-local debug-name installs ... never '
        'stored in a pool row strscan can count") plus "the 0x143aa0xxx in-place family\'s '
        '21st-40th sightings" (the per-body decodes 0x143aa0ea8/eac .. 0x143aa1200-120c, '
        'including the 0x21-length effect-system singleton name install '
        'FUN_141c4b050(&DAT_1441bd500, &DAT_143aa10dc, 0x21, 200, 0, 0x20))', lo=1535, hi=1541),
    occ(187, '0x143aa18c8–0x143aa195b',
        'The in-place family continues: the obfuscated-page init FUN_1420ff620 (the '
        'DAT_143aa18d3-gated XOR stream + the FUN_141c4b050(&DAT_1441bfc48, &DAT_143aa18d4, 1, '
        '0x10, 0, 0x80) pool-page install), the 0x80-block allocator\'s 0x143aa18eb/18ec page, '
        'the page rotate\'s 0x143aa190b page, the 0x100-slot map init\'s 0x143aa195b page, and '
        'the name-gated upsert head\'s third obfuscated page at 0x143aa1240', lo=1555, hi=1562),
    occ(188, '0x143aa1a70–0x143aa1bb0',
        'Four decoded pages + new families: the render cvar/telemetry strings 0x143aa1a70/aa0 '
        '("render.RefractionDetail 0", \'render.CaptureEXR "%s" lighting translucency post '
        'SceneKey %d\' — FUN_142125340, the "0xC22AB54C"-tagged telemetry/log sink), the '
        'job-lambda name pages 0x143aa1b00/1b18 (FUN_14212e5b0\'s 6-thread quadtree job '
        'dispatcher), the PreventSleep pages 0x143aa1b48..b60, and the error-path page '
        '0x143aa1bb0/1bb8/1bbc (FUN_142124f80, the DAT_14339542c gate)', lo=1563, hi=1571)])

continue_with('INV-0046', [
    occ(180, '0x142044960–0x14205c300',
        'The standing ladder as "the pervasive per-function prologue of the whole belt" (the '
        '0x1e2421a4798a328 manager ladder in nearly every function, the func_0x000142001f80 + '
        'popcount/bit-mix ladder + the (x<<0x2b|x>>0x15)&-idx object-resolve fold as the '
        'belt\'s standard object-resolve prologue), the &UNK_142f7aa08-keyed 0xdf/0xd1/0xcf '
        'byte-mix gate in FUN_142047580, the 0xd6b5dc5b0813de25-keyed ladder + DAT_143848a46 '
        'tail in FUN_14205ae90 ("the belt\'s second obfuscated key set"), and the '
        '((_DAT_1439aef88 + ...) ^ ...) + 0x820b88e340ab6eb0 manager-ladder slot resolves',
        lo=1503, hi=1511),
    occ(181, '0x14205c910–0x142073d20',
        'The third obfuscated manager-ladder key set first sighted: "the 0x6c3aa1633857406a-'
        'offset obfuscated manager-slot family (FUN_142066d40/142067ef0/1420692f0/14206db20 — '
        '(vt + 0x6a8) ^ 0xb441a9797379a3c4U ^ 0x4d06fcd25c0c008e slot table, ^0xc5102744c98c2a74 '
        '+ 0xa988e85c683069ca key — a third obfuscated manager-ladder key set, distinct from the '
        'pass-180 0xd6b5dc5b0813de25 set and the pass-178/179 1e2421a4798a328 set)"; the '
        '((uVar8 >> 0x2d | uVar8 << 0x13) + 0xbb5ec8d8c77352cb) +0x840-lane ladder in '
        'FUN_14205cc70; the fourth ladder-key table _DAT_1439af010 in the 0x2ad0-B owner dtor '
        'pair', lo=1512, hi=1520),
    occ(182, '0x142074c40–0x14208d010',
        'Two new obfuscated-lookup forms: "the owner-table fold (v ^ 0x73cc01350b9bc072) + '
        '0x704e4dbd364c5bd3 >> 0x26 | *0x4000000 over the table pair 0x18317a531d116c0c/'
        '0x18317a531d116c14 (FUN_142076b00/142076e40/14207b4d0\'s id->owner probe — the '
        'pass-178 0xb9e8ebfc25914309 owner fold\'s table half, now read)" and "a third '
        'manager-table address _DAT_1439aeff0 (after the pass-178 0x1439aef88 and pass-181 '
        '0x1439af010)"; the (lVar7 + 0x8de7b99822d387df ^ 0x8ef3269b22f53799) + '
        '0xb9e8ebfc25914309 owner fold third sighting in FUN_142096210', lo=1521, hi=1527),
    occ(183, '0x1420909b0–0x1420a9630',
        'The owner-table fold "now the belt\'s standard id->owner probe, first read at pass 182 '
        '— here in FUN_14209b720, FUN_14209bfa0, FUN_14209c420, FUN_14209dbc0, FUN_14209aed0, '
        'x2+ per body"; the (v^0xeb)+0x2d1d7705 name-window prologue in FUN_142065d60\'s '
        'grammar re-sighted', lo=1528, hi=1534),
    occ(188, '0x1421296e0–0x1421296e0',
        'A second anti-tamper ladder variant: "FUN_1421296e0 (zone 6) carries a second ladder '
        'variant: (x>>0x2d|x<<0x19)+0xbb5ec8d8c77352cb ^ *(_DAT_143b79598+0x104) ^ '
        '0xd6b5dc5b0813de25 -> func_0x0001405c0e10 -> DAT_143848a46 (the +0x104 key slot beside '
        'the standard +0x198)"; the _DAT_1439aefc0 != 0x41df3cd2b046bec3 manager null-stamp '
        're-sighted in FUN_14212ee00', lo=1570, hi=1570)])

continue_with('INV-0057', [
    occ(183, '0x1420a6250–0x1420a6f70',
        'The hash-A-variant ladder re-sighted: "a hash-A-variant ladder k*0x40000 + ~k -> '
        '(>>0x1f^)*0x15 -> (>>0xb^)*0x41 -> (>>0x16^) & 0x7fffffff in FUN_1420a6250/'
        'FUN_1420a6f70 (the pass-146 nav-tier ladder\'s exact form — its first re-sighting in '
        'the model belt)" — the 0x10-B row map get-or-insert', lo=1533, hi=1534),
    occ(185, '0x1420da530–0x1420db980',
        'The family F ladder *0x1001+0x7ed55d16 sighted as the rig tier\'s intrusive-map hash '
        '(see INV-0229); the hash-A re-sighting this pass is the owner-table fold (INV-0046\'s '
        'class) — the rig/controller belt\'s maps use the family-F ladder instead', lo=1546,
        hi=1546)])

continue_with('INV-0075', [
    occ(184, '0x1420b1860–0x1420b1860',
        'The hash-C ladder re-sighted: "the hash-A get-or-create — the exact pass-31/146 ladder '
        'k*0x200000+~k -> >>0x18^ *0x109 -> >>0xe^ *0x15 -> >>0x1c^ *0x80000001, the 0x20-B row '
        'create, FUN_140623720 insert" (FUN_1420b1860) — the pass-31/146 ladder is hash C\'s '
        'form', lo=1536, hi=1536),
    occ(185, '0x1420d6e60–0x1420e3fd0',
        'Hash-C dispatcher re-sightings: FUN_140599670 in the target-kill trace FUN_1420d6e60 '
        '("FUN_140599670 the hash-C") and in the near/far eval FUN_1420e3fd0; the 0x9c-key '
        'fold + FUN_1420720e0 chain of the named-target resolver', lo=1544, hi=1548),
    occ(188, '0x142128e80–0x1421292e0',
        'The hash-C close in the move-threshold gates: "FUN_140599670(&local_4a8) hash-C close" '
        '(FUN_142128e80/FUN_1421292e0, the 4-fan event flush)', lo=1568, hi=1568)])

continue_with('INV-0229', [
    occ(182, '0x142084dc0–0x14208a140',
        'The family-F ladder first sighted in the model belt as "a murmur-style bone-id hash '
        'ladder (k*0x1001 + 0x7ed55d16) -> (>>0x13 ^ k ^ 0xc761c23c) * 0x21 -> ((+0x165667b1)'
        '*0x200 ^ (+0xe9f8cc1d))*9 + 0xfd7046c5 -> (>>0x10 ^ 0x355a4f09 ^) & (cap-1) & '
        '0x7fffffff (FUN_142084dc0/FUN_14208a140 x3 — the bone/constraint-id map probe, the '
        'belt\'s fourth distinct hash family after hash-A/B/C and the Geo ladder)" — the '
        'ladder\'s constants are family F\'s', lo=1521, hi=1527),
    occ(183, '0x142095e70–0x1420a5f00',
        'The murmur ladder "now seen in three more bodies: FUN_142095e70\'s deferred-rebuild '
        'probe, FUN_1420a5ba0/FUN_1420a5ca0\'s 0xc-B-row map" — the 0xc-B hash-row get-or-'
        'insert FUN_1420a5ca0 ("the murmur ladder ((cap-1) & hash) bucket, the chain walk, the '
        'free-list pop") and the rehash FUN_1420a5f00 ("the FUN_1420997f0 sibling")', lo=1528,
        hi=1534),
    occ(185, '0x1420da530–0x1420db980',
        'The rig tier\'s "*0x1001+0x7ed55d16 hash family" read as its own get-or-insert trio '
        'FUN_1420da530/da6a0/da800 (the 0xc-B chain rows, the 0x18/0x10-B value rows, the '
        'cap-1 & bucket)', lo=1546, hi=1546),
    occ(186, '0x1420e85f0–0x1420e85f0',
        '"the inline *0x1001+0x7ed55d16 ladder (the pass-185 hash family, here as the in-body '
        'get-or-probe over the +0x120 cap — the belt\'s own copy of FUN_1420da530\'s hash, '
        'evidence the hash family is inlined at consumers, not only called)" in the rig-request '
        'countdown FUN_1420e85f0', lo=1552, hi=1552)])

continue_with('INV-0062', [
    occ(183, '0x14209d750–0x14209db10',
        'The belt\'s async job face: "the in-place XOR-8 worker-submit quintet ... the job-'
        'submit tail (x5 byte-identical): the +0x12e worker count loop with the LOCK-guarded '
        '+0x140 counters, the _DAT_1441880d0 global tick, the +0x128 = 0x400 lazy barrier + '
        'FUN_141c5c3d0\'s wait (pass-154\'s 724-caller barrier), FUN_141c69110\'s signal, and '
        'the _DAT_144187fe8 two-path drain (FUN_141c86590\'s inline vs FUN_141c875f0/141c87a10\'s '
        'deferred list)"', lo=1532, hi=1532),
    occ(188, '0x14212e5b0–0x14212ebb0',
        'The job-lambda machinery re-sighted: "func_0x000141c24990(FUN_14212ebb0, 0x18, '
        '&DAT_143aa1b0c) — the job-lambda allocator" with {param_2, param_1, index} closures '
        'and "FUN_141c68c10(param_4, local_78, count) — the job-queue submit" (the 6-thread '
        'quadtree job dispatcher); the doubling backoff uVar11 < 0x11 ? uVar11*2 : 1 + '
        'func_0x000141c48940(0) in FUN_14212f060\'s job-wait loop', lo=1569, hi=1569)])

continue_with('INV-0084', [
    occ(182, '0x14207b6b0–0x14207e360',
        'The three row-bank quicksorts: FUN_14207b6b0 (the recursive child-tree walker + '
        '0x60-row sort with the (b^c)&1^b obfuscated flag-byte swap), FUN_14207b8f0 ("the '
        '0x90-B-row quicksort master — median-of-three + insertion over the bone-bank rows") '
        'and FUN_14207e360 (the 0x80-B-row target-bank sort)', lo=1523, hi=1524),
    occ(183, '0x14209a5b0–0x1420a7320',
        '"The introsort core" FUN_14209a5b0 (0x20-B rows, comparator callback param_3 — '
        'median-of-three, the 0x1e-threshold quicksort, the 64-deep explicit stack, the '
        'insertion tail) and its 2-byte-row sibling FUN_1420a7320 (the +0x10 + idx*0x14 key)',
        lo=1530, hi=1534),
    occ(184, '0x1420c2ad0–0x1420c2ad0',
        'The 0xc-stride introsort (12-B rows, short key at +10) — "the FUN_14209a5b0-class '
        'family\'s third member"', lo=1540, hi=1540),
    occ(185, '0x1420d2330–0x1420d2330',
        'The 12-B-row introsort FUN_1420d2330 (short key +0x8, float key +0x4, the tiebreak '
        '+0x0) — "the FUN_1420c2ad0-class family\'s fourth member"', lo=1544, hi=1544)])

continue_with('INV-0154', [
    occ(185, '0x1420c8a50–0x1420e4240',
        'The intrusive-handle release over &DAT_1441b8130 as the tier\'s spine: '
        '"FUN_141fd7050 x28 the intrusive-handle release (pass-185\'s handle table — every '
        'observe/release pair goes through it)" and the func_0x000141fd6a50 + FUN_141fd3970 '
        'version-resolve pair', lo=1542, hi=1548),
    occ(186, '0x1420e5920–0x1420e5b80',
        'The 0x38-B result-row dtor/register FUN_1420e5920\'s "FUN_141fd7050(&DAT_1441b8130, '
        'uVar2, param_1+3) intrusive-handle release (pass-185\'s handle table) for the +0x18 '
        'slot"; the two/three-slot observer dtors\' func_0x000140578190(&PTR_PTR_143a01d18) '
        'slot-release idiom', lo=1549, hi=1549),
    occ(188, '0x14212f360–0x14212f660',
        'The handle-path distance FUN_14212f360 ("func_0x000141fd6a50 + FUN_141fd3970 version, '
        'the FUN_141b58410/0x141b58b40/0x141b586f0/0x141b58b20 handle-walk family (new)") and '
        'the 0x20-B row retain/release/copy family over the track-row refcounts', lo=1569,
        hi=1569)])

continue_with('INV-0253', [
    occ(182, '0x142f860e0–0x143110d50',
        'The obfuscated-quat family widens: "the slerp basis bands 0x143110d50..d7c + '
        '0x142f860e0..ec (the quaternion-basis const pair, a new band)" beside the standing '
        '0x143a1aa00..0c set, and the ^0x143a1aaXX-masked quaternion decode x3 as the '
        'belt-standard three-form (raw/inverse/position)', lo=1525, hi=1526),
    occ(183, '0x143a1aa10–0x143a1aa10',
        'The second decode band first fully read: "the +0xe0..+0xec basis decode (the '
        '^0x143a1aa10..38 second decode band — the belt\'s axis-pair idiom, first fully-read '
        'sighting)" in FUN_14209ea70', lo=1528, hi=1532),
    occ(186, '0x143a1a9f0–0x143a1aa3c',
        'The family\'s widest reading: "the 0x143a1a9f0..a1a9fc quat-xor Newton band (the '
        'pass-185 _DAT_143a1aa00..0c family\'s neighbour — same obfuscated-quat grammar)" in '
        'FUN_1420e81c0, the 0x143a1aa10..0x143a1aa3c obfuscated-axis quaternion band ("a '
        '12-qword rotation table — the 0x143a1aa00..0c family\'s own rotation extension") in '
        'FUN_1420eaef0, and the 0x143a1a9f0..fc band as "the row-standard" in '
        'FUN_1420ed780 — "the obfuscated-quat bands: new constant rows beside the known '
        '0x143a1aa00..0c set — the obfuscated-quat family is wider than pass 185 recorded (12 '
        'more qwords)"', lo=1549, hi=1554),
    occ(188, '0x143a1aa10–0x143a1aa3c',
        'The 16-entry quat-xor band re-sighted: "the 0x143a1aa10..0x143a1aa3c 16-entry '
        'quat-xor band" in the weighted-pick install row FUN_142124520 and the 12-matrix build '
        'FUN_142133da0; the 0x143a1a9f0..fc pair in the dual-doc row pair FUN_14211fea0', lo=1565,
        hi=1570)])

continue_with('INV-0390', [
    occ(181, '0x142069710–0x14206b500',
        'The render-math band read as the camera-like object family: the 0x2c8-B '
        'camera-like object ctor FUN_142069710 (x22 callers, the near/far/aspect matrices), '
        'the 0x2c8-B row copy, "the frame-normalize master" FUN_142069a20 (x19 callers — the '
        'orthonormality test, the rsqrtps Newton, the FOV clamp, the degenerate reset), the '
        'orthonormal fix, the projection init, the frustum build, the projection apply '
        'FUN_14206a1b0 (x9), the no-scale arm FUN_14206a2b0 (x8), the degenerate test, the '
        'matrix rebuild FUN_14206a4a0 (x12), the view transform wrappers, "the view/projection '
        'matrix master" FUN_14206a720, the row-batch transform FUN_14206ab80 and the camera '
        'apply FUN_14206afe0 — the belt\'s camera family whole', lo=1516, hi=1516),
    occ(184, '0x1420b5580–0x1420b5580',
        'The distance test re-sighting: "\'the Preroll Start/End\' effect-entity tick master '
        'FUN_1420b5580" calls "the distance test (func_0x000142075870 — pass-182\'s projection '
        'sub-belt)" (the pass-184 member, called from FUN_1420b5580 and FUN_1420b82b0\'s '
        'transform test)', lo=1537, hi=1537)])

continue_with('INV-0399', [
    occ(186, '0x1420e5ed0–0x1420ec670',
        'T95-5\'s first consumer read: "the giants\' 17-group walk calls func_0x0001421c78a0 + '
        'FUN_1421cd8a0 — the schema API\'s writer form is now evidenced from the consumer side '
        '(the FUN_1421cd8a0(type, buffer, key) call at chunk_1549.txt:3945/2721/2703/3884 etc.); '
        'the API\'s own bodies (chunks 1596-1599) remain unread; the thread stays open but '
        'gains its first consumer grammar" — "evidence for the API\'s shape: 1421cd8a0 is the '
        'typed-field writer the descriptor tier generates"; the 17 groups x 0x18 rows say the '
        'request doc has a 17-section schema', lo=1549, hi=1554),
    occ(187, '0x1420f9c40–0x14210d610',
        'The second and third in-range consumers: the S-box digest master FUN_1420f9c40\'s '
        '17-group schema walk ("the same &DAT_14328d4b0 table ... closing on the 17-group '
        'schema walk calling func_0x0001421c78a0 + FUN_1421cd8a0 (T95-5\'s second in-range '
        'consumer)" with FUN_1420fd010 storing the digest at +0x1d0 — "evidence the S-box '
        'digest is the per-request content hash the schema walk then replays") and the font '
        'draw install FUN_14210d610\'s schema-API call chain '
        'FUN_1421cd960/0x1421cdfd0/0x1421c30b0/0x1421c3160 ("T95-5\'s third in-range consumer '
        'sight")', lo=1556, hi=1561),
    occ(188, '0x142127fe0–0x142127fe0',
        'A new in-range consumer of the schema API neighborhood: "FUN_1421c36a0 (called from '
        'FUN_142127fe0\'s camera init): a 0x1421c schema-API-band call (T95-5\'s four-chunk '
        'territory at 1596-1599)"', lo=1567, hi=1567)])

continue_with('INV-0436', [
    occ(181, '0x142064510–0x142064510',
        'The model-instance factory call site: FUN_142064510\'s "FUN_142cc3d90 model create '
        '(the 0x2ad0-B model-instance object\'s factory, the pass-172 FUN_142cc3d90 far target '
        'now read as a call), the FUN_14155c1e0 frame init, the func_0x000142e47a30 bone-count '
        'read, the FUN_142cd7200 material init ... the FUN_142cb3940 sub-object install, the '
        'FUN_142cd7b20 close" — the model create masters A/B/C over the 0x140c75730/140c75b20 '
        'model-header reads', lo=1515, hi=1515),
    occ(182, '0x142076b00–0x14208d010',
        'The model-header family as the frame masters\' front: "the bone-table walks '
        '(func_0x000141b3c840/141b3d060/141b3cdb0/141b3cd40), FUN_141b3b000 bone index, the '
        'murmur-ladder bone-id hash x2" in FUN_142084dc0; "the model-header reads '
        'FUN_140c75730/140c75b20" in FUN_142080bd0 and FUN_14208d010\'s bone-table walk '
        '(func_0x000141b3d060/141b3c840/141b3d1c0)', lo=1524, hi=1527),
    occ(184, '0x1420c45e0–0x1420c45e0',
        'The model-header doc walk in the random-draw target attach master: "the +0x250 doc '
        'walk: FUN_140c75b20/140c75730 (the 0x140c7 model-header family), '
        'func_0x000141b3d1c0 bone walk, the +0x1e0 sub-list\'s 0x38-B model rows"', lo=1540,
        hi=1540),
    occ(188, '0x142128060–0x142128500',
        'The bone/doc resolvers as the effect-modifier spine: the 0x142cb API octet in use '
        '("func_0x000142cb3fc0/0x142cb5040 (state get/set), func_0x000142cb9e20/0x142cb9bb0/'
        '0x142cba550 (value reads), func_0x000142cbacf0/0x142cba9a0/0x142cbaf90 (value '
        'writes)") in FUN_142128060 and the child-walk family func_0x000142cb9d60/0x142cba180/'
        '0x142cc59a0 in FUN_142128500', lo=1568, hi=1568)])

continue_with('INV-0437', [
    occ(181, '0x14205fb00–0x14205fb00',
        'The anim-release as the render-object tick\'s close: "FUN_141b251d0 x13 the '
        'anim-release" (the 0x58-B owner tick FUN_14205fb00) and the get-or-clone\'s '
        '"FUN_141b251d0 old-object release"', lo=1513, hi=1513)])

continue_with('INV-0439', [
    occ(186, '0x1420e5ed0–0x1420e5ed0',
        'The S-box cascade over the same table: "the &DAT_14328d4b0 256x8-qword S-box table '
        '(the mode-4 arm\'s substitution ladder, indexed &DAT_14328d4b0 + (byte)x * 8 — first '
        'sighting of an S-box-style table in the runtime era ... ~64 rounds per block, closing '
        'in func_0x000141c697a0)" — the pass-148 CRC-64 T-table read as the request format\'s '
        'checksum/serial-number generator', lo=1549, hi=1550),
    occ(187, '0x1420f9c40–0x1420fd010',
        'The S-box digest master read as its own 70,498-B unrolled entry: "the same '
        '&DAT_14328d4b0 256x8-qword table pass 186 named, here as its own fully unrolled '
        'entry ... 63 rounds per row block ... then the 17-group schema walk" with '
        'FUN_1420fd010 storing the return at +0x1d0; the filler crossref: "crossref.py '
        '14328d4b0 lists 20 namers / 16 chunks (2198 hits corpus-wide; the top namers '
        'FUN_141de50d0 x255 @1371 and the five pass-186 giants x277), so the filler is likely '
        'in the 0x1421b/0x1421c band @1594-1595"', lo=1556, hi=1558),
    occ(188, '0x14212fe00–0x14212fe00',
        'The digest consumer read again: "FUN_1420fd010(param_3) the digest-store (pass '
        '187\'s — the S-box digest at +0x1d0 read here as the table version)" in the '
        'track-table apply master FUN_14212fe00', lo=1569, hi=1569)])

continue_with('INV-0453', [
    occ(181, '0x14206c6d0–0x14206c6d0',
        'The fourth manager-table address: "the ((_DAT_1439af010...)...)+0x820b88e340ab6eb0 '
        'manager (vt+0xb0) close (the fourth ladder-key table _DAT_1439af010 — a second '
        'manager-table address, after _DAT_1439aef88)" in the 0x2ad0-B owner dtor pair', lo=1517,
        hi=1517),
    occ(182, '0x14207ad90–0x14207ad90',
        'The third manager-table address: "the installer with the third manager-table address '
        '_DAT_1439aeff0 (((_DAT_1439aeff0 + 0xb2485ad1cf871d2cU ^ 0x89d3e0b8c0994abf) + '
        '0x820b88e340ab6eb0 — the same fold form as the pass-178 0x1439aef88 and pass-181 '
        '0x1439af010 tables, a third BSS row)"; boundary note: "the three manager-table '
        'addresses read so far (0x1439aef88/0x1439aeff0/0x1439af010) suggest the '
        '0x1439ae...-0x1439af... BSS band is a manager-table array; the 0x18317a531d116c0c/'
        '...c14 pair is its obfuscated index"', lo=1523, hi=1527),
    occ(184, '0x1420b4e80–0x1420b4e80',
        'The ping-pong volume-texture swap: "the _DAT_1439aef88 + 0xb2485ad1cf871d2c ^ '
        '0x89d3e0b8c0994abf + 0x820b88e340ab6eb0 obfuscated manager deref, (vt+0x8b0) release '
        '/ (vt+0x8a8) create mode 2 — the pass-173 ping-pong pair re-sighted"', lo=1537, hi=1537),
    occ(188, '0x14212ee00–0x14212ee00',
        'The manager null-stamp: "the _DAT_1439aefc0 != 0x41df3cd2b046bec3 manager null-stamp '
        '(pass 150\'s obfuscated-deref family)" in the flush FUN_14212ee00', lo=1569, hi=1569)])

continue_with('INV-0462', [
    occ(181, '0x14205c910–0x142073d20',
        'The handle resolver as the belt\'s id->object map: "FUN_141c524c0 x29 the '
        'type-object barrier (the schema-era type resolver, now the belt\'s object-id -> '
        'type-object map get)" — the pass-154 handle resolver FUN_141c524c0 (63,444 B, 240 '
        'callers) is the spine\'s second most-called target', lo=1512, hi=1520),
    occ(186, '0x1420e4aa0–0x1420ec670',
        'The resolver as the request belt\'s doc resolve: "FUN_141c524c0 x26 the type-object '
        'resolve (the pass-179/184-era FUN_14209d740-class doc walker — every adapter resolves '
        'its per-request doc through it)"', lo=1549, hi=1554),
    occ(188, '0x1421129b0–0x142139a70',
        'The resolver\'s doc-slot form: "FUN_141c524c0 x16 the doc-slot resolve" (the '
        'request-row belt\'s spine)', lo=1563, hi=1571)])

continue_with('INV-0469', [
    occ(180, '0x142044960–0x14205c300',
        '"FUN_141c5c3d0 x12 the lazy-init barrier" — the update/install belt\'s spine '
        '(FUN_142013520-class)', lo=1503, hi=1511),
    occ(181, '0x14205c910–0x142073d20',
        '"FUN_141c5c3d0 x11 the lazy-init barrier" (the render-object belt\'s spine)', lo=1512,
        hi=1520),
    occ(185, '0x1420c8a50–0x1420e4240',
        '"FUN_141c5c3d0 x20 the lazy-init barrier (the 0x400-slot LOCK — the belt\'s per-object '
        'init gate)" — the rig/controller tier\'s spine', lo=1542, hi=1548),
    occ(186, '0x1420e4aa0–0x1420ec670',
        'The barrier in the request belt\'s 0x400-gate form (the +0x128 = 0x400 lazy barrier '
        '+ FUN_141c5c3d0 wait idiom of the worker-submit tail, pass-183\'s grammar)', lo=1549,
        hi=1554),
    occ(188, '0x142130240–0x142130370',
        'The LOCK-gated wrappers FUN_142130240/1302a0/130300/130370 — "the FUN_141c5c3d0 token '
        'acquire/release pair" over the pass-187 row ops', lo=1569, hi=1569)])

continue_with('INV-0486', [
    occ(184, '0x1420b1d90–0x1420bb030',
        'The dataflow evaluator as the effect belt\'s channel source: "the per-type initial '
        'loads: type 1 -> FUN_141ce8350 (dataflow eval), 2 -> FUN_141ce86b0, 3/4 -> '
        'FUN_141ce8a70 (the pass-157 interpreter twin), else FUN_141c23430 bitset — the '
        'dataflow evaluator as channel source"; the spine: "FUN_141ce8a70 x17 the dataflow '
        'interpreter twin (pass-157\'s ~170-KB evaluator — now the effect belt\'s '
        'channel-value source), FUN_141ce8350 x14 the dataflow eval"', lo=1535, hi=1538),
    occ(185, '0x1420c8a50–0x1420e4240',
        '"FUN_141ce8350 x27 the track-key resolver (the 0x141d9-band curve sampler, zone 7\'s '
        'ubiquitous per-call value lookup)" — the rig tier\'s value half', lo=1542, hi=1548),
    occ(187, '0x14210f030–0x14210f5f0',
        'The evaluator as the scatter belt\'s doc-value source: the curve-follow apply '
        'FUN_14210f030 ("the 4-id doc walk with FUN_141ce8350"), the parented transform apply '
        'FUN_14210f5f0 ("the FUN_141ce8350 doc call")', lo=1562, hi=1562),
    occ(188, '0x1421129b0–0x142139a70',
        'The resolver halves as the 0x14211-0x14213 belt\'s spine: "FUN_141ce8350 x56 the '
        'track-key resolver + FUN_140b92500 x47 the entity-row resolver (the two resolver '
        'halves of every doc-row read)"; the dataflow far member FUN_141cef6c0 in the '
        'camera-state read FUN_142126830', lo=1563, hi=1571)])

continue_with('INV-0602', [
    occ(180, '0x1420448c0–0x14205c300',
        'The tier\'s third quarter read whole: "This is T179-1\'s first read — the '
        '0x1420448c0+ state-apply/registry belt the pass-179 giants called into (the NEXT.txt '
        'watch item), now read whole: the scene object\'s shape/collision resource runtime"; '
        'T179-1 CLOSED', lo=1503, hi=1511),
    occ(181, '0x14205c300–0x142073d20',
        'The fourth quarter: "This is T180-1\'s first read — the 0x14205c300+ belt the '
        'pass-180 record pointed at ..., now read whole: the model-view / render-object '
        'scene-attachment runtime" (the consumers of pass 180\'s shape/collision producers)',
        lo=1512, hi=1520),
    occ(182, '0x142074c40–0x14208d010',
        'The tier continues into its animation half: "it opens into the tier it serves: the '
        'skeleton-model init / constraint-solve / pose-blend / IK-chain runtime (the '
        'model-view owner\'s animation half, the machinery the pass-181 FUN_14206fdb0/'
        'FUN_142070ab0 pose masters dispatch into)"', lo=1521, hi=1527)])

continue_with('INV-0606', [
    occ(180, '0x14205c300–0x14205c300',
        '"FUN_141ffab90 x14 the transform/quaternion reader" (the call-target spine — the '
        'world-pose source of the whole shape/collision belt)', lo=1503, hi=1511),
    occ(182, '0x142074c40–0x14208d010',
        '"FUN_141ffab90 x13 the transform reader (pass-178\'s reader, the world-pose source '
        'of every solve)" — the solver quartet\'s spine', lo=1521, hi=1527),
    occ(185, '0x1420c8a50–0x1420e4240',
        '"FUN_141ffab90 x14 the transform reader" — the audio-attach/rig belt\'s spine', lo=1542,
        hi=1548),
    occ(188, '0x142131970–0x142139a70',
        '"FUN_141ffab90" in the 6-slab occlusion/LOD pick master FUN_142131970, the 12-matrix '
        'build FUN_142133da0, the audio-actor masters and the nearest-row pick master — the '
        'HUD/audio-actor/UI tier\'s transform source', lo=1570, hi=1571)])

continue_with('INV-0624', [
    occ(181, '0x142060b10–0x142066500',
        'The 0x30-B notify-row factory run continues: the thirteen factories '
        'FUN_142060b10..FUN_142066500 "each allocate a 0x30-B row (FUN_141baff30(0x30)), '
        'decode two XOR-8 name pages, and register via FUN_141c4b050(row+2, &DAT_143aa0xxx, '
        '0x14, <size>, 0, id) where the <size> is the owner class\'s allocation size and the '
        '+1 id byte runs 0xb-0x19 (continuing the pass-180 run\'s 0x0-0xa)" — owner sizes '
        '0x58/0x40/0x30/0x30/0x40/0x20/0x20/0x40/0x28/0xc0/0xa0/0xc0/0xc0', lo=1513, hi=1516),
    occ(184, '0x1420b5360–0x1420b5360',
        'The named-singleton install form: "the effect-system init FUN_1420b5360 — the '
        '0x143aa10d0->0x143aa10dc decode, FUN_141c4b050(&DAT_1441bd500, &DAT_143aa10dc, 0x21, '
        '200, 0, 0x20) the named system singleton install" (the 0x21-length variant)', lo=1537,
        hi=1537)])

continue_with('INV-0629', [
    occ(180, '0x1420533f0–0x1420533f0',
        'The state-apply family read whole: "the state-apply master FUN_1420533f0 (8,952 B, '
        'size=116, x23 callers — the measure block\'s top call target x55): ... the belt\'s '
        'dirty-word engine, read at last (the 179 record\'s x78 top call target, here x55 — '
        'every state change in the shape/collision belt flows through this one 8,952-B body)" '
        '— the definitions the pass-179 record said lie ahead at chunks 1506-1507 (pass 180), '
        'now read', lo=1503, hi=1511)])

continue_with('INV-0613', [
    occ(184, '0x1420aff10–0x1420aff10',
        'The per-frame update master re-called: "the area-gather apply — FUN_142014880 '
        '(pass-178\'s per-frame update master) over the resolved region, the param_1[3] filter '
        'callback, the 49-KB stack frame"', lo=1536, hi=1536)])

# ---------------------------------------------------------------------------
# Write the part file: new entities first (address order), then continues.
# ---------------------------------------------------------------------------
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    out_path = os.path.join(root, 'inventory_parts', 'group_13.jsonl')

    # Sort new entities by the union of their occurrence spans (the merge
    # declares entity spans as that union, and ids must follow that order).
    def union_lo(e):
        lo = None
        for o in e['occurrences']:
            for p in o['address_span'].split('\u2013'):
                p = p.strip()
                body = p[2:] if p.startswith('0x') else p
                prefix = ''
                for ch in body:
                    if ch in '0123456789abcdef':
                        prefix += ch
                    else:
                        break
                v = int(prefix, 16)
                lo = v if lo is None else min(lo, v)
        return lo

    ents = sorted(ENTITIES, key=union_lo)
    for i, e in enumerate(ents):
        e['id'] = 'INV-%04d' % (630 + i)
        # rebuild field order to match the schema
        ents[i] = {
            'id': e['id'], 'name': e['name'], 'kind': e['kind'],
            'aliases': e['aliases'], 'summary': e['summary'],
            'confidence': e['confidence'],
            'address_span': e['address_span'],
            'first_pass': e['first_pass'], 'parent': e['parent'],
            'occurrences': e['occurrences'],
        }

    with open(out_path, 'w', encoding='utf-8') as f:
        for e in ents:
            f.write(json.dumps(e, ensure_ascii=False) + '\n')
        for c in CONTINUES:
            f.write(json.dumps(c, ensure_ascii=False) + '\n')

    n_occ_new = sum(len(e['occurrences']) for e in ents)
    n_occ_cont = sum(len(c['occurrences']) for c in CONTINUES)
    print('wrote %s: %d new entities (%d occurrences), %d continue directives (%d occurrences)'
          % (out_path, len(ents), n_occ_new, len(CONTINUES), n_occ_cont))

if __name__ == '__main__':
    main()
