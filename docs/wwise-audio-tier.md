# The Wwise 2022.1 audio runtime tier

This page covers the embedded Audiokinetic Wwise 2022.1 SoundEngine found in the client,
from the first SoundEngine body to the close of the plugin FX belt. The tier's boundary
and its identifying evidence are stated first; the subsystem tours follow.

## Where the tier sits

The Wwise material begins at `0x142840c60` (chunk 1904, pass 232), immediately after the
NVIDIA NGX (DLSS) SDK loader closes at `0x142840c60`. Pass 232 found three things at
once: the HarfBuzz shaper machinery closed, the NGX loader was read whole, and the Wwise
2022.1 SoundEngine plugin FX tier opened. The FX belt then closed for good four passes
later at `0x1428c9c20` (chunk 1936, pass 236): passes 232–234 read ten families plus
the FFT framework, pass 235 added the embedded Ogg/Opus/Vorbis source-codec belt and
three more families, and pass 236 closed AkRoomVerb — the last family — together with
the two *source* plugins (AkSilenceSource, AkSineTone) and the WASAPI device layer. Past
that, the SoundEngine core that opened at `0x14287b860` (pass 234) has had its whole
API/node/command/render half read (pass 236, through `0x1428ef410`); the HIRC
node/bank/prepare data tier, its per-voice criterion/randomisation tier (239), the
device/spatialiser tier (240), the sink-endpoint/codec-kernel belt (241), five more
source/FX plugins plus the Wwise Vorbis decoder (242–243), and the whole
third-party mastering/partner belt — the McDSP FutzBox, the McDSP Limiter, and
the Dolby Atmos renderer `DolbyAtmosPlugin_v114` v1.1.4 — have since been read
(passes 237–247), with the Atmos plugin closing whole at `0x142aae580` (pass
247). The data tier continues past the cursor.

The audio runtime as a whole is larger than the FX belt: an earlier WWise audio runtime
belt (the engine-manager tier, the sample-stream state machine, the WWise init with its
cpuid/AVX/XCR0 probe, the bank manager and the STU provider belt) was read in passes 191
(`0x142193e10`–`0x1421bbfe0`) — see the pass 191 record for that half. This page's
scope is the 2022.1 SoundEngine half: the plugin FX tier and source-codec belt (closed),
the embedded allocator, and the SoundEngine core (its API/command half read, its data
tier open past the current cursor).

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

## The plugin FX tier (closed whole, passes 232–236)

Fourteen FX plugin families plus the shared framework were read completely:

- **AkAudioInput, AkCompressor, AkConvolutionReverb** (pass 232), including the
  mixed-radix FFT and the `AkHalfPrecisionConvolutionEngine` machinery that AkCompressor
  and AkConvolutionReverb share (pass 233): the plan ctor/init/pass-chain executor
  (`FUN_14284d770/14284d940/14284d5a0`), the factor decomposition and the twiddle
  generator, the scalar/AVX/AVX-512 radix kernel families (radix 2/3/4/5/8/10), and the
  f16c half-precision convert family gated by the AVX-512VL `__isa_available` flag
  (`_DAT_143ac5f98 > 5`) — the same CPU-gate system the 222 crypto belt uses.
