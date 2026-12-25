#!/usr/bin/env python3
"""Group_20 entities, part B: the CustomGame schema-doc + pb era, the
kind-id row-object library, the JamMessage runtime, the ProTelemetry Client pb
tier, cmark, and the 267-273 cross-belt re-identifications."""
from g20_common import ENGINE, occ, entity, continue_with

# ---------------------------------------------------------------- new entities

entity(
    'Global type-object resolver (FUN_141fd3a90, the app-object type-id resolver)',
    'component',
    ['FUN_141fd3a90 (the global resolver)',
     'the doc engine\u2019s backbone (pass 267 wording)',
     'the global type-object resolver first mapped pass 31'],
    'The engine-wide type-id-to-object resolver FUN_141fd3a90, sighted in the notes of five earlier entities (the hotfix verifier at 63, the store-row chain at 38, the provider belt at 65, the resource registry at 176, the component-attach belt at 179) and read here as the schema-doc engine\u2019s backbone: \u00d765 calls in pass 267 alone \u2014 "the doc engine\u2019s every access", with the doc tier resolving every 0x1d8-stride doc\u2019s type object through it.',
    'evidence',
    ENGINE,
    [occ(267, '0x141fd3a90\u20130x141fd3a90',
         'Cross-belt re-sights: "FUN_141fd3a90 \u00d765 (the global resolver \u2014 the doc engine\u2019s backbone, first mapped pass 31)" \u2014 the doc filter master resolves each member\u2019s type object through it, and the ushort-id builders fetch rows via FUN_141fd3a90(0xca00000000001d5).')])

entity(
    'CustomGame settings schema-doc engine (declarative settings documents, 267)',
    'subsystem',
    ['the schema-doc engine (0x142d25790-0x142d3c870, 267)',
     'the declarative custom-game settings tier',
     'the 4-bit kind-mask backtracking assigner FUN_142d32280'],
    'The declarative settings-document engine read whole at pass 267 (docs are typed rows resolved through FUN_141fd3a90, members named and stored by the FNV-1a-32 member-name hash, kind tags 1/2/3/0xf = bool/int/float/string with the RTTI four, validated against the pass-43 JSON DOM emitters, serialized to the pb wire, and 4-bit kind-mask constraint systems solved by the recursive backtracking assigner FUN_142d32280 + the fixpoint propagator FUN_142d330b0) \u2014 "a settings-schema engine in the same family as passes 95-129\u2019s STU schema tier, but runtime-doc-based (each doc a 0x1d8-stride row) rather than codegen-descriptor-based"; the packed-handle tag 0xd80000000000000 (pass 195\u2019s law) is this tier\u2019s row-tag namespace (~40 sites). The doc engine is the declarative half of the CustomGame settings feature, the pb tier the wire half.',
    'evidence',
    ENGINE,
    [occ(267, '0x142d25790\u20130x142d3c870',
         'The tier read whole: "a schema-doc engine (0x142d25790-0x142d3c870) \u2014 declarative \u0022setting-doc\u0022 rows with member names, kind tags 1/2/3/0xf \u2026 budget/nibble-mask constraint solving with a recursive backtracking assigner, and JSON-to-doc validation (\u0022Missing \u0027%s\u0027 member.\u0022)" \u2014 the doc selector twins, the doc clone master FUN_142d26d40, the 0xc5 checksum gate, the row filter master FUN_142d29f50 (the doc\u2192JSON serializer), the row validator, the \u00d796 id lookup FUN_142d2cf30, the 3-tier mask apply, the validation master\u2019s full error-code list, and the row master FUN_142d33860.')])

entity(
    'FNV-1a-32 member-name hasher (FUN_142159220, the 0x14215 writer-def band)',
    'component',
    ['func_0x000142159220 (the T44-2 writer-def region\u2019s FNV-1a-32)',
     'the member-name hasher consumed @267'],
    'The FNV-1a-32 hash function of the 0x14215 band, sighted in the notes of the hero-record engine (pass 45), the area-effect grid (51) and the overhead-marker tier (89), and consumed at pass 267 as the schema-doc engine\u2019s member-name hasher \u2014 "every doc member is stored by name hash"; the CODE_MAP thread audit names it "the FNV-1a-32 member-name hasher, consumed @267" (the T44-2 writer-def thread\u2019s closure).',
    'evidence',
    None,
    [occ(267, '0x142d29e80\u20130x142d29f20',
         'The kind setters of the doc tier: "the kind setters FUN_142d29e80/d29eb0/d29ef0/d29f20 (kind 1/0xf/3/2 again \u2014 bool/string/float/int, this time through func_0x000142159220 = the FNV-1a-32 of the 0x14215 band, T44-2\u2019s writer-def region, consumed here as the member-name hasher: every doc member is stored by name hash)".')])

