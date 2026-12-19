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

## The Enlighten solve core (closed whole, passes 247–251)

A second, separately compiled Enlighten instance — the **vendor SDK solve core**,
not the engine wrapper above — opened at `0x142aae5f0` (pass 247, after the Dolby
Atmos plugin's last body) and is being read forward. The two instances are
distinguishable by their quoted trees: the wrapper tier's PDB paths say
`3rdparty\EnlightenSDK\Src\EnlightenAPI\LibSrc\Enlighten3\...`, while this belt's
asserts say
`c:\dev2\3rdpartyarchive\enlighten\enlightensdk-3.10.r.0_blizzard\src\enlightenapi\libsrc\geocore\GeoArray.inl`
— version **3.10.r.0**, a `_blizzard`-suffixed internal build — and the
instrumentation differs too (this belt is mostly free of the Debug-CRT canary the
surrounding audio belts carry; 16 `/GS` sites in ~483 entries, versus 93 in the
Atmos belt before it).

What pass 247 read (`0x142aae5f0`–`0x142ac0c40`):

- **The precompute datablock grammar**, fully enumerated from validator asserts: the
  GUID-keyed containers carry per-type magics — **GEIW** `0x57494547` (input
  workspace), **GEOSC** `0x43534547` v0xb (cluster cube map), **GESH** `0x48534547`
  v0x28 (probe set / entire probe set), **GESG** `0x47534547` v0x25 (radiosity
  system, with a dimension match against the metadata), **GERD** `0x44524547` v2
  (resampling), **GEVS** `0x53564547` v5 (precomputed visibility) — plus the
  ProjectedPointData magic `-0x7c9bd6ee` and the datablock-type shorts
  (4/5/6/8/10/0xf/0x11/0x12/0x18) at the struct `+0x1c/+0x2c/...` slots. The
  GeoArray container (`{data, end, capacity}`, its `GeoArray.inl`-quoted
  Init/Resize/Free family) backs them all, and the assert printer `FUN_142b17e90`
  is the belt's most-called function (×142 in the pass).
- **The material system**: the GUID-keyed input-workspace gather `FUN_142ab2910`
  (binary search over the 0x18-stride GUID rows, 8-lane unrolled count sum), the
  cluster material walkers, and the dynamic-material solvers `FUN_142ab3ac0/3f80`
  with the 3×3 world-to-local basis transform + AABB clamp
  (`FUN_142abef60/f120`).
- **The probe-set spherical-harmonic solvers**: the twin bodies `FUN_142ab4bf0`
  (118,732 B decompiled) and `FUN_142ab6870` (119,849 B — the pass-247 range
  max), dispatched by the self-named **"SolveEntireProbeSetTask"** `FUN_142abea80`
  (whose asserts spell out `Enlighten::SH_ORDER_L1`/`SH_ORDER_L2`, the
  temporal-coherence buffer requirement, and the 16/4-byte SSE/NEON output
  alignment). Each solver walks 16 direction indices (4-bit, squared as the SH
  weights) against the coefficient banks at `+0x1050/+0x1060`, decodes half-float
  inputs (the `idx*0x2000` fixed-point law), and applies the `rcpps`+Newton
  reciprocal, a 0..1 clamp + sqrt tone law, and the `_DAT_1435bf190/1d0` colour
  output transform before the `packssdw` u8 write.
- **The probe/octree tier**: the recursive 8-child octree walk `FUN_142aba250`
  (0x80-stride nodes, `0xffff` empty-child sentinel), the
  "ExtractOctreeProbePositions" and "FindProbeSetOctreeNode" entries, and the
  256-direction SH basis precompute `FUN_142abb050` with its projector
  `FUN_142abc380`.
- **The task tier**: "FreezeEntireProbeSetTask" (with the rdtsc/QPC millisecond
  cost stamp), "UpdateProbeBounceBuffer" (the twin 26 KB/22 KB bodies with the
  `Enlighten::IProbeSetManager` vtable indirects at slots 0x10/0x50), and the
  per-point interpolation master "DoProbeInterpolationTask" `FUN_142ac0c40`
  (52,367 B) with its 4-arm input-lighting gather and output-format switch.

The belt continued past the cursor through passes 248–251 and is now **closed whole:
`0x142aae5f0`–`0x142b1a5e0`** (the read's longest named-vendor belt). What the
remaining passes read:

- **Passes 248–249 — the solve runtime and the task/dispatch tier** (`0x142ac0c40`–`0x142af5ba0`-class):
  the solve backend format giants (the per-output-format update masters, the
  GEMS/GEMF/BODY serialisation, the MeshSimp output classes), the named task family
  (SolveIrradianceTask/SolveCubeMapTask/SolveBounceBufferTask/FreezeIrradianceTask/
  DoResampleBounce), the octree, the input-lighting update-master family, and the
  ray-set/SAH builder.
- **Passes 249–250 — the hlrt (high-level runtime) tier** (`0x142af5ba0`–`0x142b10ad0`):
  the `enlighten3hlrt` Cpu*/Base* class model with the deleting-dtor size table
  (BaseProbeSet 0x160 … MultithreadCpuWorker 0x3c0), the sorted-GUID instance
  registries (lower_bound ×70, insert, erase ×26, the 0xdeadbef7 GeoGuid avalanche),
  the WorkerFunctionParameterCommand queue band, the worker thread, the eleven
  per-row-type visibility-cull kernels (incl. the 36,199-B SAT master), the seven
  light integrators, the range max `FUN_142b0a550` 148,688 B solid-angle
  form-factor kernel (Sutherland-Hodgman + acosf), and
  DoDirectInputLighting/DoIndirectInputLightingInternal naming the whole update
  pipeline end-to-end.
- **Pass 251 — the GeoCore/GeoBase root band** (`0x142b10c90`–`0x142b1a5e0`): the
  base layer everything above is built on.
  - **The GeoCore heap**: every GeoArray/GeoString/node allocation in the belt funnels
    through the two 6-arg wrappers `FUN_142b17da0` (alloc-with-name) /
    `FUN_142b17d60` (free-with-name) over the `_DAT_144299da8` callback table —
    the ×86/×103 call-count law of the earlier passes resolved into two physical
    bodies. The belt's error printer is `FUN_142b17e90` (×87; the 6-type log grid,
    the per-type callback stack at `0x144299dc0`).
  - **The serialisation kit**: GeoString (the count/buffer struct with its
    `geostring.cpp`-quoted reserve/free), **GeoVariant — a 13-type tagged union**
    (u2/u4/u8/qword-pair/8-qword-bank/heap-copy layouts, `geovariant.cpp` paths),
    **GeoRGBXTexture** (the `'RTXE'`/`'BODY'` IFF block pair, the `0x14159265`
    GeoArray magic, the 0x20-B {magic,w,h,1,4} header), **GeoMemoryStream** and the
    ring-buffer/task-queue base, and the **IffReader/IffWriter `'FORM'`/`'VERS'`
    container grammar** (the generic block walker `FUN_142b1a450`).
  - **The RB-tree/map kit**: the three node-size template instantiations
    (0x28/0x30/0x38-B red-black nodes) — recursive dtors, init, insert+rebalance,
    clear, erase, lower-bound — the `std::map/std::set` kit the hlrt tier's
    GUID/tick/frame maps are built on.
  - **The two hash families, both resolved**: the serialisation-GUID hash
    `FUN_142b18e00` (0xdeadbeef-seeded, 6-round avalanche) vs the GeoGuid hash
    `FUN_142b06080` (0xdeadbef7-seeded, 7-round) — two distinct avalanche
    families in one belt.
  - **The CPU probe** `FUN_142b18060` (cpuid 1 + 0x80000000/1 leaves, the SSE/SSE2/
    AVX bit grid) feeding the belt's SIMD dispatch; **the GeoNonAABB
    SetMatrices master** `FUN_142b19790` with the "Basis is not orthonormal."
    assert; and the **SetEnvironmentLightValues master** `FUN_142b12e90`
    (53,192 B, the pass-251 range max): the cube-map environment downsample —
    6 faces, both plane formats (u8 8-B and 0x10-B float), the half-float
    `*0x2000` decode, the 2×2 mip-chain average down to the 1×1 tail, and the
    6-corner border-value pass.

## Where the evidence is

- Pass 170 record: `ranges/0x141ec1870-0x141eec250.md` — the whole tier,
  chunks 1423–1429, with the zone-by-zone address map, the verbatim
  measure/gap/strscan blocks and the structural findings.
- Pass 247 record: `ranges/0x142aa0b20-0x142ac0c40.md` — the solve core opens
  at `0x142aae5f0`: the datablock magic grammar, the SH solver twins, the octree
  tier, the named task family.
- Pass 248–249 records: `ranges/0x142ac0c40-….md` — the solve runtime and the
  task/dispatch tier (the named tasks, the format update masters).
- Pass 249–250 records: `ranges/0x142af5ba0-0x142b10ad0.md` — the hlrt object
  model, the GUID registries, the cull kernels and integrators, the update
  pipeline named end-to-end.
- Pass 251 record: `ranges/0x142b10c90-0x142b393f0.md` — the GeoCore/GeoBase
  root band (the heap pair, the serialisation kit, the RB-tree kit, the two
  hash families) and the belt's closure.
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
