#!/usr/bin/env python3
"""group_16 entities part A: the zlib core + the embedded SQLite belt whole.

Records covered: passes 213-219 (the SQLite stratum 0x14252b230-0x142620146,
plus the 213 head zone: the AIO wrapper + the zlib stream-import band).
Kinds follow the docs/sqlite-belt.md naming where the records name tiers.
"""
from g16_common import entity, continue_with, occ, chunks


def build_a():
    # 1. AIO async-IO wrapper band (pass 213 zone 1 head, pre-zlib)
    entity(
        'AIO async-IO thread/request backend (pass 213 zone 1, "AIO Thread")',
        'component',
        ['the async-IO (AIO) wrapper + the zlib stream-import band head (pass 213 zone 1)',
         'the Win32 completion-port async-IO backend of the runtime belt'],
        'The async-IO backend that opens pass 213: the handle close/move pair over the CloseHandle IAT slot, the AIO completion dispatch (the +0x32 state byte: 0 = set the +0x33 done flag, 1 = call the +0x20 callback, 3 = close the +0x48 handle first), the two 3-DWORD-overlap ReadFile/WriteFile completions with the 0x3e5 ERROR_IO_PENDING filter, the async read wait FUN_142522380 (17 callers, 0x31 flag bits 0/1/4/0x10, the CancelIo sync fallback), the 6-case share/access open ladder FUN_1425226c0 (the shared-memory view opener using param_1+0x10 as the name), the 0x60-B request rows {+0x31 flags, +0x34 len, +0x20 IO callback, +0x18/+0x1c 64-bit offset}, the 8-state create FUN_142522b90, the AIO thread body FUN_142522fc0 (the "AIO Thread" name, the 16-entry GetQueuedCompletionStatus port, the 1/2 completion kinds, the 0x102 WAIT_TIMEOUT loop, the +0x30 shutdown flag), and the close-and-join FUN_142523150.',
        'evidence', '0x142521c70', '0x142523350', 213,
        'Engine and runtime below the UI',
        [occ(213, '0x142521c70–0x142523350',
             'Zone 1 head: "the async-IO (AIO) wrapper + the zlib stream-import band + the inflate core"; FUN_142521c70/ca0 the handle close/move pair over _DAT_142f2d5f0 (the Win32 CloseHandle IAT slot); FUN_142521cf0 the AIO completion dispatch; FUN_142521d70/df0 the two 3-DWORD-overlap ReadFile/WriteFile completions (the 0x3e5 ERROR_IO_PENDING filter); FUN_142522380 the async read wait (17 callers); FUN_1425226c0 the 6-case open (the shared-memory view opener); FUN_142522fc0 the AIO thread body (the "AIO Thread" name, the 16-entry GetQueuedCompletionStatus port at _DAT_142f2d5d8); FUN_142523150 the close-and-join; FUN_142523350 the 7-entry success-string table.')])

    # 2. zlib 1.2.x core (inflate + deflate + Adler/CRC) — the 213 read
    entity(
        'zlib 1.2.x core (inflate + deflate + Adler-32/CRC-32)',
        'library',
        ['the zlib 1.2.x core (inflate + deflate + Adler-32/CRC-32) (pass 213)',
         'the 0x14252xxxx zlib-import band + the 0x142526xxx deflate family (T-212)'],
        'The client\'s own zlib 1.2.x instance, read whole in pass 213 zone 1-2: inflate FUN_1425233d0 (47,441 B, the range max; the 32-case state machine over the 0x3f34..0x3f52 inflate states, the verbatim zlib error strings, the 0x8b1f gzip-magic check, the 0xfff1 Adler base, the window-size tables DAT_143475650/143475e50, the code-length order table UNK_143475ed0); the init FUN_142524d90 (the \'1\'+0x58 version gate, the 0x1bf0 z_stream alloc, the 0x8000 wsize default); deflate_stored/fast/slow FUN_142525150/1425255f0/142525ac0; deflate FUN_142526010 (18,260 B, the 0x100400400011001 state bitmask, the flush ladder 0x0..0x5, the strategy dispatch PTR_FUN_143476168); deflateInit2 FUN_142526d40 (the 0x1718 internal-state alloc, the 4-array lit/dist/hash alloc); inflate_fast FUN_142528cc0; the tree builders FUN_142528700/142529890 + pqdownheap; Adler-32 FUN_142527e80 (MOD 65521, NMAX 5552, the 0x79baa6bb6398b6f7 reciprocal); CRC-32 FUN_142528260 (slicing-by-4, the 5-table set 0x143476200..143477200); deflateBound FUN_142526a90. This is the same zlib the 197 \'ZlibChunks\' streaming decompressor and the 211 BLTE \'Z\' codec drive.',
        'evidence', '0x1425233d0', '0x14252a8e0', 213,
        'Resource-content streaming tier (TACT/CASC/HTTP/hotfix four-backend mount)',
        [occ(213, '0x1425233d0–0x14252a8e0',
             'Zone 1-2: "the zlib core whole (evidence)": inflate FUN_1425233d0 (range max, 47,441 B, the 32-state 0x3f34..0x3f52 machine with the verbatim error strings), deflate FUN_142526010 (18,260 B, the 0x100400400011001 state mask), the strategy dispatch PTR_FUN_143476168 (stored/fast/slow/rle/huff), the tree builder FUN_142529890 + pqdownheap, inflate_fast FUN_142528cc0, Adler-32 FUN_142527e80 (MOD 65521, NMAX 5552) and CRC-32 FUN_142528260 (slicing-by-4, 5 tables 0x143476200..143477200), deflateBound FUN_142526a90. "This is the same zlib the 197 ZlibChunks streaming decompressor and the 211 BLTE Z codec drive; the 198/211 inferences stand confirmed."',
             ),
         ],
    )

    # 3. SQLite amalgamation (the umbrella library)
    entity(
        'Embedded SQLite 3.45.2 amalgamation ("alt1" build)',
        'library',
        ['SQLite IDENTIFIED @0x14252b230–0x14254daf0+ (pass 213)',
         'the embedded SQLite belt 0x14252b230–0x142620146 whole (passes 213-219, T-213 closed)'],
        'The client\'s embedded database engine: the SQLite amalgamation ("alt1" build tag on every error string, the SQLITE_SOURCE_ID salt "4d8adfb30e03f9cf27f800a2c1ba3c48fb4ca1b08b0f5ed59a4d5ecbf45ealt1"), identified at pass 213 by the "SQLite format 3\\0" header magic at 0x14347a820 (dumped from the image), the BINARY/NOCASE/RTRIM collations, the "etilqs_" temp prefix, the os_win.c line-number error formats, the 0x1e212 version constant (the record\'s 3.45.2 gloss; docs/sqlite-belt.md notes the gloss is arithmetically broken and the identity rests on the strings and keyword count), and the VS2017/VS2019 library matches. The belt runs 0x14252b230-0x142620146 across passes 213-219 (T-213 CLOSED); the read is whole but the client-side consumer question closed negative (no client-side .db open / CREATE VIRTUAL TABLE ever sighted; the sole sqlite3_open caller is the in-belt open-16 wrapper).',
        'evidence', '0x14252b230', '0x142620146', 213,
        'Resource-content streaming tier (TACT/CASC/HTTP/hotfix four-backend mount)',
        [occ(213, '0x14252b230–0x14254daf0',
             'Zone 2: FUN_14252b230 = sqlite3_open whole (the 0x310-B connection object, the BINARY/NOCASE/RTRIM collation installs, the ":memory:" special path, the URI parser FUN_14252c5a0, the "misuse" states, the "unable to close due to unfinalized statements or unfinished backups"). Reading-state notes: "SQLite IDENTIFIED @0x14252b230-0x14254daf0+ (open)": the "4d8adfb30e03f9cf...f45ealt1" amalgamation tag on every error string (27 occurrences across 1762-1768), the "SQLite format 3\\0" header magic at 0x14347a820 (evidence), the 0x1e212 = 304502 → SQLite 3.45.2 version constant, and the read half (main.c/util.c/os_win.c/mem1.c/pager.c/btree.c) now mapped.'),
         occ(214, '0x14254dc70–0x14257afd0',
             'Reading-state notes: "the write/compiler half is now the compiler belt" — the pass resolves into btree.c write half + the whole pcache1/mutex/status/util tier + tokenize.c whole + the build.c/delete.c DDL tier + bitvec.c whole + expr.c whole + json.c (the JSON1 extension) whole + the select.c compiler opening. "The SQLite belt timeline (evidence): 213 opens @0x14252b230 (read half), 214 the write/compiler half".'),
         occ(215, '0x14257bc50–0x1425a4eb0',
             'Reading-state notes: "the SQLite belt advances: btree/tokenizer/build/expr/func/json (213-214) → select/VDBE/pragma/vtab/fts3/rtree/geopoly/fts5-open (this pass)". The PRAGMA dispatcher FUN_142581c30 is the range max (84,073 B).'),
         occ(216, '0x1425a5210–0x1425ca310',
             'Reading-state notes: "the FTS5 core belt 0x1425a1f80-0x1425ca310 is fully read end-to-end" (the 215-opened fts5 head closed). "The SQLite belt timeline (evidence): 213 opens... 216 the FTS5 core whole".'),
         occ(217, '0x1425ca420–0x1425f7c10',
             'Reading-state notes: the VDBE interpreter FUN_1425cc1d0 (162,283 B, "the biggest single body of the whole SQLite belt") read whole with every opcode arm; the lemon parser reduce engine FUN_1425e5d50 (58,999 B, 344 rules), the WAL subsystem, the WHERE planner pair, the ALTER TABLE belt whole. The 215/216 "ALTER TABLE pair FUN_1425e5d50" mislabel corrected: it is the lemon parser reduce engine.'),
         occ(218, '0x1425f7d60–0x14261f290',
             'Reading-state notes: "T-213 remainder part 5 LARGELY RESOLVED": the walker bodies read (correction: no FUN_1425f82c0 exists; family = 82d0/8340/8420/8550/86b0), the WHERE codegen/analysis halves whole (FUN_142619df0 = sqlite3WhereCodeOneLoopStart, 61,194 B the range max), plus window.c, date.c, rowset.c, vdbesort.c, fts3_write.c, fts3_aux/expr/tokenizers, vacuum.c, upsert.c.'),
         occ(219, '0x14261f3a0–0x142646a00',
             'Reading-state notes: "T-213 CLOSED: the SQLite belt whole runs 0x14252b230-0x142620146 (passes 213-219)". The 218 "sqlite3_complete/API tail" closes NEGATIVE-cheap: "no separate complete.c body exists in the image (the client\'s amalgamation linked only what it calls)".')],
    )

    # 4. os_win VFS tier
    entity(
        'SQLite os_win VFS + win32 syscall table (89-row GetProcAddress loader)',
        'component',
        ['the os_win VFS tier whole (pass 213 zone 4)',
         'the SQLite Windows VFS (the win32-function-pointer table, the lock ladder, the SHM region map)'],
        'The SQLite Windows file layer read whole at pass 213 zone 4: the winFullPathname (the \\\\?\\//?/ long-path prefix, the 0xfde9 CP_UTF8 wide-convert), the 89-row win32 api table PTR_s_AreFileApisANSI_143ab0190 (the dynamic GetProcAddress loader for the "win32" syscall abstraction), the close/read/write/truncate/sync/size pair with their "win*" error lines, the lock ladder FUN_1425354b0 (the 1/2/4 PENDING/RESERVED/EXCLUSIVE lock levels, the 0x3e5-based retry, the 0x6 → 0xf0a SQLITE_IOERR_LOCK map), the 0x14-case winControl (the persistent/wal/snapshot knobs, the mmap-size, the handle fetch), the winOpen (the "exclusive"/"readonly" URI flags, the GENERIC_* maps), the shm tier (the shmMap 4/6-KiB region map, the WINSHM struct, the 1<<n bit masks), the current-time-64 wrapper (the 0xb5310d9cba00 = the 2440587.5-day Julian epoch constant), the winGetTempname ("etilqs_" prefix — "sqlite" reversed — the 62-char template), the zero-deadlock retry loop, the os_win error reporter FUN_142537d30 ("os_win.c:%d: (%lu) %s(%s) - %s") and the mmap path.',
        'evidence', '0x142534480', '0x1425386c0', 213,
        'Embedded SQLite 3.45.2 amalgamation ("alt1" build)',
        [occ(213, '0x142534480–0x1425386c0',
             'Zone 4: "the os_win VFS tier whole. Read fully." — FUN_142534480 the winFullPathname; FUN_142534c30/4d00/4d60 the win32 api table (the 0x59 = 89 rows PTR_s_AreFileApisANSI_143ab0190, the dynamic GetProcAddress loader); FUN_142534e50 the close retry; FUN_142534f00 the read (the "delayed %dms for lock/sharing conflict at line %d" log, the 0x804000018000001 6-error retry mask); FUN_1425354b0 the lock ladder; FUN_1425359e0 the 0x14-case winControl; FUN_142535db0 the winOpen; FUN_1425364a0 the shmMap (the WINSHM struct, the 0x150a = SQLITE_IOERR_SHMOPEN); FUN_142536c30 the random XOR mix (the 32-byte seed); FUN_142536f90 the current-time (the 0xb5310d9cba00 Julian epoch); FUN_1425374b0 the winGetTempname (the "etilqs_" prefix); FUN_142537d30 the os_win error reporter ("os_win.c:%d: (%lu) %s(%s) - %s").')])

    # 5. SQLite main API layer + config
    entity(
        'SQLite main API layer (open/config/status/prepare/exec/step/finish)',
        'component',
        ['the SQLite main API layer (pass 213 zone 3)',
         'sqlite3_config/db_config/lib_status master + the prepare/step/finalize/exec chain'],
        'The SQLite public API surface read at pass 213 zone 3: the corruption reporter FUN_14252bda0 (x64 callers, the "database corruption" line-number format carrying the alt1 amalgamation tag on every error string), the user-function register (create_function, the UTF16LE/ANY recursion), the URI parser FUN_14252c5a0 whole (the file: prefix, the %xx hex decode, the vfs=/cache= keys, the "no such vfs: %s" errors), the config master FUN_14252d1b0 (the 0x1d-case sqlite3_config switch: 1/2/3 the threading modes, 4/5 the malloc table, 9 the 64-KiB heap cap, 10 the mutex methods, 0x12 the page-cache table, 0x16 the heap/soft limits, 0x19 the worker-threads), the initialize master FUN_14252e560 (the mutex + pcache inits, the OS-layer init), the 0x21-case lib_status/options switch (the 0x16 = VERSION_NUMBER 0x1e212), the schema load master FUN_14252fe30 (the sqlite_temp_master/sqlite_master duality, the CREATE TABLE x(...) shadow schema, the "attached databases must use the same text encoding" check), the prepare core FUN_142530b20 (the 1,005-B stack frame), the step master FUN_1425316a0 (the 0x11 SQLITE_SCHEMA re-prepares, the 100/101 ROW/DONE ladders, the VDBE exec forward), the bind core, the column getters, the finalize FUN_142532e50, the exec master FUN_142533580, and the malloc-status family (the lookaside push/pop, the sqlite3_malloc/free core FUN_14253b910 x365 callers corpus-wide).',
        'evidence', '0x14252bda0', '0x1425341a0', 213,
        'Embedded SQLite 3.45.2 amalgamation ("alt1" build)',
        [occ(213, '0x14252bd50–0x1425341a0',
             'Zone 3: "the SQLite main API layer. Read fully." — the corruption reporter FUN_14252bda0 (x64 callers), the config master FUN_14252d1b0 (the 0x1d-case switch), the initialize master FUN_14252e560, the 0x21-case lib_status switch (the 0x16 = VERSION_NUMBER 0x1e212 = SQLite 3.45.2), the schema load master FUN_14252fe30, the prepare core FUN_142530b20 (1,005-B stack frame, "statement too long"), the step master FUN_1425316a0, the exec master FUN_142533580; zone 4 tail: the malloc-status family + the free master FUN_14253b910 (x365 corpus-wide = sqlite3_free).')])

    # 6. SQLite pager/journal tier
    entity(
        'SQLite pager and journal tier (commit, rollback, WAL hooks, hot-journal recovery)',
        'component',
        ['the SQLite pager tier (pass 213 zones 4-5)',
         'the pager/journal machinery (the commit phases, the 20-B journal header magic, the super-journal scan)'],
        'The SQLite pager read at pass 213 zones 4-5: the page fetch core FUN_142540440 (the 0xd SQLITE_CORRUPT, the +0xf8/+0xfc hit/miss counters, the DRAM spill), the no-content fetch with the wal-hook check, the commit path A FUN_142540b80 (the dirty-row walk, the (page+4)*n round), the sync-master, the rollback/close FUN_142541030 (the 6-state master), the commit phase 2 FUN_142541830 (the 15-case journal state), the journal recovery FUN_142541b70 (the 20-B journal header with the 8-byte magic &DAT_14347a7a8, the "recovered %d pages from %s" log), the super-journal scan FUN_142542910 (the magic read via memcmp), the journal read-undo FUN_142542b10 (the 4-way i32 sum checksum), the cache-resize, the new-database bootstrap FUN_142544e30 (the page-1 write, the schema cookie), and the wal-block tier (the wal-block-get, the "memdb(%p,%lld)" form).',
        'evidence', '0x142540440', '0x142542b10', 213,
        'Embedded SQLite 3.45.2 amalgamation ("alt1" build)',
        [occ(213, '0x142540440–0x142542b10',
             'Zone 4-5: FUN_142540440 the page fetch core ("the +0xf8/+0xfc hit/miss counters, the DRAM spill FUN_142542840"); FUN_142540b80 the commit path A; FUN_142541030 the rollback/close (the 6-state master); FUN_142541830 the commit phase 2 (the 15-case journal state); FUN_142541b70 the journal recovery (the 20-B journal header, the &DAT_14347a7a8 8-byte magic, the "recovered %d pages from %s" log); FUN_142542910 the super-journal scan ("the SQLite journal header magic read via memcmp"); FUN_142542b10 the journal read-undo (the 4-way i32 sum — the checksum).')])

    # 7. SQLite btree tier
    entity(
        'SQLite btree tier (page format, insert/balance, integrity check, the "SQLite format 3" magic)',
        'component',
        ['the btree tier (pass 213 zones 6-7)',
         'the b-tree page machinery (the >>8|<<8 BE cell decode, the balance/insert masters, the integrity-check text family)'],
        'The SQLite btree engine read at pass 213 zones 6-7: the open-database core FUN_1425440d0 (7,944 B; the 16-KiB/32-KiB page-size probe, the -journal/-wal name suffixes), the allocate-page master FUN_142546000 (12,818 B; the freelist trunk walk, the ptrmap page hop), the insert/balance master FUN_142546f00 (32,649 B; the 5-part balance, the parent-pointer walk, the >>8|<<8 BE cell offsets, the drop/insert pair), the payload read whole FUN_142545b50 (the overflow page walk, the corruption lines), the savepoint roll/open masters, the btree begin-transaction FUN_14254d2b0 (the s_SQLite_format_3_14347a820 header magic = "SQLite format 3\\0" dumped from the image, the BE page-size decode), the integrity-check machinery (FUN_1425492b0 the walk, FUN_14254a570 the page-integrity master 11,658 B with the "Tree %u page %u cell %u: " context strings and the fragmentation verify, FUN_14254a160 the freelist-integrity walk with the "2nd reference to page %u" texts, FUN_14254a390 the ptrmap check), the defragment-page whole FUN_14254b420, the cell-insert master FUN_14254b8d0, the free-page master FUN_14254c000, and the insert-cell master FUN_14254cd40.',
        'evidence', '0x142542d70', '0x14254d2b0', 213,
        'Embedded SQLite 3.45.2 amalgamation ("alt1" build)',
        [occ(213, '0x142542d70–0x14254daf0',
             'Zone 6-7: "the btree tier (read half). Read fully." — FUN_1425440d0 the open-database core (the -journal/-wal suffixes at plVar8[0x1c]/[0x26]); FUN_142546000 the allocate-page master (12,818 B); FUN_142546f00 the btree insert/balance master (32,649 B, "the whole balance_nonroot/balance_deeper family"); FUN_14254a570 the page-integrity master (11,658 B, the "Tree %u page %u cell %u: " context strings); FUN_14254b420 the defragment-page whole; FUN_14254d2b0 the btree begin-transaction (the s_SQLite_format_3_14347a820 header magic = "SQLite format 3\\0", "dumped from the image: 66206574694c5153 7358993341780611411 (evidence)"; the write-version/read-version bytes at +0x12/+0x13, the page-size BE decode).')])

    # 8. btree write half (pass 214)
    entity(
        'SQLite btree write half + pcache1/mutex/status tier (pass 214)',
        'component',
        ['the btree.c write half + the whole pcache1.c page-cache tier (pass 214 zone 1)',
         'the btree commit/delete/count drivers + the pcache1 global cache + the mutex.c win32 half + status.c'],
        'The pass-214 SQLite continuation: the new-database header writer FUN_14254dc70 (the 100-byte page-1 bootstrap, the "SQLite format 3\\0" magic copied as two qwords), sqlite3BtreeInsert FUN_14254f420 (12,541 B; the 0x2000-row/5-cell insert array, the intkey-vs-index fork), sqlite3BtreeDelete FUN_14254ffa0 (8,657 B; the OPFLAG_SAVEPOSITION reposition), sqlite3BtreeOpen FUN_142550b00 (the ":memory:" check, the 0x200..0x10000 power-of-2 page-size gate), the insert-payload assemble FUN_142551740 (the 0x60 local-vs-overflow threshold), zeroPage FUN_142551ce0, the btreeCount/checkTreePage/clearTable/btreeMoveto pair; the pcache1.c tier whole FUN_142551f60-0x142553500 (the pcache1 global cache, the 31-slot merge sort, the slot register/unregister, the free-list pop, the low-water mark); the mutex.c win32 half (the 12 x 0x30-B mutex array DAT_143ab0d10 with InitializeCriticalSection per slot, the TryEnterCriticalSection probe cached); status.c whole (sqlite3_status64, the 0x1d-case sqlite3_db_status).',
        'evidence', '0x14254dc70', '0x142554910', 214,
        'Embedded SQLite 3.45.2 amalgamation ("alt1" build)',
        [occ(214, '0x14254dc70–0x142554910',
             'Zone 1: "the btree.c write half + the whole pcache1.c page-cache tier. Read fully." — FUN_14254dc70 the new-database header writer (the "SQLite format 3\\0" magic from s_SQLite_format_3_14347a820 copied as two qwords); FUN_14254f420 sqlite3BtreeInsert whole (the 0x2000-row / 5-cell insert array); FUN_14254ffa0 sqlite3BtreeDelete whole (8,657 B); FUN_142550b00 sqlite3BtreeOpen whole; FUN_142551740 the insert-payload assemble whole; FUN_142551ce0 zeroPage whole; the pcache1 tier FUN_142551f60-142553500 (the pcache1SortDirtyList 31-slot merge sort); the mutex.c win32 half FUN_142554780/800/870/8d0 (the 12 x 0x30-B mutex array); status.c whole FUN_142554990/554ad0.')])
