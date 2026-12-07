# The Enlighten radiosity and upscaler runtime

This page covers the tier read in passes 162 and 170 — the Geomerics Enlighten
radiosity subsystem (opened at pass 162 with its cvar belt, Geo hash maps and
block loaders, and closed at pass 170 with its solve worker, proxy volumes and
debug visualisation), and the temporal-upscaler subsystem (the in-house compute
upscaler plus four vendor APIs, read whole at pass 170 after the pass-160/161
post-process pack names pointed at it). Both sit at the far end of the render
stack, after the device and render-manager tiers.

## The Enlighten (Geomerics) subsystem

Enlighten is the precomputed radiosity middleware the client uses for its
indirect lighting: light probes whose spherical-harmonic (SH) coefficients are
solved offline, shipped in a data file, and blended at runtime as dynamic
objects move. The client tier around it is named `teEnlighten*` in the
plaintext PDB paths that survive in the assert strings
(`D:\Madness\production\Worker\2_25_0_1\Tank\Render\Enlighten\teEnlightenCoreData.cpp`),
and the vendor SDK paths name the third-party side
(`3rdparty\EnlightenSDK\Src\EnlightenAPI\LibSrc\Enlighten3\EnlightenUtils.inl`,
`Enlighten3HLRT\Worker\MultithreadCpuWorker.h`,
`Enlighten3HLRT\DynamicObject\BaseDynamicObject.h`).

### What the pieces are

- **The solve worker — the "CPU Update Manager".** The mysterious XOR-8 page
  pair that pass 169 saw one chunk early ('CPU Update Manager' /
  'SHProxyVolume' at `FUN_141ec3d30`) resolves to the Enlighten worker. The
  manager object owns a 0x3d0-byte Enlighten worker core created by the vendor
  constructor `FUN_142af97c0`, wrapped with the vendor string family
  (`FUN_142b17b90/30/40`), and gets its own thread:
  `FUN_141ec66d0` calls `FUN_141bb7520(0x8000, FUN_141ec6e40, …, "0x0EF87D66", 4)`
  — a 32-KB-stack thread whose body `FUN_141ec6e40` is a pump that drains work
  (`FUN_142b18400` + `FUN_142b05830`) until a quit flag is set. Every submit to
  it is guarded by the 0x400-epoch lock `FUN_141c5c3d0` (36 call sites this
  pass — the busiest lock in the tier).
- **The SHProxyVolume.** The second page name is a *named material*:
  `FUN_141ec3d30` registers it with
  `FUN_141c4b050(manager+0x248, "SHProxyVolume", 0x11, 0x70, 0, 0x10)`. The
  proxy volumes are the runtime side: each is an oriented box with an
  influence radius, and the query master `FUN_141ec48b0` answers "which
  probes affect this position" — divide the position by the cell size, binary
  search the 3-D grid rows, run the AABB query `FUN_142ac27a0`, and return
  result rows `{id, dist, maxdist}` sorted by distance. The batch path
  `FUN_141ecb4d0` does the same for all volumes on the job arena
  (`FUN_141c48740`/`FUN_141c48650`), with per-row blend-toward-target and a
  velocity/teleport test that snaps a volume that moved too far in one frame.
- **The core-data file format.** `FUN_141ecbda0` is a versioned block reader
  with fourteen block types dispatching through a version table at
  `&DAT_1439ab760`. The interesting blocks are tagged: **'LAMP'**
  (0x504d414c) holds the light-atlas material pages, **'LPRO'**
  (0x4f52504c) the light-probe pages, and **'LSVL'** (0x4c56534c) the
  light-to-probe-set assignment table. The probe SH coefficients are stored
  as half-float pairs before data version 0x25 and through the same
  nibble-opcode codec the sprite atlas uses (`FUN_141ebcf90`, ops 9/0xf/2/0/1/3,
  first decoded at pass 169) from 0x25 on — the two subsystems share a
  compression format. The block stream itself goes through a
  Geo::MemoryAllocator stream (`FUN_142b193b0`) over the probe manager.
