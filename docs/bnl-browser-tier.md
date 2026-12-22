# The BNL_Browser / BNL_Scene out-of-process browser tier

Belts: `0x142ec3ba0`–`0x142efb550` (client + service client + IPC kernel), read in
passes 275–276 (chunks 2210–2227). This page is the prose summary; the evidence and
per-address detail live in `ranges/0x142e9c520-0x142ec9600.md` (pass 275) and
`ranges/0x142ec9700-0x142f2c360.md` (pass 276).

## What the tier is

The game embeds a Battle.net in-game web browser without embedding a browser engine.
The tier found in `.text` is the client-side harness — two of them, in fact — for an
**out-of-process browser**: a separate `BlizzardBrowser` executable under the
Battle.net directory, launched and supervised by the game process. The HTML/JS engine
itself is not in this image. Two log tags name the two halves: `"BNL_Browser"` for the
browser client and `"BNL_Scene"` for the scene (compositing) client. The IPC layer
logs under `"Shmem"`, `"MutexLock"` and `"FileIO"`.

## Architecture

The browser-client object is 0xc98 bytes (factory `FUN_142ec3ba0`, vtables
`0x143615c48/d70`). Every asynchronous method — navigate, set zoom, get cookie,
execute javascript, resize, focus, mute — follows one idiom: it copies its arguments
into a heap closure and posts `{fn, ctx, dtor}` through the task-queue vector
push_back `FUN_142ec3bc0` under the mutex pair at `this+0xc50/+0xc58`. The drain
(`FUN_142ecd370`) swaps the queue out under lock and invokes each closure. A
per-message ready gate (`FUN_142eca240`, state byte `+0xc88`) drops messages logged
as "Attempted to send message while not ready." while the service is down.

Outbound messages are built as 0x20-stride typed rows on a message object: a length
or tag word followed by a pointer or inline payload, with small-string optimization
threshold 14 characters. The recursive builder `FUN_142ecf5c0` maps C++ values to
this grammar (bool, number, string, array, object); the same grammar is read back by
`FUN_142edcbd0`. Inbound messages are JSON; `FUN_142e62a70` parses them, and the two
dispatchers read the `"type"` integer and switch: 47 browser message ids
(`FUN_142ed1be0`) and 32 scene message ids (`FUN_142eebe50`), one handler per id,
each validating its fields and logging "Received ... with missing fields." or
"[On*] callback not assigned." on failure. The full field-name inventory
(`user_agent`, `start_url`, `cache_path`, `callback_id`, `keep_selection`,
`character_bounds`, `anchor_rect`, ...) is recorded in the pass-276 record.

## The service launch and supervision

The scene client builds `%LOCALAPPDATA%\Battle.net\Scene` (`SHGetFolderPathW`),
resolves the service executable relative to the app directory, and launches it with
`CreateProcessW` (`FUN_142ef9840`) using a Chromium/CefClient-grammar command line:
`--client=<pid> --width=... --height=... --cachepath=...
--blizzarderrorpath=... --crashreportpath=... [--nocrashreport]
[--nocrashdialog] [--crashme] [--disablesandbox] [--usesharedtexture]
--gpuluid=<guid>`. A lifecycle state machine at `+0x6b8` (disconnected / ready /
relaunch-pending / running) supervises the process with a watchdog that backs off
5,000 → 10,000 → 20,000 ms between relaunches and a circuit breaker that disconnects
for good after six consecutive shared-memory errors. Exit is
`OpenProcess(1)` + `TerminateProcess` (`FUN_142ef9a20`).

## The IPC kernel

Message transport is memory-mapped files named `"<uid>_<scene>_msg.shmem"`, with
frame/asset data in `"<scene>_asset.shmem"` and `"<scene>_bfr.shmem"`, opened with a
sidecar lock file and mapped via `CreateFileMappingA`/`MapViewOfFile`. Cross-process
mutual exclusion uses named mutexes created with the SDDL security descriptor
`"D:(A;;GA;;;WD)(A;;GA;;;AN)"` so both the game and the service (running at different
integrities) can open them. Each shmem file carries a version-1 common block
`{version, common_size, proc_data_offset, sequence}` followed by pid-keyed process
blocks; the allocator `FUN_142efcbe0` inserts, resizes and removes a process block
under the mutex, checking the sequence number before committing and retrying on
concurrent modification. The queued messages inside a process block are separated by
`"||"`. Frame data flows back as BufferTexture/SharedTexture regions with
`{x,y,w,h}` quad rows, driving the texture add/resize/update/remove/order handler
belt; the IME handlers (set, commit, composition-range-changed, state-changed) carry
caret and character-bounds rectangles.

## Why it stops where it does

After the IPC kernel the range runs into the second MSVC CRT tail — memcpy
(`FUN_142efe2b0`, the most-referenced function in the corpus), memset, memcmp, the
EH4 funclet band — and then the atexit teardown registrar: roughly 380 three-line
static destructors over the BSS, each nulling a vtable sentinel and calling the same
three destructor helpers, a reverse-indexed map of every static object the binary
constructed. The last function of the corpus is one of them (`FUN_142f2c360`). Three
vendor build paths leak through this band's assertion strings — Oodle
(`v:\devel\projects\oodle2\...`), Wwise Dolby Atmos (`D:\DEV\Prometheus\...`) and
Enlighten (`c:\dev2\...\enlightensdk-3.10.r.0_blizzard\...`) — giving the project's
internal name: **Prometheus**.