entity(
    'Contentful headless-CMS CDN client + competitive rank-stat tier (267)',
    'component',
    ['the HTTP / Contentful / rank-stat tier (pass 267 zone 4)',
     'the Contentful Delivery API client (FUN_142d37b00 the URL master)',
     'the MongoDB-style search-filter builder FUN_142d38040',
     'the competitive-rank service client (the rank-member namespace, the leaderboard introsort, the Crockford-base32 share-code encoder)'],
    'The interleaved CDN/rank tier read at pass 267: the Contentful Delivery API client (the URL master FUN_142d37b00 with the verbatim query grammar \u0027%s/v3/content_types/%s/entries\u0027 + \u0027&environment=%s\u0027/\u0027&locale=%s\u0027/\u0027&limit=%i\u0027/\u0027&asc=%s\u0027/\u0027&desc=%s\u0027/\u0027&query=%s\u0027/\u0027&only[BASE][]=%s\u0027, the MongoDB-style filter builder FUN_142d38040 and the field-list builder FUN_142d38370, the api_key/access_token header pair, manifest.json, the content-addressed path builder, the curl-easy writer init + the stream-write loop, and the 2026-12-22 thread-audit closure: base host DAT_1439dc6c0 default-filled at bootstrap with "https://cdn.blz-contentstack.com") beside the competitive rank-stat tier (the rank-tier comparator + the 5-sub-tier ladder + the \u0027Invalid\u0027/\u0027Narrow\u0027/\u0027Wide\u0027 tier-name pages, the 11-threshold band _DAT_1439bc468..6a0, the recursive stat-requirement evaluator with modes 0..5 = sum/min/max/mean/difference/add, the hero-row sort comparator, the shop-id lookup + the currency packer, the I/L/O\u21921/0 normalizer and the \u00270123456789ABCDEFGHJKMNPQRSTVWXYZ\u0027 Crockford-base32 share-code encoder, the double-mix row hash, and \u2014 in the pb tier\u2019s zones \u2014 the competitive-rank member namespace tables and the 0x68-row leaderboard introsort FUN_142d433d0).',
    'evidence',
    ENGINE,
    [occ(267, '0x142d33e30\u20130x142d3c770',
         'Zone 4 \u2014 "the HTTP / Contentful / rank-stat tier (the pass\u2019s plaintext belt)": the URL master FUN_142d37b00 ("the Contentful Delivery API CDN query grammar, verbatim"), the keypair adder, the MongoDB-style filter builder FUN_142d38040 + the field-list builder, the tier-value walk + tier-name pages, the 11-tier range gates, manifest.json + the content-addressed path, the recursive stat-requirement evaluator, the shop-id lookup, the base32 share-code generator FUN_142d3b9f0, and the thread-audit note "base host cdn.blz-contentstack.com \u2026 entries JSON read via the shared DOM fetchers".'),
     occ(267, '0x142d406e0\u20130x142d433d0',
         'The rank surfaces inside the pb tier\u2019s zones: "the rank member tables \u2026 (\u0027leaderboard_position\u0027, \u0027input_pool\u0027, \u2027match_platform\u0027, \u0027new_season_rank_sub_tier\u0027, \u2027new_season_rank\u0027, \u0027rank_sub_tier\u0027, \u0027role_guid\u0027, \u0027ranks\u0027, \u0027rulesetqueue_guid\u0027, \u0027rank_info\u0027, \u0027highest_rank\u0027, \u0027old_rank\u0027, \u0027old_rank_subtier\u0027, \u0027new_rank\u0027, \u0027new_rank_subtier\u0027, \u0027level_delta\u0027 \u2014 the competitive-rank member namespace)" and "FUN_142d433d0 (4,694 B) the 0x68-row introsort \u2014 the in-place leaderboard sort".')])

entity(
    'CustomGame.pb.cc generated-protobuf tier (opens @0x142d3c870, closes whole 267-268)',
    'library',
    ['the CustomGame.pb.cc tier (passes 267-268)',
     'the game/Core/Utilities/Protobuf generated unit (the Worker\\2_25_0_1 build stamp)',
     'the descriptor-pool building master FUN_142d58960',
     'the top-level 18-field CustomGame-settings parser FUN_142d4f660'],
    'The generated protobuf-2.6.1 message tier of the CustomGame settings feature, pinned by 25 CHECK-failure copies of \u0027D:\\Madness\\production\\Worker\\2_25_0_1\\game\\Core\\Utilities\\Protobuf\\CustomGame.pb.cc\u0027 (the same Worker\\2_25_0_1 build stamp as the BNetCommon belt) and closing at 268 with the .proto registration \u0027game/Core/Utilities/Protobuf/CustomGame.proto\u0027 and the 3rd-party path \u0027\u2026\\3rdparty\\protobuf\\src\\google\\protobuf\\message.cc\u0027; the shape census (24 generated vtables, 19 arena ctors, 24 deleting dtors, ~20 ByteSize, 8+ Clear, 25 CopyFrom, 11 _InternalParse, 3 serializers, the shutdown walker of 49 default instances) with the arena sizes matching the dtor frees 1:1; the tier\u2019s sub-message pool fetchers resolve as the generated mutable_ accessors and the 267 "18 global-arena shard-id pairs" as the descriptor pool\u2019s offset+factory table _DAT_1442a2ff8..3198.',
    'evidence',
    'CustomGame settings schema-doc engine (declarative settings documents, 267)',
    [occ(267, '0x142d3c870\u20130x142d50300',
         'The tier opens: "pinned by 25 CHECK failed: (&from) != (this): copies of \u0027D:\\Madness\\production\\Worker\\2_25_0_1\\game\\Core\\Utilities\\Protobuf\\CustomGame.pb.cc\u0027 \u2014 the same Worker\\2_25_0_1 build stamp as the BNetCommon belt (pass 262), a NEW .pb.cc unit": the arena ctor pool \u00d719, the JSON\u2192pb member decoders, the rank member tables, the leaderboard introsort, "the wire serializer FUN_142d470e0/142d471a0/142d47220 with the (field<<3)|wiretype tag law", the generated-message class tier (the 24 vtables, the deleting dtors, the ByteSize/Clear families, the CopyFrom thunks), and the range max "FUN_142d4f660 (26,916 B) \u2014 the top-level 18-field CustomGame-settings parser".'),
     occ(268, '0x142d50600\u20130x142d5a1b0',
         'The tier CLOSES whole: "the CustomGame.pb.cc protobuf-2.6.1 tier: CLOSED whole 0x142d3c870-0x142d5a1b0 (passes 267-268)": the parse recursions (FUN_142d50820 18,547 B the range max), the wrapper parser FUN_142d52b60, "the generated-file init master FUN_142d57ea0 \u2026 FUN_14241bf60(\u0022game/Core/Utilities/Protobuf/CustomGame.proto\u0022, FUN_142d59950) (the .proto registration)", the descriptor-pool master FUN_142d58960 (the \u00d726 "pool master" of 267), the .proto callback FUN_142d59950 with the \u0027Type is already registered: \u0027 CHECK from the 3rd-party message.cc, and the shutdown walker FUN_142d59d20.')])