- **The probe atlas.** `FUN_141ed1b10` is a textbook guillotine packer: sort
  the probe tiles by size, find a free rectangle, split it, merge neighbours
  (`FUN_141ebef00`). `FUN_141ed2650` then walks a six-level mip pyramid of
  the packed atlas, evaluates the SH basis functions
  (`FUN_141ebce80`), accumulates the three band sums and normalises by
  n²·6 — this is the ambient SH transfer that the renderer samples.
- **The bindings.** The probe irradiance goes to the GPU as two 0x400×0x400
  atlases (`FUN_141ed22b0`, format pair 0x3e/0x51 with a BC gate at
  `+0x48c`); the lights and probe sets bind through the DX11 device ladder
  (`FUN_141ec9350`/`FUN_141ec8900`), and the Enlighten light preview draws
  through the PrimDraw tier (`FUN_141e3e590`, the pass-166 debug draw).
- **The debug visualisation is an embedded Dear ImGui.** The Enlighten debug
  draw (`FUN_141ed62e0` onward) registers itself at slot
  `0xe100000000000c1` in the same namespace as the font/content/compute
  slots, and its shader page is literally named **'ImGuiShader'** in the
  string pool. It reuses the ImGui core from passes 155–156: the context
  (`func_0x000141ca4410`), the nav/multi-viewport/docking config flags
  (`|0x40/|0x400/|0x1406`), the texture-callback triplet over the DDS loader
  `FUN_141ed5610` (FourCC map 'ATI1'/'DXT1'/'ATI2'/'DXT3'/'DXT5'), the font
  atlas (`FUN_141cc36a0`), the NewFrame pair, and a draw-list submit
  (`FUN_141ed6bd0`) that feeds the render node whose body is the quad
  renderer `FUN_141ed5d80`. A vendor ladder scales its intensity:
  0x1002 (AMD) / 0x10de (NVIDIA) / 0x8086 (Intel) at `FUN_141ed90d0`.
- **The statistics one-shot.** The range's largest function,
  `FUN_141ed7780` (48,851 B), creates three CityHash64WithSeed'd resource
  blobs (0x2b8, 0x134c0 and 0x3f4 bytes), five shaders and four resource
  binders, then runs a twenty-iteration dispatch loop with GPU query
  objects, stalls on the result (`(*_DAT_142f2d888)(1)`), and picks the
  maximum and the smallest positive value out of a twenty-double ring. Its
  only caller is the debug-draw intensity resolver — it measures the
  environment's brightness statistics in one compute pass.

### The device-layer state machine

Chunk 1427 is a small DX11 technique engine dedicated to the debug draw: four
technique slots, SRV/CBV/UAV banks with 32-slot unbind sweeps, a render-target
stack three deep, a shadow-cascade splitter with the reciprocal-Newton
iteration, a topology enum, and a flush master that applies viewport, stencil,
blend and render-target state through the pass-163 device API. It is the
device half of the same visualisation, not a separate subsystem.

## The temporal-upscaler subsystem

The upscaler tier is two layers: an in-house compute implementation and four
vendor APIs behind configuration ids.

### The in-house compute upscaler

`FUN_141ee4fc0` (11,579 B) drives six dispatch passes over **seven named
compute pipelines** (`_DAT_1441a58d8`–`_DAT_1441a5918`, with an Intel-vendor
variant selected at 0x8086). The render targets live in a **26-entry mip
table** at `&DAT_143a6e264` whose per-entry mode is 0 (full size), 1 (render
size), 2 (`>>5`), 3 (`>>6`) or 4 (1×1) — a cascade of intermediate textures
at fixed relative resolutions. The dispatch grid runs at full resolution,
half resolution and a 16×16 mip; a copy-resource updates the history
texture; a frame-parity bit (`+0x100 & 1`) ping-pongs the buffers. Around it
sit the dynamic-resolution ladder `FUN_141ee3f30` (frame-time-driven, floored
at 640×480) and the sub-pixel TAA jitter pair `FUN_141ee4080`.

