# The CustomGame settings tier: schema-doc engine, Contentful client, and `CustomGame.pb.cc` (pb tier closed whole at pass 268)

This page covers the three-part band that opens where the Domino physics
engine ends (pass 267, `.text` `0x142d25790`–`0x142d50300`, with its
continuation read at pass 268 through `0x142d5a1b0`): a declarative
**schema-doc engine** for custom-game settings, a **Contentful headless-CMS
client** plus the competitive-rank service that travels with it, and the
**`CustomGame.pb.cc` generated protobuf (2.6.1) tier** that carries those
settings on the wire. All three are one feature seen from three sides — the
doc engine is the declarative half, the pb tier the wire half, and the
Contentful client the content source that feeds it. The evidence pointers
are to the pass records in `ranges/`, principally pass 267
(`0x142d23be0-0x142d50300.md`) and pass 268
(`0x142d50600-0x142d7b660.md`).

## The schema-doc engine (`0x142d25790`–`0x142d3c870`)

The engine's documents are runtime rows, not codegen descriptors: each doc
is a `0x1d8`-stride row whose type object is fetched through the global
resolver `FUN_141fd3a90` (×65 in this pass — the same resolver the whole
read has mapped since pass 31). Members are `0x58`-stride rows inside the
doc, and each member carries:

- a **name**, hashed with the FNV-1a-32 function of the `0x142159220`
  band (the writer-definition region tracked as T44-2 since the early
  passes — consumed here, at last, as the member-name hasher);
- a **kind tag** 1/2/3/0xf (bool/int/float/string), checked against a
  four-entry RTTI set (`&DAT_143e7a0d0`/`a230`/`a390`/`a4f0`);
- value rows addressed through the packed-tag namespace
  `| 0xd80000000000000` — the row-tag law first recorded at pass 195,
  re-sighted here at ~40 sites as this tier's id namespace.

The engine can build a doc from a JSON DOM (the pass-43 emitters
`FUN_141940c00`/`141940ea0`/`141940e00`/`141941360` are the sink for
bool/int/float/handle values), clone it (`FUN_142d26d40`, with the
four-way RTTI member copy), compare it deeply (`FUN_142d26920`), filter
its members by include/exclude lists (`FUN_142d29f50`, 25,577 B — the
doc→JSON serializer with its `+0x62` include/exclude flag), and validate
it (`FUN_142d2b050`/`d2bea0`, with the `"Missing '%s' member."` /
`"Member '%s' failed to deserialize."` error emitters).

The most interesting piece is the **constraint solver**: members may
declare 4-bit kind masks and tier budgets, and the engine solves the
assignment with a recursive backtracking assigner (`FUN_142d32280`:
per-row kind pick from the remaining counts, mask write-back
`~(0xf << (i*4)) & mask | kind << (i*4)`) inside a fixpoint propagator
(`FUN_142d330b0`: repeat until no change), with the validation master
`FUN_142d32c80` producing the error-code list (budget-exceeded 6,
count-mismatch 0xa/0xd, tier checks from the `0xf38640` family, and
ten more). This is the exact-cover machinery behind the custom-game
settings UI's "what combinations are legal" rules.

## The Contentful client and the rank service (interleaved)

The same zone carries the CDN content fetch, hard-identified by its own
strings: `FUN_142d37b00` builds the **Contentful Delivery API** URL
`'%s/v3/content_types/%s/entries'` with `'&environment=%s'`,
`'&locale=%s'`, `'&limit=%i'`, `'&asc=%s'`/`'&desc=%s'`, `'&query=%s'`
and `'&only[BASE][]=%s'`; `FUN_142d37d40` adds the `'api_key'` /
`'access_token'` pair; `FUN_142d38040`/`FUN_142d38370` build the
MongoDB-style search filters verbatim
(`'{"$and":[{"%s.filterMode":"exclude"},{"%s.items":{"$ne":"%s"}}]}'`,
`'{"$or":[{"%s.%s":{"$exists":false}},{"%s.%s":"%s"}]}'`, the `'required'`
/`'prohibited'` field-list grammar). `FUN_142d371f0` builds the
content-addressed path (`'/%s/%d/%s/'` with a `'%04llx'` hash), and
`FUN_142d37130` names `'manifest.json'` — the client is the
news/announcement fetcher, and its response side (the HTTP GET loop and
the entries-array consumption) is still ahead of the cursor.
*(Still open 2026-12-22 thread audit: the read completed at 276 — pass 267 read the client half (URL master FUN_142d37b00 builds '%s/v3/content_types/%s/entries'), but pass 275 still lists "the Contentful response side" OPEN; it is a CODE_MAP §B residual data-side thread, closeable by dumpva.py/crossref.py — ranges/0x142d23be0-0x142d50300.md)*

The rank service travels in the same compilation unit: the member
namespace of the generated messages is
`'leaderboard_position'`, `'input_pool'`, `'match_platform'`,
`'new_season_rank_sub_tier'`, `'new_season_rank'`, `'rank_sub_tier'`,
`'role_guid'`, `'ranks'`, `'rulesetqueue_guid'`, `'rank_info'`,
`'highest_rank'`, `'old_rank'`, `'old_rank_subtier'`, `'new_rank'`,
`'new_rank_subtier'`, `'level_delta'` — the competitive-rank vocabulary.
Around it: the `'Invalid'`/`'Narrow'`/`'Wide'` tier-name pages, the
11-threshold range band `_DAT_1439bc468..6a0`, the 0x68-row in-place
leaderboard introsort (`FUN_142d433d0`, median-of-9, insertion below
27 elements), the **Crockford-base32 share-code encoder**
(`FUN_142d3b9f0`, alphabet `'0123456789ABCDEFGHJKMNPQRSTVWXYZ'` with
the I/L/O → 1/1/0 disambiguation fix in `FUN_142d3b950`), the read's
first **xxHash64** row hash (`FUN_142d3f5f0`, the
`-0xae502812aa7333` / `-0x3b314601e57a13ad` avalanche pair), and the
recursive stat-requirement evaluator (`FUN_142d390e0`/`d38f80`/`d3a0e0`:
depth-capped walks whose mode switch 0..5 is sum/min/max/mean÷count/
difference/add over sub-row stat values — the champion/hero stat
requirement engine).

