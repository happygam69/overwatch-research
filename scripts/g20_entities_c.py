#!/usr/bin/env python3
"""Group_20 entities, part C: the second zstd instance, the UCRT #2, the
QR-code generator, the BNL_Browser/BNL_Scene out-of-process browser tier, the
atexit static-teardown registrar belt, and every remaining cross-belt continue
(the far-band re-identifications of passes 264-276)."""
from g20_common import ENGINE, occ, entity, continue_with

# ---------------------------------------------------------------- new entities

entity(
    'Embedded zstd compression library, second instance (full compressor, 273-275)',
    'library',
    ['the second zstd instance (T-NEW-273c, belt 0x142e6b9b0-0x142ebae20)',
     'the ZSTD_defaultCParameters table @0x143612cd0 + the ZSTD_selectBlockCompressor dispatch @0x143612b30',
     'the mls-specialized kernel grid + the row-matchfinder engine (274)',
     'the complete 27-head strategy grid + the btopt/btultra price-DP cores (275)'],
    'The second embedded zstd instance \u2014 the full library, unlike the passes 208-210 decompression-only instance (the two-instances pattern the binary already set with LZ4): 273 reads the frame/scheduling/profile layer (the zstd frame magic 0xfd2fb528, the dictionary magic 0xEC30A437, the 23-level cParams table, the 10-strategy\u00d73-dictMode block-compressor dispatch, the FSE/HUF entropy machinery, the multi-width Huffman bit-packer FUN_142e75220 the range max) and 274 the whole mls-specialized compressor kernel grid (the literals/sequence codec front, the fast/doubleFast/lazy mls families with the two byte-verified shims, the binary-tree search family, and the 33-kernel row-matchfinder engine \u2014 the five hash.h primes machine-verified in compiler-folded form); 275 reads the strategy heads (the complete {greedy,lazy,lazy2}\u00d7{noDict,dMS,dDS,extDict}\u00d7{chain,row} grid of 27 heads), the twelve BtGetAllMatches collectors + the selector, the btopt/btultra price-DP cores (FUN_142eb5920 43,322 B the range max), the LDM tier, the serializers and ZSTD_compressBlock_internal \u2014 with ZSTD_count_2segments the belt\u2019s one decompiler-resolved symbol ("Library: Visual Studio 2019 Release") and the belt CLOSED whole (docs/zstd2-tier.md); T-NEW-274b answered (ms+0x114 = targetLength).',
    'evidence',
    None,
    [occ(273, '0x142e6b9b0\u20130x142e75220',
         'The belt opens: "the second zstd instance \u2014 and this one has the full compressor (T-NEW-273c). Hard evidence: the zstd frame magic 0xfd2fb528 \u2026 the cParams table at 0x143612cd0 \u2026 = zstd\u2019s ZSTD_defaultCParameters, 23 levels \u00d7 4 src-size classes \u2026 the 30-entry fnptr table at 0x143612b30 (read from the image) = the 10-strategy \u00d7 3-dictMode block-compressor dispatch \u2026 the FSE spread step (N>>1)+(N>>3)+3 \u2026 the four seq-table modes \u2026 the 300-sample block splitter" + "the passes 208-210 zstd instance (the CASC download side) had no compressor; this second instance is the full library".'),
     occ(274, '0x142e76b20\u20130x142e9bee0',
         'The kernel grid reads whole: "the zstd#2 compressor-core read: the whole mls-specialized kernel grid (the literals/HUF front + the fast/doubleFast/lazy mls families + the binary-tree search family + the complete row-matchfinder engine + the strategy dispatch shims byte-verified)" \u2014 "the hash constants are zstd hash.h\u2019s five primes \u2014 machine-verified" (prime4/5/6/7/8bytes in compiler-folded form), 33 row-matchfinder kernels, the matchState layout fully mapped, "100.1% fill \u2014 the cleanest gap report of the read so far".'),
     occ(275, '0x142e9c520\u20130x142ebae20',
         'The belt CLOSES whole: "the zstd#2 belt CLOSES whole: 0x142e6b9b0-0x142ebae20 (T-NEW-273c)" \u2014 the 27-head strategy grid ("{greedy, lazy, lazy2} \u00d7 {noDict, dMS, dDS, extDict} \u00d7 {chain search, row matchfinder} minus nothing"), the bt collectors + the 12-entry selector, "FUN_142eb4b20 (31,223 B \u2026 the btopt core" + "FUN_142eb5920 (43,322 B \u2014 THE RANGE MAX, the btultra core", the LDM tier, ZSTD_compressBlock_internal, and "ZSTD_count_2segments (0x142eb6c30 \u2026 the corpus header itself names it \u2014 the only decompiler-resolved zstd symbol in the belt)"; T-NEW-274b answered (ms+0x114 = targetLength); docs/zstd2-tier.md.')])