entity(
    'Kind-id row-object library (opens @0x142d5a1b0, 268-271)',
    'subsystem',
    ['the kind-id-dispatched row-object library (T-NEW-268a)',
     'the five-piece family kit (pool host, kind dispatcher, copy dispatcher, clone masters, vector kits)',
     'the 105-kind 0x77ec-0x7854 mega-family',
     'the 0x5e88-0x5eb7 (48-kind) and 0x8dcc-0x8de9 (30-kind) families'],
    'The kind-id-dispatched, pool-hosted polymorphic row-object library that follows the CustomGame tier: every family the same five-piece kit \u2014 a pool host (the 0x142694 pool API), a ushort kind-id dispatcher (or the signed-short form normalized by FUN_142dfc900), a copy dispatcher keyed by the source\u2019s kind id, per-kind clone masters (the row[0xe] arena-owner slot-+0x48 dispatch, else the central allocator + vtable + copy), and row dtors/vector kits (the pass-195 grow-1.5\u00d7 law over the 0x142c5x-cax row-copy bands). 268 reads 16 families (~250 ids, the vtable band PTR_FUN_1435f2770..53a0, rows 0x88-0x960, the ids read as type ids in the Worker build\u2019s settings/hero/ability data model \u2014 inference); 269 adds ~35 families (~310 ids: the 0x5014-0x5021 resolution, the decimal bases 28000/59000/39000/53000, the 0x470-B widest row, the 0x52-B odd stride, the _DAT_144188200 release path); 270 adds ~57 families (~350 ids: the 0x5e88-0x5eb7 48-kind mega-family, nine decimal bases total, the sub-kind stamp reaches 4); 271 adds ~18 families (~242 ids: the 105-kind 0x77ec-0x7854 mega-family with the 31,059-B copy twin FUN_142df7d30 the range max, the 0x708-B row, the 0x4f4c family, twelve decimal bases) and then the family band leaves the cursor behind \u2014 "the tier is the settings feature\u2019s runtime object half", ~126 families / ~1,150 ids cumulative, with its consumer half (the serializer walkers + the JamMessage runtime) read at 271.',
    'evidence',
    ENGINE,
    [occ(268, '0x142d5a1b0\u20130x142d7b660',
         'The tier opens: "a kind-id-dispatched, pool-hosted polymorphic row-object library \u2014 sixteen kind-id families \u2026 each with a per-family pool host (the 0x142694 band \u2026), a kind dispatcher (new-by-ushort-id), a copy dispatcher (clone-from-source with the FUN_142dfc900 kind-id normalizer), and per-kind clone masters" \u2014 the vtable band PTR_FUN_1435f2770..53a0, ~250 kind ids, the kind ids "type ids in the Worker build\u2019s settings/hero/ability data model (inference from placement)".'),
     occ(269, '0x142d7b930\u20130x142daf640',
         '~35 more families (~310 ids): the 0x1b0-row family resolves (kinds 0x5014-0x5021), "the 53000-family copy twin FUN_142dab380 18,018 B (the range max, single-entry)", the decimal bases 28000/59000/39000/53000 join 24000/27000 ("evidence the ids are enumeration values from several distinct enums, not one address space"), the widest rows 0x3b8/0x328/0x118/0x1f8/0x178/0x280/0x310/0x470, "the 0x52-B (82-byte) stride \u2014 the tier\u2019s first non-16-multiple row stride", and the _DAT_144188200 singleton release path.'),
     occ(270, '0x142daff50\u20130x142de6360',
         '~57 families (~350 ids): "the 0x5e88-0x5eb7 family is the library\u2019s widest single family read so far (48 kinds \u2026 displacing 269\u2019s 31-kind families); the 0x8dcc-0x8de9 family is second (30 kinds)"; nine decimal bases (43000/55000/35000/60000 join), the sub-kind stamp reaches 4, the guid-default pages in double/triple quartets; the range max FUN_142dd75e0 13,355 B single-entry.'),
     occ(271, '0x142de65a0\u20130x142e0f590',
         '~18 families (~242 ids) + the consumer era: "the 105-kind 0x77ec-0x7854 mega-family" (the copy twin FUN_142df7d30 31,059 B, the range max, single-entry), the 0x708-B row (the tier\u2019s new widest), three new decimal bases (25000/3000/4000 \u2014 twelve total), the new guid page _DAT_1441880e8, "the kind-id normalizer FUN_142dfc900 is read \u2014 200 callers"; then the family band leaves the cursor behind ("~126 families, ~1,150 ids cumulative across 268-271, inference"), the consumer half arriving at 0x142dfc7d0.')])

