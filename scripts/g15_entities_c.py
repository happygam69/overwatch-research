#!/usr/bin/env python3
"""group_15 new entities, part C: passes 210-212 (0x1424a16e0-0x142521b30)."""


def build_c(entity, continue_with, occ, chunks):
    # ---- pass 210: TACT/CASC download client whole
    entity(
        'TACT/CASC download client and BLTE/index extraction tier',
        'component',
        ['the TACT/CASC content client whole (pass 210; the 209 T-209 support belt resolved)',
         'the download-client state machine master FUN_1424a4880 (38,609 B) + the BLTE entry-type codec dispatcher + the TSV reader + the bsdiff patch tier + the libcurl multi-handle engine'],
        'The TACT/CASC download client whole read at pass 210 (the 209 T-209 support belt resolved into "the TACT/CASC content client whole"; eight sub-tiers): the download client (the 0x210-B object ctor/dtor FUN_1424a20f0/21f0, the 0xa48-B download-config object ctor FUN_1424a3f00 (defaults 0.75, 200, 0x101, 0x20000), the local/remote backend factory FUN_1424a4590 (case 0 the local file, case 1 the 0x40-B remote/http backend, installed at the host\'s +0xd78 backend-vt slot), the state machine master FUN_1424a4880 (38,609 B, single-entry — the range max: case 3 the encoding open probe, case 4 the file open, case 7 the encoding-table open with the block-range queue at +0x7c8, case 8 the index-table load, case 10 the download queue, case 0xc the local-file verify, case 0xe the local-file load), the progress-report master FUN_1424a6c90 (the 600 ms throttle, 599,999,999 ns), the download-request configure master FUN_1424a6df0; the BLTE/index extraction (the TACT index-file parser FUN_1424a90e0 (6,675 B; magic _DAT_143471104 image-gated, versions 15/16 with 0x18/0x28 strides, the 16-B digest verify — "evidence: the complete grammar"; the binary serializer writes big-endian per byte — "evidence: the wire format is big-endian"), the range->entry compiler FUN_1424a97c0, the per-entry BLTE codec dispatcher FUN_1424aa2e0 (the switch on the entry\'s first byte: 0x34 (\'4\')/0x45 (\'E\')/0x46 (\'F\')/0x4e (\'N\')/0x4f (\'O\')/0x5a (\'Z\') — "the CASC BLTE entry-type set: \'N\' (no compression), \'Z\' (zlib), \'F\' (recursive), \'E\' (encrypted frames), \'4\', \'O\' (evidence: the switch cases + the frame grammar)"), the extract drivers and the text entry-list parser with the 9-row codec-name table); the TACT text-table (TSV) reader (the \'z\' scheme parser with the "mpq"/"zlib"/"lz4hc" sub-keywords — verbatim; the \'b\' entry-list parser FUN_1424abe60, the scheme classifier FUN_1424ac3e0 (\'b\'->6, \'c\'->4, \'e\'->5, \'g\'->7, \'n\'->1, \'o\'->8, \'z\'->2/3), the TSV column-value parser with the 0x50-stride column descriptors PTR_PTR_143aafeb8/PTR_PTR_143aafec0 ({name, element-size, align, parse-fn, finish-fn, flags, row-offset, row-count-offset} — "the TACT .versions/.cdns/.builds TSV reader grammar (evidence)"), the header validator (the 15-column case-insensitive name match), the 0xb0-stride introsort port FUN_1424aceb0 (27,055 B) and the 8-B introsort port); the download-group tier (the CDN URL builder FUN_1424b0130 — "data/", "patch/", "config/", ".index" all VERBATIM; the 0x248-B download-group object, the 0x158-B product object, the product state machine FUN_1424b46f0); the bsdiff patch tier (the HTTP status mapper, the 0x5b8-B patch object, the patch-open masters FUN_1424b9020/FUN_1424b9800 with the 0x25800000 (600 MB)/0xc800000 (200 MB) caps and "patch_file.bsdiff.insufficient_memory" VERBATIM x2 — "the patch format is named bsdiff (evidence: the tag string)"); the host scheduler (the 0x180-B host-session object, the throttle timers, the HTTP status handler FUN_14248bad30 (the 200-207 mask 0x51, 404/429/500/501-503 special-cased), the host-queue build FUN_1424bd060 with the candidate cost scan, the URL config parser FUN_1424bdfa0 with the "fallback"/"strict"/"maxhosts" query params — "the TACT CDN URL grammar"; the statsd-style metric emitters "%s:%lld|c|@%0.2f\\\\n"/"%s:%lld|g\\\\n"/"%s:%lld|s\\\\n"/"%s:%lld|ms|@%0.2f\\\\n" — verbatim format evidence); the libcurl multi-handle download engine (the per-transfer curl-easy setup FUN_1424c1030 with CURLOPT_WRITEFUNCTION 0x4e2b/CURLOPT_URL 0x2712/CURLOPT_RANGE 0x2717 and the "%s%llu-"/"%s%llu-%llu" Range-header values — "evidence: the option codes match the published libcurl enums", the transfer-complete handler with CURLINFO_RESPONSE_CODE 0x200002/CURLINFO_PRIVATE 0x100015, "Cache-Control: no-cache" via curl_slist_append, the download-thread pump master FUN_1424c1ef0 (13,439 B) with "download.throttle.time_to_reach" x3, the shutdown master FUN_1424c2f20 with "download.throughput.total_bytes" and the global curl refcounts _DAT_144228e74/_DAT_14429f6fc/700, the temp-file ".temp" builder); and the encoding-table build tier (the 0x50-row introsort with the 16-B memcmp comparator FUN_1424c5080 (26,895 B), the 3-key/string-comparator sorts FUN_1424c5710/FUN_1424c5e10, the run-merge master FUN_1424c8ae0 with the 0x2000/0x3fff thresholds, the encoding-file state machine FUN_1424c9100 = the pass terminal body).',
        'evidence', '0x1424a16e0', '0x1424c9100', 210,
        'TACT/CASC content-addressing storage client (download, storage engine, dynamic container)',
        [occ(210, '0x1424a16e0–0x1424c9100',
             'Zones 1-8: "the TACT download-client object and state machine" (FUN_1424a4880 the 38,609-B range max), "the completion callbacks + progress + the BLTE/index extraction tier", "the TACT text-table (TSV) reader + two introsort ports", "the metrics + download-group tier" (the CDN paths and statsd formats verbatim), "the bsdiff patch tier" ("patch_file.bsdiff.insufficient_memory" evidence), "the download scheduler / host tier", "the libcurl multi-handle download engine" (the CURLOPT/CURLINFO codes), "the encoding-table build tier (the pass terminal)".',
             zone=None)])

    # ---- pass 211: TACT/CASC storage engine runtime whole
    entity(
        'TACT/CASC storage-engine runtime (build.info manifest, archives, local files, BLTE codecs)',
        'component',
        ['the TACT/CASC storage-engine runtime whole (pass 211; the 210 T-210 support bands resolved)',
         'the .build.info/VFS manifest parser FUN_1424ccc00 (36,647 B) + the encoding-file/archive/local-file objects + the BLTE codec tier with LZ4 + zlib + Salsa20 + the libcurl multi-socket pump'],
        'The TACT/CASC storage-engine runtime whole read at pass 211 (the 210 T-210 support bands): the .build.info/build-config manifest parser master FUN_1424ccc00 (36,647 B, single-entry — the range max; the first-char switch with the inline key compares: "build-partial-priority"/"build-file-db"/"client-version"/"chunk-<N>"/"download"/"encoding"/"feature-use-hardlinks"/"install"/"key-layout-index-bits"/"no-frame-encoding" (default "3.0.0" VERBATIM)/"patch"/"root"/"size"/"vfs-root"/"vfs-<N>" — "the TACT VFS/build-info manifest grammar (evidence: every key quoted)"), the archives manifest master FUN_1424ce680 ("archives"/"archive-group"/"file-index"/"patch-archives"/"patch-archive-group"/"patch-file-index" + the "patch-entry" six-field rows), the encoding-file objects (the 0x1b0-B object ctor FUN_1424cfbd0 with PTR_FUN_1434726c8 vt, the state machine FUN_1424cfe70 (16,012 B; the hash-9 index build with the directory iterator + the ".index" suffix + 0x20-hex name parse), the version-mismatch path FUN_1424d0c80 (the (1<<n)-1 bitmask), the encoding-file open master FUN_1424d11c0 with the "indices" literal — "the local indices directory discovery"), the 0x170-B archive-list ctor FUN_1424d1390 and the archive-list state machine FUN_1424d16c0, the local-archive header parser FUN_1424d9af0/9c90 (the 0x14-B header {u8 version, 3-B pad, u32 BE block-size, u32 BE block-count, 3 archive counts, key-size} with the MD5 verify — "evidence: the complete grammar"), the 0x160-B local-file object ctor FUN_1424d1f40 and the local-file state machine FUN_1424d21a0, the 0x40-B remote/http backend ctor FUN_1424d3510; the residency bitset container (the set/zero-run enumerators, the bit-range set/clear/test FUN_1424d4410/1424d4540 — "the residency container whole") and the three CASC container types ("hard_link_container.reserve.file_already_exists"/"residency_container.reserve.file_already_exists"/"dynamic_container.reserve.file_already_exists" — the 210 "dynamic_container" sibling: "the three CASC container types" (evidence)); the BLTE codec tier (the \'E\' encrypted-frame codec: the stream init FUN_1424d5d50 with the S-box key derive, the frame decompress pump master FUN_1424d61b0 (7,653 B; the \'E\' header E\\\\x08 magic + 16-B key + S-box name + \'S\' suffix), the encrypt twin FUN_1424d66c0 with the 0x845 magic; the \'4\' LZ4 codec set (FUN_1424d6e00 the LZ4-HC compress init, FUN_1424d6e50 the LZ4 frame decompress with the BLTE \'4\' block header {0x01 magic, 4-B BE size, block-size byte 5..0xb -> 1<<n}, FUN_1424d7160 the LZ4-HC frame compress — "calling LZ4_compress_HC_continue BY NAME (the decompiler-resolved import; the pass\'s only named call)", FUN_1424d7470 the whole-buffer decode); the \'Z\' zlib codec set (the 0x58-B z_stream vt over &DAT_142f84d44, FUN_1424d7b90 the inflateInit twin, FUN_1424d7bf0 the deflateInit twin (deflateInit2(8,8)), FUN_1424d7ca0 the inflate pump, FUN_1424d80b0 the whole-buffer zlib inflate with the Z_BUF_ERROR -5 retry loop); the \'N\' copy codec; the codec-object factory FUN_1424de340/4d0/650 (scheme 1->\'N\', 2->\'Z\', 3->LZ4-HC, 4->0x10-B, 5/6->0x80-B encrypt/decrypt wrapper)); the read-decompress master FUN_1424dc0c0 (the scheme dispatch \'n\'/\'z\'/\'zlib\'/\'g\'/\'o\'/\'8\' + the final MD5) and the \'b\' BLTE build master FUN_1424dd440 (8,877 B); the bsdiff "ZBSDIFF1" codec (the header parse FUN_1424e0310 with the s_ZBSDIFF1_143473138 literal — "the 8-B magic at *param_1", the 0x20-B header + three 8-B sizes with the sign bits, "the bsdiff variant magic … \\"ZBSDIFF1\\" = zlib-compressed bsdiff", the apply core FUN_1424e04b0 (7,557 B) over the zlib-inflated control/diff/extra streams with the add-copy-seek loop over the 12-B control triplets ("inference: the \\"bspatch\\" name"), the 0x1c0-B bsdiff object ctor FUN_1424e0a70); the Salsa20 keystream core (FUN_1424e3370 23,162 B — the pass\'s #2 body: 16x32-bit lanes in 4x4 groups, the ARX quarter-rounds with rotl 7/9/13/18, 20 rounds, the per-block additive constants, the final masked merge — "Salsa20-class (evidence: the rot constants + 16-lane 20-round structure + the 1749 s_expand_16_byte_k_143473320 \\"expand 16-byte k\\" sigma constant read at FUN_1424e3e20; inference: the exact primitive name)" — "the \'E\' BLTE codec\'s cipher"); the libcurl multi-socket pump (the curl global-init/cleanup callback set, the UDP socket-pair setup FUN_1424e2830 (the 0x7f000001 htonl loopback, 0x8004667e FIONBIO — "the IAT socket band 0x142f2e0f8..0x142f2e208 whole (a loopback UDP socket pair)"), the socket-registry update (the curl socket callback), the select/poll pump FUN_1424e2d40 (7,472 B; FUN_142c12160 = curl_multi_socket_action — "the libcurl multi-socket API half of the 210 download engine")); the stream-host tier (the 3-priority stream queue, the 0x188-B CASC session ctor/dtor, the session state machine with the multi-connection open, the "Battle.net Armadillo" directory builder FUN_1424e4150 (s_Battle_net_Armad0123456789ABCDEF_143473360 + the 0x6f6c6c69 "illo" half — "the Battle.net Agent-family data directory name", verbatim evidence), the download-stream state machine whole (the MD5 at +0x110 with the init constants 0x67452301/0xefcdab89/0x98badcfe/0x10325476 — "evidence: the +0x110/+0x160 hash state at every tier is MD5"), the EWMA throttle-rate calculator FUN_1424e2520); and the CASC file-API host (the 0xc58-B host + the entry heap build FUN_1424f0920 + the container open/read/close API with the "dynamic_container.read_truncated.count" tag, the CASC storage-open master FUN_1424f3ee0, the pass terminal body FUN_1424f48d0 = the CASC container read).',
        'evidence', '0x1424c9200', '0x1424f48d0', 211,
        'TACT/CASC content-addressing storage client (download, storage engine, dynamic container)',
        [occ(211, '0x1424c9200–0x1424f48d0',
             'Zones 1-8: "the .build.info/VFS manifest reader + the encoding-emit half" (FUN_1424ccc00 the range max, "the TACT VFS/build-info manifest grammar"), "the archives/patch-archives manifest half + the encoding-file/archive objects", "the residency bitset container + the BLTE codec tier (LZ4/zlib)", "the pipe-format parsers + local-archive index format + container/codecs factory", "the write-path codec streams + the bsdiff \\"ZBSDIFF1\\" codec + the Salsa20 keystream + the libcurl multi-socket pump", "the Salsa20 64-byte core + the stream-host tier + the CASC session objects", "the download-stream host + the MD5 verify state", "the CASC file-API host + the entry heap + the container API" (the pass terminal body FUN_1424f48d0).',
             zone=None)])

    # ---- pass 212: dynamic-container compaction/key-state tier
    entity(
        'Dynamic-container compaction/key-state tier (file-lock, key descriptors, free-space cache)',
        'component',
        ['the dynamic-container compaction/key-state tier whole (pass 212; the 211 T-211 bands resolved)',
         'the file-lock open master + the 0x2b0-B key-descriptor table + the free-space cache + the 4-record-geometry merge sorts + the key-state update VM'],
        'The dynamic-container compaction/key-state tier whole read at pass 212 (the 211 T-211 CASC container + local-file bands; "the dynamic container\'s own defragmentation and residency machinery"): the file-API front (the container read/write open pair FUN_1424f7e90/7ef0 differing only in the mode flag, the key-at-a-time read/poke/residency wrappers over the +0x1e-offset key rows), the 0xe10-B file-lock host ctor FUN_1424f5cd0 (dual pages, the wait queue, the 0xc58-B 16-row state array, the +0xb38 session link — "the 0xc58-B host of 211 now has its ctor"), the key-descriptor table ctor FUN_1424f6950 (the 0x2b0-B object: 16 rows x 0x50 over the 0x1408 0x1e-B key-descriptor rows with the 16-B key, size and three (1<<n)-1 bitmasks — "the file-lock\'s per-shard key material"), the key-descriptor match FUN_1424f6ce0, the stats logger FUN_1424f8440 (the s_casc_stats__143474960 "casc stats" prefix + the four statsd-format pages), the fmix64 find-or-insert FUN_1424f8570, the in-flight row register FUN_1424f8c40, the batched key-inflight collector FUN_1424fadf0; the container I/O tier (the write-side multi-chunk composer, the read-side chunk-completer, the 12-arg multi-key write master FUN_1424fb9c0, the "data.NNN" directory scanner FUN_1424fc700 (the 0x61746164/"data." literal, the 3-digit suffix, the data.%03d page-id map), the container read FUN_1424fcd20 — "the 211-named terminal", the key-table write FUN_1424fd410, the 0x9-row key-table sort FUN_1424fd5c0 with the 9-byte XOR-fold (>>4^)&0xf bucket, the file-lock open master FUN_1424fef80 (the 0x15-row state machine, the 0x9050400/0x10080800 initial page maps, the "section header"/"file header" allocations, 16 x 0x18 records x 0x12 stride, 0x200-B pages >>9, the 0x40000000 row-id scale), the 16-shard bulk-update family FUN_1424fffe0-class (the (sum>>4^sum)&0xf shard pick), the 0x41-row/16-page key-descriptor generator FUN_142500d40 (the MD5 digest over the path, the 0x3d6be971 third-arg checksum)); the local-file front (the extent-table find-or-insert FUN_142501b40, the session open master FUN_142501f40, the row-pool build, the compaction key-install master FUN_142502ad0 with the "dynamic_container.index.segment_header.key_exists" tag — "NEW 4th CASC container tag", the local-file stat/read FUN_142501630/FUN_1425033e0, the 0xb48-B shared-memory host ctor FUN_142504130 (the 0x504/0x1000 magic, the 0x106/0x104 page maps), the 0x1e-B key-descriptor emitter FUN_142504e90 (the AVX2 path pmovzxbd/vpsllvd for _DAT_143ac5f98 >= 5, the 8x8 &DAT_1434749f0 table), the 0x50-row merge sort FUN_1425053c0 (18,185 B) and the 0xc-row shared-pointer move FUN_142507040 (x76 — "the pass\'s widest shared utility"), the 0x103c-B container-object ctor FUN_142506c80); the shared-memory/page tier (the compaction whole FUN_1425075b0 (the page-scan -> row resize -> data.%03d scan -> 0x41-page descriptor emit -> 0x50-row sort -> drain -> close; the PTR_s_dynamic_compaction_*_143475200/208/210 telemetry, the _DAT_143474a40 compaction threshold), the truncation drain FUN_1425086e0 with the dynamic_compaction_error_truncat tag, the ".extract_bu" temp dir, the 0x8-row hole scan FUN_142508a20 ("the compaction estimate\'s input"), the free-space cache (the flush FUN_14250cb50 with the "free_space_cache.bytes_reallocated"/"free_space_cache.bytes_unused" tags — "NEW free-space-cache namespace", the first-fit alloc FUN_14250cd40, the free/reset pair), the shared-memory session family FUN_14250d630-class (the "Global\\\\" Win32 namespace — "evidence: the 0x5c backslash + \\"Global\\\\" Win32 namespace", the ".lock" suffix (0x636f6c2e+0x6b), the 5000000000/100000000 the 5-s/100-ms retry), the SDDL UAC-string session open FUN_142512020 (L"D:(A;;GA;;;WD)(A;;GA;;;AN)S:(ML;;NW;;;ME)" — "evidence: the Win32 CreateFileMapping/MapViewOfFile SACL path"), the global-lock gate FUN_142512170 (x21); the key map and size classes (the 0xc-record file-lock checksum FUN_142512c60 (x19): the seed 0x21524111, the 6-round ARX rotate ladder + 6-tail mix — "evidence: a 6-round + 6-tail ARX/rotate checksum distinct from MD5", the 0x34-row size-class family FUN_1425123c0-class over the &DAT_143474d70..d88 4-deck ladder — "NEW: the 0x34-row size-class table"), the 0x21-page 6-candidate + 8-row emit FUN_142513230, the compaction read/write chain FUN_142514560-class (the "dynamic.compaction.error.async_write"/".remove_key"/".async_read"/".update_residency"/".reconstruct_key_mapping" tags — "NEW dynamic.compaction namespace"), the 0x50-row merge sort FUN_142515600 (18,241 B — the range max; "the 0x50-row sort of FUN_1425053c0\'s family over the compaction row pool"), the compaction driver FUN_142516b30 (the second namer of the range max), the post-compaction drain FUN_142517130; the 0x60-row tables (the find-or-insert FUN_142517620 with the (h>>0x10^h)*-0x7a143595; (h>>0xd^h)*-0x3d4d51cb ladder — "NEW: a 32-bit xxhash-style … ladder, distinct from the fmix64 family"), the 0x14/0x18-page pair and the hole-table six, the 20-hex-char key filename grammar FUN_14251ae30-class (strlen == 0x14, the "data.local"-class suffix — "the 211-named \\".idx\\"/\\"data\\"/\\"shmem\\" family\'s own 20-char key filenames"), the golden-ratio combine FUN_14251c1d0-class (the standing fmix64 double-mix then (u4>>2)+0x9e3779b9+(u3>>0x10^u3)+u2*0x40^u2 with the & *(int*)(param_1+0x20)-1 bucket — "the 32-bit boost::hash_combine golden-ratio 0x9e3779b9 seed finally read as a body (inference for the \\"boost\\" name; evidence for every constant)" — "the fmix64/golden-ratio family finally unified"); and the key-state tier (the 0x21-page pair, the 0x12/0x20-record IO family with the 0x12-B v7 vs 0x20-B v8 record geometry, the key-state update VM FUN_142520590 with the 7-case switch (1 = set-range, 2 = set, 3 = clear, 4 = "dynamic_container.key_state.mark_fully_resident", 5 = ".mark_fully_nonresident", 6 = append, 7 = compact) and the "grew_update_buffer" tag, the SEH handler FUN_142520e50 with the "dynamic_container.structured_exception.in_page_error.retries_failed"/".unhandled" tags — "NEW structured_exception namespace", the SEH-retry logger FUN_142520f50 (x23: the retry_1_succeeded/retry_2_succeeded pair), the key-state apply family FUN_1425214f0-class, and the pass terminal body FUN_142521b30 = the 0x20-record erase).',
        'evidence', '0x1424f4b30', '0x142521b30', 212,
        'TACT/CASC content-addressing storage client (download, storage engine, dynamic container)',
        [occ(212, '0x1424f4b30–0x142521b30',
             'Zones 1-8: "the file-API front + the 0x1424f6xx-faxx container-band head + the mode-dispatch pair", "the container I/O tier + the free-space cache + the compaction estimate", "the local-file front + the extent/key-descriptor pair + the sort quartet", "the shared-memory/page tier + the free-space cache + the entry-block sort quartet", "the shared-memory/file-map tier + the Win32 error family + the entry-block merge sort", "the compaction drivers + the 0x14-row key map + the free-space estimator", "the 0x60-row tables + the 0x14/0x18-page pair + the 0x20-record merge sort", "the 0x21-page pair + the 0x14-record merge sort + the key-state VM + the SEH pair" ("the pass terminal body FUN_142521b30: the 0x20-record erase").',
             zone=None)])

    # ---- cross-group continuations (no new entities; occurrences into existing inventory entities)
    # INV-0728: the pb belt continues through pass 201 (14 more .pb.cc files + the wire novelties zone)
    continue_with('INV-0728', [
        occ(201, '0x14233a850–0x14235b170',
            'The Battle.net client pb belt\'s 201 tail: "14 proto files" read (connection_service tail, rpc_config, game_utilities_service_2, authentication_types/listener/service, account_service_4 (api/server/v2 — the first server-side API file), channel_id (api/client/v1 — the first v1 file), semantic_version + the global_extensions quintet); "The belt is still self-referential: pass-200\'s attribute_types/game_account_handle/rpc_types bodies are reused as embedded submessage ctors/parsers/serializers throughout"; the account_types_3 mega-file at 202 closes the belt: "the .pb.cc belt is CLOSED … the belt\'s file count stands at 18+5 = 23 .pb.cc files across passes 199-202".',
            zone=None)])

    # INV-0400: the pb runtime gets its defining bodies (206-208)
    continue_with('INV-0400', [
        occ(201, '0x1423fb…–0x1423ff…',
            'The 201 record\'s T-200 carried set gains named defs behind the cursor: FUN_14241cb10 (enum-out-of-range -> unknown fields), the 0x142436… RegisterExtension family (FUN_1424361f0), the 0x142448… descriptor.pb option handles (FUN_142448440/4a0/470/4d0/89d0) added to the already-open 0x1423fb…-0x1423ff… band.',
            zone=None),
        occ(202, '0x1423fb…–0x1423ff…',
            'T-200 carried again (the 202 record): "the protobuf runtime defs (0x1423fb…-0x1423ff…, FUN_14241cb10, the 0x142436… RegisterExtension family, the 0x142448… option handles — now including FUN_142448500 the ServiceOptions handle) stay behind the cursor (chunks ~1704+)".',
            zone=None),
        occ(205, '0x1423fb560–0x1423fc210',
            'The blz telemetry pb belt\'s shared plumbing names the runtime defs as its biggest consumer: "the belt\'s shared plumbing — the CHECK-message builder FUN_1423fc2d0 (the 201-era string concat), the 0x1423fc380 builder, the varint reader family FUN_1423fd7c0/960/a60/d3c0/d340/300 (the 47/31/30-hit readers), the wire-writer family FUN_1423fe180/1c0/520/4c0/730/880/8f0/ab0/fdd0/eff0/0c0/160/1a0/2f0/3c0/490/560/570/5e0 — all live in chunks 1705+" (T-NEW: the protobuf runtime tail continues @1705+).',
            zone=None),
        occ(206, '0x1423fc2d0–0x142427960',
            'T-200\'s protobuf-runtime proper read whole this pass: "the protobuf message_lite tail + the io layer (coded_stream / zero_copy_stream_impl) + the whole descriptor.cc build half + the whole generated_message_reflection.cc Reflection API + reflection_ops.cc + wire_format.cc parse/serialize halves — i.e. T-200\'s protobuf runtime proper, the defs every pb-cc belt calls" (the named giants FUN_142416670 40,417 B SetOptionValue / FUN_142410de0 35,914 B InterpretSingleOption / FUN_142406df0 37,197 B BuildFile / the range max FUN_142427960 10,390 B WriteFieldByType); "T-200 CLOSED for the runtime proper".',
            zone=None),
        occ(207, '0x142428150–0x14244c9f0',
            'T-200 CLOSED whole: "This pass read its two remaining named defs: FUN_1424489d0 (the descriptor.pb.cc AddDescriptors/registration master — 21 default instances, the 0x1161-byte AddSerializedFile, the \\"google/protobuf/descriptor.proto\\" RegisterFile, the 0x25b/0x25c startup gates) and FUN_142449270 (the reflection-object install master — 21 GeneratedMessageReflection ctors over the 0x1441f41d8..4340 field-offset band)"; plus the text_format belt, the extension_set_heavy tier and the descriptor_database.cc tier whole.',
            zone=None),
        occ(208, '0x14244cb20–0x142454060',
            'The pb runtime tail closes at 0x142454060: "the tokenizer.cc/strtod.cc/substitute.cc/dynamic_message.cc heads + the T-207 named defs all read whole" (the $n-formatter trio defs, the FUN_142452850 extension parse driver, the FUN_142453830 field-999 writer, the DynamicMessageFactory remainder); "no further T-207 target exists in-corpus".',
            zone=None)])

    # INV-0491: the telemetry/statsd client tier — the 204 "blz" client is the SDK sibling, not the same tier;
    # but the statsd metric grammar ("%s:%lld|c|@%0.2f" formats) is the same wire family -> occurrence
    continue_with('INV-0491', [
        occ(210, '0x1424af9c0–0x1424afa60',
            'The TACT download client\'s four metric emitters re-use the statsd wire grammar verbatim: "%s:%lld|c|@%0.2f\\\\n", "%s:%lld|g\\\\n", "%s:%lld|s\\\\n", "%s:%lld|ms|@%0.2f\\\\n" (VERBATIM format evidence: the statsd-style |c/|g/|s/|ms grammar) — the pass-158/159 statsd wire writer\'s grammar in the TACT client.',
            zone=None),
        occ(212, '0x1424f8440–0x14250c650',
            'The CASC stats logger re-sights the same four statsd formats ("casc stats" prefix, the four format pages FUN_14250c650/6b0/6d0/6f0 = "%s:%lld|c|@%0.2f" / "%s:%lld|g" / "%s:%lld|s" / "%s:%lld|ms|@%0.2f").',
            zone=None)])

    # INV-0492: the libcurl engine — the 159-tier wrappers now seen with TACT call sites
    continue_with('INV-0492', [
        occ(210, '0x1424c1030–0x1424c2f20',
            'Library identified by codes: "the HTTP layer is libcurl — the FUN_142c10df0 setopt / FUN_142c10d70 getinfo / FUN_142c11f90 multi-setopt / FUN_142c11c30 multi-info-read wrappers (the 159-tier libcurl belt) are now seen with their TACT call sites; the option codes 0x4e2b (WRITEFUNCTION), 0x2712 (URL), 0x2717 (RANGE), 0x200002 (RESPONSE_CODE), 0x100015 (PRIVATE) match the published CURLOPT/CURLINFO enums (evidence: the codes; inference: the enum names, cross-checked against the 159 libcurl identification)" — the per-transfer curl-easy setup FUN_1424c1030 and the download-thread pump master FUN_1424c1ef0.',
            zone=None),
        occ(211, '0x1424e2660–0x1424e2d40',
            'The libcurl multi-socket half: the curl global-init/cleanup callback set over the _DAT_144228e74 refcount, and the select/poll pump FUN_1424e2d40 (7,472 B) with FUN_142c12160 = curl_multi_socket_action — "the libcurl multi-socket API half of the 210 download engine" (the 210 easy-handle engine\'s event-driven twin).',
            zone=None)])

    # INV-0096: the game JSON DOM — the 203 bs JSON belt is the SDK\'s own; the 207 text-format is pb\'s.
    # Neither merges (different object models); the record distinguishes them, so no continuation here.

    # INV-0013: the 181-B/TLS-guard epoch idiom re-sightings
    continue_with('INV-0013', [
        occ(202, '0x14237b380',
            'The SSPI singleton FUN_14237b380 (magic-static TLS-guard _DAT_1441f2cd8 returning &DAT_1441f2cc8 = the SecurityFunctionTableA) — the magic-static epoch-guard idiom in the SChannel backend.',
            zone=None),
        occ(204, '0x1423aa990–0x1423d1f00',
            'The shared-lib init gate FUN_1423dea90 (the FUN_1423fcf20/_DAT_1441f4008 once-init, the FUN_1423fb5a0 default-instance install — "the pb default-instance + descriptor-pool pattern", the PTR_FUN_1431428d8 init routine) — the once-init epoch idiom in the pb belt.',
            zone=None),
        occ(209, '0x14248a360',
            'The logging/event tier\'s init-once guard pair FUN_14248a360/3a0 ("0x101 state, _Init_thread_footer the magic-static epoch — the TLS-guard convention, x1 here").',
            zone=None),
        occ(212, '0x142511f60',
            'The 0x50-row magic-static FUN_142511f60 (_DAT_144228e80 the init-epoch) — the TLS-guard convention in the compaction tier.',
            zone=None)])

    # INV-0446: _DAT_144188200 re-sightings
    continue_with('INV-0446', [
        occ(201, '0x14235b170–0x14235b8a0',
            'The field_options release FUN_142357b80 "frees the raw ExtensionSet row via _DAT_144188200+0x40" — the allocator singleton\'s vt+0x40 free in the pb extension mechanism.',
            zone=None),
        occ(204, '0x1423c1af0–0x1423c1c80',
            'The telemetry client\'s multi-bucket destructors and hash-map removes free through the _DAT_144188200 vtable (vt+0x40); the 204 record\'s new-BSS list names "_DAT_144188200 (the allocator singleton the final frees route through, vt+0x40 free)".',
            zone=None),
        occ(205, '0x1423fb560–0x1423fb5a0',
            'The message_lite default-instance release FUN_1423fb560: "the _DAT_1441f4000 sentinel free via the _DAT_144188200 vt+0x40 — the belt\'s null-string singleton release".',
            zone=None),
        occ(206, '0x142425050',
            'The reflection_ops MergeFrom master and the descriptor.cc table allocator route their row frees through the allocator singleton\'s vt+0x40 (the 206 zone-2 table allocator FUN_1424045c0 family).',
            zone=None),
        occ(209, '0x14247c800–0x142482850',
            'mimalloc serves the whole client: "the allocator serves the whole client (the func_0x0001424a8df0-class alloc-fail paths and the PTR_FUN_143aafdc8 malloc-free pair — the free func_0x000140578190 and alloc func_0x000141b1ab00 of ledger 13 route here)" — the central allocator front-end\'s backend identified as mimalloc.',
            zone=None)])

    # INV-0062: worker/job thread pools re-sightings
    continue_with('INV-0062', [
        occ(203, '0x1423873b0–0x142387780',
            'The net-stack thread-pool start FUN_1423873b0 (0x20 threads at param_1+0x2c, each 0x38-stride slot spawned by FUN_14269d680(entry=FUN_142387780, param=slot, +0x34 prio)) and the resolver thread FUN_142384580 (FUN_14269d680 spawning entry FUN_142384a50 = "bs Resolver") — the standing thread-launch family in the bs net stack.',
            zone=None),
        occ(210, '0x1424c1390–0x1424c33e0',
            'The download-thread launch FUN_14269d680(FUN_1424c33e0, …) + "the download-thread main loop FUN_1424c33e0 (the 1-s wait, the pump, the shutdown exit)" — the same thread-launch family in the libcurl engine.',
            zone=None),
        occ(209, '0x142492750–0x142492d20',
            'The TACT worker-thread pool: "FUN_142492750/820/9f0/a30/be0/d20 the worker-thread pool (FUN_14269d680 the thread create, FUN_142492d20 the thread loop: the +0xd8 work list, the 0xe8-stride args, 0x30-column job rows)" (read @209 zone 6; consumed through 211).',
            zone=None)])

    # INV-0084: record introsort/heapsort family — the 209/210/212 introsort ports
    continue_with('INV-0084', [
        occ(209, '0x1424939a0–0x142493bd0',
            'The TACT introsort port FUN_1424939a0/3bd0 ("median-of-9 pivot FUN_142493bd0, the 0x100/8 threshold, the 0x58-FUN_1424afe80 emit — this sort feeds FUN_142494d10\'s block-table rebuild; evidence: the same insertion/heap skeleton as pass 85\'s FUN_140df2c80").',
            zone=None),
        occ(210, '0x1424aceb0–0x1424c5e10',
            'The 210 introsort ports: the 0xb0-stride port FUN_1424aceb0 (27,055 B — "the classic introsort shape"), the 8-B port FUN_1424aed90/af180, the 0x14-row port FUN_1424c4b70, the 0x50-row 16-B-memcmp port FUN_1424c5080 (26,895 B) and the 3-key/string-comparator sorts FUN_1424c5710 (24,933 B)/FUN_1424c5e10 (21,676 B) — all with the median-of-9 + heap + insertion skeleton.',
            zone=None),
        occ(212, '0x1424fd5c0',
            'The 212 sort twins: "the 28 next-entry-inside overlaps are the sort-family twins (sharing the median-of-9/heap/insertion skeleton: the 0x9-row key-table sort FUN_1424fd8d0/heap FUN_1424fea50/cf0, the 0xc-row merge/heap FUN_1424fdf70/FUN_1424fe910, the 0x50-row FUN_1425053c0/heap FUN_142506600/move FUN_142507040, the 0x13/0x21-pair FUN_14251d160/FUN_14251d830, the 0x20/0x12-record merge FUN_14251ff30/FUN_1425202b0, and the 16-B-key FUN_14250b290/heap FUN_14250b790)".',
            zone=None)])

    # INV-0055: the container/allocator library — the SSO/vector plumbing re-sightings
    continue_with('INV-0055', [
        occ(202, '0x1405b2d10',
            'The 0x1405b2d10 buffer-extend master is the 202 belt\'s densest consumer: "FUN_1405b2d10 x56 = the buffer-extend master (the 0x1405b2d10 string-growth family — this pass is its densest consumer yet: every HTTP/SChannel string builder calls it)".',
            zone=None),
        occ(204, '0x140593b20',
            'The SSO string assign FUN_140593b20 x64 — "the range\'s top call targets are the two subsystems\' own plumbing: FUN_140593b20 the SSO string assign x64".',
            zone=None),
        occ(205, '0x140593b20',
            'The SSO assigns FUN_14072d770 x17 and the SSO copy FUN_14053b270 x30 across the storage-engine tier (the HTTP response-apply and row-copy paths).',
            zone=None),
        occ(211, '0x141c6c7b0',
            'The 206-era array grow FUN_141c6c7b0 x21 ("the 206 array grow") consumed by the compaction tier\'s row-array family.',
            zone=None)])

    # INV-0339-family: none. The 202 channel/router is the SDK\'s own reliable-ordered protocol (new entity),
    # not the game\'s net-message protocol tier.

    # INV-0046: masked-pointer layer — the 202 router\'s obfuscated callbacks + the anti-tamper log gates
    continue_with('INV-0046', [
        occ(202, '0x142364a70–0x142366070',
            'The router dtor pair\'s anti-tamper gated service iteration: "the +0x32fbc41b3c18810c ^ 0xf1ceb9b2a03ed26b masked-ptr store, the DAT_143848313 ^ *(_DAT_143b79598+0x7d) ^ rot(x+0xd30cc6035a9fd50d) verify — the ledger-36/T164-1 obfuscation family" used for every service/connection pointer in the router\'s trees; plus the token-map callback chains ((x ^ 0xf1ceb9b2a03ed26b) + 0xcd043be4c3e77ef4 and the 0xc7fe19fefb93709b ^ 0xaf9693a7ae000a29 / rot 0x36/0xb / ^ 0x6056d344ac5e6c7 / ^ 0xbc / + 0x4f1f96ff1ee123f9 chain).',
            zone=None),
        occ(202, '0x142368b30–0x142369050',
            'The per-connection timeout state machine\'s anti-tamper log gate: "the anti-tamper log gates (_DAT_143b795a0/98 + 0x946f72f578e548d3-rot mix + the &UNK_142f7aa08/142f7aa18 nibble tables … the trace-emit guard wrapped around every state change)".',
            zone=None)])

    # INV-0048: anti-tamper constant-compare traps — the canary family FUN_1426c3d40 sightings
    continue_with('INV-0048', [
        occ(201, '0x1426c3d40',
            'The frame-guard close FUN_1426c3d40 x102 ("FUN_1426c3d40 x102 = frame-guard close") in the pb belt\'s top call targets — the anti-tamper canary of the whole 201-212 runtime era (x102/x88/x53/x58/x96/x149/x106/x86/x92/x107/x156/x133 across the passes).',
            zone=None),
        occ(205, '0x1426c3d40',
            'The canary x96 in the 205 telemetry pb belt ("FUN_1426c3d40 anti-tamper canary x96") with the func_0x0001423c1f10 interlocked scope guards ("the MSVC/LLVM atomic lowering, not obfuscation").',
            zone=None),
        occ(209, '0x1424847e0–0x1424847e0',
            'mimalloc\'s own canary: "the _DAT_143ac5f40 ^ stack canary + the 512-MB-aligned segment mask" opening the free path — the anti-tamper stack-cookie seed _DAT_143ac5f40 ("the anti-tamper stack-cookie seed this whole belt uses in its canary", the 204 record).',
            zone=None)])

    # INV-0229 / INV-0057 / INV-0075: hash families by exact ladder constants
    # (a) the golden-ratio/fmix64 double-mix (the 199 fmix64 law) — recorded as INV-0057 continuation? No:
    # the -0xae502812aa7333 ladder was recorded in the group_14 notes as "the bgs SDK's own map hash" within
    # INV-0727's belt; group_14's note keeps it there. The ladder re-sights here via INV-0727 continuations.
    continue_with('INV-0727', [
        occ(202, '0x1423802d0–0x1423802d0',
            'The fmix64 fd-table get-or-insert FUN_1423802d0 ("the 199 fmix64 law verbatim: x -0xae502812aa7333 then x -0x3b314601e57a13ad, xor-shift 0x21") and the proactor register FUN_142386df0 / unregister+close FUN_142387140 (the same law at +0x760) — the bgs SDK\'s own map hash in the socket layer.',
            zone=None),
        occ(203, '0x142383190',
            'The fd-table register FUN_142383190 ("the fmix64 family verbatim ((x>>0x21)^x x -0xae502812aa7333, then x -0x3b314601e57a13ad, bucket & (cap-1)) on the fd, chains at +0x2, rows 8-B at +0x8") and the 8-B-row hash insert/grow FUN_142384270/3a0 — the same law in the resolver band.',
            zone=None),
        occ(204, '0x1423bff60–0x1423c1af0',
            'The telemetry client\'s two fmix64 instances: the pointer-keyed registry insert FUN_1423bff60 ("the standing 199-law family verbatim … chained rows 0x30-B, load-factor grow") and the counter registry insert/remove FUN_1423c8770/8930 ("the 199 law again") — both instances of the standing 199 law.',
            zone=None),
        occ(205, '0x1423d4850–0x1423d7ea0',
            'The 205 re-sights: the counter/attribute name lookup FUN_1423d4850 ("the (x>>0x21)^x * -0xae502812aa7333 / * -0x3b314601e57a13ad / >>0x21^x ladder (the 199 law, evidence — case-folded via the +0x20 wrap)") and the pointer-keyed map insert FUN_1423d7ea0 ("the 199 law verbatim") — the bgs SDK\'s own map hash across the telemetry client.',
            zone=None),
        occ(206, '0x1424003c0–0x1424009b0',
            'The pb runtime\'s own 5*+c symbols hash (FUN_1424003c0: "the 5*+c hash, *0xffff + name-hash bucket") — a different (non-fmix64) string hash family native to the pb runtime; recorded here as the SDK-belt\'s hash note, not merged with the fmix64 law.',
            zone=None),
        occ(210, '0x1424a1cb0',
            'The 0x20-stride open-addressing cache with "the ledger-32 fmix64 double-mix (-0xae502812aa7333 / -0x3b314601e57a13ad, the 207-sibling), power-of-2 grow + rehash" in the download-client object tier.',
            zone=None),
        occ(211, '0x1424ca4d0–0x1424f11f0',
            'The fmix64 caches across the storage engine: the 0x188-row cache inserter FUN_1424ca4d0 ("the -0xae502812aa7333/-0x3b314601e57a13ad double-mix"), the five fmix64-keyed session caches of the file-IO host (0xe0/0x210/0xa48/0x48/0x1e0-row), the fmix64 find-or-insert FUN_1424f8570 and the 0x10-stride table remove FUN_1424f11f0 in the CASC file-API host.',
            zone=None)])

    # INV-0057: hash family A — no 201-212 record re-sights the *0x40000+~k ladder; the golden-ratio
    # combine of pass 212 is a NEW family (the record says "distinct from both fmix64 and ... family"),
    # carried inside the 212 entity's summary, not merged.

    # INV-0229: hash family F — no re-sightings in 201-212 (the 204/210 xxhash-style ladders are new and
    # recorded in-entity).

    # INV-0470: inline MD5 — the TACT digest computer pair is MD5
    continue_with('INV-0470', [
        occ(210, '0x1426a5100',
            'The TACT digest-computer update/final pair FUN_1426a4f40/FUN_1426a5010 ("x31/x24 callers … MD5 — confirmed by the 4 init constants read at FUN_1424ee600" at pass 211; first consumed as the index-parser digest verify at 210: "the digest verify (FUN_1426a5100/4f40/5010 the 16-B digest computer, memcmp vs the content key)").',
            zone=None),
        occ(212, '0x14251a4a0–0x14251a4a0',
            'The 0x14-record reassembly digest: "the FUN_1426a4f40/-a5010 MD5 over the 0x14-record head — evidence: the 0x14-record digest is MD5"; the key-descriptor generator FUN_142500d40 re-uses the pair.',
            zone=None)])

    # INV-0053: voice/chat Vivox — no 201-212 re-sighting.

    # INV-0596: resource-content streaming tier (the game-side TACT consumer) — the 209-212 belt is the
    # SDK-side storage client; the record ties them ("the belt ties to the 204/205 telemetry client's
    # decompression needs"), the game-side tier stays its own entity. No merge (different sides).

    # INV-0325: the metric/telemetry channel subsystem 0x142364xxx/0x142365xxx — its pb.cc/gRPC transport
    # runtime read whole at pass 202 per the thread audit. That is the bgs channel/router + range/routing/
    # register_method_types belt; the 202 zones 3-5 router runtime IS the transport runtime the thread audit
    # resolved. Continuation occurrence (the audit answer landed in this group's records):
    continue_with('INV-0325', [
        occ(202, '0x142361e80–0x142369eb0',
            'The 0x142364xxx/0x142365xxx band read whole as the bgs RPC channel/router + account_types_3/range/routing/register_method_types .pb.cc belt: "the router (FUN_1423649b0 … sink at +0x268, two 0x7ff-bucket tables …)" with "FUN_142361e80 x28 (account_types_3\'s registration master, pulled by its own lazy getters and the 12 sibling registration masters)" — the thread-audit answer (the pb.cc/gRPC transport runtime) read in this range.',
            zone=None)])

    # INV-0444: the 0x20-B SSO string kit — the pb belt's SSO/`repeated_field.h` plumbing re-sights
    continue_with('INV-0444', [
        occ(205, '0x1423df280',
            'The telemetry pb belt\'s message-family ctors use the 0x28-B SSO default rows (the _DAT_1441f4000-tagged SSO installs; "the field-zero families (the 0x28-B SSO _DAT_1441f4000 default install)") — the SSO string-kit conventions in the generated belt.',
            zone=None),
        occ(207, '0x14243e8a0–0x14243fd50',
            'The descriptor.pb.cc CopyFrom drivers use the "_DAT_1441f4000 SSO-copy idiom: 0x28-B string row create + FUN_140593b20 copy — evidence, 12 uses".',
            zone=None)])

    # INV-0522: the PDB build-path strings — the 2_25_0_1 build tag extends to three more SDK roots
    continue_with('INV-0522', [
        occ(204, '0x1423aa990–0x1423d1f00',
            'The 204-205 telemetry SDK\'s PDB paths: "the belt carries no PDB paths" (identified by literals) but the 205 record pins the third SDK root: "The PDB paths are verbatim D:\\Madness\\production\\Worker\\2_25_0_1\\… (build-tag 2_25_0_1, matching the Battle.net client 2.25.0.1 belt read at passes 199-202)".',
            zone=None),
        occ(205, '0x1423dcd60–0x1423fc210',
            'The blz telemetry pb belt PDB paths: "The PDB paths are verbatim D:\\Madness\\production\\Worker\\2_25_0_1\\3rdparty\\telemetry-standard-messages-blizzard\\…" — the second embedded SDK under the same build tree.',
            zone=None),
        occ(206, '0x1423fc2d0–0x142427960',
            'The protobuf runtime PDB root: "The PDB paths are verbatim D:\\Madness\\production\\Worker\\2_25_0_1\\3rdparty\\protobuf\\src\\google\\protobuf\\… throughout (the same 2_25_0_1 build tag as the 199-202 Battle.net client belt and the 204-205 \\"blz\\" telemetry SDK)" — "the 2_25_0_1 build tag is now confirmed as the protobuf source root too … one build tree, three SDKs".',
            zone=None),
        occ(207, '0x142428150–0x14244c9f0',
            'The 207 PDB set (descriptor.pb.cc / text_format.cc / extension_set.cc / repeated_field.h / descriptor_database.cc / message.cc / zero_copy_stream.cc under the same root) — the third-party protobuf checkout continues.',
            zone=None)])

    return