entity(
    'MSVC UCRT #2 (second statically-linked CRT tail + the shared memcpy/memset kernel, 275-276)',
    'library',
    ['the second statically-linked MSVC CRT tail (T-NEW-275b)',
     'the CRT memory/EH kernel (memcpy FUN_142efe2b0 / memset FUN_142efe950 / memcmp / memchr)',
     'the mspdb140.dll PDB loader pair (the RTC source-line resolution)',
     'the EH4 FrameHandler4 funclet band 0x142f00174-0x142f01530'],
    'The second statically-linked MSVC CRT belt, interleaved with the QR family and the browser tier and closing at the final pass: the 275 tail (the __CxxFrameHandler3 wrapper, the _RTC_CheckStackVars/_RTC_StackFailure/_RTC_UninitUse set, the mspdb140.dll PDB loader/reader pair reading the registry\u2019s VisualStudio 14.0 ProductDir, the libm pow pair over the new 0x144777xxx-0x144779xxx polynomial band, the AVX expf/logf kernel, the strftime/expand_time/mbs family, and the identical-code-folded strtok twins) and the 276 core (the find/time/IO helpers with the CRT-named common_find_first_wide/convert_file_time_to_time_t, the memcpy/memset/memcmp/memchr kernels \u2014 memcpy = the most-referenced function of the entire corpus \u2014 the EH4 FrameHandler4 funclets with the 0x19930520/21/22 magic, and the Unwind@ funclet band): "the CRT tail is contiguous with the EH machinery to the end of .text".',
    'evidence',
    None,
    [occ(275, '0x142ebae20\u20130x142ec2260',
         'The tail opens: "a second statically-linked MSVC CRT tail carrying a complete QR-code generator" \u2014 the zone map: "the RTC reporter, the mspdb140.dll PDB loader/reader pair (FUN_142ebb9f8: registry \u2026 \\bin\\amd64\\MSPDB140.DLL, PDBOpenValidate5 \u2026 the RTC source-line resolution), and a libm pow pair" + the CRT/QR zone (the _wassert/_Strftime/expand_time/__acrt_strtok_s_novalidation set) + the compiler\u2019s identical-code-folding of the CRT duplicates.'),
     occ(276, '0x142efbc00\u20130x142f01530',
         'T-NEW-275b CLOSED: "the UCRT #2 extent: the second CRT belt runs from 0x142ebcb00 (275) through the find/time/IO helpers (0x142efdd4c-0x142efdfbc), the memcpy/memset/memcmp/memchr kernels (0x142efe2b0/0x142efe950/0x142efecf0/0x142efedd0), the EH4 core (0x142f00174-0x142f01530) into the unwind funclets \u2014 i.e. the CRT tail is contiguous with the EH machinery to the end of .text"; the CRT-named helpers read "Library Function - Visual Studio 2017/2019".')])

entity(
    'qrcodegen-shaped QR-code generator (payment-QR display path, 275)',
    'library',
    ['the whole QR-code generator (pass 275 zone 7, 11 entries)',
     'the Reed-Solomon ECC computer FUN_142ec0710 (GF(256) 0x11D)',
     'the 8-case mask applier + the zigzag data placer',
     'the format/version BCH writers (0x537/0x5412, 0x1f25)'],
    'The complete QR-code generator family read at 275 (mechanics evidence, identity inference): the Reed-Solomon ECC computer over GF(256) with the 0x11D primitive polynomial and the 41-version block tables, the 8-case mask applier, the zigzag data placer with the timing-column skip, the format-info BCH writer (generator 0x537, mask 0x5412), the alignment/version placer (version BCH 0x1f25, size 4*ver+17), the four-rule mask penalty scorer, the function-pattern drawer, the encode master (the L/M/Q/H capacity tables, the 0xEC/0x11 pad ladder) and encodeText (numeric/alphanumeric/byte mode with the base-45/base-10 packing and the "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:" charset) \u2014 "the complete pipeline of a QR-code generator in the Nayuki qrcodegen shape (inference: the exact library)"; the same band\u2019s payment-QR display path of the BNL SimpleCheckout tier (273).',
    'mixed',
    'BNL "SimpleCheckout" in-game checkout-browser tier (region\u00d7environment URL matrix, purchaseRequest JS bridge, 273)',
    [occ(275, '0x142ec02e0\u20130x142ec3900',
         'The family reads: "QR tier (11 entries, 0x142ec02e0-0x142ec2260): \u2026 the Reed-Solomon ECC computer FUN_142ec0710 (GF(256) with reduction term 0x1d = 0x11D&0xff \u2026 41 versions) \u2026 the 8-case mask applier FUN_142ec0af0 \u2026 the zigzag data placer \u2026 the format-info writer (10-bit BCH generator 0x537, mask 0x5412) \u2026 the mask penalty scorer \u2026 the function-pattern drawer (size 4*ver+17)" + "FUN_142ec2a30 (the QR encode master \u2026 the full ECC\u2192patterns\u2192zigzag\u2192mask-try pipeline), FUN_142ec3290 (encodeText \u2026 the alphanumeric charset \u2026 at 0x143b78250)" \u2014 "inference on the identity, evidence on the mechanics".')])