entity(
    'Object-pool API band 0x142694xxxx (acquire/release/init/lock, the kind-library pool backend)',
    'component',
    ['the 0x142694 pool API (FUN_1426946f0 acquire / FUN_142694860 release)',
     'the pool-init func_0x0001426940c0 + the member ctor FUN_142694c30',
     'the pool dtor FUN_142694130 + the \u00b5s clock FUN_142694a20'],
    'The object-pool API of the 0x142694 band (inside the BC platform-support belt\u2019s address range, its pool role newly identified at 268): FUN_1426946f0 acquire (\u00d732 at 268, \u00d776 at 269, \u00d7120 at 270, \u00d742 at 271), FUN_142694860 release, func_0x0001426940c0 the pool init (host+2, cookie, row-size, 1, 0x80, 8), FUN_142694c30 the member ctor, the lock/unlock pair, the pool dtor FUN_142694130 and the \u00b5s clock FUN_142694a20 (two new members at 271, plus FUN_1426948f0 at 273 as the browser-scene helper) \u2014 the backend of every kind-id family\u2019s pool host and of the Jam broker\u2019s two pools.',
    'evidence',
    None,
    [occ(268, '0x1426946f0\u20130x142694c30',
         'The support band named: "the 0x142694 band = the pool API (FUN_1426946f0 acquire \u00d732, FUN_142694860 release \u00d732, func_0x000142694c20/c50 lock/unlock, func_0x0001426940c0 pool init, FUN_142694c30 member ctor)" \u2014 the per-family object pool behind the kind-id library.'),
     occ(269, '0x1426946f0\u20130x142694c30',
         'The band\u2019s density: "FUN_1426946f0 acquire \u00d776, FUN_142694860 release \u00d768, FUN_142694c30 member ctor \u00d737" in the top call targets.'),
     occ(270, '0x1426946f0\u20130x142694c30',
         '"FUN_1426946f0 acquire \u00d7120, FUN_142694860 release \u00d7102, FUN_142694c30 member ctor \u00d760" \u2014 the tier\u2019s #2/#3/#6 call targets.'),
     occ(271, '0x1426946f0\u20130x142694a20',
         'Two new members: "the 0x142694 pool API \u2014 now six members: acquire, release, member ctor, pool-init, pool dtor FUN_142694130, \u00b5s clock FUN_142694a20"; the Jam broker ctor\u2019s two pools (0x100 rows + 0x18 rows) allocate through it.')])

entity(
    'JamMessage network messaging runtime (T69-2 ANSWERED: broker, endpoint, descriptor-driven codec, 271)',
    'subsystem',
    ['the JamMessage network messaging runtime (0x142dfc7d0-0x142e0b720, 271)',
     'the protocol decoder entry FUN_142dffd40 (named by its own CHECK strings)',
     'the SUBSCRIBE master FUN_142e02e00 (57 callers) + the time-budgeted dispatch pump',
     'the encode+send master with the per-string XOR-8 protocol keys 0x143b70c10/c30/c50/c78/c80'],
    'The Jam library\u2019s corpus bodies, read whole at pass 271 (T69-2 ANSWERED \u2014 "the Jam library HAS corpus bodies"): the kind-id library\u2019s consumer half with the 0x30-stride field-descriptor grammar (types 0..0x11 incl. the tagged variant and the vector), the descriptor-driven serializer walkers over the delta-sync engine\u2019s bit-reader/writer, the protocol decoder entry FUN_142dffd40 (protocol 1 = binary, 2 = JSON with the "_msgID" field, named by "Unable to allocate JamMessage for binary decoding" & co.), the broker (kind-id and name RB-trees of 0x28-B subscription nodes, the SUBSCRIBE master, the 100-message time-budgeted dispatch pump), the network endpoint (the 0x150-B ctor, the state machine 0..6 with \u00b5s timeouts, the socket opener with port-scan bind, the 0x1f8-B broker ctor with two pools, the framed-packet varint reader, the 64\u00d78 connection ring, the encode+send master with five per-string XOR-8 key pages), the connection state machine (the kind-1 token compare, the kind-2 subscription sync, the timeouts/keepalive), and the incoming dispatch master FUN_142e0a450 15,572 B.',
    'evidence',
    'Kind-id row-object library (opens @0x142d5a1b0, 268-271)',
    [occ(271, '0x142dfc7d0\u20130x142e0b720',
         'The runtime read whole: "T69-2 ANSWERED: the Jam library is the 0x142dfc7d0-0x142e0b720 band read in this pass (the far-band target from pass 69 has landed at the cursor)" \u2014 "the JamMessage decoder (FUN_142dffd40, named by its own CHECK strings) is driven by the same 0x30-stride field descriptors the serializer walkers consume; messages are looked up by kind id \u2026 and by name; the wire format is the descriptor-driven bitstream \u2026 or JSON (\u0022_msgID\u0022); the broker keeps kind-id and name RB-trees \u2026 the endpoint runs a state machine 0..6 with \u00b5s timeouts \u2026 and SRW locks".')])

entity(
    'ProTelemetry generated_protos Client pb tier (opens @0x142e0f8a0, 271)',
    'library',
    ['the ProTelemetry Client pb tier (pass 271, T-NEW-271b)',
     'the RenderDeviceLost.pb.cc message (Client\\Engine, 22 fields)',
     'the ResourcePackageLoad.pb.cc message (Common\\Tank\\Resource \u2014 the first Common-tree proto)',
     'the MoviePlaybackStart/Finish.pb.cc pair (Client\\UX)'],
    'The generated pb-2.6.1 message wave opening at 0x142e0f8a0 (five .pb.cc files read at 271, the tier continuing): RenderDeviceLost (Client\\Engine, the 22-field _InternalParse FUN_142e104d0 20,744 B), ResourcePackageLoad (Common\\Tank\\Resource \u2014 the first Common-tree proto of the belt, with the repeated_field.h CHECK), FirstTouchInput (Client\\Engine), MoviePlaybackStart and MoviePlaybackFinish (Client\\UX, three cross-wired default instances) \u2014 all under the build stamp \u0027D:\\Madness\\production\\Worker\\2_25_0_1\\ProTelemetry\\generated_protos\\\u2026\u0027 (a NEW SDK path family beside 267\u2019s game\\Core unit) with the display-name getters returning the "Blizzard Telemetry Pro Client En\u2026/UX\u2026/Pro Tank Reso\u2026" strings; the same Blizzard.Telemetry.Pro.Client product family as the pass-93 Bleep tier but a separate physical belt (the two-instance pattern).',
    'evidence',
    None,
    [occ(271, '0x142e0f8a0\u20130x142e16340',
         'The tier opens: "the ProTelemetry Client pb tier opens (evidence: the .pb.cc CHECK paths): RenderDeviceLost.pb.cc \u2026 the MergeFrom FUN_142e10040 (CHECK \u0027D:\\Madness\\production\\Worker\\2_25_0_1\\ProTelemetry\\generated_protos\\Client\\Engine\\RenderDeviceLost.pb.cc\u0027)" + ResourcePackageLoad (Common\\Tank\\Resource), FirstTouchInput (Client\\Engine), MoviePlaybackStart/Finish (Client\\UX) \u2014 "same build stamp \u2026 as the CustomGame tier (pass 267) \u2014 a NEW SDK path family"; 272 confirms the tier closed at the range start ("the pb tail was fully inside 271").')])

