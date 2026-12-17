# The Wwise 2022.1 audio runtime tier

This page covers the embedded Audiokinetic Wwise 2022.1 SoundEngine found in the client,
from the first SoundEngine body to the close of the plugin FX belt. The tier's boundary
and its identifying evidence are stated first; the subsystem tours follow.

## Where the tier sits

The Wwise material begins at `0x142840c60` (chunk 1904, pass 232), immediately after the
NVIDIA NGX (DLSS) SDK loader closes at `0x142840c60`. Pass 232 found three things at
once: the HarfBuzz shaper machinery closed, the NGX loader was read whole, and the Wwise
2022.1 SoundEngine plugin FX tier opened. Three passes later (232, 233, 234) the plugin
FX belt closed whole at `0x1428978e0` (chunk 1927, pass 234), and two further subsystems
opened inside the same Wwise runtime: an embedded allocator and the SoundEngine core
itself (the event/music/RTPC machinery), which continue past `0x1428978e0`.

The audio runtime as a whole is larger than the FX belt: an earlier WWise audio runtime
belt (the engine-manager tier, the sample-stream state machine, the WWise init with its
cpuid/AVX/XCR0 probe, the bank manager and the STU provider belt) was read in passes 191
(`0x142193e10`–`0x1421bbfe0`) — see the pass 191 record for that half. This page's
scope is the 2022.1 SoundEngine half: the plugin FX tier (closed) plus the SoundEngine
core and its allocator (open, past the current cursor).

## Identity evidence

The identification rests on quoted source paths in the decompiled strings, Wwise
vtable symbols, and a set of DSP idioms that recur across the belt:

- Source paths, quoted verbatim in the chunk bodies, all rooted at
  `D:\DEV\Prometheus\3rdPartyArchive\Audiokinetic\Wwise2022\SDK\`, with one exception:
  the ConvolutionEngine files carry `C:\Jenkins\ws\wwise_v2022.1\Wwise\SDK\` — the
  official Audiokinetic build machine, not the in-tree Prometheus archive. Two source
  trees supply one binary: Jenkins for the convolution engines, Prometheus-archive for
  everything else. (Pass 232 established the split; 233 confirmed it.)
- Vtable symbols: `AK::IAkPlugin::vftable` and `AK::IAkRTPCSubscriber::vftable` appear
  as direct symbol references in the deleting destructors throughout the belt.
- DSP idioms: the Knuth/MMIX LCG multiplier `0x5851f42d4c957f2d` (seen in the random
  LFO waveform at 233, the channel-picker and the row-picker at 234); the dB→linear
  constant pair `_DAT_142f84b3c`/`_DAT_142f8a550`; the sample-rate constant
  `_DAT_143ac9fec` with the `0x142f80e50`/`0x142fa4248`/`0x143290df8` rounding triple;
  and the `0x11` frame-length feed-state grammar shared by every FX `execute`.

## The plugin FX tier (closed whole, passes 232–234)

Ten FX plugin families plus the shared framework were read completely:

- **AkAudioInput, AkCompressor, AkConvolutionReverb** (pass 232), including the
  mixed-radix FFT and the `AkHalfPrecisionConvolutionEngine` machinery that AkCompressor
  and AkConvolutionReverb share (pass 233): the plan ctor/init/pass-chain executor
  (`FUN_14284d770/14284d940/14284d5a0`), the factor decomposition and the twiddle
  generator, the scalar/AVX/AVX-512 radix kernel families (radix 2/3/4/5/8/10), and the
  f16c half-precision convert family gated by the AVX-512VL `__isa_available` flag
  (`_DAT_143ac5f98 > 5`) — the same CPU-gate system the 222 crypto belt uses.
- **AkDelay** — notable because its source path is the *samples* tree
  (`samples\Plugins\AkDelay\Sources\AudioEngineFX\AkDelayFX.cpp`), a distinct subtree
  from the `source\SoundEngine\Plugins\Effects\` tree the other nine use.
- **AkExpander** — with the 64,768-B AVX-512 expander/gate kernel `FUN_14285c4f0`, the
  range max of pass 233: the `vpermilps` envelope ladder, the `vdivps` cubic soft-knee,
  and the `vpslld/vpsrld/vcvtdq2ps` 2^x mantissa reconstruction.
- **AkFlanger** (the 6-waveform LFO, the UniComb pair), **AkGain**, **AkGuitarDistortion**
  (the 6-band EQ matrix and the four waveshaper curves), **AkHarmonizer** (the
  AkPhaseVocoder family ×3, TimeWindow, FreqWindow, CircularBuffer — the
  `Plugins\Common` DSP kit).
- **AkMeter** (pass 234, in the core tier but an FX-shaped plugin): the
  `AkMeterManager` singleton with its intrusive sorted list, and the RMS/peak analysis
  family feeding the `-96.3`/`-200.0` dB-floored usage meter.
- **AkFDNReverb** — the last family, opened at `0x14286b0b0` in pass 233 and closed in
  pass 234: the 20-way process dispatch master `FUN_14286b6e0` selects per
  channel-config id `(3, 4, 0x607, 0x60f, default)` × num-delays `(4, 8, 12, 16)`;
  all twenty arms share one skeleton — per-delay one-pole damping state, the
  `0x143512ea0..f0c` 4×6 feedback-matrix pages, the `DAT_143512f10..f4c`/`DAT_143513310`
  damping banks (two banks, selected by the `+0x20` flag), and the interleaved-frame
  scatter writes at lanes `k*n` through `k*n*5`.

## The embedded allocator (open, pass 234)

At `0x142876c80`, between the FDNReverb params tail and AkMeter, a self-contained
allocator opens: 0x18-stride size bins, 0x80 alignment round-up, `+0x28` chunk headers
with the `|4`/`|0xb` flag bits, a `0x3120`-stride arena table at `0x144292a88` with the
`0x5c9882b931057263` reciprocal-division constant, a TLS-slot arena bootstrap, and a
deferred free list at `+0x2d20`. The belt reserves/commits pages through a
function-pointer pair installed at `0x1442925e8/0x1442925f0`. No strings or PDB names
survive in it; the dlmalloc-style identification is shape inference (an MSVC-flavoured
dlmalloc is the likeliest reading), and the whole SoundEngine tier reaches it through
the four `func_0x000142877740/…750/…730/…760` allocation gates. This is a second
allocator in the client alongside the jemalloc 5.2.0 belt closed at pass 229 — the
Wwise runtime carries its own.

## The SoundEngine core (open, pass 234)

From `0x14287b860` the event/music half of the SoundEngine begins. What has been read
through `0x1428978e0`:

- the global init `FUN_14287cf40` installing the banking thread proc and four
  callback arms, with the `_DAT_144293300` device list as the engine's object spine;
- the SoundEngineObject node hierarchy — in-place-constructed objects on intrusive
  lists, with the vt bands `0x143513888` through `0x143515e08` (the pass-234 vtable
  census found 18 bands, 44 corpus-wide ctor sites, the first census sighting since
  the FX belt went to direct `IAkPlugin` symbol references);
- the RTPC interpolation core `FUN_142885730` (28 callers): the 0xc-stride point rows
  `{time, value, interpolation}`, the eleven-case curve ladder over the
  `0x143514074..0b4` constant pages, and the output-conversion modes that rebuild
  dB and 2^x values from mantissa/exponent bits;
- the prepared-event and music-segment deserialisers (`FUN_142884930`, `FUN_14288a7d0`,
  `FUN_14288bd20`, `FUN_14288f380`) reading the packed stream with the 0x60-stride
  track rows and the 0x1f-bitflag packets;
- the channel-picker `FUN_14288b350`: the eight arms (oldest, round-robins,
  sequence/random, first-free, last) with the Knuth LCG seeded from the global
  `_DAT_1442936c8`;
- the music-queue transition executor `FUN_142895e80` (32,746 B decompiled, the range
  max of pass 234): the candidate-list walk, the pause/restore candidate pair, and the
  `FUN_1428971d0` segment install with the fade-flag bits at `+0x48`.

The core tier's own forward calls — the `0x1428fxxxx` bank/prepare/seek families and the
`0x1429xxxx` playback families — sit past the read cursor and are the current open
thread (T-234-2 in `CODE_MAP.md`). The record for the state of this half is
`ranges/0x14286da30-0x1428978e0.md`.

## Where the evidence lives

- Pass 232 record: `ranges/0x14281de60-0x14284a850.md` — the FX tier opens, AkAudioInput
  and AkCompressor read, the two-source-tree split established.
- Pass 233 record: `ranges/0x14284aa50-0x14286d440.md` — the FFT framework, six more
  FX families, AkFDNReverb opens with 3/20 arms.
- Pass 234 record: `ranges/0x14286da30-0x1428978e0.md` — the 17-variant tail, the
  tier closes, the allocator and the SoundEngine core open.
- The earlier audio half (passes 190–191): the WWise sample-stream state machine, the
  engine-manager tier, WWise init, the bank manager and STU provider belt —
  `ranges/0x142193e10-0x1421bbfe0.md` and neighbours.