entity(
    'BNL_Browser/BNL_Scene out-of-process browser client tier (275-276, READ COMPLETE)',
    'subsystem',
    ['the BNL_Browser client + BNL_Scene service IPC tier (T-NEW-275a/275c, belt 0x142ec3ba0-0x142efb550)',
     'the browser client factory FUN_142ec3ba0 \u2192 FUN_142ec6000 (0xc98-B object)',
     'the task-queue vector push_back FUN_142ec3bc0 (callers=46)',
     'the launch/kill/watchdog state machine (5-20 s backoff, 6-error shmem breaker)',
     'the Shmem/MutexLock IPC kernel (the SDDL mutex belt + the pid-block allocator)'],
    'The Battle.net in-game browser tier, complete at the final pass: the client half (the 0xc98-B browser-client object, the {fn,ctx,dtor} task-queue closures under the mutex pair, the 21 copy/destroy dispatcher closures, the ready gate, the navigation gate, the 0x20-stride tagged-row JSON serializer with the 14-char SSO threshold, the browser message handler FUN_142ed1be0 with the service-0/client-1 "type" switch over 47 ids and the full init schema, the outbound setter band, the cookie table) and the scene half (the 0xf0-B scene-client object with the 32-callback table, the lifecycle tick state machine +0x6b8 with the exponential 5,000\u219220,000 ms relaunch backoff and the 6-error shmem circuit breaker, the %LOCALAPPDATA%\\Battle.net\\Scene directory, the CreateProcessW launch / TerminateProcess kill / watchdog, the CefClient-grammar --client/--width/--height/--cachepath/--crashme/--disablesandbox/--gpuluid command line, the BufferTexture/SharedTexture shmem band, the IME event set, the scene message handler\u2019s 32 ids) over the Shmem/MutexLock IPC kernel (the "<uid>_<scene>_msg.shmem"/"_asset.shmem"/"_bfr.shmem" names, the SDDL "D:(A;;GA;;;WD)(A;;GA;;;AN)" mutexes, the lock-file + CreateFileMappingA/MapViewOfFile binder, the pid-block allocator with the sequence-number CAS discipline); the tier\u2019s own log tags are "BNL_Browser"/"BNL_Scene"/"Shmem"/"MutexLock"/"FileIO"; the in-process HTML engine 273 predicted is definitively absent \u2014 "the tier is the client + supervisor of the out-of-process Battle.net-scene browser service" (docs/bnl-browser-tier.md).',
    'evidence',
    ENGINE,
    [occ(275, '0x142ec3ba0\u20130x142ec9600',
         'The client half opens: "the 0x142ec band is the BNL_Browser in-game browser client (evidence: strings)" \u2014 the browser client factory FUN_142ec3ba0 \u2192 FUN_142ec6000 (0xc98-B object), "FUN_142ec3bc0 (callers=46, the task-queue vector push_back \u2014 every async browser method posts a {fn, ctx, dtor} closure through it)", the callback validation catalogue ("required \u0027onConnected\u0027/\u0027onDisconnect\u0027, optional \u0027onWindowSizeRequested\u0027 \u2026 \u0027onBrowserReset\u0027 \u2026 every log line tagged \u0022BNL_Browser\u0022"), the service path resolver (the BlizzardBrowser strings), and "FUN_142ec84f0 \u2014 the connect/init \u2026 the browser runs as a separate BlizzardBrowser service executable".'),
     occ(276, '0x142ec9700\u20130x142efb550',
         'The tier CLOSES whole: "CLOSED (this range): T-NEW-275c \u2014 the BNL_Scene/BlizzardBrowser service tier whole (passes 275-276, belt 0x142ee62d0-0x142efb550)" + the client belt 0x142ec3ba0-0x142ee6260 \u2014 "T-NEW-273a is hereby fully resolved: the tier is the client + supervisor of the out-of-process Battle.net-scene browser service; the in-process HTML engine 273 predicted is definitively absent"; the CefClient-shaped launch flags ("--crashme/--disablesandbox/--usesharedtexture/--gpuluid \u2026 the CEF/Chromium CefClient flag grammar"), the Shmem/MutexLock kernel, and "the JSON grammar of the protocol is fully machine-checked \u2026 The 47 browser message ids + 32 scene message ids, every field name \u2026 read in the bodies above".')])

entity(
    'Atexit static-teardown registrar belt (~380 dtors, the BSS reverse index, 276)',
    'construct',
    ['the atexit teardown registrar belt 0x142f006f8-0x142f2c360 (276)',
     'the 311-B static-dtor army (FUN_142f01970-FUN_142f28bf0)',
     'the final function of the corpus FUN_142f2c360 (83 B, a static dtor)',
     'the internal project name Prometheus (three leaked build paths)'],
    'The binary\u2019s teardown half, read at the final pass: ~380 three-line static dtors over the 0x1439xxxx-0x1442f3xxx BSS \u2014 "each {vtable-set, 3x dtor-call, sentinel-store} via FUN_14055db40/FUN_141bdc430/FUN_141bdc3c0" \u2014 "the teardown half of the same registrar machine whose ctor half filled passes 1-136", their address order mirroring the BSS order of the statics they release ("a reverse-indexed map of the entire static-object layer"); the EH unwind funclet band ahead of it leaks three build paths (Oodle \u0027v:\\devel\\projects\\oodle2\\core\\oodlejob.h\u0027, the Wwise Dolby \u0027D:\\DEV\\Prometheus\\3rdPartyArchive\\Audiokinetic\\Wwise2022\\SDK\\plugins\\DolbyAtmosPlugin_v114\\src\\SoundEnginePlugin\\DolbyWwiseFX.cpp\u0027, the Enlighten \u0027c:\\dev2\\3rdpartyarchive\\enlighten\\enlightensdk-3.10.r.0_blizzard\\src\\enlightenapi\\libsrc\\geocore\\geovariant.cpp\u0027) \u2014 "the internal project name is Prometheus"; FUN_142f2c360 (83 B) is the last function of the entire corpus.',
    'evidence',
    'Startup type/object registry machine',
    [occ(276, '0x142f006f8\u20130x142f2c360',
         'The belt reads: "the atexit static-teardown registrar tail (chunks 2226-2227: ~380 three-line static dtors over the 0x1439xxxx-0x1442f3xxx BSS, each {vtable-set, 3x dtor-call, sentinel-store} via FUN_14055db40/FUN_141bdc430/FUN_141bdc3c0, ending at the last static dtor FUN_142f2c360 \u2014 which is also the last function of the corpus)" \u2014 "the ~380 three-line dtors are the _onexit/atexit registrations made by the same magic-static machinery that built the registry in passes 1-136".')])

# ------------------------------------------------------------------- continues
# -- 267 far-band re-identifications + CustomGame-era consumers

continue_with('INV-0400', [
    occ(267, '0x142d3c870\u20130x142d50300',
         'The CustomGame tier consumes the runtime: "the top call targets are \u2026 FUN_1423fd960/FUN_1423fda60 \u00d736/\u00d734 + FUN_142425bc0 \u00d733 + FUN_14241c6d0 \u00d726 + FUN_1423fcf20/FUN_1423fc380/FUN_1423fc210 \u00d726/\u00d726/\u00d726 (the protobuf 2.6.1 runtime family of the 0x1423fb-0x1423ff band, first read at passes 204-207 and 93-95 \u2014 the varint readers, the unknown-field walk, the arena thread-epoch gate, the check-fail formatter and thrower)".'),
    occ(268, '0x142d50600\u20130x142d7b660',
         'The runtime consumed end-to-end: "the full pb-2.6.1 runtime band (FUN_1423fe520 \u00d784, FUN_1423fe4c0 \u00d764, FUN_1424282d0 \u00d741, FUN_1423ff1f0 \u00d737, FUN_1423ff160 \u00d729 \u2026) \u2026 consumed at its designed site end-to-end".'),
    occ(273, '0x142e698a0\u20130x142e6b880',
         'The Battle.net.client pb tier re-uses the same runtime: "the shared CodedInputStream 0x1423fdxxx, repeated fields 0x14241xxx, FUN_142425050 \u2026 the 199-era BNetCommon pb runtime" \u2014 the third generated consumer belt of the group.'),
])