entity(
    'cmark markup engine + embedded utf8proc (opens @0x142e14f50, closes whole 271-272)',
    'library',
    ['the cmark belt (0x142e14f50-0x142e2c020, T-NEW-271c CLOSED)',
     'the CommonMark reference implementation + the embedded utf8proc',
     'the utf8proc case-fold giant FUN_142e18870 (131,105 B text)',
     'the scanner offcut band 0x142e22520-0x142e28dd0'],
    'The formatted-text/markup document engine opened unnamed at 271 (the node tree with the kind-compatibility grammar, the 4-column tab metrics, the block renderer, the line-wrap master) and named + closed at 272: it is cmark, the CommonMark reference implementation with an embedded utf8proc \u2014 hard evidence the \u0027[cmark]\u0027-prefixed abort strings, the strbuf kit, the 16-bucket reference map (hash*0x1003f+c), the 0x88-B cmark_node, parse_list_marker\u2019s bullet/ordered law, the backtick-index code-span parser, process_emphasis with openers_bottom and the useCount%3 rule, handle_close_bracket, the HTML5 entity binary search, handle_pointy_brace\u2019s email/URI/html scanners, the smart-punctuation extension, and the node-kind grammar = cmark\u2019s cmark_node_can_contain; the utf8proc layer is the case-fold giant FUN_142e18870 (131,105 B text, the ~2,000-arm fold switch with Unicode-9-era tables) + utf8proc_encode_char FUN_142e21b70 (the \u00d71,345 #1 call target) + the punctuation bit-mask ladder; the 271 style-renderer inference is corrected by 272 (the LAB band is the scanner offcut; ledger 130); a specific version pin is not visible (inference: cmark 0.29.x-era).',
    'evidence',
    ENGINE,
    [occ(271, '0x142e14f50\u20130x142e16340',
         'The engine opens: "a formatted-text/markup engine opens @0x142e14f50 (evidence)": the node-tree cleanup with the kind grammar, the sibling adoptions with the kind-compatibility rules, the tab-metrics scanner, the block renderer FUN_142e159c0, the line-wrap master FUN_142e15f20 (whose five far-window stamps are ahead in the style band), and the document flush master.'),
     occ(272, '0x142e16440\u20130x142e2c020',
         'T-NEW-271c CLOSED \u2014 the engine is cmark + utf8proc: "the markup engine is cmark \u2014 the CommonMark reference implementation \u2014 with an embedded utf8proc (hard by strings)": the [cmark] abort strings, the complete cmark API surface, the utf8proc case-fold master FUN_142e18870 (the range #2 body) + FUN_142e21b70 utf8proc_encode_char \u00d71,345, the inlines parser (cmark_parse_inlines, parse_reference_inline, the code-span/backacket/emphasis/entity handlers), the scanner offcut band, and the correction: "the 271 record read the wrap master\u2019s five far-window stamps as \u0027style-renderer targets\u0027 \u2026 This pass reads the LAB band: 0x142e22520-0x142e28dd0 is cmark\u2019s scanner body band".')])

entity(
    'DXGI-shaped texture-format registry + image/screenshot/device-format tier (opens @0x142e2c060, 272-273)',
    'component',
    ['the texture-format/DXGI descriptor registry + image/screenshot tier (T-NEW-272a)',
     'the DXGI-format-table master constructor FUN_142e32120 149,816 B (the 272 range max)',
     'the PNG writer FUN_142e39ee0 (\\x89PNG\\r\\n\\x1a\\n, IHDR/IDAT/IEND)',
     'the SSE row-transform/quad-emit master FUN_142e2d040'],
    'The texture-format and image tier opened at 272 and supported at 273: the typed-array accessor band (the type-hash u32 switch), the SSE row-transform/quad-emit master, the packed texture-dimension decoder, the format-class query behind the anti-tamper gate, the main format-registry constructor FUN_142e2e650 and the DDS-variant row builder (FNV-1a-32-sealed descriptor rows), the DXGI-format-table master constructor FUN_142e32120 (149,816 B, the range max \u2014 the 512-entry master table at 0x1442e5f10, the B5G6R5/A8/R8G8B8A8-style channel layouts, the sRGB 0x207/0x217 seeds), the surface-size/mip calculators (the D3D11 GetSurfaceSize law), the region encoder + the serpentine dithering pass + the aspect-fit region layout + the screenshot composer + the PNG writer and the zlib RGBA\u2192PNG encoder (the pipeline behind teScreenShot\u2019s PNG arm), the name-keyed weak-ref image cache (FNV-1a-64 keys, fibonacci-scrambled buckets \u2014 the pass-91 object-cache idiom), the device-format master initializer + its nine render-state sub-ctors + the 0xe100000000000XXX slot selector, and at 273 the support bands (the format-size switch FUN_142e52d60, the shared offcut helper func_0x000142e52a50, the surface handle pool).',
    'evidence',
    ENGINE,
    [occ(272, '0x142e2c060\u20130x142e3f840',
         'The tier opens: "the texture-format/DXGI descriptor tier (a 512-entry format registry whose master constructor FUN_142e32120 149,816 B is the RANGE MAX)" + "the image/screenshot tier (a complete PNG writer + zlib + serpentine dithering)" + "the device render-format table tier" \u2014 the PNG writer\u2019s evidence "\u0027\\x89PNG\\r\\n\\x1a\\n\u0027 + IHDR/IDAT/IEND FourCCs, CRC32 table", "the pipeline behind teScreenShot\u2019s PNG arm (the pass-162 BMP/WIC writer is the other arm; inference from placement)", the slot selector driven by the 0xe100000000000XXX namespace, the typed-array accessor band with the ~29-hash switch.'),
     occ(273, '0x142e517a0\u20130x142e58210',
         'The support bands land: "the named bit-matrix solver (the 0x142e53/55 bands), the 12 SSE cull kernels (0x142e55f-0x142e582), the format-size switch FUN_142e52d60 + the shared offcut helper func_0x000142e52a50" (reached from the per-format row-size accessors FUN_142e517a0/FUN_142e517d0) \u2014 "the T-NEW-272a image tier\u2019s support bands \u2026 The image tier itself closes for the range".')])

