# The GPU vendor-extension tier (AMD AGS/ADL + Intel INTC)

**Belt: `0x142c08fc0`–`0x142c10d70` (passes 259–260, CLOSED at pass 260).**
A short belt — about 0x1DB0 bytes of `.text` — sitting directly after the
libvpx codec belt's last entry (`FUN_142c08dc0`, the VP8 8-neighbour MV
wrapper). The belt is the game's **GPU vendor query/extension layer**: the
AMD GPU Services (AGS) SDK with its ADL (AMD Display Library) resolver, and
the Intel driver-extension (INTC) loader. It is the code that answers
"which GPU is this, and which vendor extensions can I turn on" — the same
question the 158–162 device-init tier answered through WMI/DXGI, answered
here through the vendors' own SDKs.

## What it is

Two vendor SDKs, back to back:

1. **AMD AGS/ADL** (`0x142c08fc0`–`0x142c0df90+`): the AGS SDK is a thin
   wrapper family over an ADL2 function table resolved from
   `atiadlxx.dll`/`atiadlxy.dll`. It opens with the tier's own
   operator-new (`FUN_142c08fc0`), the 35-name `ADL2_*` resolver
   (`FUN_142c09060` — Main_Control_Create/Destroy, AdapterInfo,
   MemoryInfo, Overdrive6/7/8/N, Display_DisplayMapConfig/SLSMap/Modes/
   FreeSync_Cap, GcnAsicInfo), `agsInitialize` (version 0x1803000 =
   18.3.0, the 0x438-byte context, the `ADL_4KWORKAROUND_CANCEL` env
   gate), the 19-entry `agsDriverExtensionsDX11_*` family
   (BeginUAVOverlap, MultiDraw×4, SetDepthBounds, SetClipRects,
   WriteBreadcrumb, …) and the 7-entry DX12 family, the DX11
   extension-query master `FUN_142c099e0` (`AmdDxExtCreate11`, the
   0xf/0xb/0x11/0x17/0x18/0x14/0x1d interface ids, the
   `0x2400fff`/`0x401fff`/`0x403fff` version gates, the 0x1c-bit
   capability grid), the D3D12 `AmdExtD3DCreateInterface` tier
   (`amdxc64.dll`, the `0x1435e25f8..2648` GUID row), and the
   0x624-stride adapter-info sort tail. Pass 260 then read the display
   half: the D3DKMT display query (`FUN_142c0cf80`, via `gdi32.dll`'s
   `D3DKMTEnumAdapters`/`D3DKMTQueryAdapterInfo`, the 0x6e..0x9a
   connector-type ladder), the monitor sweep (`FUN_142c0d8e0`/`da70`/
   `e170` over 0x228-stride rows and the registry keys
   `0x1435e2698/26a0/a8`), the display-name lookup (the 0x1002
   connector rows), `agsCheckDriverVersion` (the `0xfffff000` mask) and
   `agsSetDisplayMode` (the 6-case mode-key switch).

2. **Intel INTC** (`0x142c0d8e0`–`0x142c10d70`): the Intel
   driver-extension loader. `FUN_142c0e6a0`–`FUN_142c0ee40` is a band of
   15+ extension-slot thunks, each reading a slot from `_DAT_14429d858`
   (+0x98..+0x178) and tail-calling through the CFG guard
   (`PTR__guard_dispatch_icall_142f2e558`) or returning `0x80004002`.
   `FUN_142c0ef10` is the loader init: it honours the
   `INTC_ALT_DRIVER_EXTENSIONS_PATH` and `INTC_IGDEXT_DEBUG_LOG_LEVEL`
   env vars, then resolves an ~80-name export table from
   `igdext64.dll` — `_INTC_D3D11_CreateDeviceExtensionContext`,
   `_INTC_D3D12_CreateDeviceExtensionContext`,
   `D3D11EnumInternalExtensions`, `D3D12EnumInternalExtensions`, the
   `_INTC_D3D11_MultiDrawInstancedIndirect*` family, the
   `_INTC_D3D12_Create*` resource family, the raytracing
   `_INTC_D3D12_BuildRaytracingAccelerationStructure*` set, and the
   `_INTC_D3D12_INT_*` internal set — the same surface-shape as AMD's
   AGS family one vendor over. `FUN_142c0ffb0` (23,671 B) is the
   driver-store search: it enumerates display devices via cfgmgr32
   (`CM_Get_Device_ID_ListW`, `CM_Locate_DevNodeW`,
   `CM_Get_DevNode_PropertyW`), matches the `VEN_%x`/`DEV_%x` pair,
   builds the `DriverStore\FileRepository` path, and loads
   `igdext64.dll` from there (with the five "Loading Intel Extensions
   library from …" log strings). `FUN_142c10a10` is the
   `[INTC_D3D12][ERROR|INFO|DEBUG]` log filter;
   `FUN_142c10b40` builds the 0x3a8-B device rows.

## The identification

The vendor names are quoted at density no other tier of the read matches:
the ADL2 resolver's 35 import names, `atiadlxx.dll`/`atidxx64.dll`/
`amdxc64.dll`, `AmdDxExtCreate11`, `AmdExtD3DCreateInterface`, the
`agsInitialize`/`agsGetGPUInfo`/`agsDriverExtensionsDX11_*` Ghidra-lifted
export names, `agsInitialize`'s `0x1803000` version constant — and on the
Intel side `igdext64.dll`, `INTC_ALT_DRIVER_EXTENSIONS_PATH`, the ~80
`_INTC_*` exports, `DriverStore\FileRepository`, `VEN_%x`/`DEV_%x`, and
the `[INTC_D3D12]` log prefixes. Pass 259's record carries the AMD half's
evidence; pass 260's record (`ranges/0x142c0c630-0x142c3cbf0.md`) carries
the Intel half plus the display/D3DKMT tail.

## Why it is here

The tier is the vendor-query layer that the 159–162 device tiers call
into: the AGS capability grid (`0x1c` bitmask) is what decides whether the
game uses AMD's MultiDrawIndirect fast paths, and the INTC loader is the
Intel-side equivalent (the AGS/ADL and INTC SDKs are the two vendor
alternatives to the plain-D3D11/12 path in the same call family). The
tier opens at `0x142c08fc0` — the operator-new of the AGS context — and
closes at `0x142c10d70`, where the read's **second libcurl instance**
begins (the HTTP client used for the vendor/CDN tiers' network traffic;
the first instance is the pass-159–162 belt at `0x141c76b30`+).

## Evidence pointers

- Pass 259 record `ranges/0x142be69e0-0x142c0c4a0.md` — the AGS/ADL
  opening half (resolver, wrappers, DX11/DX12 extension-query masters,
  adapter sort).
- Pass 260 record `ranges/0x142c0c630-0x142c3cbf0.md` — the display/
  D3DKMT tail, `agsCheckDriverVersion`/`agsSetDisplayMode`, the whole
  Intel INTC loader, and the belt boundary to libcurl instance #2.
- The tier boundary hand-off: `docs/libvpx-codec-tier.md` (the belt
  before this one).
