# The controller input tier — the Sony DualShock 4 / DualSense HID SDK

The controller input tier is the client's pad layer for PlayStation controllers on
PC: a complete, self-contained HID SDK for the **DualShock 4** and **DualSense**
controller families. It was read whole in pass 228 at
`0x14277bf90`–`0x142789060` (chunks 1875–1877), sitting directly above the Oodle
LZ tier and below the embedded jemalloc allocator.

Its identity is **evidence**, not inference: nearly every function compares a
device row's `+2/+4` word pair against USB vendor id `0x054c` (Sony) with
product ids `0x05c4` (DualShock 4 v1), `0x09cc` (DS4 v2), `0x0ce6` (DualSense),
`0x0df2` (DualSense v2), and `0x0e5f` (the DS4 USB dongle); and the API surface
returns Orbis-shaped error constants (`0x8001002d` not-found, `0x80010004`
no-memory, the `0x8092xxxx` pad-API family) — the `scePad*`-shaped front of the
Sony SDK family.

## What it does

The SDK tracks up to ten pads concurrently, each in a **0x2c58-byte device-state
row** in the table at `0x14422a9a0` (with a second 4-row bank at `0x14423b3b0`
used by the audio-path pads and a 3-row virtual-pad bank at `0x144240c60`).
Per row: the VID/PID pair at `+2/+4`, the connection handle at `+0x1c`, the
firmware version at `+0x50` (gating features by `< 0x110`/`< 0x220`/`< 0x352`/
`< 0x390` checks), the player lightbar RGB at `+0x2c08..0x2c0e`, the rumble and
trigger-effect descriptors at `+0x2c10+`, and — the core — a **0x40-slot input
ring at `+0x170`** of 0xa8-byte input states (timestamp, button dword, gyro and
accel readings, stick and trigger values, touch-pad slots, battery), written by
the reader threads and read with a 20,000-µs staleness window.

A HID transport table of twelve 0x880-byte rows at `0x144246530` holds the
device paths, HID handles, and usage pairs; the device paths live in an MSVC
`std::map`-shaped red-black tree set (the `"map/set too long"` throw string
identifies the STL).

## The three-thread model

`FUN_1427825d0` starts all three worker threads and `FUN_142782f90` joins them
(the 5000-ms wait with the `WAIT_TIMEOUT` force-kill):

1. **The hotplug watcher** `FUN_1427866d0` — the tier's largest body (8,730 B
   binary). It keeps three red-black trees of device nodes (add/remove/rename),
   enumerates devices through a CM_/SetupDi_-shaped call vector, reads each
   device's MAC with the `0xe5/0x12/0x9` feature reports, matches it against
   the known rows, and launches a per-pad reader thread when a new pad appears.
   (The API-vector identification is inference from call shape; the symbols are
   not in strings.)
2. **The output pump** `FUN_1427844f0` — waits on an event, drains the
   free/work list pair at `_DAT_144278438`/`_DAT_144278430`, and submits each
   queued report through the feature-report master `FUN_1427828a0`, which picks
   the report size per controller (0x31/0x30 B for DualSense, 0x20 B for DS4)
   and stamps the `0xa2` checksum.
3. **The audio/pad poll** `FUN_1427843d0` (the third `_beginthread` target) and **the per-pad readers** `FUN_142783500`/`FUN_1427850c0` (launched by the hotplug watcher of item 1, not by `FUN_1427825d0`) — 0x40-byte input
   report loops with the 0x3e5 (`ERROR_IO_PENDING`) overlapped-read retry
   wrapper `FUN_1427892b0`, the DS4/DualSense/dongle report grammars, and the
   calibration/pairing feature reports (`0xe3`/`0x12`/`0xa3`/`0x31` heads).

## The report grammars

Three input-report parsers cover the hardware generations:
`FUN_142788920` (DS4: the button-byte ladder `0x10/0x30/0x20/0x60/0x40/0xc0/
0x80/0x90` into the 0x14 button dword, sticks, the 12-bit trigger fold),
`FUN_142788d90` (DualSense: the 0x11-stride touch-slot walk, the
firmware-split mic bit, and the adaptive-trigger state copy at `+0x5c..0x6f`),
and `FUN_142789060` (the dongle variant).

The output side is one grammar: 0x20/0x30-byte reports with the lightbar RGB,
rumble values, and the **adaptive-trigger effect descriptor** parsed by
`FUN_14277def0` — a five-mode grammar (`'!'`, `'"'`, `'%'`, `'&'`, `'\x05'`)
covering 1–8 strength ladders, bit-flag positions, and frequency-clamp modes,
applied per trigger (L2/R2) through `FUN_14277e340`.

## The IMU tail

The SDK closes with sensor handling: the `0x12`-report calibration parser
`FUN_14278b9c0` (eleven big-endian bias/gain values with `0xffff` wrap masks),
the rest-state detector `FUN_14278c1c0` (a min/max settle window with a
6-sample mean and a 5-second re-arm), the 3×3 matrix inverse `FUN_14278bd30`,
and the fusion master `FUN_14278b2e0` — quaternion integration with the
swing-twist drift correction `FUN_14278af40` and the `0x40e33333/0x40aaaaab`
dt constants. This is the pad-IMU orientation source the game's aim/motion
features would sit on.

## Where it sits

The tier sits between the XInput/RawInput layer of the pass-158 input belt
(`0x141cf5f40`+) and the game's own input tier: XInput covers Xbox-style pads,
this SDK covers the Sony pads over raw HID. The API front
(`FUN_14277c310..14277cb10` — init, stick deadzones, connection type, button
sampling mode, lightbar/rumble, trigger effects, IMU mode, the pad-state
snapshot getter `FUN_14277bf90`) is the `scePad*`-shaped surface the client
calls.

## Evidence and confidence

The VID/PID set, the Orbis error constants, the report ids and sizes, the
feature-report heads, and every structure offset above are **evidence** —
visible in the decompiled text of chunks 1875–1877. The CM_/SetupDi_ and
`scePad*` namings are **inference** from call/API shape (the symbols are not in
strings); the function roles (hotplug, output pump, reader) are evidence from
the `_beginthread` call sites and the loop bodies.

The record: pass 228 (`ranges/0x14276f780-0x142793a20.md` — the zone-4/5/6
sections carry the full per-function detail).