continue_with('INV-0096', [
    occ(267, '0x142d25790\u20130x142d3c870',
         'The doc engine\u2019s JSON face: "the 5-kind push to the JSON DOM emitters of pass 43 (FUN_141940c00 bool, FUN_141940ea0 int, FUN_141940e00 float, FUN_141941360 the 0xd80000000000000-tagged handle, FUN_14193e0d0 array) \u2026 the doc\u2192JSON serializer" + "the JSON DOM store of pass 262\u2019s 0x142ca presence engine" (the FUN_141944000() global-instance fetchers).'),
    occ(273, '0x142e61460\u20130x142e68b70',
         'The two-library distinction: "This is distinct from the pass-43 JSON DOM tier at 0x140673120 (FUN_140674f90/FUN_140672490 here are the pass-43 helpers re-sighted \u2014 the two libraries coexist)" \u2014 rapidjson is the second JSON DOM.'),
])

continue_with('INV-0075', [
    occ(267, '0x142d2cf30\u20130x142d2cf30',
         'The hash-C probe at the doc tier\u2019s core: "FUN_142d2cf30 (\u00d796, the tier\u2019s most-called engine function): the id lookup \u2014 the 0xd80000000006161-tagged hash-C probe h=(k*0x200000+~k)\u2026& (cap-1) over the 0x143281554-era table + the 4-way RTTI fetch \u2014 the id\u2192enum/int/handle/string resolver".'),
])

continue_with('INV-0047', [
    occ(267, '0x142d2cf30\u20130x142d2cf30',
         'The pass-29/31/42 far anchor 0x142d2cf30 is read at pass 267 as the schema-doc tier\u2019s id lookup (the \u00d796 most-called engine function, the 0xd80000000006161-tagged hash-C probe + the 4-way RTTI fetch) \u2014 the doc engine\u2019s member-id resolver, not a console-variable reader.'),
])

continue_with('INV-0067', [
    occ(267, '0x142d2cf30\u20130x142d2cf30',
         'The pass-39 far anchor 0x142d2cf30 is read at pass 267 as the schema-doc engine\u2019s id lookup (the hash-C probe over the 0x143281554-era table) \u2014 the doc tier\u2019s member-id resolver.'),
])

continue_with('INV-0181', [
    occ(267, '0x142d2cf30\u20130x142d2cf30',
         'The pass-40 far anchor 0x142d2cf30 is read at pass 267 as the schema-doc engine\u2019s id lookup \u2014 the kill-feed sighting resolves to the CustomGame doc tier\u2019s member-id resolver.'),
])

continue_with('INV-0212', [
    occ(267, '0x142d259b0\u20130x142d26d40',
         'The pass-44 far anchor 0x142d26d40 is read at pass 267 as the schema-doc engine\u2019s doc clone master (13,622 B \u2014 the 4-way RTTI member clone): the 0x142d26xxx band the in-match HUD tier sighted far-ahead is the CustomGame settings-doc tier.'),
])

continue_with('INV-0213', [
    occ(267, '0x142d25790\u20130x142d2dd30',
         'The pass-44 far anchors (the 0x142d26xxx/0x142d29xxx entity-component writers, T44-7) are read at pass 267 as the schema-doc engine\u2019s zone 1-2 (the selector twins, the doc clone master FUN_142d26d40, the member-installer, the kind-row fetchers at 0x142d286e0-0x142d28820, the fill twins and kind setters at 0x142d29e80-0x142d29f20) \u2014 the CustomGame settings-doc tier.'),
])

continue_with('INV-0124', [
    occ(267, '0x142d38040\u20130x142d38040',
         'The pass-32 far anchor FUN_142d38040 is read at pass 267 as the Contentful client\u2019s MongoDB-style search-filter builder \u2014 the countries-table sighting\u2019s far band resolves to the CDN tier\u2019s query grammar.'),
])

continue_with('INV-0125', [
    occ(267, '0x142d38040\u20130x142d38370',
         'The Mongo-style document-query builder is read at pass 267: "FUN_142d38040 the MongoDB-style filter builder (\u0027{\u0022$and\u0022:[{\u0022%s.filterMode\u0022:\u0022exclude\u0022},{\u0022%s.items\u0022:{\u0022$ne\u0022:\u0022%s\u0022}}]}\u0027 \u2026) and FUN_142d38370 the field-list builder \u2026 the Contentful search-query-builder response grammar" \u2014 the pass-32/37 far band lands at the cursor as the CDN client\u2019s query tier.'),
])

continue_with('INV-0168', [
    occ(267, '0x142d38040\u20130x142d38370',
         'The live-ops web-feed\u2019s far band is identified: the pass-37 feed tick\u2019s Mongo-style query builders (FUN_142d38040/142d37b00/142d37f70) are read at pass 267 as the Contentful Delivery API CDN client \u2014 the news/announcement fetcher behind the live-ops web feeds (base host default-filled at bootstrap with "https://cdn.blz-contentstack.com").'),
])

continue_with('INV-0327', [
    occ(267, '0x142d3b000\u20130x142d3bf70',
         'The pass-68 far anchor band 0x142d3bxxx is read at pass 267 as the doc tier\u2019s JSON offset fetchers \u2014 "FUN_142d3b000/d3b040/d3b080/d3b0c0/d3b100 (each with the FUN_141944000() global-instance override \u2014 the JSON DOM store of pass 262\u2019s 0x142ca presence engine, the offsets naming the specific members)" beside FUN_142d3bf70\u2019s guarded row lookup \u2014 not a class/definition database.'),
])