- **AkDelay** — notable because its source path is the *samples* tree
  (`samples\Plugins\AkDelay\Sources\AudioEngineFX\AkDelayFX.cpp`), a distinct subtree
  from the `source\SoundEngine\Plugins\Effects\` tree the other families use.
- **AkExpander** — with the 64,768-B AVX-512 expander/gate kernel `FUN_14285c4f0`, the
  range max of pass 233: the `vpermilps` envelope ladder, the `vdivps` cubic soft-knee,
  and the `vpslld/vpsrld/vcvtdq2ps` 2^x mantissa reconstruction.
- **AkFlanger** (the 6-waveform LFO, the UniComb pair), **AkGain**, **AkGuitarDistortion**
  (the 6-band EQ matrix and the four waveshaper curves), **AkHarmonizer** (the
  AkPhaseVocoder family ×3, TimeWindow, FreqWindow, CircularBuffer — the
  `Plugins\Common` DSP kit).
- **AkParametricEQ, AkPeakLimiter, AkPitchShifter** (pass 235): the parametric EQ's
  biquad design/apply pair re-uses the 233 `BiquadFilterSimd.h` kit; the limiter carries
  the 90 ms lookahead with the exp2 2^x polynomial (the same mantissa-reconstruction
  idiom as AkExpander — it is the belt's output-volume law, sighted again in the 236
  node tier); the pitch-shifter is the AkDelayPitchShift fractional-delay resampler on
  top of the `0x14286` PhaseVocoder.
- **AkMeter** (pass 234, in the core tier but an FX-shaped plugin): the
  `AkMeterManager` singleton with its intrusive sorted list, and the RMS/peak analysis
  family feeding the `-96.3`/`-200.0` dB-floored usage meter.
- **AkFDNReverb** — opened at `0x14286b0b0` in pass 233 and closed in pass 234: the
  20-way process dispatch master `FUN_14286b6e0` selects per channel-config id
  `(3, 4, 0x607, 0x60f, default)` × num-delays `(4, 8, 12, 16)`; all twenty arms share
  one skeleton — per-delay one-pole damping state, the `0x143512ea0..f0c` 4×6
  feedback-matrix pages, the `DAT_143512f10..f4c`/`DAT_143513310` damping banks (two
  banks, selected by the `+0x20` flag), and the interleaved-frame scatter writes at
  lanes `k*n` through `k*n*5`.
- **AkRoomVerb** — opened at `0x1428bff10` in pass 235 and closed in pass 236: the
  0x200-B master with the same channel-config dispatch grammar as AkFDNReverb (the
  `0x603..0x63f` AkSpeakerConfiguration masks). Four process masters cover the speaker
  classes (`FUN_1428c2fc0` ≤4ch with the L/R/C/LFE output masks, `FUN_1428c3820` the
  quad arms, `FUN_1428c4400` the 5.1 family with the 5-output comb, `FUN_1428c4f20`
  the 7.1 family with the per-channel gain ramps); inside each master one cascade:
  input scatter → delay read → reflection swap → the `ERUnitDual.cpp` early-reflection
  bank → the image-bank 10-tap FIRs (two passes) → the `0x18`-stride allpass rows
  (`AllpassFilter.cpp`) → the 4-delay comb bank (`DelayLine.cpp`) → the wet mix
  `FUN_1428c9c20` (the tier's most-called function, ×44 in pass 236). The params class
  subclasses `AK::IAkRTPCSubscriber` directly.

Two *source* plugins were also read whole in pass 236, closing the plugin picture:
**AkSilenceSource** and **AkSineTone** — the latter from the `samples\Plugins\AkSineTone`
tree (like AkDelay), whose generator `FUN_1428ca830` is the four-lane odd polynomial
sin(x) approximation. With AkRoomVerb the FX tier is closed for good: nothing in it
remains unread past `0x1428c9c20`.

## The source-codec belt (closed whole, pass 235)

Between the FX tier and the RoomVerb opening, pass 235 read the SoundEngine's embedded
Ogg-paged Opus/Vorbis decoder stack whole (`0x142897990`–`0x1428ba800`-class): the
`'OggS'` page parser with the `+0x16` CRC field protocol, the RFC-7845 `'OpusHead'`/
`'OpusTags'` readers, the RFC-6716 TOC/frame-length grammar `FUN_1428a0ab0`, the
CELT coarse/fine energy split and the algebraic pulse quantizer with its
`-0x272/0x2055/-0x1de3` polynomial, the Vorbis floor0/floor1/residue2 readers and the
setup header, the range coder in both directions with the `0x800001` normalization,
the mixed-radix FFT (shared with the FX framework), the polyphase resampler with
2×/1.5×/3:2/6:1 ratio kernels, and the 46,544-B dispatcher `FUN_1428a5030` that
switches SILK against CELT — the range max of pass 235. The exact library identity
(Audiokinetic in-house decoder vs stock libopus/libvorbis) is shape inference; the
container magics and grammars are exact. The record is
`ranges/0x142897990-0x1428c1e10.md`.

## The embedded allocator (open, pass 234)
*(Closed 2026-12-22 thread audit: pass 236 confirmed from the consumer side — every heap operation in the API/node/command range goes through the quad; the allocator *is* the SoundEngine's heap — pass-236 record ranges/0x1428c2fc0-0x1428ef410.md)*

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
Wwise runtime carries its own. Pass 236 confirmed from the consumer side: every heap
operation in the API/node/command range goes through this quad and its free twin —
the allocator *is* the SoundEngine's heap.

## The SoundEngine core (open; API/command half read whole, passes 234–236)
*(Closed 2026-12-22 thread audit: pass 237 landed the HIRC node/bank/prepare data tier — the Wwise .bnk parser (BKHD/DIDX/DATA/HIRC/STMG/STID/PLAT/INIT/ENVS/FNVS) and the per-HIRC-type loaders, T-236-1's first two-thirds whole — ranges/0x1428ef620-0x14291a2c0.md)*

From `0x14287b860` the event/music half of the SoundEngine begins. What has been read
through `0x1428978e0` (pass 234):

- the global init `FUN_14287cf40` installing the banking thread proc and four
  callback arms, with the `_DAT_144293300` device list as the engine's object spine;
- the SoundEngineObject node hierarchy — in-place-constructed objects on intrusive
  lists, with the vt bands `0x143513888` through `0x143515e08`;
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

Pass 236 then read the core's upper half whole (`0x1428c9910`–`0x1428ef410`), so the
core now divides into a read API/command/render band and the data tier still ahead:

- **The device layer**: the WASAPI enumeration into 0x214-stride device rows with the
  GUID-string FNV hashes and the `PKEY_Device_FriendlyName` reads; the notification
  watcher with its 6-case event pump; the plugin-DLL loader `FUN_1428cb6f0`
  (`LoadLibraryA` + `GetProcAddress("g_pAKPluginList")`).
- **`AK::SoundEngine::Init`/`Term`** (`FUN_1428cd180`/`FUN_1428d0150`): the init copies
  the AkInitSettings to the `_DAT_1442936d0..778` bank, builds the thirteen singletons
  (the 0x4d0-B game-object manager with its fourteen critical sections, the bank
  manager, the command queue, the audio context, the callback registry), and quotes
  the Audiokinetic licence GUID `779AD1D9-3419-4cbf-933B-B038DF5A2818` verbatim; Term
  tears the same list down in reverse.
- **The node runtime**: the AkSound/AkAudioNode object model (the 0x390-B sound with
  its four-vtable hierarchy, the 0x7018-B node pool whose free list lives in the
  node's own `+0xe00..0xe02` fields), the RTPC gather masters over the
  `UNK_143526410`/`DAT_143525fc0` parameter tables with the double-buffered
  double-buffer `+0x30/+0x38` toggle, the virtual-voice manager, and the bus-chain
  notification walk with its accumulate-what-your-parent-did-not mask grammar.
- **The CAkAudioMgr render pipeline**: the ten quoted task names
  (`CAkAudioMgr::PerformPrologue/BeginPerform/EndPerform/PerformEpilogue/…`) over the
  task-graph scheduler, the per-voice tick, and the command-ring interpreter
  `FUN_1428eb170` (80,596 B) — the switch over command ids 0–0x3e that every API
  setter's post lands in, including the named event-action callbacks
  (`PTR_s_ExecuteActionOnEvent`/`PostMIDIOnEvent`/`StopMIDIOnEvent`/`SeekOnEvent`)
  and the plugin-registration id packing `(company·0x1000+plugin)·0x10+type`.

The core's remaining open half is the HIRC node/bank/prepare data tier — the
`0x1428f`–`0x1429x` families (bank manager, prepare/seek, the node tables, the
node-kind resolver `FUN_142951250` whose 0x403/0x503/0x1820/0x2103 constants every
action walker consults, the action tier, device init) — all named by the consumers read
in pass 236, all ahead of the cursor (T-234-2/T-236-1 in `CODE_MAP.md`). The records
for the state of this half are `ranges/0x14286da30-0x1428978e0.md` and
*(Closed 2026-12-22 thread audit: pass 237 read that half — the HIRC node/bank/prepare tier with the .bnk section grammar (BKHD/DIDX/DATA/HIRC/…), T-234-2/T-236-1 closed by it and the passes after — ranges/0x1428ef620-0x14291a2c0.md)*
`ranges/0x1428c2fc0-0x1428ef410.md`.

## The mastering/partner belt and the Dolby Atmos renderer (closed whole, passes 243–247)

After the first-party plugin wave, passes 243–247 read the partner belt whole.
Pass 243 closed the ATVIQuadDelay, the "Mastering Suite" (the audiomaster
compressor/limiter/filter module belt with the 164-arm preset dispatch
`FUN_1429f84a0`, 94,852 B) and the **McDSP FutzBox** — the read's first
`Partners\` tree. Pass 244 added the **McDSP Limiter** (five
`LimiterProcess*FloatImpl` kernels) and opened the **Dolby Atmos renderer**
`DolbyAtmosPlugin_v114` ("1.1.4"): the 12/17-channel bed, the 37-slot renderer object
table, the 24-arm channel-remap state machine — the read's first
Debug-CRT-instrumented belt (`0xcccccccc` poison, `_RTC_CheckStackVars`, 46 canary
sites). Pass 245 read the renderer's **DSP core** (the `dvlim` crossfade-limiter
framework, the FFT framework with four 27-arm size dispatchers and twelve twin
kernels, the object-audio band machinery with the 10×39-band matrix convolution
master `FUN_142a61720`, 35,267 B). Pass 246 read the **post-DSP consumer belt** (the
STFT/MCLT filter-bank tier, the loudness kit, the MDCT framework and the
multi-resolution render-kernel grid, the 3/5-plane render masters, the
channel/pan/config tier). Pass 247 closed the plugin with the
**parameter/config-page tier** (`0x142aa0b20`–`0x142aae580`): the band-page gain
fetch over the 0x28-stride render-config row, the 5-term-polynomial time law, the
page installers with their 20-frame stat rings, the sub-page/arena/alloc family
(sizes {0, 0x2f, 0x1be, 0x280}), the render-page analysers (multi-resolution gather,
clip-ratio detector, dwell-time tracker), and the complex 2×2 transfer-matrix
solver family with its `{int8×4, int16×4}` mantissa-exponent estimator
outputs. The Dolby Atmos plugin whole is `0x142a02d10`–`0x142aae580` — four
passes, the read's longest named-plugin belt.

At `0x142aae5f0`, immediately after the plugin's last body, the audio-adjacent
material ends: the next belt is the Enlighten SDK solve core (see
`enlighten-upscaler-runtime.md`), into which the renderer's final RGBA-pack
quantisers (`FUN_142aae5f0/aaeaf0/aaeff0`) hand their albedo-format output.

## Where the evidence lives

- Pass 232 record: `ranges/0x14281de60-0x14284a850.md` — the FX tier opens, AkAudioInput
  and AkCompressor read, the two-source-tree split established.
- Pass 233 record: `ranges/0x14284aa50-0x14286d440.md` — the FFT framework, six more
  FX families, AkFDNReverb opens with 3/20 arms.
- Pass 234 record: `ranges/0x14286da30-0x1428978e0.md` — the 17-variant tail, the
  tier closes, the allocator and the SoundEngine core open.
- Pass 235 record: `ranges/0x142897990-0x1428c1e10.md` — the source-codec belt
  whole, three more FX families, AkRoomVerb opens.
- Pass 236 record: `ranges/0x1428c2fc0-0x1428ef410.md` — AkRoomVerb whole (the FX
  tier ends), the source plugins, the WASAPI/device layer, Init/Term, the node
  runtime, the CAkAudioMgr command-ring + render tier.
- The earlier audio half (passes 190–191): the WWise sample-stream state machine, the
  engine-manager tier, WWise init, the bank manager and STU provider belt —
  `ranges/0x142193e10-0x1421bbfe0.md` and neighbours.
- Pass 244 record: `ranges/0x142a02d10-0x142a36e00.md` — the McDSP Limiter
  whole, the Dolby Atmos renderer first half, the Debug-CRT frame shape.
- Pass 245 record: `ranges/0x142a36e30-0x142a6b980.md` — the Dolby Atmos DSP
  core (the FFT framework, the object-audio band machinery).
- Pass 246 record: `ranges/0x142a6b9f0-0x142aa0ae0.md` — the post-DSP consumer
  belt (the STFT/MDCT filter banks, the render masters, the channel tier).
- Pass 247 record: `ranges/0x142aa0b20-0x142ac0c40.md` — the parameter/config-page
  tier; the plugin closes at `0x142aae580`.
