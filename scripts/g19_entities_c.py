#!/usr/bin/env python3
"""Group_19 continue directives: the cross-group constructs sighted in
passes 251-263, absorbed as new occurrences into the existing entities.

14 continued entities, mirroring the group_18 pattern (single-sight
idiom/consumer continuations plus the wider tier continuations)."""
from g19_common import continue_with, occ


def build_continues():
    # INV-0833: the Enlighten solve core -- closed by 251's root band
    continue_with('INV-0833', [occ(
        251, '0x142b10c90–0x142b1a5e0',
        'T-247-1 CLOSED at 251: the GeoCore/GeoBase root band (the serialisation layer, the GeoCore heap pair, the RB-tree/map kit, the CPU probe, the IffReader/IffWriter, the GeoVariant union, the GUID hashes) lands complete and the Enlighten belt whole is 0x142aae5f0-0x142b1a5e0 (passes 247-251) -- the belt closure is this entity\'s last tier; the hlrt update master FUN_142b13b70, the probe-set instance updater FUN_142b14650 and the AlbedoHandler band are the root band\'s hlrt-side consumers.')])

    # INV-0522: build-path strings -- the Worker\2_25_0_1 BNetCommon stamp
    continue_with('INV-0522', [occ(
        262, '0x142ca24b0–0x142ca2cd0',
        'The build-stamp census gains a new confirmed sighting of the D:\\Madness\\production\\Worker\\2_25_0_1 tree: the BNetCommon Presence.pb.cc/Authentication.pb.cc assert paths (the 262 record\'s own line: "a new build-stamp sighting -- the first since the 213-214 SQLite/Wwise 3.45.2-style stamps"), with the s_game_BNetCommon_Protobuf_Presenc/Authent filename blobs at 0x1435ebb18/0x1435ebcd0.')])

    # INV-0450: the central allocator -- the container tier's allocator pair
    continue_with('INV-0450', [occ(
        261, '0x142c3ce20–0x142c72410',
        'The central heap allocator pair re-sighted as the container tier\'s own allocator: every one of the ~60 resize twins and ~57 assign twins allocates via func_0x000141bb6660(bytes, align) and frees via func_0x000141b328e0 -- the same central-allocator band the 150 bootstrap read, now measured at its densest consumer set (the row/vector container instantiation belt 261-262).'),
        occ(263, '0x142cbeb70–0x142cbeb70',
        'The world-init master\'s 16+ pool bands allocate through the same central pair (the 263 record\'s own cross-belt re-sight list: func_0x000141b328e0/func_0x000141bb6660 "free/alloc pair, the 261 container law").')])

    # INV-0444: the SSO string kit -- the row tier's string primitives
    continue_with('INV-0444', [occ(
        261, '0x142c3ce20–0x142c72410',
        'The SSO string law re-sighted as the row-field primitive: the 0x800000000000000f sentinel (the 15-char inline buffer + the high flag bit) in every row dtor\'s string re-init and the move-construct paths of FUN_14072d770/FUN_140593b20 (the string move-assign-from re-poisoning with &DAT_142f7aa00) -- the same MSVC std::string SSO layout the schema belt used from pass 95 on, x202/x101 (261) and x243/x63 (262) the two passes\' top call targets.'),
        occ(263, '0x142ca4a20–0x142cab2a0',
        'The locale belt\'s 0xa48-B locale rows carry 12 SSO strings each (the 12-string copy master FUN_142cac1e0); FUN_1405b2d10 the string-reserve x45 in the 263 call fingerprint -- the string kit at the locale tier\'s service.')])

    # INV-0084: the introsort family -- the collation sort + the adapter sort
    continue_with('INV-0084', [occ(
        260, '0x142c0c630–0x142c0c630',
        'The AGS/ADL adapter-info sort tail FUN_142c0b990/baa0/bdb0/bf00: the 0x108/0x10c pair-key sort with the 9-element 3-swap network and the heapsort-with-ninth -- the introsort/heapsort family at the vendor tier\'s service.'),
        occ(263, '0x142ca4bd0–0x142ca4bd0',
        'The locale belt\'s collation sort FUN_142ca4bd0: the intro/quick/insertion hybrid (median-of-3, the 64-deep explicit stack, the >0x1e-element quicksort tail) over u16 rows -- the same hybrid-sort shape, the locale belt\'s own instantiation.')])

    # INV-0029: the CRT primitives -- the belt's mem* pair at its densest
    continue_with('INV-0029', [occ(
        251, '0x142b10c90–0x142b393f0',
        'The CRT workhorses at the libvpx belt\'s opening: FUN_142efe2b0/efe950 memcpy/memset x25/x46 in the 251 top-call list, the CRT jumptable thunks 0x142efe522/7c6 in the funnel-copy master FUN_142b11320 (the pass-223/224 CRT family), the FUN_1426cea00-class exp/log absent but the __chkstk + canary FUN_1426c3d40 x45 in every instrumented body.'),
        occ(252, '0x142b39520–0x142b4bde0',
        'The belt\'s mem* pair re-sighted: FUN_142efe950 x21/FUN_142efe2b0 x11 in the 252 top-call list + the far-CRT memset jumptable stamps inside FUN_142b3be10 (the window-reach line names the CRT body, not an unread region).'),
        occ(262, '0x142c72570–0x142ca4880',
        'The container tier\'s mem* pair: FUN_142efe2b0 x14 (262 fingerprint), the FUN_142efe950 memset zero-fill of the grown tail in the 8 POD resize primitives, the FUN_14060f870 memmove/FUN_140a5b5e0 wmemmove re-sights -- the UCRT belt\'s mem family at the row tier\'s service.'),
        occ(263, '0x142ca4a20–0x142cca460',
        'The physics/locale pass\'s fingerprint: FUN_142efe2b0 memcpy x113 (the pool-copy density of the world init + mesh cook) + FUN_142efe950 x41 -- the belt\'s densest memcpy pass.')])

    # INV-0793: the UCRT belt -- the delayload fragment + the CRT #2 tail reuse
    continue_with('INV-0793', [occ(
        260, '0x142c379f8–0x142c381e0',
        'The delay-load (DloadHelper) band 0x142c379f8-0x142c381e0 read whole: the delay-load hook master FUN_142c37f18 (the IMAGE_LOAD_CONFIG_DIRECTORY64_143614c50.GuardFlags gate, the 0xc06d007e/7f errors, the LoadLibrary/GetProcAddress pair), the SRWLock resolver FUN_142c37ba0 and DloadMakePermanentImageCommit (a named Ghidra library function) -- the VS-2017/2019 delayload support, a VC runtime fragment inside the 260 range (the record\'s own classification: "not a third-party belt; a VC runtime fragment").'),
        occ(262, '0x142c98290–0x142c98290',
        'The row tier\'s POD resize primitives reuse the UCRT mem* pair directly (FUN_142efe950 memset fill / FUN_142efe2b0 memcpy move in FUN_142c97ff0/98130/98290) -- the UCRT belt as the container tier\'s memset/memcpy source.')])

    # INV-0062: the thread pools -- the libvpx row-threaded encode + the physics job fan
    continue_with('INV-0062', [occ(
        257, '0x142ba0ec0–0x142ba13c0',
        'The libvpx row-threaded encode master: the thread-pool creator FUN_142ba0ec0 (_beginthreadex(0,0,FUN_142ba06f0,...) + Ordinal_1 events + the 0x20-B worker contexts + the quoted cpi->h_encoding_thread/mb_row_ei/en_thread_data strings) and the 259 tile-thread launcher FUN_142c02090 (the FUN_142b276f0 pool trio, the cpi->workers/tile_thr_data strings) -- the job-pool family\'s libvpx instance.'),
        occ(263, '0x142cc1390–0x142cc2ae0',
        'The physics island-solve task fan: the job-system vtable &PTR_PTR_143b2e258 at world+0x170, the per-island task submit FUN_142cc1c80 (0xe0-B task rows, SUB_142cf91e0 prologue) and the job-arena alloc/free pair FUN_142cee0e0/142cee300 x17 each -- the worker/job tier at the physics engine\'s service (the 154-era belt\'s vtable).')])

    # INV-0013: the 181-B TLS-guard template -- the belt's magic-static population ends
    continue_with('INV-0013', [occ(
        251, '0x142b10c90–0x142b393f0',
        'The belt\'s magic-statics thin out: _Init_thread_epoch x1 in the 251 calls census (the downsample loop\'s static quartet) and the canary FUN_1426c3d40 x45 -- the per-compilation-unit law; the libvpx belt proper carries no 181-B descriptor rows (the codec API uses plain objects).'),
        occ(263, '0x142cafa80–0x142cb58f0',
        'The "dmBody"/"dmFixture" registrations are magic-static plain-data descriptors: 1426c3bcc x2 = the two epoch checks (the 263 calls census), canary x62 -- the idiom\'s first descriptor-shaped use since the schema era, applied to the physics object model.')])

    # INV-0055: the container/allocator library -- the murmur3-fmix64 + hashtable rehash
    continue_with('INV-0055', [occ(
        262, '0x142ca4660–0x142ca4880',
        'The murmur3-fmix64 keyed subscription registry (the (x>>0x21^x)*-0xae502812aa7333 / *-0x3b314601e57a13ad mixer, the 0x28-B subscriber nodes, the FUN_140659500 load-factor rehash -- the 0x14065-band hashtable family) and the 263 locale cache FUN_142ca4a20 (the same mixer, 3-qword key rows) -- the hash-map family\'s murmur3-keyed arm, a new house idiom with its first two homes.'),
        occ(263, '0x142ca4a20–0x142ca4a20',
        'The second murmur3-fmix64 sighting (the locale belt\'s find-or-insert) confirms the mixer as a house keyed-hash idiom, not a one-off -- the 262 inference upgraded to a pattern (the record\'s own line).')])

    # INV-0492: the first libcurl instance -- the two-instance distinction
    continue_with('INV-0492', [occ(
        260, '0x142c10d70–0x142c36b30',
        'The two-instance distinction held: this pass\'s belt is a separate static link -- the two curl_easy_setopt giants (the 159-belt\'s and this pass\'s FUN_142c18f20) are distinct bodies at distinct addresses, the mprintf engines likewise (FUN_1426e2060-class vs FUN_142c2b4f0/2bbc0), and the instances do not call each other (the FUN_141c23430 0x20-row memset reuse is CRT, not curl) -- the first instance\'s identity is unchanged by the second\'s opening.')])

    # INV-0728: the Battle.net client pb belt -- the BNetCommon tier as consumer #3
    continue_with('INV-0728', [occ(
        262, '0x142ca1d40–0x142ca4880',
        'The pb-instance census now three generated-code belts: 93-95 (ProTelemetry/Bleep), 197 (BNL voice) and 262+ (BNetCommon Presence/Authentication -- the embedded Battle.net client\'s own messages), all over the single T93-5 runtime far band; the 262 tier is the message layer this 8-.pb.cc SDK belt feeds -- the belt\'s consumer relationship extended, not merged (the BNetCommon tier is the client SDK\'s own Presence/Authentication surface at a new address band).')])

    # INV-0400: the pb runtime -- the T93-5 consumer map enriched
    continue_with('INV-0400', [occ(
        262, '0x142ca1d40–0x142ca4880',
        'The second pb.cc consumer belt + the first message.cc registry-path exercise: the 262 tier calls the runtime band 0x1423fb..-0x1423ff.. by name throughout (FUN_1423fd7c0/1423fd960/1423fda60 varint, FUN_1423fe8f0/1423ffca0 nested parse, FUN_1423fe4c0/5e0/730 write, FUN_1424287f0/425bc0/4282d0 unknown-field, FUN_142425050 MergeFrom fallback, the descriptor-pool trio FUN_14241a570/14240f930/14241e240 + FUN_14241bf60/bc20/c540, the check/crash + startup set) -- T93-5\'s far-band targets gain a full consumer map; the runtime bodies remain ahead of the cursor.')])

    # INV-0498: the font/text-shaping engine -- the carried T-231 lines
    continue_with('INV-0498', [occ(
        251, '0x142b10c90–0x142b393f0',
        'T-231 (the FT cache/base tail): unchanged -- nothing FT this pass; it sits past the libvpx belt (the record\'s own thread line).'),
        occ(256, '0x142b74380–0x142b91fa0',
        'T-231: nothing FT this pass; unchanged, sits past the belt (the record\'s own thread line).'),
        occ(259, '0x142be69e0–0x142c0c4a0',
        'T-231: unchanged; sits past the ADL tier (the record\'s own thread line -- the belt closure does not reach the FT tail).'),
        occ(261, '0x142c3ce20–0x142c72410',
        'T-231: no sighting this pass (no FreeType name, no FT_ prefix, no outline/face call in the 696 entries); unchanged, sits past the container tier.'),
        occ(263, '0x142ca4a20–0x142cca460',
        'T-231: no FT sighting; unchanged, behind the cursor (the record\'s own thread line).')])

    # INV-0311: the video recorder tier -- the libvpx consumer inference
    continue_with('INV-0311', [occ(
        251, '0x142b1a900–0x142b1a900',
        'The belt\'s likely downstream consumer named (inference, the record\'s own label): the client-side wrapper tier -- the game\'s video-playback/recorder consumer, the FUN_142b1a900-class frame-worker objects -- sits at the belt\'s head, and the recorder tier\'s encoder-device band (the pass-64 open tail, docs/recorder-tier.md) is "a plausible downstream consumer (inference: the recorder tier\'s encoder device names the VP9 encoder)"; T63-1 stays closed, the consumer identity remains the record\'s labelled inference.')])

    # INV-0496: the AMD ADL GPU-telemetry belt -- the 159 sighting resolved
    continue_with('INV-0496', [occ(
        259, '0x142c08fc0–0x142c0c4a0',
        'The ADL/AGS tier opens whole at the libvpx belt\'s close: the ADL2_* resolver FUN_142c09060 (35 names), agsInitialize with the atiadlxx.dll load pair and the 0x1803000 version gate -- the record\'s own line: "the GPU-vendor query layer the 159-pass ADL sighting anticipated (CODE_MAP 116: \'ADL + font/ICU\' -- the earlier teRenderMgr-side ADL reference)"; the pass-159 worker-dispatcher/adapter-info parser sighting resolves to this SDK implementation at 0x142c08fc0+ (the 260 close carries the D3DKMT display query + the adapter-info sort the 159 belt\'s telemetry consumed).')])

    # INV-0174: the 0x142cbxxxx band -- the 263 re-identification
    continue_with('INV-0174', [occ(
        263, '0x142cbb720–0x142cc7740',
        'The 0x142cb../0x142cc.. band is read at pass 263 as the "dm" physics engine\'s body/fixture/broadphase/GJK tier (the dynamic AABB tree FUN_142cbb720+, the pair manager, the GJK kernels FUN_142cc6740/7740) -- the far-band anchor\'s earlier shape-based readings (the material/texture-graph accessor family, the "collider API" reading) resolve to the physics engine the records now identify from their own field-name strings; the entity keeps its anchor span and gains the physics-side identification as the band\'s read identity.')])