continue_with('INV-0370', [
    occ(267, '0x142d3b000\u20130x142d3b100',
         'The pass-90 far anchor 0x142d3b2c0 falls inside the schema-doc tier\u2019s JSON offset fetcher band (FUN_142d3b000-d3b100 over the JSON DOM store) read at pass 267 \u2014 the widget-side DOM provider\u2019s far band resolves to the CustomGame doc tier\u2019s JSON members.'),
])

continue_with('INV-0308', [
    occ(267, '0x142d3c870\u20130x142d3c870',
         'The pass-90 far anchor 0x142d3cb00 falls at the CustomGame.pb.cc tier\u2019s opening (0x142d3c870+, the id-row lookup / descriptor-registry band) read at pass 267 \u2014 the world-iterator quartet\u2019s far band lands in the pb decode tier.'),
])

continue_with('INV-0449', [
    occ(267, '0x142d37b00\u20130x142d37b00',
         'The bootstrap fills the CDN base host: the thread-audit note \u2014 "base host DAT_1439dc6c0 is zero at rest, default-filled at bootstrap by FUN_141be7d80 with \u0022https://cdn.blz-contentstack.com\u0022 (Blizzard\u2019s Contentstack CDN, not cdn.contentful.com)".'),
])

continue_with('INV-0728', [
    occ(273, '0x142e698a0\u20130x142e6b880',
         'A second message set of the same SDK generation: the Battle.net.client 2.25.0.1 pb tier at 0x142e698a0+ (bgs/low/pb/client/attribute_types.proto) beside the passes 199-207 belt \u2014 the two-instance pattern (the same BGS pb grammar, a separate compiled unit).'),
])

# -- Domino-era far-band re-identifications (264-265)

continue_with('INV-0331', [
    occ(264, '0x142ccc120\u20130x142ccc1a0',
         'The pass-69 far anchor 0x142ccc120 is read at pass 264 as the Domino cook dtor pair FUN_142ccc120/1a0 ("cook dtor pair (3 frees + arena free)") \u2014 the record-store sighting\u2019s far band resolves into the physics cook tail.'),
])

continue_with('INV-0340', [
    occ(264, '0x142ccc680\u20130x142ccc680',
         'The pass-75 far anchor 0x142ccc680 is read at pass 264 as the Domino cook tail\u2019s point-to-capsule kernel ("FUN_142ccc680 \u2014 point-to-capsule (param_1[4] radius, endpoint pair, axis projection with clamp)") \u2014 the entity-view camera tier\u2019s far band lands in the physics cook tail.'),
])

continue_with('INV-0342', [
    occ(264, '0x142ccc680\u20130x142ccc680',
         'The pass-76 far anchor 0x142ccc680 is read at pass 264 as the Domino cook tail\u2019s point-to-capsule kernel \u2014 the movement/pose runtime\u2019s far band resolves into the physics cook tail.'),
])

continue_with('INV-0343', [
    occ(264, '0x142ccc680\u20130x142ccc680',
         'The pass-77 far anchor 0x142ccc680 is read at pass 264 as the Domino cook tail\u2019s point-to-capsule kernel \u2014 the VFX-query walker tier\u2019s far band resolves into the physics cook tail.'),
])

continue_with('INV-0040', [
    occ(265, '0x142cf2e40\u20130x142cf3f80',
         'The pass-27 far anchor 0x142cf2f60 is read at pass 265 inside the Domino broadphase patch kit band ("FUN_142cf2e40/f60/080/150/210/2d0/330/390/3b0 \u2014 the 0x200-slot handle-table init, the handle encode, the packed-handle query, the 4-round-robin rehash, the notify wrapper, the batch refilter \u2014 the patch/pair cache that drives the trimesh narrowphase"): the physics struct-schema registrations\u2019 far band resolves into the Domino broadphase machinery.'),
])

# -- 271: the JamMessage-era far-band re-identifications + codec re-use

continue_with('INV-0103', [
    occ(271, '0x142dfc7d0\u20130x142e0b720',
         'T69-2 ANSWERED: "the JamMessage network messaging runtime whole (T69-2 ANSWERED)" \u2014 the far-band target from pass 69 has landed: the Jam corpus bodies are the 0x142dfc7d0-0x142e0b720 band (the descriptor-driven codec, the broker, the socket layer), and the pass-31/69/75 far anchor FUN_142dfc900 is read as the kind-id normalizer (+0x1c u16, 200 callers) at every dispatch site.'),
])

continue_with('INV-0329', [
    occ(271, '0x142dfba40\u20130x142dfc250',
         'The pass-69 far anchor 0x142dfbd10 is read at pass 271 as a kind-id row-object pool host (the 0xd548-0xd54b family\u2019s host FUN_142dfbd10, 0xb8 rows) \u2014 not Jam-session machinery; the Jam session/connection corpus itself is answered by T69-2 as the 0x142dfc7d0-0x142e0b720 runtime.'),
])

continue_with('INV-0339', [
    occ(271, '0x142dfc900\u20130x142dfc900',
         'The pass-75 far anchor FUN_142dfc900 is read at pass 271 as the kind-id normalizer of the Jam runtime\u2019s message lookup ("FUN_142dfc900 (+0x1c u16 kind id \u2014 the normalizer, 200 callers, the 270 watch item read)"), and the Jam wire format is the net-message protocol\u2019s descriptor-driven bitstream/JSON codec.'),
])

continue_with('INV-0104', [
    occ(271, '0x142e01210\u20130x142e05570',
         'The pass-40 far anchor 0x142e01210 is read at pass 271 as the JamMessage broker\u2019s intrusive-list op ("the broker: intrusive-list ops FUN_142e01210/12c0/1370"), with the pass-31 anchor 0x142e029b0 landing inside the broker\u2019s tree-lookup belt (FUN_142e027b0/29b0, 125 callers) \u2014 the gameplay event bus\u2019s far band resolves into the Jam broker.'),
])

continue_with('INV-0178', [
    occ(271, '0x142e01210\u20130x142e01210',
         'The pass-40 far anchor 0x142e01210 is read at pass 271 as the JamMessage broker\u2019s intrusive-list op \u2014 the roster/session-view sighting\u2019s far band resolves into the Jam broker tier.'),
])