entity(
    'mapbox earcut triangulation engine + 2D vector-path tessellator (272)',
    'component',
    ['the mapbox earcut + vector tessellator (pass 272, reads whole)',
     'earcut::operator() FUN_142e416b0 (the "earcut Node pool" memory tag)',
     'the second earcut master FUN_142e44380 (hole handling)',
     'the path-command interpreter FUN_142e43ac0 + the adaptive bezier flattener'],
    'The ear-clipping triangulation engine + its host path engine, read whole at 272 (hard evidence: the "earcut Node pool" memory tag quoted twice): the node pool + doubly-linked rings, the shoelace winding, the z-order Morton curve (the 0xaaaa/0xcccc/0xf0f0 bit-interleave cascade), isEar/isValidDiagonal/getLeftmost/splitPolygon/cureLocalIntersections, plus the host path engine (the close/end/line/quad-bezier/cubic/line2 command interpreter with the recursive adaptive bezier flattening, the stroke tessellator with miter joins, and the hole-bridging per-contour master) \u2014 "the UI/text-rendering half of this belt (inference: the consumer of the cmark output + the typed-row geometry)".',
    'evidence',
    ENGINE,
    [occ(272, '0x142e416b0\u20130x142e468a0',
         'Reads whole: "the mapbox earcut engine (evidence: the memory tag \u0022earcut Node pool\u0022 quoted twice): FUN_142e416b0 earcut::operator() \u2026 FUN_142e41c90 (size 861) the linked-list ctor + shoelace winding \u2026 FUN_142e45d80 (size 486) the z-order curve init \u2026 FUN_142e428a0 (size 1,594) the stroke tessellator \u2026 FUN_142e43ac0 (size 1,386) the path-command dispatch \u2026 FUN_142e44050 (size 808) the recursive adaptive bezier flattening \u2026 FUN_142e44380 (size 4,090) the second earcut master".')])

entity(
    'Enlighten EEDC runtime-container loader (opens @0x142e46a70, 272-273)',
    'component',
    ['the Enlighten EEDC runtime container loader (T-NEW-272b)',
     'the "EEDC" magic 0x43444545 parser FUN_142e46a70',
     'the ~50-FourCC element unpacker FUN_142e4a780 (the 53-entry tag table 0x143610490)',
     'the EEDC runtime-object master builder FUN_142d4d920 + the pointer-fixup pass FUN_142e50310'],
    'The client-side runtime data-container half of the Enlighten belt (the solve core was passes 247-251): the "EEDC" magic parser with zlib inflate and u64 kind-tagged elements, the Enlighten runtime-config initializer (the "Water placement infinite edge"/"Diffuse GI volumes" strings), the EEDC element weak-ref resolver against the image cache, and the range-#3 element unpacker FUN_142e4a780 (71,117 B \u2014 the 53-entry FourCC table with ~50 \u0027\u2026CE\u0027 precompute vs \u0027\u2026CT\u0027 runtime tags); at 273 the runtime-object construction half reads (the second element unpacker FUN_142cc60-class \u0027\u2026CE\u0027 dispatch, the \u0027\u2026GSE\u0027 geo-system dispatch, the master builder FUN_142d4d920 with the packed-handle bit-reversal registration, the element-object dispatcher FUN_142e4e8e0 37,670 B = the range #2, the sub-container helpers, and the pointer-fixup master FUN_142e50310 16,617 B); the 2026-12-22 thread audit closes the consumer: FUN_141eccfd0 of the pass-168-174 teEnlighten belt (the \u2027\\Tank\\Render\\Enlighten\\teEnlightenCoreData.cpp\u0027 assert path).',
    'evidence',
    'Enlighten SDK 3.10.r.0 _blizzard solve core (the vendor enlightenapi/libsrc belt, 247-250)',
    [occ(272, '0x142e46a70\u20130x142e4a780',
         'The loader opens: "the Enlighten EEDC runtime-container loader (magic 0x43444545 = \u0022EEDC\u0022, ~50 FourCC element tags) interleaved with an AWS S3 client configuration tier \u2026 FUN_142e4a780 (71,117 B, the range #3) = THE ENLIGHTEN EEDC ELEMENT UNPACKER \u2014 the ~50-FourCC dispatch over the 53-entry tag table at 0x143610490" + the runtime config initializer\u2019s Enlighten strings + the thread-audit consumer note (FUN_141eccfd0, teEnlightenCoreData.cpp).'),
     occ(273, '0x142e4cc60\u20130x142e50310',
         'The runtime-object half: "the EEDC runtime-object construction tier + the region/string decode": the second element unpacker FUN_142e4cc60 (\u0027\u2026CE\u0027 precompute tags), the \u0027\u2026GSE\u0027 geo-system dispatch FUN_142d4d690, "the EEDC runtime-object master builder FUN_142d4d920", "FUN_142e4e8e0 (text 37,670 B = the range #2) the EEDC element-object dispatcher", the sub-container helpers FUN_142e4f\u2026/50\u2026, and "FUN_142e50310 (text 16,617 B) the EEDC pointer-fixup pass" \u2014 the tier remains open past the range end.')])