### The four vendor APIs

Each backend hides behind a cvar id, and each has a 5–7-mode quality ladder
auto-picked from the output resolution (the breakpoints are 1920×1080, 1440p,
2160p, 2560 and 3840 wide):

- **NVIDIA NGX DLSS (cvar 3).** The feature is created with
  `NVSDK_NGX_D3D12_CreateFeature` / `NVSDK_NGX_D3D11_CreateFeature`
  (feature id 1), configured through a plaintext parameter set —
  "Width", "OutWidth", "PerfQualityValue", "DLSS.Feature.Create.Flags"
  (0x4f), "DLSS.Enable.Output.Subrects" — and evaluated with a
  ~sixty-parameter pack naming every input and output: "Color", "Output",
  "Depth", "MotionVectors", "Jitter.Offset.X/Y", "Sharpness", "Reset",
  "MV.Scale.X/Y", "TransparencyMask", "ExposureTexture", the whole
  "GBuffer.*" family (Albedo, Roughness, Metallic, Specular, Subsurface,
  Normals, ShadingModelId, MaterialId, Attrib.8–15), "TonemapperType",
  "MotionVectors3D", "IsParticleMask", "AnimatedTextureMask",
  "DepthHighRes", "Position.ViewSpace", "FrameTimeDeltaInMsec",
  "RayTracingHitDistance", the "DLSS.Input.*.Subrect.Base.*" family,
  "DLSS.Output.Subrect.Base.X/Y", "DLSS.Render.Subrect.Dimensions.*",
  "DLSS.Pre.Exposure", "DLSS.Exposure.Scale" and the indicator-invert
  flags. The NGD error sentinel is 0xbad00000. The capability check asks
  "SuperSampling.NeedsUpdatedDriver", "SuperSampling.Available" and
  "SuperSampling.FeatureInitResult".
- **NVIDIA Streamline SL (cvar 6).** The interposer path: feature evals by
  name — "slDLSSSetOptions", "slDLSSGetOptimalSettings", "slSetConsts",
  "slSetTag_General", "EvaluateDLSS" — with four 128-bit tag constants
  (0x6ac826e4/0x41014c61/0x8d632da9/0xb8571042 and
  0xef1d0957/0x4df7fd58/0x698b04b5/0x766baad8).
- **Intel XeSS (cvar 4).** Gated on the Intel vendor id 0x8086 and a
  six-entry device whitelist at `_DAT_143356e00`; the adapter query pair
  `func_0x000141fa5ac0/141fa5a20` picks the D3D12/D3D11 instance, and the
  failure paths log 'XeSS - not allowed' and "Xess: Couldn't get version
  information - %s".
- **AMD FSR (cvar 7).** The `_DAT_1441b02d0` API object with command tags
  0x10009/0x4d/0xd, and the per-mode minimum/maximum render-scale ladder
  `FUN_141eebec0`.

## Where the evidence is

- Pass 170 record: `ranges/0x141ec1870-0x141eec250.md` — the whole tier,
  chunks 1423–1429, with the zone-by-zone address map, the verbatim
  measure/gap/strscan blocks and the structural findings.
- Pass 162 record: `ranges/0x141d95e90-0x141dbe9a0.md` — the
  `enlighten.*` cvar belt, the five Geo hash maps, the RadSystemCore /
  InputWorkspace loaders, and the device-lost release master that is the
  tier's shutdown half.
- Pass 163 record: `ranges/0x141dbeef0-0x141de50d0.md` — the DX11 device
  API the bindings and the debug-draw state machine call into.
- Pass 155/156 records — the ImGui core this debug draw embeds; pass 166
  record — the PrimDraw submit the light preview reuses.

Confidence: high throughout — the subsystem names come from plaintext PDB
paths and pool rows ('ImGuiShader'), the API parameter names are plaintext,
and the only labelled inference in the tier is what the twenty-query
statistics pass measures (an ambient brightness grade, inferred from its
consumer and its output shape).