continue_with('INV-0114', [
    occ(271, '0x142e04110\u20130x142e04e50',
         'The pass-32 far anchor 0x142e04e00 falls inside the Jam endpoint\u2019s zone read at pass 271 (between the dispatch entries FUN_142e04110/4420 and the frame step FUN_142e04e50, the 100 ms poll loop) \u2014 the hash-obfuscated event-id resolver\u2019s far band lands in the Jam network endpoint.'),
])

continue_with('INV-0193', [
    occ(271, '0x142de65a0\u20130x142de6a80',
         'The pass-66 far anchor 0x142de6e00 falls inside the kind-id library\u2019s 0xa604-family clone-master zone read at pass 271 (FUN_142de65a0-142de6a80) \u2014 the voice-client device tier\u2019s far band resolves into the row-object library.'),
])

continue_with('INV-0344', [
    occ(271, '0x142debfa0\u20130x142dec200',
         'The pass-77 far anchor 0x142debfa0 falls inside the kind-id library\u2019s 0x4f4c-family zone read at pass 271 (the 0x708-B row\u2019s pool host FUN_142dec200 and init FUN_142dec010) \u2014 the entity-panel tier\u2019s far band resolves into the row-object library.'),
])

continue_with('INV-0428', [
    occ(271, '0x142dfe430\u20130x142e004f0',
         'The delta-sync engine\u2019s codec primitives re-used by the Jam tier: "the wire format is the descriptor-driven bitstream (re-using the delta-sync engine\u2019s reader FUN_1406232f0 and writer FUN_1406264c0, passes 138+) or JSON" + "FUN_14238fb40/38fc80 \u00d727/\u00d723 (the bit-writer resize/ptr \u2014 the 138+ delta-sync engine\u2019s writer, now the Jam wire codec too)".'),
])

# -- 272-273: the image/EEDC/S3/checkout-era re-identifications

continue_with('INV-0493', [
    occ(272, '0x142e47b10\u20130x142e47b60',
         'The designed second consumer found: "the SigV4-band consumers FUN_1426af190/1426aea10/1426ae780 (the pass-159 AWS SigV4 tier \u2014 its designed second consumer)" \u2014 the S3 client config\u2019s 14-byte keyed checksum pair.'),
])

continue_with('INV-0378', [
    occ(272, '0x142e3a4e0\u20130x142e3ace0',
         'New consumer sites for the pass-91 weak-ref pair: "FUN_141fd7050 \u00d716 + func_0x000141fd3950 (the pass-91 generational weak-ref release/acquire pair \u2014 the image cache and the EEDC resolver are new consumer sites)" \u2014 the name-keyed image cache (FNV-1a-64 keys, fibonacci-scrambled buckets) and the EEDC element weak-ref resolver.'),
])

continue_with('INV-0503', [
    occ(272, '0x142e3bc90\u20130x142e3bc90',
         'The slot namespace re-sighted: "FUN_142e3bc90 the render-target format selector driven by the 0xe100000000000XXX slot namespace (cases \u202622/23/28/2a/2e/30/33/b5/b6/c3/da/df/e9/105/10d \u2014 the pass-160 slot namespace re-sighted, pushing format ids through FUN_1405c3690 \u00d740, the #5 call target)".'),
])

continue_with('INV-0461', [
    occ(272, '0x142e2dc70\u20130x142e2dc70',
         'The gate re-sighted: "FUN_142e2dc70 the format-class query (bit-flags \u2026, behind the FUN_141c24170 anti-tamper gate with the four DAT-guarded constant strings and the swi(3) abort)".'),
])

continue_with('INV-0174', [
    occ(272, '0x142e2d040\u20130x142e2d040',
         'The debug-draw reading re-sighted: the SSE row-transform/quad-emit master FUN_142e2d040 "draws the box through FUN_142cbb720 (the pass-188 0x142cb API octet \u2014 debug-draw re-sighted)" \u2014 the 0x142cb API band\u2019s consumer face beside its 263 Domino broadphase identification.'),
])

continue_with('INV-0498', [
    occ(272, '0x142e2e180\u20130x142e2e180',
         'The pass-167 far anchor 0x142e2e180 is read at pass 272 as the texture-format registry\u2019s magic-static accessor ("FUN_142e2e180 (\u00d723) the magic-static accessor" of the 0x142e2e650 registry tier) \u2014 the font/text-shaping engine\u2019s far band resolves into the DXGI format registry.'),
])

continue_with('INV-0502', [
    occ(272, '0x142e2e180\u20130x142e2e180',
         'The pass-160 far anchor 0x142e2e180 is read at pass 272 as the texture-format registry\u2019s magic-static accessor \u2014 the render-state/device-object init master\u2019s far band resolves into the DXGI format registry tier.'),
])

continue_with('INV-0568', [
    occ(272, '0x142e2e180\u20130x142e2e180',
         'The pass-172 far anchor 0x142e2e180 is read at pass 272 as the texture-format registry\u2019s magic-static accessor \u2014 the tier-registry boot-rows sighting\u2019s far band resolves into the DXGI format registry tier.'),
])

continue_with('INV-0581', [
    occ(272, '0x142e2e180\u20130x142e2e180',
         'The pass-174 far anchor 0x142e2e180 is read at pass 272 as the texture-format registry\u2019s magic-static accessor \u2014 the technique-state change engine\u2019s far band resolves into the DXGI format registry tier.'),
])

continue_with('INV-0523', [
    occ(272, '0x142e38770\u20130x142e3a150',
         'The PNG arm of the screenshot pipeline: "FUN_142e38770 the surface-file writer wrapper \u2026 FUN_142e39ee0 (size 617, /GS) THE PNG WRITER (evidence: 0x474e5089 + 0xa1a0a0d = \u0027\\x89PNG\\r\\n\\x1a\\n\u0027, \u0022IHDR\u0022/\u0022IDAT\u0022/\u0022IEND\u0022 FourCCs \u2026) \u2026 FUN_142e3a150 the RGBA\u2192PNG encoder via zlib \u2026 This is the pipeline behind teScreenShot\u2019s PNG arm (the pass-162 BMP/WIC writer is the other arm; inference from placement)".'),
])

