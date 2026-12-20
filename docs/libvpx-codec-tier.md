# The embedded libvpx VP8+VP9 codec belt

**Belt: `0x142b1a900`–`0x142c08dc0` (passes 251–259, CLOSED at pass 259).**
The read's longest vendor belt by span — about 1.45 MB of `.text` between the
Enlighten solve core's end (`0x142b1a5e0`) and the AMD AGS/ADL SDK's operator-new
(`0x142c08fc0`). The next entry after the belt's last function is AMD's, which is
how the boundary was found.

## What it is

The image embeds a complete libvpx build containing **both codecs**: the VP9
encoder, the VP9 decoder, the VP8 encoder, and the VP8 decoder, in one fused
link. Both sides of both codecs share one heap gate, one rtcd-style SIMD
dispatch table, and one error-raise function. The identification is the
strongest of any belt in the read because the config validators quote the
libvpx string tables byte for byte.

## The identification

Pass 251 found the two config validators `FUN_142b1f930`/`FUN_142b22640`
carrying the entire `vpx_codec_enc_cfg` / `vp9e_extra_cfg` validation
catalogue verbatim: `g_w/g_h [1..65535]`, `rc_max_quantizer [..63]`,
`cq_level [0..63]` with the min/max cross-check, `cpu_used [-8..8]` /
`[-16..16]`, the `arnr_*` ranges, `ts_number_layers
[1..VPX_TS_MAX_LAYERS]`, the colour `VPX_CS_*`/`VPX_CR_*` grammar, the
two-pass stats-packet law, the `--tune=ssim` VP9-only note — the
`vp9_cx_iface.c`/`vp9_dx_iface.c` tables. The VP9 sync code `0x49 0x83 0x42`
and the 4:2:0/4:4:4 profile rules are the uncompressed-header law verbatim.
Later passes added the `cpi->` string family (`mb_row_ei`, `h_encoding_thread`,
`source_diff_var`, `tile_data`, `alt_ref_buffer`, then the tile-thread set
`cpi->workers`, `cpi->tile_thr_data`, `thread_data->td`,
`thread_data->td->counts`, `Tile encoder thread creation failed`) — the
compressor-struct field names of `vp8cx_set_active_map`, `vp9_encode_frame`,
and `vp8cx_create_encoder_threads` respectively.

## The layout, pass by pass

- **Codec API + VP9 decoder + encoder front** (pass 251): the vpx codec-API
  tier, the whole VP9 decoder (bit/bool readers, uncompressed-header parser,
  tile decode, prediction core, loop filter, the 0x4ed0-B instance), the
  encoder's first third (the 0x2d600-B `cpi` ctor, rate control, alt-ref/arnr).
- **Encoder mid + DSP** (252–254): SSE2 kernels, the forward transforms
  including the corpus maximum `FUN_142b567b0` 571,552 B (a read body — the
  unrolled fdct), the encoder-DSP band.
- **Decoder DSP + loop filter + VP8 decoder + VP9 readers** (255–256): the
  `^0x80` flat/flat2/hev filter grammar, the multi-threaded decode drivers,
  the whole VP8 decoder, the VP9 MV-reference search.
- **VP8 encoder + VP9 encoder half** (257): the VP8 bool writer
  `FUN_142b93810` (put-bit core), the frame-header writer, token/trellis,
  rate control/two-pass/GF-group, the row-threaded encode, the VP9
  RD/MV-search half.
- **VP9 encoder bitstream tail + transforms** (258): the uncompressed-header
  writer `FUN_142bcd800` (marker, profile, the `0x49 0x83 0x42` emit),
  tile packers, the RD/non-RD partition family, arnr, Wiener loop
  restoration, the VP9 decoder frame loop, and the transform drivers —
  the range max `FUN_142be1890` 118,355 B is the hand-unrolled 16×16
  idct-add.
- **The VP8 RD/token/bitstream tier + the writer band + closure** (259): the
  pick-mode masters (`FUN_142bf7830` 34,665 B, `FUN_142bf9600` 28,456 B,
  `FUN_142bfcaf0` 43,677 B, `FUN_142bfe8f0` 57,498 B, `FUN_142c04bb0`
  59,995 B), the token-tree RD walker `FUN_142bf3ec0`, the `0x1435e03f0`
  zigzag-quant pair table, the `0x142c0xxxx` bool-writer band
  (`FUN_142c00930` put-bit / `FUN_142c009b0` write-literal /
  `FUN_142c00dd0` write-signed), the tile-thread launcher, and the last
  libvpx entry `FUN_142c08dc0` at `0x142c08dc0`.

## The belt's own infrastructure

libvpx arrives with its own support layer, distinct from both the CRT and the
jemalloc allocator tiers:

- **Heap gate**: `FUN_142b244b0/24550/24590` — a +0x17-header, 0x10-aligned
  malloc/free/realloc trio over the `_DAT_144299da8` callback table.
- **SIMD dispatch**: `FUN_142b23110/23300/23da0/23e00` install the
  42-slot `_DAT_14450a000..a288` function-pointer grid, cpuid + XCR0 gated —
  an rtcd table of its own, beside the process-wide `0x14450a000`-family
  slots the game tiers use.
- **Error raise**: `FUN_142b1d860` — `vpx_internal_error` shaped, the
  most-called function of the early belt passes.
- **Thread pool**: `FUN_142b276f0` — the tile-thread pool the VP9 and VP8
  encoders both dispatch through.

## Constant families worth remembering

The belt's grammar is carried by a few `.rdata` pages that recur across
passes: the block-size ladder `0x1435cf000..060`, the token-cost table
`0x1435d9f80`, the norm table `0x1435d8eb0`, the zigzag-quant pair table
`0x1435e03f0` (256 entries, `(mv, 0x100-mv)` pairs), the MV-class pair
`0x1435dc390/392`, the transform coefficient banks
`0x1435ca4f0..cb900`, and the fwd-txfm stage pairs `0x1435d9980/9970`.
Sighting any of these in a far window is libvpx evidence.

## What is deliberately not here

The 258 record's forecast of a "two-pass stats pack" and "SVC tail" beyond
the writer band turned out negative: the encoder's remaining surface was the
VP8 half that pass 259 read, and the next entry is AMD's. Both codecs'
encoders and decoders are now fully accounted for in `.text`.

## Evidence pointers

- Pass 251 record (`ranges/...`): the belt opens; the validators' string
  catalogue; the VP9 decoder whole.
- Passes 252–258 records: the transform/DSP/loop-filter/VP8-decoder/
  VP8-encoder/VP9-bitstream tiers.
- Pass 259 record (`ranges/0x142be69e0-0x142c0c4a0.md`): the VP8
  RD/token/bitstream tier, the writer band, the closure at `0x142c08dc0`,
  and the AMD AGS/ADL tier opening.