entity(
    'AWS S3 client configuration tier (opens @0x142e47c40, 272)',
    'component',
    ['the AWS S3 client config tier (T-NEW-272c)',
     'the S3Client configuration-key parser FUN_142e47c40',
     'the two junk-injected anti-tamper decode loops FUN_142e48220/48700'],
    'The aws-cpp-sdk S3Client configuration grammar read at 272 (hard evidence: the exact key set \u0022version\u0022/\u0022access_key\u0022/\u0022secret_key\u0022/\u0022region\u0022/\u0022bucket\u0022/\u0022endpoint\u0022/\u0022virtual_addressing\u0022/\u0022use_ssl\u0022, the XOR-8-obfuscated blob, the S3 ETag-shaped \u0022%02X/%02X/\u2026\u0022 16-byte-hex formatter, and the pass-159 SigV4 band\u2019s 14-byte-key trio as its designed second consumer); the 2026-12-22 thread audit closes the tier NEGATIVE \u2014 no S3 request builders or transfer manager exist in .text, the endpoint/credentials are fully dynamic-config-driven (the "teStreamingMovieS3Config" row), and the "credentials blob" corrects to a \u0027Missing required fields in provided dynamic config\u0027 error-reporter string.',
    'evidence',
    None,
    [occ(272, '0x142e47c40\u20130x142e48700',
         'The tier opens: "FUN_142e47c40 (size 1,466, /GS) THE AWS S3 CLIENT CONFIG PARSER (evidence \u2014 the exact aws-cpp-sdk S3Client configuration keys read from a JSON tree)" + the two "anti-tamper-obfuscated string decode loops FUN_142e48220/FUN_142e48700 (Ghidra flags them \u0027Bad instruction \u2026 deliberately junk-injected code\u0027)" + the thread-audit closure "negative \u2014 no S3 builders or transfer manager exist in .text; endpoint/credentials are fully dynamic-config-driven (\u0022teStreamingMovieS3Config\u0022 row \u2026 272\u2019s \u0022credentials blob\u0022 correction: DAT_143b7660c decodes to \u0027Missing required fields in provided dynamic config\u0027)".')])

entity(
    'Named bit-matrix solver (mtxSourceBit/mtxCheckBit/mtxInvCheckBit, 273)',
    'component',
    ['the named bit-matrix solver tier (T-NEW-273d)',
     'the solver master FUN_142e53690 (the XOR-8-named three-matrix binding)',
     'the "lock" bit-matrix \u00d7 input-bits AND repack FUN_142e54ab0'],
    'The pass-272 "bitmap ctx" consumer read at 273: a solver whose three inputs are the XOR-8-named bit matrices \u0027mtxSourceBit\u0027/\u0027mtxCheckBit\u0027/\u0027mtxInvCheckBit\u0027 (bound by name against three shipped static tables 0x143b76920/b20/d20), running a random-restart capacity-3..6 assignment over the bipartite sets derived from the source matrix, then an iterative weight refinement with bit-pack output and a mean/RMS quality check \u2014 the record\u2019s labelled inference: an error-diffusion/stochastic-screen encoder for the pass-272 screenshot composer (the image tier\u2019s 1-bit encode half); the hard facts are the three matrix names and the capacity bounds.',
    'mixed',
    'DXGI-shaped texture-format registry + image/screenshot/device-format tier (opens @0x142e2c060, 272-273)',
    [occ(273, '0x142e53400\u20130x142e558d0',
         'The solver reads: "the named bit-matrix solver tier (T-NEW-273d): FUN_142e53400 the 0x170-B context ctor \u2026 FUN_142e53690 (text 22,215 B) the solver master \u2014 binds the three XOR-8-named inputs \u2018mtxSourceBit\u2019 \u2026 \u2018mtxCheckBit\u2019 \u2026 \u2018mtxInvCheckBit\u2019 \u2026 then builds 0x38-stride node rows \u2026 and runs a random-restart capacity-3..6 matching \u2026 inference (shape): an assignment/blue-noise-style solver" + "FUN_142e54ab0 \u2018lock\u2019 (272\u2019s word)".')])

entity(
    '12-kernel SSE box-cull family (plane-mask corner culls, 273)',
    'component',
    ['the SSE cull-kernel family (pass 273 zone 2)',
     'the blendvps corner master FUN_142e569b0',
     'the 12-plane in/out mask + corner emitter FUN_142e55980'],
    'The twelve SSE cull kernels read at 273 (scalar-emulated + blendvps/movmskps variants): the 12-plane in/out mask + corner emitter, the support-corner variants, the blendvps corner master (0xc0-stride plane batches, per-box 2 mask bytes), and the 24-plane/single-mask/+corner/scalar tails \u2014 the cull half of the pass-272 image tier, its consumer the quad-emit/AABB band FUN_142e2d040 (inference by placement + the shared 0x70-B row shape).',
    'evidence',
    'DXGI-shaped texture-format registry + image/screenshot/device-format tier (opens @0x142e2c060, 272-273)',
    [occ(273, '0x142e55980\u20130x142e58210',
         'The kernel family: "the SSE cull-kernel family (12 kernels, scalar-emulated + blendvps/movmskps variants): FUN_142e55980 the 12-plane in/out mask + corner emitter \u2026 FUN_142e569b0 the blendvps corner master \u2026 and FUN_142e56f90/57770/57c30/57ec0/58210 \u2026 the remaining variants (24-plane, single-mask, +corner, scalar). The consumer is the pass-272 quad-emit/AABB band FUN_142e2d040 (inference by placement + the shared 0x70-B row shape)".')])