continue_with('INV-0558', [
    occ(272, '0x142e371a0\u20130x142e371a0',
         'The pass-170 far anchor 0x142e371a0 is read at pass 272 as the image tier\u2019s bits-per-element query ("FUN_142e371a0 (\u00d73) bits-per-element") \u2014 the Enlighten per-frame render belt\u2019s far band resolves into the texture-format size tier.'),
])

continue_with('INV-0570', [
    occ(272, '0x142e37070\u20130x142e37070',
         'The pass-172 far anchor 0x142e37070 is read at pass 272 as the image tier\u2019s mip-chain total-size calculator ("FUN_142e37070 (\u00d714) the mip-chain total size calculator") \u2014 the occlusion/LOD-cull tier\u2019s far band resolves into the surface-size tier.'),
])

continue_with('INV-0626', [
    occ(272, '0x142e2d040\u20130x142e2d040',
         'The pass-179 far anchor 0x142e2d040 is read at pass 272 as the image tier\u2019s SSE row-transform/quad-emit master ("FUN_142e2d040 (size 1,661, 14,562 B text, /GS) \u2014 0x70-B rows \u2026 transforms 4 corners by the 3\u00d74 basis \u2026 emits 4 vertices + 6 indices per row") \u2014 the query-belt\u2019s far band resolves into the quad-emit tier.'),
])

continue_with('INV-0578', [
    occ(272, '0x142e2dc70\u20130x142e2dc70',
         'The pass-173 far anchor 0x000142e2dec0 falls at the head of the texture-format registry zone read at pass 272 (the format-class query FUN_142e2dc70 through the registry ctors) \u2014 the draw-technique dispatch tier\u2019s far band resolves into the DXGI format registry.'),
])

continue_with('INV-0567', [
    occ(272, '0x142e47820\u20130x142e47820',
         'The pass-172 far anchor 0x142e47820 is read at pass 272 as the object-cache create of the EEDC/S3 belt ("FUN_142e47820 the object-cache create via the FUN_142694dd0 pool member (0x40 rows \u2014 the 0x142694 band re-sighted)") \u2014 the teMoviePlayer far band resolves into the EEDC loader\u2019s object-cache band.'),
])

continue_with('INV-0649', [
    occ(272, '0x142e40ab0\u20130x142e415c0',
         'The pass-183 far anchor 0x142e410e0 falls inside the surface/resource handle pool band read at pass 272 ("FUN_142e40ab0/40b60/40b90/40be0/40d80/40f50/41010/410e0/411c0/41250/413d0/414e0/415c0 the surface/resource handle pool (0x58-B rows \u2026)") \u2014 the anim-stream channel tier\u2019s far band resolves into the image tier\u2019s handle pool.'),
])

continue_with('INV-0436', [
    occ(272, '0x142e47900\u20130x142e47a60',
         'The pass-181 far anchor 0x000142e47a30 falls inside the EEDC loader\u2019s weak-ref row band read at pass 272 (the 0x60-B weak-ref row ctors FUN_142e47900/47a60 of the EEDC element resolver) \u2014 the content-addressing tier\u2019s far band lands beside the Enlighten container loader.'),
])

continue_with('INV-0469', [
    occ(273, '0x142e526a0\u20130x142e52d60',
         'The pass-196 far anchor 0x000142e52d00 falls inside the shared table-lookup offcut band read at pass 273: "the func_0x000142e52a50 band \u2014 a shared table-lookup helper with no decompiled entry, reached from the texture-format-size accessors FUN_142e517a0/FUN_142e517d0 \u2026 and from the already-read 196-era UI value engine" \u2014 the lazy-init barrier\u2019s far band resolves into the format-table lookup helper.'),
])

continue_with('INV-0199', [
    occ(273, '0x142e4cc60\u20130x142e517a0',
         'The pass-43 far anchor 0x000142e51600 falls inside the EEDC runtime-object construction zone read at pass 273 (0x142e4cc60-0x142e517a0, between the per-format row-size accessors FUN_142e517a0/17d0 and the dependency-closure builder) \u2014 the widget resolve/notify far band lands in the EEDC construction tier.'),
])

continue_with('INV-0729', [
    occ(273, '0x142e692d0\u20130x142e69430',
         'The pass-198 far anchor FUN_142e692d0 is read at pass 273 as a bitstream reader/writer pair ("FUN_142e692d0/69430 the bitstream reader/writer pair (the 33-entry mask table DAT_1436122a0, end-of-buffer saturation, the growable writer)") beside the BNL_Scene surface blit \u2014 not Vorbis/VP8-specific IO.'),
])

continue_with('INV-0046', [
    occ(273, '0x142e50c40\u20130x142e50c40',
         'The gate constant re-sighted: the obfuscated region resolver "FUN_142e50c40 \u2014 deliberately junk-injected (Ghidra \u0022Bad instruction\u0022 warnings), the (ret^0xeb)+0x2d1d7705 gate (the same constant as the 1239-1286 content-tier load masters)" \u2014 the checkout tier\u2019s region-table lookup behind the masked-pointer gate.'),
])

continue_with('INV-0253', [
    occ(273, '0x142e51320\u20130x142e51320',
         'The 16-entry quat-xor band re-sighted: the oriented-box bounds evaluator FUN_142e51320 computes "8 corners via the float-bit-magic tables 0x143a1aa10..3c/0x14328cdc0..e8, min/max out" \u2014 the EEDC tier\u2019s consumer of the XOR-float constant tables.'),
])

# -- 275-276: the final belts\u2019 consumers and the CRT/teardown re-identifications

