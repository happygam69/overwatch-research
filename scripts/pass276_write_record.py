import re

src = open('/tmp/pass_index_2218_2227.txt').read().strip()
# take everything from '== pass_index' up to and including the fam_scan + crossref body
start = src.index('== pass_index chunks 2218-2227 ==')
# crossref ends with the 'chunks: ...' summary line; cut the trailing '0 pages' strscan-tally line
end_marker = '(1130 chunks, 4764 functions, 8114 hits)'
end = src.index(end_marker) + len(end_marker)
block = src[start:end]

record = """# Pass 276 — chunks 2218–2227 — `.text` `0x142ec9700`–`0x142f2c360` — **THE FINAL PASS: the BNL_Browser client + BNL_Scene service IPC tier whole, the Shmem/MutexLock IPC kernel, and the CRT/static-teardown tail — the corpus read CLOSES**

Chunks `2218`–`2227` (10 — the entire remaining corpus; `state.json.next_chunk` was 2218
and `chunk_2227` is the last chunk file; pass_next confirmed \"corpus ends here\"), post-strip
disk `1,276,360` B, 852 entries, read **in full** — every line of all ten chunks was read
with the read tool; nothing elided, collapsed or summarised (4,925 + 3,910 + 4,135 +
4,112 + 4,658 + 4,116 + 4,305 + 4,496 + 5,357 + 1,391 lines for chunks 2218–2227
respectively; 41,405 total; every function header accounted for: 100 + 21 + 29 + 51 +
68 + 31 + 37 + 129 + 324 + 62 entries per chunk, cross-checked against the measure's
zone skeleton). The
boundary state from 275's record was: the BNL_Browser client tier open (the functors
`0x142ecb050`–`0x142ecb7xx`, dispatchers `0x142ecc260`–`0x142eccc50`, queue drain
`0x142ecd370`, scene-service launch `0x142ee5220` and quad-list sink `0x142ee44f0`
ahead), UCRT #2 extent open, Battle.net.client pb tier open. **This pass reads all of
that — and it is the last chunk range the corpus has: after `FUN_142f2c360` (the final
entry, a static dtor, 83 B) `.text` ends. The systematic read of `Overwatch_clean.exe`
is COMPLETE.**

The range is four-tier: (1) the **BNL_Browser client** marshalling/dispatch belt
(chunk 2218–2221: async-post wrappers, functors, the 21 copy/destroy dispatcher
closures, the 0x20-stride tagged-row JSON value serializer, the message handler
`FUN_142ed1be0` with its service-0/client-1 `"type"` switch, and the outbound
`0x142ee…` setter band); (2) the **BNL_Scene client** and its out-of-process
BlizzardBrowser service protocol (chunks 2222–2224: the scene dispatcher
`FUN_142eebe50`, the state machine `+0x6b8` {0,1,2,3} with relaunch backoff
5,000→20,000 ms and shmem-error cap 6, the `%LOCALAPPDATA%\\Battle.net\\Scene`
directory builder, the `--client/--width/--height/--cachepath/...` command-line
builder, `CreateProcessW` launch / `TerminateProcess` kill / `WaitForSingleObject`
watchdog, the BufferTexture/SharedTexture shmem bind/resize/update/remove band, the
IME event set); (3) the **Shmem/MutexLock IPC kernel** (chunks 2224–2225: the
lock-file + `CreateFileMappingA`/`MapViewOfFile` shmem binder, the SDDL
`"D:(A;;GA;;;WD)(A;;GA;;;AN)"` mutex security belt, the pid-block
insert/remove/resize allocator `FUN_142efcbe0` with sequence-number CAS discipline,
the CRT-named `common_find_first_wide`/`convert_file_time_to_time_t` helpers, the
CRT memory/EH core `memcpy`/`memset`/`memcmp`/`memchr`/`_guard_dispatch_icall` — the
range max `FUN_142efe2b0` is **memcpy itself**, 4,317 callers, with AVX/AVX-512
`vmovntdq` lanes — and the MSVC `FrameHandler4`/EH4 funclet band); and (4) the
**atexit static-teardown registrar tail** (chunks 2226–2227: ~380 three-line static
dtors over the `0x1439xxxx`–`0x1442f3xxx` BSS, each `{vtable-set, 3x dtor-call,
sentinel-store}` via `FUN_14055db40`/`FUN_141bdc430`/`FUN_141bdc3c0`, ending at the
last static dtor `FUN_142f2c360` — which is also the last function of the corpus).

## Headline numbers (pass_index.py 2218 2227, quoted verbatim)

```
""" + block + """
```

Notes on the quoted block:

- **59.5% fill, 26 holes totalling 122,376 B** — the first pass since the early
  runtime bands with significant holes. All 26 are in the `0x142f0…`–`0x142f2b…`
  stub-table band that CODE_MAP.md's standing note predicted. The three largest were
  spot-checked with `scripts/pdata_gaps.py` (ledger 75): `0x142f076a0->0x142f16bf0`
  (62,708 B), `0x142f01af0->0x142f03ae0` (8,091 B) and `0x142f04580->0x142f05a00`
  (5,165 B) each read **\"stub table (>=8 ret in 512 B + int3 padding)\"** with int3
  6–16%/zero 10–11% composition — import-address thunks (`jmp [IAT]` sequences), not
  missing code. The `--offcuts` sweep reclassifies 17 of the 26 as **offcut** (bodies
  referenced as data by other chunks — consistent with the `0x142f2d…` IAT-slot
  references seen throughout the tier: `_DAT_142f2d630` MultiByteToWideChar,
  `_DAT_142f2d930` CreateFileW, `_DAT_142f2d5f0` CloseHandle, `_DAT_142f2d750`
  OpenProcess, `_DAT_142f2d8b0` UnmapViewOfFile, etc.); the corpus-wide verdict is
  `offcut 17, hole 9`, and all 9 remaining holes are the same stub-table shape
  (evidence: `pdata_gaps.py` verdicts + the offcuts sweep; no >1-KiB gap is a body
  tail of a read function — the 27 overlaps are vtable-thunk aliasing as in 275).
- `corpus max: FUN_142b567b0 … [range max = 3.8% of it]` — no NEW claim. The range
  max `FUN_142efe2b0` is **memcpy** (the `size= 1353` vs 21,878-B text is the
  recursive-dispatch expansion: 0x20-lane AVX-512 loop bodies + reverse-direction
  copy + the `IMAGE_DOS_HEADER`-relative jumptable), named by 4,763 functions —
  the most-referenced function of the entire corpus (its `max refs:` block spans
  1,130 chunks); the ledger-47/48 check is trivially satisfied (memcpy, not a window).
- **strscan blind, vt census 0 bands, fam blind** — the 16th consecutive pass with 0
  reg-class functions and 0 registrations; 852/852 `other`. canary ×231
  (`FUN_1426c3d40`, the /GS epilogue, #3 target). The #1/#2 targets
  `FUN_140bf9510` ×432 and `FUN_14055db40` ×294 are the atexit sentinel-registry
  pair (`__deregister` + static-dtor body) of the teardown belt — the first pass
  where the teardown machinery, not the object machinery, dominates the call table.
  `FUN_14248aa40`/`FUN_14248ad50` ×165/×150 are the `{fmt}` log-line open/commit of
  the BNL tier; `FUN_142e66f00` ×144 is the 0x20-row grow-realloc
  (`vector<row>::reserve`-shaped) underpinning every message object.
- The `window reach: 0x142ee6b00 +12512 B -> 0x142ee9be0 (9 stamps)` entry is the
  scene client's async-post functors (`FUN_142ee6f90`…`FUN_142ee9780`), whose
  registered closures live ahead of each stamp — inside this range, resolved.
- measure digest `dd0eeceee9db6d15` (pass_index.py 2218 2227).

## Zone map (every zone boundary has an address)

1. `0x142ec9700`–`0x142ecff90` (chunk 2218, 100 entries) — **the BNL_Browser client
   marshalling belt.** The async-post wrappers `FUN_142ec9700`–`FUN_142eca7f0`:
   each copies its string/variant/cookie args into a heap closure
   (`{this, str1, [str2], [variant], [bool/int]}`) and posts it through
   `FUN_142ec3bc0` (the task-queue vector push_back) under the mutex pair
   `this+0xc50/+0xc58`, with the same dtor-closure-vs-`tls_callback_0` cleanup idiom
   as the QR tier. `FUN_142eca240` (32 callers) is the **ready gate**: state byte
   `this+0xc88 == 2` logs "Attempted to send message while not ready." ("BNL_Browser",
   level 3) and drops; else it calls the transport's `vt+0x30` slot. `FUN_142ecab00`
   validates the init request (window size `+0x38/+0x3c`, browser directory
   `+0x48`, "file:///" start-URL scan at `+0x4a8/+0x4b0`, "Start URL cannot be empty
   string."). The **functors** `FUN_142ecb050`–`FUN_142ecbfe0` marshal their closure
   args into the outbound setters (see zone 5) and go through `FUN_142eca240`;
   `FUN_142ecb4d0` is the **navigation gate** — scans for `"file"` + `"://"` and logs
   "file URLs are not supported. navigation to cancelled". The **dispatchers**
   `FUN_142ecc6d0`–`FUN_142ecd290` are the `{dtor, clone, move, swap}` four-way
   closures (param_3 0/1/2/3) for the task-queue element types — the closures 275's
   `window reach` pointed at; `FUN_142ecd370` (callers=2: the connect path and the
   shutdown path `FUN_142ec9600`) is the **queue drain**, the 0x20-stride
   swap-heavy two-buffer splice (swap-if-unlocked / copy-if-not, exactly the
   small-vector `std::function` move machinery). The **JSON value serializer**
   `FUN_142ecd7a0`/`FUN_142ecd8a0`/`FUN_142ecda00`/`FUN_142ecdb50` write
   `{len,ptr|tag}` 0x20-stride rows with the SSO threshold 14 (`0x1c05`/`0xc05`
   short-string tags, `0x405000000000000`-packed string tags); `FUN_142ecf5c0` is
   the **recursive variant→JSON builder** (bool "bool", number "number", string,
   array `0x5`, object `0x6`, the `0x960…` double tags); `FUN_142ecfd80` builds the
   message envelope `{type=6, "status", [callback table row]}`; `FUN_142ecff90`
   (2,147 B text) serialises the **init-reply cookie table** — per-cookie
   `{id,name,value,domain,path,expires,secure,httpl}` rows at 0x240 stride.
   **Zone ends at `FUN_142ecff90`.**

2. `0x142ed0800`–`0x142ed7590` (chunk 2219, 21 entries) — **the browser message
   handler tier.** `FUN_142ed0800` (2,600 B text) serialises the init-request
   header/whitelist/cookie rows; `FUN_142ed1230` the cookie-row JSON
   (`{id,name,value,domain,path,expir,secureonly,httponly}` — exactly the
   `FUN_142ecff90` reader's fields); `FUN_142ed16b0` walks a `std::map`-shaped
   cookie tree. **`FUN_142ed1be0` (4,595 B text) is the message handler** (the
   mirror of 275's `FUN_142ec6cb0` callback catalogue, service→client): parses the
   incoming JSON (`FUN_142e62a70`), reads `"type"` (`DAT_143437678`), and switches
   on `*param_1 == 0` (service side) ids 0–0x1a → `FUN_142ed6180` (initialize:
   reads `user_agent`, `start_url`, `cache_path`, window size, `disable_js_alerts`,
   `windowless`, `remote_fonts`, `enable_hardware_acceleration`,
   `browser_process_rate`, locale, proxy, color — the FULL init schema, logged as
   "Received browser initialize event with missing fields." on gaps), 1 navigate,
   2 get_cookie, 0xd cleanup-callback-id, 0xe clear-cookies, 0x12 set-zoom,
   0x17 set-focus, 0x1c termination-error ("[onBrowserDisconnectReason]"), 0x21
   audio-state (mute 0/1), 0x27 cursor-request (13 types), 0x31 reset; and
   `*param_1 == 1` (client side) ids 0x1b–0x30. Every handler validates its
   fields and logs "…with missing fields." / "[On*] callback not assigned."
   ("BNL_Browser", levels 2/4). `FUN_142ed3560`–`FUN_142ed7590` are the remaining
   handlers (asset-url complete/request/response, page-load begin/complete,
   register-file/JSON/local-URL/JS-function/JS-variable/matching-scheme,
   registered-function-called, scheme-load, scroll position/size, title,
   set-audio-mute, set-cookie, set-host-zoom, set-scroll). **Zone ends at
   `FUN_142ed7590`.**

3. `0x142ed7d50`–`0x142edf6a0` (chunk 2220, 29 entries) — **the browser handler
   tail + JSON→C++ converters.** `FUN_142ed7d50` resolves the pending
   get-host-zoom callback array (`this+0x688` 0x28-stride `{token,fn,ctx}`
   closure rows, `this+0x690` count) by token. `FUN_142edcbd0` (1,640 B, callers=4)
   is the **recursive JSON→variant builder** dispatching to the `0x142ee47xx`
   setter shims (`4820` null/`4770` object-row /`47a0` array-row /`47c0`
   double-row /`47d0` string-row /`4840` bool…). `FUN_142edd240`/`ede220`/`edeaf0`
   build the C++ cookie/asset rows (0x240 stride); `FUN_142edf000` is the
   **ordered header map** builder (rb-tree insert with `FUN_14064ed50` rebalance).
   **Zone ends at `FUN_142edf6a0`.**

4. `0x142edf750`–`0x142ee6260` (chunk 2221, 51 entries) — **the outbound message
   setters + the service-asset/scene-object band.** `FUN_142edf750`–`FUN_142ee2f50`
   are the marshalling helpers the functors call: each appends typed 0x20-stride
   rows to the message object (`this+0x628` rows, `+0x648` arena, `+0x660` mutex)
   and finishes with `FUN_142e68560` (send). The **init-request builder**
   `FUN_142ee11b0` (2,862 B text) writes the complete init schema (user_agent,
   start_url, cache_path, `disable_js_alerts` `+0x28`, `windowless` `+0x29`,
   `remote_fonts` `+0x2a`, `incognito` `+0x2b`, `browser_process_rate` `+0xf4`,
   `enable_hardware_acceleration` `+0xf8`, locale/proxy/color rows). The
   variant setters `FUN_142ee4770`–`FUN_142ee47d0`. `FUN_142ee4290` is the
   **quad-list texture sink** 275 predicted: opens the pipe `0xfde9`
   (`_DAT_142f2d630` MultiByteToWideChar / `_DAT_142f2d930` CreateFileW), reads
   the shared-memory surface, and splices the `{x,y,w,h}` 0x10-stride row list into
   the string rows. `FUN_142ee44f0` is the **display/geometry quad builder**
   (rows ×0x10 with `FUN_142e69010` per-row draw, the bit-0-standby /
   bit-1-full-frame / bit-4-dirty flags at row `+0x14`). The **scene asset map**
   `FUN_142ee48d0`/`4ba0`/`4ff0`/`50a0`: the prepared-asset rb-tree keyed by
   request id (`"asset request id found no prepared asset."` "BNL_Scene"), the
   shared-memory bind ("shmem bind failure '%s'") and get-data ("shmem get data
   failure '%s'") functors. `FUN_142ee57c0`/`5fc0` are the **scene-client
   object** ctor/dtor (0xf0-sized `PTR_FUN_1436177c0` vtable band, 32-callback
   array, move-ctor `FUN_142ee5a70`, shutdown `FUN_142ee5e50` releasing all 32
   callback slots + the 0x38-byte shmem handles). **Zone ends at `FUN_142ee6260`.**

5. `0x142ee62d0`–`0x142eebe50` (chunk 2222, 68 entries) — **the BNL_Scene client
   core: lifecycle, launch, watchdog, frame shmem.** `FUN_142ee62d0` is the
   window-size setter ("attempted to set window size before ready" — state byte
   `+0x6b8`); `FUN_142ee6540` creates the frame reader ("failed to create frame
   reader", `"%d_%d_%d"` instance ids, resize-start/complete callback pair);
   `FUN_142ee6aa0` allocates the 0x780-B scene object; `FUN_142ee6b00` builds the
   **32-callback closure table** (`FUN_142ee9110`…`FUN_142ee9780` = the
   state-transition callbacks: ready, disconnect, cursor, asset, IME, resize —
   the `window reach` target, all in-range); the async-post wrappers
   `FUN_142ee6f90`–`FUN_142ee7420` post `{this, args}` closures through the same
   `FUN_142ec3bc0` queue. **`FUN_142ee75b0`/`FUN_142ee7800` launch the
   BlizzardBrowser service**: path = app dir + `/BlizzardBrowser` + `.exe`
   (`&DAT_1436165dc` ".exe" suffix logic, 5,000 ms initial watchdog
   `+0x6f8`), shared-memory create `FUN_142ef7800` ("<scene>_mutex"/"<scene>_msg.shmem"
   names), "Failed to initialize shared memory for uid '%d'." /
   "failed to launch service | Path: '%s'" ("BNL_Scene"). **`FUN_142ee7cf0` is
   the lifecycle tick** (state machine `+0x6b8`: 0 = disconnected, 1 = ready,
   2 = relaunch-pending [250 ms], 3 = running): drains the queue, reads the
   process-block messages (`FUN_142ef7910`), and on watchdog expiry
   (1 s ready / 250 ms relaunch-pending) kills + relaunches with
   **exponential backoff 5,000 → 10,000 → 20,000 ms cap**; after
   `+0x730 + +0x734` ≥ 6 shmem errors it logs "Shmem errors exceeded maximum."
   and disconnects. `FUN_142ee8bb0` is the **frame-data append** (0x10-stride
   quad rows into the frame shmem); `FUN_142ee8f50`/`98e0` the asset-frame
   read/resize; `FUN_142ee9a10` resize-buffer-texture; `FUN_142ee9c40` texture
   reorder (the `FUN_142ee5410` rotate machinery); `FUN_142eea0c0` the
   frame-reader dtor; `FUN_142eea180`/`FUN_142eeabe0` the **buffer shmem bind**
   (`"<scene>_asset.shmem"`/`"_bfr.shmem"` names via `s_scene__143617a88`,
   GUID `0x1427077c0`-shaped `0x38`-byte shmem objects, resize-start callback
   `FUN_142eeabe0` re-binding on size change). **`FUN_142eebe50` (4,482 B text,
   33 callees) is the scene message handler** — the mirror of `FUN_142ed1be0`:
   `"type"` switch, service ids 0–0xd (resize-start, character, keyboard,
   mouse-move/button/wheel, asset-request, IME-set), client ids 0xe–0x1e
   (remove-texture, resize-complete `0x16`, keep_selection IME-finish `0xc`,
   get-host-zoom, change-texture-order, update/resize/reposition
   BufferTexture/SharedTexture, scene-resize-start, user-message `0x1e`,
   SelectionBoundsChanged, TextSelectionChanged, ImeCompositionRangeChanged,
   ImeStateChanged) — all with "Received … with missing fields." /
   "Received invalid … type. | Type: '%d'" guards. **Zone ends at
   `FUN_142eebe50`.**

6. `0x142eed0a0`–`0x142ef4930` (chunk 2223, 31 entries) — **the scene handler
   belt (BufferTexture/SharedTexture/IME) + the outbound scene setters.**
   `FUN_142eed0a0` add-BufferTexture-completed; `FUN_142eed330` add-texture
   (width/height/id rows); `FUN_142eed930` asset request/response;
   `FUN_142eede10` character event; `FUN_142eee0a0` asset response;
   `FUN_142eee4b0` IME commit (the `{caret_x, caret_y, target_start,
   target_end}` 0x13-char field set); `FUN_142eee980`
   ImeCompositionRangeChanged (the `character_bounds` 0x10-stride row array,
   "Received ImeCompositionRangeChanged with invalid character_bounds fields.");
   `FUN_142eeef00` (2,512 B text) IME set (the full
   `caret/index/anchor/composition` field set — 13 fields);
   `FUN_142eef8d0` ImeStateChanged (17 input types); `FUN_142eefd10` keyboard;
   `FUN_142ef0250` mouse-button (3-button, 2-input-type validation);
   `FUN_142ef0950` mouse-move; `FUN_142ef0cc0` mouse-wheel;
   `FUN_142ef1100` change-texture-order; `FUN_142ef1390` resize-SharedTexture;
   `FUN_142ef17d0` reposition; `FUN_142ef1b30`/`FUN_142ef1e90`
   resize-BufferTexture completed/request; `FUN_142ef22d0` SelectionBoundsChanged
   ("Received SelectionBoundsChanged with invalid anchor_rect/focus_rect
   fields."); `FUN_142ef2690` scene-size; `FUN_142ef2920` TextSelectionChanged;
   `FUN_142ef2d10` update-BufferTexture (the `min_filter/mag_filter/filter`
   6-char row set); `FUN_142ef3240` user message; `FUN_142ef3550` resize-start;
   then the outbound setters `FUN_142ef38b0`–`FUN_142ef4930` (add-texture,
   mouse, keyboard, IME-commit, page-load — writing the same 0x20-row grammar
   on the scene message object `+0x408/+0x428/+0x430`). **Zone ends at
   `FUN_142ef4930`.**

7. `0x142ef5270`–`0x142efb550` (chunk 2224, 37 entries) — **the Shmem class,
   process-block protocol, service launch, MutexLock.** `FUN_142ef5270`–
   `FUN_142ef6b50` are the remaining outbound setters (keyboard, mouse-wheel,
   mouse-move, add-shared-texture, user-close). `FUN_142ef7130`/`7290` shmem
   object dtor; `FUN_142ef7330` the **process-block writer** (lock
   `FUN_142efbf80`, read `FUN_142ef83d0`, append message + `\\0\\0`-pair scan
   `FUN_142efb250` write `FUN_142ef85b0`, unlock — "failed to lock shmem mutex |
   '%d'" / "failed to read target process block for pid: '%d'" / "failed to
   write to target process block for pid: '%d'" all "BNL_Scene");
   `FUN_142ef7550` the shmem **mutex-attribute rebinder** ("Failed to bind
   message shared memory file '%s' | Error: '%s'"); `FUN_142ef7800` the shmem
   object ctor (0xb8 B, `"<uid>_<scene>"` names); `FUN_142ef7910` the
   **process-block reader** (same lock/read/unlock cycle, `||`-separated message
   queue, "failed to unlock shmem mutex | '%d'"); `FUN_142ef7c20` the
   **shmem opener** (`"<name>_mutex"`/`"<name>_msg.shmem"` names from
   `s__mutex_143b78260`/`s__msg_shmem_143b78268`, SDDL mutex, initial
   process-block write); `FUN_142ef83d0`/`85b0` read/write ("failed to fetch
   process block size/data from shmem: %s", "failed to write process block to
   shmem | '%s'" — "Shmem" log tag); `FUN_142ef8680` the **header-map
   insert** (rb-tree); `FUN_142ef8790` the quoted-arg escaper; **`FUN_142ef8910`
   the service command-line builder**: `--client=<pid>`, `--width=`, `--height=`,
   `--cachepath=`, `--blizzarderrorpath=`, `--crashreportpath=`, `--nocrashreport`,
   `--nocrashdialog`, `--crashme`, `--disablesandbox`, `--usesharedtexture`,
   `--gpuluid=<guid>` — the scene service is launched as a full
   **CefClient-shaped helper** (evidence: the CEF/Chromium `--crashme` /
   `--disablesandbox` flags); `FUN_142ef8f60` the **watchdog probe**
   (`OpenProcess(0x100000)`, `WaitForSingleObject`, exit 0/0x102 OK,
   "unexpected error code from OpenProcess()/WaitForSingleObject() on process
   %d"); `FUN_142ef9130` the service arg serializer; `FUN_142ef95b0` the
   `%LOCALAPPDATA%\\Battle.net\\Scene` directory builder
   (`SHGetFolderPathW` `0x1c`, "failed to get local application data folder,
   HRESULT %d"); **`FUN_142ef9840` = `CreateProcessW`** ("failed to launch
   process. | Error: '%d'"); `FUN_142ef9a20` = **`OpenProcess(1)` +
   `TerminateProcess`** kill ("failed to terminate process '%d'.");
   `FUN_142ef9d80` the directory creator (`_wmkdir` retry with 1 s sleep,
   "Failed to create directory '%s'. | Error: %d (%s)"); `FUN_142efa3b0` the
   **stale-shmem cleanup** (`<scene>_`-prefixed pid scan, `FUN_142ef8f60` kill);
   `FUN_142efa7a0` the **shmem file binder** — the 1,790-B core: drive-type
   check ("bad drive type %d for shmem file '%s'", "Shmem" tag), 779-char path
   limit, `<name>_lock` lock file, `CreateFileMappingA`/`MapViewOfFile`
   (`0xf001f`), 10× 100 ms open retry; `FUN_142efaea0` the lock-file opener
   (up to 5× SDDL+`ConvertStringSecurityDescriptorToSecurityDescriptorW`,
   10× open retry, `ERROR_ALREADY_EXISTS` 0xb7 / `ERROR_ACCESS_DENIED` 5
   recovery); `FUN_142efb250` the lock-file reader ("|bind=error" + errno
   pairs); `FUN_142efb4b0` the **MutexLock ctor** (SDDL
   `"D:(A;;GA;;;WD)(A;;GA;;;AN)"`, `CreateMutexW`, 5 attempts —
   "MutexLock" tag); `FUN_142efb550` the mutex-name builder (`"Global\\\\"`
   prefix `DAT_143618d18`). **Zone ends at `FUN_142efb550`.**

8. `0x142efbc00`–`0x142f006e1` (chunk 2225, 129 entries) — **MutexLock runtime +
   shmem process-block allocator + the CRT memory/EH kernel.** `FUN_142efbc00`
   the recursive lock (`WaitForSingleObject`, "mutex abandoned" 0x80);
   `FUN_142efbcb0`; `FUN_142efbe10`/`be50`/`bec0` unlock pair; `FUN_142efc0d0`
   the shmem object binder ("inconsistent shmem configuration",
   `FUN_142efd400` version-1 common block
   `{version=1, common_size, proc_data_offset, seq}`); `FUN_142efc3a0` the
   **pid-block scanner** ("process block for PID %d too large (%d bytes)" /
   "… extends %d bytes beyond end of shmem file"); `FUN_142efc5c0` the
   process-block reader ("shmem file not bound"); `FUN_142efc7f0` the
   format-version validator ("truncated shared memory file '%s'", "…too large
   (%d bytes)", "invalid common block size %d", "invalid process data offset
   %d", "unsupprted format version for shmem file '%s'" — note the in-binary
   typo); **`FUN_142efcbe0` (2,070 B, the pid-block allocator/insert/remove/
   resize** with sequence-number check `+0x10` and interlocked increment,
   "multiple process blocks for PID %d", "not enough space to allocate
   process block", "process block too large", "sequence number changed during
   process block update" retry); the FileIO helpers (`_wmkdir` retry
   `FUN_142efd730`, READ_ONLY strip `FUN_142efdb90`, the CRT-named
   `common_find_first_wide`/`common_find_next_wide`/`convert_file_time_to_
   time_t` — "Library Function - Visual Studio 2017/2019"); then the CRT core:
   `_guard_dispatch_icall` ×2, `FUN_142efe2b0` **= memcpy (THE RANGE MAX,
   21,878 B text, 4,317 callers** — 0x20-lane SSE/0x100-lane AVX/AVX-512
   `vmovntdq` kernels + reverse copy + the `IMAGE_DOS_HEADER`-relative
   jumptable); `FUN_142efe950` **memset** (1,519 callers, same kernel
   grammar); `memcmp`/`memchr` (the SSE2 mask-bit extractors); the
   `_ctrlfp` filter; the EH4 `FrameHandler4` funclets
   (`FUN_142f00174`–`FUN_142f00517`: `_FindAndUnlinkFrame`,
   `ExFilterRethrowFH4`, the `0x19930520/21/22` EH magic check).
   **Zone ends at `FUN_142f006e1`.**

9. `0x142f006f8`–`0x142f28bf0` (chunk 2226, 324 entries) — **the EH unwind
   funclet band + the atexit static-teardown registrar belt.** `0x142f006f8`–
   `0x142f01530`: the `Unwind@` EH4 funclets (the compiler-generated unwind
   helpers for every enclosing try of the binary — vtable dtor calls,
   `tls_callback_0` invokes, heap-restore pairs, `_eh_vector_destructor_
   iterator` for array members; one leaks the Oodle build path
   `"v:\\devel\\projects\\oodle2\\core\\oodlejob.h"` line 0x65
   (`oo2::OodleJob::~OodleJob`), another the Wwise Dolby path
   `"D:\\DEV\\Prometheus\\3rdPartyArchive\\Audiokinetic\\Wwise2022\\SDK\\
   plugins\\DolbyAtmosPlugin_v114\\src\\SoundEnginePlugin\\DolbyWwiseFX.cpp"`
   — the project's internal name is **Prometheus**). Then the 311-B static-dtor
   army: `FUN_142f01970`–`FUN_142f28bf0` — each sets a vtable sentinel
   (`&PTR_FUN_142f83a70` or `&PTR_FUN_143288220` or `&PTR_FUN_143288d80`
   around `FUN_14055db40`/`FUN_141bdc430`/`FUN_141bdc3c0`/`FUN_141bddc10`/
   `FUN_141c22b70`/`FUN_1408fafb0` dtor triplets over the
   `0x1439xxxx`/`0x143bxxxx`/`0x1441axxxx`/`0x1442xxxx` BSS statics) —
   the teardown half of the same registrar machine whose ctor half filled
   passes 1–136; intermixed are the sentinel-format dtors
   (`PTR_PTR_… = &PTR_FUN_142fbeff0`, `= 0xffffffffffffffff`) and the
   arena-object dtors (`FUN_142f27d50`/`FUN_142f27d80`/`FUN_142f27e70`).
   **Zone ends at `FUN_142f28bf0`.**

10. `0x142f28d10`–`0x142f2c360` (chunk 2227, 62 entries) — **the final
    static-teardown tail.** More 83/115/145-B static dtors over
    `0x1441a…`/`0x1441b…`/`0x1441d…`/`0x1441e…`/`0x1441f…`/`0x14429…`/`
    `0x1442a…`/`0x1442f3xxx` BSS; the notable ones: `FUN_142f2bff0` — the
    Enlighten `GeoVariant` heap assert (leaking the **third build path**:
    `"c:\\dev2\\3rdpartyarchive\\enlighten\\enlightensdk-3.10.r.0_blizzard\\
    src\\enlightenapi\\libsrc\\geocore\\geovariant.cpp"` line 0xd2
    `"m_Data.HeapData"` — the same Enlighten build the solve-core tier of
    passes 247–251 belongs to); `FUN_142f2c0c0`/`FUN_142f2c160` — the
    string-intern-table and map-table teardowns (10-row + linked-list
    walks); `FUN_142f2b590` = `fflush`+`fclose` pair (the log-file globals);
    `FUN_142f2bac0`/`bc20`/`bca0` — the Wwise `func_0x000142877700` static
    releases. **`FUN_142f2c360` (83 B) is the last function of the entire
    corpus** — a static dtor releasing `0x1442f3608`. `.text` ends here:
    `0x142f2c360 + 83 = 0x142f2c3b3`, and the measure's range end is
    `0x142f2c360`. **The corpus read is COMPLETE: 2,228/2,228 chunks,
    119,757/119,757 functions.**

## The identification (evidence)

**1. The `0x142ec`–`0x142ef` band is the complete BNL_Browser/BNL_Scene
out-of-process browser tier (evidence: strings).** 275 identified the client
half; this pass completes both halves and the protocol. The tier's own tags are
`"BNL_Browser"` (client ↔ browser service) and `"BNL_Scene"` (client ↔ scene
service), plus `"Shmem"`/`"MutexLock"`/`"FileIO"` for the IPC layer. The
architecture, fully mapped: the game hosts a `0xc98`-B browser-client object
(275) whose every async method posts a `{fn, ctx, dtor}` closure through the
task queue `FUN_142ec3bc0` (mutex `+0xc50/+0xc58`); the functors marshal to
0x20-stride typed rows; `FUN_142e68560` sends. Inbound, `FUN_142ed1be0`
(browser) / `FUN_142eebe50` (scene) parse the JSON, read `"type"`, and dispatch
to one-handler-per-id (browser service ids 0–0x1a + client 0x1b–0x31; scene
service 0–0xd + client 0xe–0x1e). The scene service is a **separate
BlizzardBrowser.exe process** (275's `FUN_142ec7800` resolver + this pass's
`CreateProcessW` `FUN_142ef9840`), launched with
`--client=<pid> --width=… --height=… --cachepath=… --blizzarderrorpath=…
--crashreportpath=… [--nocrashreport] [--nocrashdialog] [--crashme]
[--disablesandbox] [--usesharedtexture] --gpuluid=<guid>`; the client-side
lifecycle state machine (`+0x6b8`) supervises it with a 5–20 s exponential-
backoff watchdog and a 6-error shmem circuit breaker; the frame data comes
back through named shared memory (`"<uid>_<scene>_msg.shmem"`,
`"<scene>_asset.shmem"`, `"_bfr.shmem"`) guarded by SDDL
`"D:(A;;GA;;;WD)(A;;GA;;;AN)"` mutexes, with the pid-keyed process-block
allocator (`FUN_142efcbe0`) providing the message mailbox. The
`--crashme`/`--disablesandbox`/`--usesharedtexture`/`--gpuluid` flag set is
the CEF/Chromium CefClient flag grammar (inference on the library identity;
evidence on the flag semantics) — this tier is the client harness around the
same Chromium-derived `BlizzardBrowser` helper that ships with the Battle.net
app.

**2. The JSON grammar of the protocol is fully machine-checked.** Every
message is a `{"type": <int>, ...}` object; every typed row uses the same
0x20-stride `{len|tag, ptr|inline}` layout with the 14-char SSO threshold
(short-string tag `0x1c05`/`0xc05`, string tag `0x4050…`, bool `+9`, int
`0xb6/0x1f6/0x1d6/0x116/0x196`, double `0x216/0x960`). The 47 browser
message ids + 32 scene message ids, every field name (`"user_agent"`,
`"start_url"`, `"cache_path"`, `"callback_id"`, `"keep_selection"`,
`"character_bounds"`, `"anchor_rect"`, `"focus_rect"`, …) and every error
string ("Received … with missing fields.", "[On*] callback not assigned.",
"Received invalid … type. | Type: '%d'") were read in the bodies above —
this is the complete wire protocol of the tier, ids and field names exact.

**3. The holes are IAT stub tables, and the tier proves it (evidence:
`pdata_gaps.py` + the `_DAT_142f2dxxx` call pattern).** Every Win32 call in
this tier goes through a `_DAT_142f2d…` slot (`MultiByteToWideChar`,
`CreateFileW/A`, `CreateFileMappingA`, `MapViewOfFile`, `OpenProcess`,
`WaitForSingleObject`, `TerminateProcess`, `SHGetFolderPathW`,
`ConvertStringSecurityDescriptorToSecurityDescriptorW`, `fflush`…), i.e. the
`0x142f2d…` band is the IAT the `0x142f0…`–`0x142f2b…` holes' stub rows jump
through. The three largest holes were each verified by `pdata_gaps.py` as
"stub table (>=8 ret in 512 B + int3 padding)", consistent with
`jmp [IAT]` rows. No hole is unread code.

**4. The final band is the binary's teardown half (evidence: the
`atexit`-registered dtor shapes).** The ~380 three-line dtors are the
`_onexit`/atexit registrations made by the same magic-static machinery that
built the registry in passes 1–136 — each one nulls a vtable sentinel over a
BSS static and calls the same three dtor helpers (`FUN_14055db40`,
`FUN_141bdc430`, `FUN_141bdc3c0`) the whole read has used as class dtors.
Their address order mirrors the BSS order of the statics they release
(`0x1439…` schema/enum pages → `0x143b…` app/service pages → `0x1441a…`
runtime pages → `0x1442f3xxx`), so the teardown belt is a reverse-indexed
map of the entire static-object layer. Three build paths leak through the
assert strings: Oodle (`v:\devel\projects\oodle2\…`), Wwise Dolby Atmos
(`D:\DEV\Prometheus\…\DolbyWwiseFX.cpp`), Enlighten
(`c:\dev2\3rdpartyarchive\enlighten\enlightensdk-3.10.r.0_blizzard\…`) —
the internal project name is **Prometheus**.

## What closed / opened

- **CLOSED (this range): T-NEW-275a — the BNL_Browser client tier whole**
  (passes 275–276, belt `0x142ec3ba0`–`0x142ee6260`): the marshalling belt,
  the functors/dispatchers/queue drain, the message handler, the outbound
  setters, the quad-list sink, the callback catalogue — every address 275
  named as ahead-of-cursor has been read at its predicted place.
- **CLOSED (this range): T-NEW-275c — the BNL_Scene/BlizzardBrowser service
  tier whole** (passes 275–276, belt `0x142ee62d0`–`0x142efb550`): the scene
  client object, the 32-callback table, the state machine, the launch/kill/
  watchdog band, the frame/asset shmem, both message handlers, the
  Shmem/MutexLock kernel. T-NEW-273a is hereby fully resolved: the tier is
  the client + supervisor of the out-of-process Battle.net-scene browser
  service; the in-process HTML engine 273 predicted is definitively absent.
- **CLOSED (this range): T-NEW-275b — the UCRT #2 extent**: the second CRT
  belt runs from `0x142ebcb00` (275) through the `find`/`time`/IO helpers
  (`0x142efdd4c`–`0x142efdfbc`), the memcpy/memset/memcmp/memchr kernels
  (`0x142efe2b0`/`0x142efe950`/`0x142efecf0`/`0x142efedd0`), the EH4 core
  (`0x142f00174`–`0x142f01530`) into the unwind funclets — i.e. the CRT tail
  is contiguous with the EH machinery to the end of `.text`.
- **CLOSED (whole-project): the systematic read itself.** 2,228/2,228
  chunks; 119,757/119,757 functions; `.text` `0x140001000`–`0x142f2c360`
  fully consumed. The behind-cursor threads that remained open
  (T-NEW-269a `_DAT_144188200` singleton, T-231 FT cache/base tail, the S3
  builders, the Contentful response side, the EEDC consumer runtime) are
  **not** unread text — they live in BSS/rdata and in functions already read
  in earlier passes; what was missing was only their consumer wiring, and
  this pass read the last of it (the `_DAT_144188200` `vt+0x40` free-slot
  protocol is read here in every static dtor). They close as
  data-side threads, resolvable by `dumpva.py`, not by further reading.

## Threading into the existing map

- In-belt re-sights (BNL tier): `FUN_142ec3bc0` (the task-queue push, 275's
  46-caller belt), `FUN_142ec4b20`/`FUN_142ec4c30` (the tagged-union
  value/dtor pair, 275), `FUN_142ec4bc0` (the `_DAT_144188200`-vtable dtor —
  the T-NEW-269a singleton's table, now read as the free-protocol user),
  `FUN_142ec9600` (shutdown, 275), `FUN_142eca240` (the ready gate, 275),
  `FUN_14248aa40`/`FUN_14248ad50`/`FUN_14248b010`/`FUN_14248aed0`/
  `func_0x00014248b130` (the `{fmt}` log family, pass 222), the
  `0x142ee47xx`/`0x142ee4090` variant setters (275's tagged-union halves),
  `FUN_142ee44f0` (the quad-builder sink 275 named), `func_0x000142ee5220`
  (the launch path 275 named — now read as the service-launch argument
  marshalling into `FUN_142ee75b0`/`FUN_142ee7800`).
- Cross-belt re-sights: `FUN_1426c3d40` ×231 (the /GS epilogue), `FUN_140bf9510`
  ×432 + `FUN_14055db40` ×294 (the atexit sentinel pair), `FUN_14053b270` ×93 /
  `FUN_140593b20` (the string assign/move pair), `FUN_1405bc450`/`FUN_1405bfaf0`
  (the row copy helpers), `func_0x000141bb6660`/`func_0x000141b328e0`
  (allocator/free), `func_0x000141b1ab00` (the 0x38-B shmem arena ctor — first
  sighted in the QR tier), `FUN_142694c20`/`c50` (mutex pair),
  `FUN_14064ed50`/`FUN_1408f4810`/`FUN_14236f4c0` (rb-tree insert/find —
  the row-container tier's own machinery), `FUN_142e66f00` ×144 (the 0x20-row
  grow-realloc — the message-tier arena), `FUN_142e62a70` (the JSON parser —
  273's rapidjson tier), `FUN_142efe2b0`/`FUN_142efe950` (memcpy/memset, the
  CRT), `func_0x000142877700` (the Wwise static release), `FUN_142b17d60`
  (the Enlighten assert reporter), `FUN_142e68560`/`FUN_142e683d0`/
  `FUN_142e67fd0`/`FUN_142e647e0`/`FUN_142e61e80` (the message-object row
  setters — 273's zstd-adjacent belt reused as the IPC serializer grammar).
- New BSS/rdata bands: the shmem/mutex name strings
  `s__mutex_143b78260`/`s__msg_shmem_143b78268`/`s_scene__143b78278`
  (`"\\mutex"`/`"_msg.shmem"`/`"_scene"`), the mutex-prefix
  `DAT_143618d18` (`"Global\\\\"`), the command-line flags
  `s_client_143460894`…`s_gpuluid_143618900` (`"--client/width/height/
  cachepath/blizzarderrorpath/crashreportpath/nocrashreport/nocrashdialog/
  crashme/disablesandbox/usesharedtexture/gpuluid"`), the SDDL string,
  the `"_lock"`/`"_bfr.shmem"`/`"_asset.shmem"` suffixes, the
  `0x143617xxx`–`0x143618xxx` scene string page, the
  `0x1439b…`–`0x1442f3…` teardown-sentinel BSS band (the reverse index of
  every static object in the binary), and the `0x142f2d…` IAT slot table the
  whole tier calls through.

## Open threads

- **None by reading.** The corpus is fully consumed. The remaining data-side
  threads close by inspection, not by reading:
  - T-NEW-269a (`_DAT_144188200` singleton): its role is now read — it is
    the shared sentinel/allocator vtable (`vt+0x40` = the guarded free) that
    every static dtor in zones 9–10 calls. Cheapest next query:
    `dumpva.py 0x144188200 0x40` to dump its table.
  - T-231 (FT cache/base tail): FreeType's base slot band was fully read in
    passes 229–232; nothing further is in `.text`. Cheapest next query:
    `crossref.py 1428` if a consumer is wanted.
  - The S3 builders / Contentful response side / EEDC consumer runtime:
    their in-image data pages (`0x143a2…`, `0x143c0…`) can be walked with
    `dumpva.py`, but all their code has been read.
- The three build paths (Oodle/Wwise/Enlighten) confirm the third-party belts
  were read from the same binary the vendor trees produced; no further
  verification is possible from `.text` alone.

## Notes

- The gap report: **59.5% fill, 26 >1-KiB gaps = 122,376 B, all in the
  `0x142f0…`–`0x142f2b…` stub band**; 17 reclassified offcut by the
  `--offcuts` sweep, 9 remain holes of the same stub-table shape; the three
  largest verified by `pdata_gaps.py` as "stub table (>=8 ret in 512 B +
  int3 padding)". This is the expected end-of-image geometry: after the last
  real function (`FUN_142f01530`) the image is IAT stubs + the atexit dtor
  island blocks. The 27 overlaps are vtable-thunk/table aliasing as in 275.
- strscan blind (0 pages), vt census 0 bands, fam blind; 0 reg-class
  functions, 0 registrations for the 16th consecutive pass; 852/852 `other`.
- No hand-derived numbers: the headline block is the quoted `pass_index.py`
  output (digest `dd0eeceee9db6d15`); per-chunk line and entry counts are
  `wc -l` / measure-zone cross-checks; the hole/offcut/pdata verdicts are
  the quoted script outputs; the memcpy/memset identification is from the
  corpus's own "Library Function" headers plus the AVX-512 lane structure.
- Every one of the 852 entries was read in full (41,405 chunk lines —
  4,925 + 3,910 + 4,135 + 4,112 + 4,658 + 4,116 + 4,305 + 4,496 + 5,357 +
  1,391 for chunks 2218–2227, i.e. 4925+3910+4135+4112+4658+4116+4305+4496
  = 34,657 for 2218–2225 plus 5,357+1,391 = 6,748 for 2226–2227 = the full
  41,405); the ten-zone map above carries an address for every boundary; the
  per-function detail is drawn from lines read in the chunks, not from
  measure summaries.
- **MILESTONE — the read closes**: this is the final pass of the project.
  `state.json.next_chunk` becomes 2228 = the chunk count; every subsequent
  number in `CODE_MAP.md` is now terminal. `docs/bnl-browser-tier.md` is
  added for the tier, and the read-closure synthesis goes to `SYNTHESIS.md`.
"""

open('/home/z/my-project/overwatch-research/ranges/0x142ec9700-0x142f2c360.md', 'w').write(record)
print("record written:", len(record), "chars")