## The `CustomGame.pb.cc` protobuf tier (closed whole at pass 268: `0x142d3c870`–`0x142d5a1b0`)

The wire half is pinned by 25 copies of the CHECK-fail guard string
`'D:\Madness\production\Worker\2_25_0_1\game\Core\Utilities\Protobuf\CustomGame.pb.cc'`
— the same `Worker\2_25_0_1` build stamp as the BNetCommon belt (pass
262), but a new `.pb.cc` unit under `game\Core\Utilities\Protobuf\`. The
consumed runtime is the protobuf 2.6.1 band of `0x1423fb–0x1423ff` first
read at passes 204–207 (`FUN_1424287f0` unknown-field walk,
`FUN_142425050` MergeFrom, `FUN_142425bc0` arena size, the check-fail
formatter `FUN_1423fc380`/thrower `FUN_1423fc210`), so the version is
the same one measured at pass 93.

The generated shape census: **24 generated vtables**
(`PTR_FUN_1435f02d8`–`1435f11b8`), **19 arena constructors**
(`FUN_142d47300`-family, each stamping its vtable then zeroing its
fields through the `func_0x000141b1ab00` arena at sizes
{0x20, 0x28, 0x30, 0x38, 0x40, 0x48, 0x60, 0x70, 0x80, 0x98, 0xa8,
0xb8, 0xc0} — matched 1:1 by the 24 deleting dtors' free sizes), ~20
`ByteSize` functions (the `(field<<3)|wiretype` tag sizes, varint
lengths, the `+0x14` cached-size store), 8 `Clear` functions (has-bit
group clears, the `FUN_14241cba0` unknown-field free), 25 `CopyFrom`
thunks (each carrying the CHECK guard with its own source line number —
the file is ~11.5k lines in this build), 11 `_InternalParse` masters,
and three wire serializers (`FUN_142d470e0`/`d471a0`/`d47220`).

The range's largest body, `FUN_142d4f660` (26,916 B), is the top-level
**CustomGame settings parser**: 18 fields (tags 0xa/0x12/…/0x92,
has-bits 1..0x10000). Its wrapper is `FUN_142d52b60` (read at pass 268):
field 1 is a uint32 and field 2 lazy-creates the settings sub-message
through the arena ctor `FUN_142d474e0`, then calls the 18-field parser.

**What closed at pass 268** (`.text` `0x142d50600`–`0x142d5a1b0`, the
back half): the parse recursions `FUN_142d50820` (18,547 B, the
settings-doc sub-parser) and `FUN_142d529e0`; the generated
**`mutable_` accessor band** `FUN_142d57840`–`FUN_142d57e20` (the 267
"pool fetchers" — each sets a has-bit and lazy-allocates the
sub-message); the **file-init master** `FUN_142d57ea0` (the
startup-library CHECK gates, then 30 default-instance constructions into
`_DAT_1442a2f10.._f98` and the shutdown registration); the
**descriptor-pool master** `FUN_142d58960` (the ×26-called "pool master"
of pass 267 — it builds the 46-char path
`"game/Core/Utilities/Protobuf/CustomGame.proto"`, looks it up in the
`FUN_14241a570` DescriptorPool with the `"CHECK failed: file != NULL: "`
guard, then registers 24 messages with their offsets, default instances
and name strings into the BSS pair table `_DAT_1442a2ff8..3198`); the
**`.proto` callback** `FUN_142d59950` (the `FUN_140f5e410` TLS-guard
wrapper, 24 defaults registrations, and the message-factory insert with
`"Type is already registered: "` from
`'D:\Madness\production\Worker\2_25_0_1\3rdparty\protobuf\src\google\protobuf\message.cc'`
line 0x127 — the 3rd-party source path); the **shutdown walker**
`FUN_142d59d20` (49 default instances → vtable slot 5); and the two
**serializer bands** — the CodedOutputStream serializers
(`FUN_142d53670`–`d54bf0`, has-bit-gated field writers with the inlined
five-type unknown-field tail) and the byte-buffer serializers
(`FUN_142d54cf0`/`FUN_142d55390`/`FUN_142d56fa0`, writing tags directly
with the varint encoders and recursing per sub-message). After
`FUN_142d59d20` there is no pb content — the tier ends at
`0x142d5a1b0`, where the kind-id row-object library opens (see
`CODE_MAP.md` §B).

## What is still open

The Contentful response side (the actual HTTP GET loop and the entries
consumption) is still ahead of the cursor, near the `FUN_142d33e30`
handle pair's completion; the FreeType cache/base tail (T-231) is also
still unplaced. The pass-267 and pass-268 records carry the full zone
*(Still open 2026-12-22 thread audit: partly placed — pass 231/232 read the HarfBuzz shaper half (ranges/0x14281de60-0x14284a850.md); the FT cache/base tail and the S3/Contentful response pages stay CODE_MAP §B residual data-side threads, closeable by dumpva.py/crossref.py with no reading)*
maps with addresses.