continue_with('INV-0749', [
    occ(273, '0x142e6b9b0\u20130x142e75220',
         'The two-instance distinction: "The passes 208-210 zstd instance (the CASC download side) had no compressor; this second instance is the full library \u2014 the two-instances pattern the binary already set with LZ4 (pass 210 vs 219)" \u2014 the embedded decompression belt\u2019s compressor half found at 0x142e6b9b0+.'),
])

continue_with('INV-0752', [
    occ(275, '0x142e9c520\u20130x142ec9600',
         'The BNL tier\u2019s logger: "FUN_14248aa40/FUN_14248ad50 (the 0x14248 structured-log builder family, pass 197) \u00d727 each \u2014 every \u0022BNL_Browser\u0022 log line in chunk 2217 flows through them".'),
    occ(276, '0x142ec9700\u20130x142f2c360',
         'The teardown-dominant call table: "FUN_14248aa40/14248ad50 \u00d7165/\u00d7150 are the {fmt} log-line open/commit of the BNL tier" + "FUN_14248b010 \u00d740" \u2014 the #4/#6/#12 call targets of the final pass.'),
])

continue_with('INV-0791', [
    occ(275, '0x142ec8f50\u20130x142ec8f50',
         'The browser tier on {fmt}: "FUN_142ec8f50 (the JS console \u2192 log bridge, built on the {fmt} runtime FUN_1422fc3c0, levels 1/3/4/5, \u0022, line \u0022 fragments)".'),
])

continue_with('INV-0793', [
    occ(276, '0x142ebcb00\u20130x142f01530',
         'The two-instance distinction: the second statically-linked MSVC CRT belt (0x142ebcb00 through the memcpy/EH kernel to 0x142f01530) closes at the final pass beside the 222-224 UCRT belt \u2014 "the second CRT tail \u2026 is contiguous with the EH machinery to the end of .text" (T-NEW-275b).'),
])

continue_with('INV-0020', [
    occ(276, '0x142f006f8\u20130x142f2c360',
         'The shutdown half read at last: "the ~380 three-line dtors are the _onexit/atexit registrations made by the same magic-static machinery that built the registry in passes 1-136 \u2014 each one nulls a vtable sentinel over a BSS static" \u2014 the pass-1..16 far anchors into 0x142f0xxxx resolve as the atexit teardown registrar belt (a reverse-indexed map of the entire static-object layer).'),
])

continue_with('INV-0588', [
    occ(276, '0x142efbc00\u20130x142f006e1',
         'The pass-175 far anchor 0x142efec98 falls inside the CRT memory/EH kernel zone read at pass 276 (between the memcmp FUN_142efecf0 and memchr FUN_142efedd0 members of the second CRT belt) \u2014 the VMA heap tier\u2019s far band resolves into the CRT #2 kernel.'),
])

continue_with('INV-0031', [
    occ(276, '0x142f006f8\u20130x142f2c360',
         'The pass-26/27 far anchors 0x142f16b90/0x142f17490 fall inside the atexit static-teardown registrar belt read at pass 276 (the ~380 three-line static dtors over the 0x1439xxxx-0x1442f3xxx BSS) \u2014 the settings-variable stubs\u2019 far band resolves into the teardown belt.'),
])

continue_with('INV-0013', [
    occ(276, '0x142f006f8\u20130x142f2c360',
         'The pass-146 far anchor 0x142f16bb0 falls inside the atexit static-teardown registrar belt read at pass 276 \u2014 the 181-B template\u2019s far band resolves into the teardown half of the same magic-static machinery.'),
])

continue_with('INV-0450', [
    occ(268, '0x142d5a1b0\u20130x142d7b660',
         'The row allocator at its densest: "FUN_141baff30 \u00d7289 (the 262-belt object-pool alloc \u2014 the library tier\u2019s row allocator)" \u2014 the #1 call target; every clone master\u2019s else-arm allocates its row through the central pair.'),
    occ(270, '0x142daff50\u20130x142de6360',
         'Still the top call target: "FUN_141baff30 \u00d7447 (the 262-belt object-pool alloc \u2014 the range\u2019s top call target; the tier\u2019s row allocator)".'),
    occ(271, '0x142de65a0\u20130x142e16340',
         '"FUN_141baff30 \u00d7250 (the row allocator \u2014 the #1 call target again)" in the consumer-era range.'),
])

continue_with('INV-0055', [
    occ(267, '0x142d3f260\u20130x142d3f5f0',
         'The house double-mix at the doc tier\u2019s pick master: "FUN_142d3f5f0 the row hash (the >>0x21-fold * -0xae502812aa7333 / * -0x3b314601e57a13ad double-mix \u2014 the xxHash64 avalanche constants, first sighting in the read; \u00d72 rehash at load 1.0)" + the threading note "the xxHash64 constants \u2026 are the read\u2019s first sighting of the xxHash avalanche pair \u2014 recorded as a new hash-family member beside the FNV-1a-32/64 and murmur3 sets" \u2014 the same constant pair INV-0055\u2019s 262/263 occurrences carry under the murmur3-fmix64 label.'),
    occ(268, '0x142d5a1b0\u20130x142d7b660',
         'The kind-library row currency: "FUN_140593b20 \u00d776 (the string/array copy-assign of pass 31\u2019s container belt)" + "the vector-resize kits \u2026 the grow-1.5\u00d7/copy/free vector law of pass 195 re-sighted as this library\u2019s own row containers".'),
    occ(270, '0x142daff50\u20130x142de6360',
         'The row members: "FUN_1406be9b0 \u00d782 (the guid-quartet member copy, now the range\u2019s #4 call target \u2014 the dominant row member of this range\u2019s families) and FUN_140593b20 \u00d757 (the SSO-string copy-assign, the second row member)".'),
    occ(273, '0x142e4cc60\u20130x142e75220',
         'The checkout/JSON tier\u2019s string machinery: "FUN_14053b270 \u00d749 (the 0x10-stride string copy \u2014 the 195-era string API) and FUN_140593b20 \u00d732 (its copy twin); FUN_1405bc450 \u00d740 (the string ctor \u2014 the #3 target)".'),
])
