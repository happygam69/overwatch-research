# The CustomGame settings tier: schema-doc engine, Contentful client, and `CustomGame.pb.cc` (open)

This page covers the three-part band that opens where the Domino physics
engine ends (pass 267, `.text` `0x142d25790`–`0x142d50300`, with its
continuation ahead): a declarative **schema-doc engine** for custom-game
settings, a **Contentful headless-CMS client** plus the competitive-rank
service that travels with it, and the **`CustomGame.pb.cc` generated
protobuf (2.6.1) tier** that carries those settings on the wire. All three
are one feature seen from three sides — the doc engine is the declarative
half, the pb tier the wire half, and the Contentful client the content
source that feeds it. The evidence pointers are to the pass records in
`ranges/`, principally pass 267 (`0x142d23be0-0x142d50300.md`).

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

## The `CustomGame.pb.cc` protobuf tier (`0x142d3c870`+, open)

The wire half is pinned by 25 copies of the CHECK-fail guard string
`'D:\Madness\production\Worker\2_25_0_1\game\Core\Utilities\Protobuf\CustomGame.pb.cc'`
— the same `Worker\2_25_0_1` build stamp as the BNetCommon belt (pass
262), but a new `.pb.cc` unit under `game\Core\Utilities\Protobuf\`. The
consumed runtime is the protobuf 2.6.1 band of `0x1423fb–0x1423ff` first
read at passes 204–207 (`FUN_1424287f0` unknown-field walk,
`FUN_142425050` MergeFrom, `FUN_142425bc0` arena size, the check-fail
formatter `FUN_1423fc380`/thrower `FUN_1423fc210`), so the version is
the same one measured at pass 93.

The generated shape census read so far: **24 generated vtables**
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
has-bits 1..0x10000), with its sub-message pool fetchers
(`FUN_142d57a40`/`d57ae0`/`d579c0`/`d57bf0`/`d57d80`) living **ahead of
the cursor** in the `0x142d57/0x142d58` band, along with the parse
recursions `FUN_142d50820`/`d529e0` and its single forward namer
`FUN_142d52b60` (chunk 2156). The tier continues into the next pass.

## What to watch next

The pb sub-message band (`FUN_142d57xx`/`d58xx`, including the
`FUN_142d58960` pool master called ×26 in this pass), the two parse
recursions, and the forward namer are the named-ahead evidence; the
Contentful response side (the actual HTTP GET loop and the entries
consumption) should land near the `FUN_142d33e30` handle pair's
completion. The pass-267 record carries the full zone map with
addresses.