entity(
    'BNL "SimpleCheckout" in-game checkout-browser tier (region\u00d7environment URL matrix, purchaseRequest JS bridge, 273)',
    'component',
    ['the BNL "SimpleCheckout" in-game web-browser tier (T-NEW-273a)',
     'the region\u00d7environment URL-matrix master FUN_142e5c400 (13 hardcoded URLs)',
     'the checkout-window init master FUN_142e5f320 (the SimpleCheckout/5.3.0/ user-agent)',
     'the JS-injection + purchaseRequest bridge master FUN_142e5fd80',
     'the checkout client message dispatcher FUN_142e64910 (12-entry event table)'],
    'Blizzard\u2019s Battle.net in-game checkout window, read at 273: the obfuscated region resolver FUN_142e50c40 (the (ret^0xeb)+0x2d1d7705 gate, the decoded https://checkout.qa.cn.commerce / login.identity.blzdev.cn plaintexts), the region/environment URL-name builder, the checkout-config ctor (the PROD_NAVBAR_URL/PROD_CHECKOUT_URL/about:blank defaults), the region-code mapper (US/EU/KR/TW/CN/PTR/GLOBAL), the five per-region default URL-set twins, the URL-matrix master FUN_142e5c400 (29,932 B \u2014 8 regions \u00d7 5 environments, us.checkout.battle.net, checkout.battlenet.com.cn & co.), the 0x570-B browser object + the callback registration + the checkout-window init master (the "SimpleCheckout/5.3.0/" user-agent, the full error-string set, the %s\\CheckoutWindow\\%s cache paths), the JS-injection + purchaseRequest bridge master (four injected scripts, the "purchaseRequest" fnptr), the resize/close/input-forwarding handlers, the 12-entry client-message dispatcher (windowCloseRequested \u2026 navbarBack/Forward), the 16-key purchase-result JSON schema parser, and the BNL_Scene surface blit \u2014 the client feature layer over the BNL_Browser engine (the 0x142ec band, read at 275-276).',
    'evidence',
    ENGINE,
    [occ(273, '0x142e50c40\u20130x142e61240',
         'The tier opens: "the checkout-browser tier (\u0022BNL_Scene_Checkout\u0022, \u0022BNL_Scene\u0022, \u0022SimpleCheckout/5.3.0/\u0022 user-agent, the 8-region \u00d7 5-environment URL matrix)" \u2014 the identification: "the checkout-browser tier is Blizzard\u2019s Battle.net in-game \u0027SimpleCheckout\u0027 window (T-NEW-273a)" with the 12-entry client-message table + the 16-key purchase-result schema quoted, the JS bridge "purchaseRequest", and the "underlying browser engine factory FUN_142ec3ba0 \u2026 in the 0x142ec band ahead".')])

entity(
    'Embedded rapidjson library (second JSON DOM, 273)',
    'library',
    ['the embedded rapidjson (T-NEW-273e, inference on the identity)',
     'the MemoryPoolAllocator with 0x18-B chunk headers',
     'the SIMD JSON string parser FUN_142e62be0 + the number parser FUN_142e622f0',
     'the short-string optimization (0x1c05/0xc05 tags)'],
    'A second embedded JSON library read at 273 (distinct from the pass-43 JSON DOM tier, which coexists \u2014 its helpers FUN_140674f90/FUN_140672490 re-sighted here): the MemoryPoolAllocator with 0x18-B chunk headers, the short-string optimization (0x1c05/0xc05 tags, threshold 0xe), the 16-byte SIMD string scan against the 48-byte comparison table, the \\uXXXX surrogate-pair decoding, the number parser with the precomputed 10^k table, the writer with the escape table and the Grisu-style dtoa \u2014 "inference: vendored rapidjson 1.1-era, used by the checkout JS bridge"; the allocator\u2019s dtors all free through the _DAT_144188200 singleton, and the growable-buffer reserve (FUN_142e66f00) becomes the BNL message tier\u2019s row arena at 275-276.',
    'evidence',
    None,
    [occ(273, '0x142e61dc0\u20130x142e68b70',
         'The library reads nearly whole: "the JSON library is rapidjson (a second embedded JSON DOM, T-NEW-273e). Hard evidence by shape \u2026 the MemoryPoolAllocator with 0x18-B chunk headers; the short-string optimization \u2026 the 16-byte SIMD string scan \u2026 the writer with the \u0022uuuuuuuubtnufruuu\u2026\u0022 escape table" \u2014 "distinct from the pass-43 JSON DOM tier at 0x140673120 \u2026 the two libraries coexist" + the checkout message dispatch built on it (the 12-entry event-name table).')])

entity(
    'Battle.net.client 2.25.0.1 pb tier, second message set (bgs/low/pb/client, 273)',
    'library',
    ['the Battle.net.client 2.25.0.1 SDK pb tier (T-NEW-273b)',
     'the bgs/low/pb/client/attribute_types.proto registration',
     'the attribute_types_2.pb.cc CHECK strings (the read\u2019s second hardcoded Blizzard build path)'],
    'The second message set of the embedded Battle.net.client SDK (the same SDK generation as the passes 199-207 belt, a separate physical unit): the attribute_types_2.pb.cc CHECK strings (\u0027D:\\Madness\\production\\Worker\\2_25_0_1\\3rdparty\\Battle.net.client\\src\\low\\pb\\client\\attribute_types_2.pb.cc\u0027), the "bgs/low/pb/client/attribute_types.proto" registration via the 199-era grammar, the serialized descriptor at s_bgs_low_pb_client_attribute_type_143612550, the ByteSizeLong calculators + the mergeFromCodedStream parsers + the serializers over the shared BGS pb runtime, and the AttributeValue default instance \u2014 "a second message set from the same SDK generation".',
    'evidence',
    None,
    [occ(273, '0x142e698a0\u20130x142e6b880',
         'The tier opens: "the pb tier is the embedded Battle.net.client SDK, version 2.25.0.1 (T-NEW-273b). Hard evidence: the CHECK-failure path D:\\Madness\\production\\Worker\\2_25_0_1\\3rdparty\\Battle.net.client\\src\\low\\pb\\client\\attribute_types_2.pb.cc (quoted \u00d76) \u2026 the registered proto name \u0022bgs/low/pb/client/attribute_types.proto\u0022" \u2014 "the same BGS pb grammar as the passes 199-207 embedded Battle.net client \u2026 i.e. a second message set from the same SDK generation".')])
