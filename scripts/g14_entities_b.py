"""Group_14 entity definitions, part B: passes 190-193."""
# noqa
from __future__ import annotations


def build_b(entity, continue_with, occ, chunks):

    # ================= PASS 190 =================
    P = 190
    entity(
        'Script-bytecode VM (FUN_14217f060, opcodes 0x01..0x72)',
        'component',
        ['the script bytecode VM (pass 190 zone 5)',
         'the range max FUN_14217f060 192,641 B (0x18-stride stack, opcodes 0x01..0x72)'],
        'The 192,641-B interpreter (the range max, a 230x window body): prologue FUN_1421455a0 + TLS '
        'cookie _DAT_143ac5f40; the value stack is local_1c8[192] of 0x18-stride slots (depth '
        'local_1c0, grow via FUN_14217eed0); the opcode ladder 0x01..0x72 with default LAB_1421879ae '
        '(stack unwound + FUN_1421450b0 finish); per-opcode groups: pop-discard/jump/conditional '
        'pops/equality-compare, the multi-arg chains (0x0b..0x0d), push constants (0x0e..0x14: '
        'int/float/guid/bool), host-object walks (0x15/0x16/0x17 over the parent chain '
        '(**(code**)(*param_1+0x1e8))), rule-set probes (0x18/0x19 over the +0x4a0 root), typed '
        'predicates, out2 writer (0x1e), stack row copies, id reads, list construction, resource '
        'lookups (0x27..0x2a), the two-list intersect (0x2b), the arg-chain + binary-op family '
        '(0x2c..0x3a: add/sub/mul/div/non-zero/log), out2 release and row swaps, the typed '
        'add/sub/mul/div scalars (0x3d..0x42), the 0x14328cd50 obfuscated constant (0x43), '
        'bool-not/rule-set probes/compare family (0x44..0x4a), deep-equal push-bool (0x4b/0x4c), '
        'rsqrt (0x4d), the scalar lib (0x4e..0x57 exp/log/sqrt/atan2 with _DAT_142f84b34 = 2pi), '
        '3/4-vector normalise and distance/mid (0x5a..0x61), cross product (0x62), the 4-vector '
        'normalise (0x63 with the NEW Newton band 0x14339a010..02c), 3/4-arg applies, stack pops, '
        'round-to-int, the typed blend (0x6f), abs diff (0x70) and the vector lerp (0x71 with the '
        '0x14418a290 template pair); the 1,000,000-op guard with the op counter, and FUN_14217e4a0 '
        'the 5-arg re-export.',
        'evidence', '0x14217d700', '0x14217f060', 190, 'Engine and runtime below the UI',
        [occ(P, '0x14217f060', None, 1584, 1584,
             'Zone 5: "the interpreter core ... the range max FUN_14217f060 — the script bytecode VM: '
             'prologue FUN_1421455a0 + TLS cookie _DAT_143ac5f40; the value stack is local_1c8[192] of '
             '0x18-stride slots; opcode ladder 0x01..0x72" with the full per-opcode ladder read '
             '(evidence, full ladder read).')]
    )

    entity(
        'Statescript event/cond-gate and logical-button provider band',
        'component',
        ['the statescript event/cond gate + logical-button provider band (pass 190 zone 1)',
         'the per-ability input/action slots band'],
        'Zone 1\'s gameplay runtime over the pass-189 content-value host: every function walks the '
        'func_0x00014214dcc0 getters lVar+0xc0/0xd0/0xd8/0xe0/0xe8/0xf0/0xf8/0x100/0x108/0x110 — "the '
        'per-ability input/action slots: primary, secondary, crouch, jump, reload, ultimate, melee, '
        'interact" — with the 0x1a0/0x1a8 view entity + param_1+0x238 rate + param_1+0x1b4 '
        'state-flags grid; the bitstream apply pair FUN_14216b8b0/FUN_14216bac0 (writer bits '
        '0x273..0x275 + the 0x26c 10/20-bit selector over FUN_1406264c0; reader the exact inverse '
        'over FUN_1406232f0); the logical-button telemetry formatter FUN_142177780 (the XOR-8 pages '
        '0x143AA26D0-class: m_instanceID/m_timestamp/m_logicalButton/m_bButtonGoingDown plus the '
        'true/false pages); the resolver probe pair FUN_142169420/0x142169590; the pending-event pop '
        'FUN_1421696b0 and the 7-slot provider probe FUN_142169720 (both pass-189 watch items read '
        'as bodies); and the multi-eval gate FUN_142168e20 (the type codes 5/0xb vs 0xc/0xd '
        'release pair).',
        'evidence', '0x1421687e0', '0x142177780', 190, 'Engine and runtime below the UI',
        [occ(P, '0x1421687e0–0x142177780',
             'Zone 1: "the statescript event/cond gate + logical-button provider band ... Every '
             'function is gameplay-runtime over the pass-189 content-value host", with the '
             'per-ability input/action slot list quoted.')]
    )

    entity(
        'Interp/eval twin belt and shuffle pickers (0x14216dea0-0x1421719d0)',
        'component',
        ['the interp/eval + rate-scale + shuffle band (pass 190 zone 2)',
         'the byte-identical interpreter-driver twins FUN_14216f760/0x14216f830/0x14216f870'],
        'The eval band: the probe-eval/event-fire pair FUN_14216dff0/0x14216e230; the three '
        'byte-identical interpreter-driver twins FUN_14216f760/0x14216f830/0x14216f870 (the '
        '0xa4000000000008e id pages, PTR_LAB_14311bca8 logging, one cascade per ledgers 39/49); the '
        'row ctor belt FUN_14216fbd0..0x14216fe10 (0x1d8-B rows, the pass-189 track-table family); the '
        '0x28-row pool FUN_142173490/0x1421742f0/0x142174130 (0x24 uid, 0x26 in-use flag); the '
        '0x1c8-row state cache FUN_14216c390; the in-place-vs-shareable probes '
        'FUN_142169de0/0x14216a370; the RNG-seeded Fisher-Yates shuffle pickers FUN_142175ad0/'
        '0x142175ee0 ("RNG-seeded Fisher-Yates over FUN_14054ce70(1)"); and the sort pair '
        'FUN_142171180/0x1421719d0 read as bodies (the pass-189 FUN_142164d30/0x142166170 pair).',
        'evidence', '0x14216dea0', '0x142175ee0', 190, 'Engine and runtime below the UI',
        [occ(P, '0x14216dea0–0x142175ee0',
             'Zone 2: "the interp/eval + rate-scale + shuffle band"; the record names the three '
             'byte-identical interpreter-driver twins, the row-ctor belt (the pass-189 track-table '
             'family), the 0x28-row pool and the RNG-seeded Fisher-Yates shuffle pickers.')]
    )

    entity(
        'Generic-object factory belt and heap tiers (0x14217b2a0-0x142171010)',
        'component',
        ['the generic-object factory + interpolator-schema belt (pass 190 zone 3)',
         'the ~30 8-B factories FUN_14217b2a0..FUN_14217e230'],
        'The object factory belt: the ~30 8-B factories FUN_14217b2a0..0x14217e230 (each '
        'FUN_141baff30(8,0) + one PTR_FUN_14339xxxx stamp — the per-object-type singleton factory '
        'table at 0x143397xxx..0x14339bxxx); the heap belt FUN_1421703e0..0x142171150 (sizes '
        '0x1d0/0x1d8/0x200/0x220/0x260/0x2d0/0x600/0xca0, "the pass-188 0x142cb octet read as '
        'bodies": e.g. FUN_1421724a0 is the 0x142cb octet member with vtable PTR_FUN_143398838); the '
        'interpolator-schema validators FUN_142179d50/0x1421796b0 with the 4-page 0x143aa2a40..0x143aa2c30 '
        'XOR-8 error family; the fx-bit probes FUN_142177560..0x142177d30; and the lookup-key chain '
        'FUN_142178620/0x142178530 (the 0xd80000000000000|key sub-eval namespaces).',
        'evidence', '0x1421703e0', '0x14217e230', 190, 'Engine and runtime below the UI',
        [occ(P, '0x1421703e0–0x14217e230',
             'Zone 3: "the generic-object factory + interpolator-schema belt"; the record counts the '
             '~30 8-B factories and the heap belt "the pass-188 0x142cb octet read as bodies".')]
    )

    entity(
        'Per-object component runtime (0x1421776b0-0x14217d290)',
        'component',
        ['the per-object component runtime (pass 190 zone 4)',
         'the init-state 9-case driver FUN_14217a110 and the weighted cumulative pick'],
        'The component belt: the init-state 9-case driver FUN_14217a110 (0x1c4 state-on, 0x1ca flag, '
        'three spawn masters at 0xf0/0x100/0x108); the teardown FUN_14217a680; the weighted '
        'cumulative-pick FUN_14217dae0 (prefix sums, the RNG threshold *_DAT_142f84168); the '
        'loop-guard iterator FUN_14217d290 (the 1000-cap); and the 10-member 0x50-slot '
        '0x158-tail dispatcher family FUN_14217bb80..0x14217d1d0 ("the pass-188 request-row belt\'s '
        'runtime half, all closing with FUN_14214b150").',
        'evidence', '0x1421776b0', '0x14217d290', 190, 'Engine and runtime below the UI',
        [occ(P, '0x1421776b0–0x14217d290',
             'Zone 4: "the per-object component runtime: init/cleanup states, weighted pick, and the '
             '0x20-row event queues" with the init-state 9-case driver, teardown, weighted pick and '
             'the pair family itemised.')]
    )

    entity(
        'Interpreter stack kit and 0x18-row blend family (FUN_14217e570-0x14217eb50)',
        'component',
        ['the interpreter core stack kit (pass 190 zone 5)',
         'the 4-way typed-blend FUN_14217eb50'],
        'The VM\'s stack primitives read as bodies: the 0x18-row push FUN_14217e570, the pop '
        'FUN_14217e6e0, the resize FUN_14217e790 (the _DAT_1441880e8 sentinel 0x1fffffff check in '
        'FUN_14217e980\'s head-replace), the 0x30-stride rotate FUN_14217e890, and the 4-way '
        'typed-blend FUN_14217eb50 (kind codes 1/2/3/6/8 at 0xc, FUN_14193e5c0 bool-eval).',
        'evidence', '0x14217e570', '0x14217eb50', 190, 'Engine and runtime below the UI',
        [occ(P, '0x14217e570–0x14217eb50',
             'Zone 5: "the interpreter core ... FUN_14217e570 (0x18-row push), FUN_14217e6e0 (pop), '
             'FUN_14217e790 (resize), FUN_14217e890 (the 0x30-stride rotate), FUN_14217e980 '
             '(head-replace), FUN_14217eb50 (the 4-way typed-blend)".')]
    )

    entity(
        'Sound/SoundSwitch tier and 0x19a0-B world host (0x142187cd0-0x14218f4f0)',
        'component',
        ['the sound/SoundSwitch tier (pass 190 zone 6)',
         'the 0x19a0-B sound host + the world tick FUN_142193090'],
        'The sound-switch belt: ~65 8-B type-factory stamps FUN_14218a6e0..0x14218bac0 '
        '(PTR_FUN_14339a030..0x14339b760 — the audio object-type table, incl. the look-ahead vt band '
        '0x142F83808 whose ctor is the pass-31 hotfix-record family FUN_14056cd40); the SoundSwitch '
        'predicate stubs FUN_142187cd0..0x142188140 (the 0x790000000000000 id OR-mask and the '
        '0x1e2421a4798a328+0xe1379e3cb308170d ladder probes — "the second anti-tamper ladder key '
        'sighted as a family"); the container kit FUN_14218c1a0/0x14218c210/0x14218c280 with the '
        '0x10-stride SSO-string clone FUN_14218ff00; the 0x19a0-B world host ctor/dtor '
        'FUN_14218c3b0/FUN_14218cad0; the switch master FUN_1421925c0 (the XOR-8 pages '
        'sound.mute / sound.Denylist / sound.solo / sound.Allowlist plus the '
        'Sound / Mastering_Suite_Sharesets / 2D page family); the device-name getters '
        'FUN_14218d970..0x14218dfd0 (\'No Device\' pages); the update core FUN_14218ef10/0x14218f350 '
        'with the 0x10000-B worker-thread trampoline FUN_14218fab0; and the 0x103-wide-char '
        'device-string resolver FUN_14218f380.',
        'evidence', '0x142187cd0', '0x14218f4f0', 190, 'Engine and runtime below the UI',
        [occ(P, '0x142187cd0–0x14218f4f0',
             'Zone 6: "the sound/SoundSwitch tier ... ~65 8-B type-factory stamps (PTR_FUN_14339a030..'
             '0x14339b760 — the audio object-type table)"; the record also names the second '
             'anti-tamper ladder key "sighted as a family" across zones 6-7.')]
    )

    entity(
        'World-tick and render-proxy belt (FUN_142193090 tier)',
        'component',
        ['the world/update tick + render proxy (pass 190 zone 7)',
         'the world-entity tick FUN_142193090 and the 0x164-priority introsort FUN_142192b20'],
        'The world-tick belt: the 0x98-lock helper FUN_14218f770; the 0x78-row grow FUN_14218f7e0 '
        'and swap/merge pair FUN_14218f910/0x14218fac0; the 0x19a0-B world host factory '
        'FUN_1421900b0 (the _DAT_1439aeff0 obfuscated manager-table stamp — "the pass-150 '
        'DAT_1439aeea0 60-entry manager table, here with the 0x89d3e0b8c0994abf XOR form"); the '
        'input-device predicate stubs FUN_142190120..0x1421905b0; the obfuscated-ladder update '
        'masters FUN_142190640..0x142192220 ("the far-window watch list entries 0x1421a172e/0x1421a071d/'
        '0x1421b93f0"); the console-name pair FUN_1421918f0; the 0x250-lazy create/release '
        'FUN_1421921b0..0x1421924c0; the 0x164-priority introsort FUN_142192b20; the 0x708-row '
        'state host ctor FUN_142192ea0; the 0x20-row teardown FUN_142192f80; and the range tail '
        'FUN_142193090 — the world-entity tick (the param_2 frame fields, the 0x1e2421a4798a328 '
        'ladder + FUN_141ffab90 transform apply, the slot registry probes, the entity install, the '
        'priority apply and the PTR_FUN_142f83900 vtable stamp).',
        'evidence', '0x14218f770', '0x142193090', 190, 'Engine and runtime below the UI',
        [occ(P, '0x14218f770–0x142193090',
             'Zone 7: "the world/update tick + render proxy + last anti-tamper belt" with the '
             'world-entity tick FUN_142193090 (31,624 B) and the 0x164-priority introsort itemised.')]
    )

    # ================= PASS 191 =================
    P = 191
    entity(
        'WWise audio runtime belt (0x142193..0x1421c)',
        'subsystem',
        ['the WWise audio runtime belt whole (pass 191)',
         'the complete WWise audio runtime (CODE_MAP row 191)'],
        'The WWise runtime read whole at pass 191: the engine-manager tier (the engine init master '
        'FUN_14219eb50, the state machine +0x151c/+0x1520, the speaker-type switch FUN_14219d890 '
        'with the nine share-set pages, the six byte-identical audio-thread pump twins '
        'FUN_1421a0990..0x1421a0bd0, the frame update master FUN_1421a00a0, the audio debug-dump '
        'formatter FUN_1421a1980), the sound-event runtime (the spawn master FUN_14219c6a0 31,993 B '
        'single-entry, the post master FUN_1421a52b0, the per-frame update master FUN_1421a6890, '
        'the 0x150-B listener ctor and the listener frame update FUN_1421a79a0), the init master '
        'FUN_1421a3d40 (cpuid/AVX/XCR0 detection, the four init-error pages, the pump '
        'registrations), the RIFF/XWMA wrapper tier (the parser FUN_142199090, the file probe '
        'FUN_14219b790, the global-callback registration master FUN_14219c7e0 with the four '
        'WWise file-type name pages), the raycast/portal/occlusion tier (the four-direction probe '
        'FUN_1421a7e00, the portal tracer FUN_1421abf20, the room update master FUN_1421aad30, '
        'the 0xb8-B occlusion-component ctor FUN_1421a9960), the aux-bus/environment tier '
        '(the environment register FUN_1421adc10, the room finder FUN_1421ae3e0, the obfuscated '
        'priority-sort/parameter-writer FUN_1421afa10, the FNV-1a-64 sound-object hash generator '
        'FUN_1421b0de0), the bank-manager tier (the 0x300-B bank-manager ctor FUN_1421b2b40, the '
        '4-queue pump FUN_1421b47a0, the queue processors, the LRU eviction walk FUN_1421b6b40), '
        'and the STU audio-file provider belt (the audio-component event-post master FUN_1421b8d90 '
        '15,801 B, the class registration FUN_1421b9760 at &DAT_1441bb148, the STU provider '
        'classes FUN_1421ba910..0x1421bbfe0).',
        'evidence', '0x142193e10', '0x1421bbfe0', 191, 'Engine and runtime below the UI',
        [occ(P, '0x142193e10–0x1421bbfe0',
             'The record\'s reading-state note: "this pass is the WWise audio runtime belt whole — '
             'the 0x142193..0x1421c continuation pass 190 named", with the WWise API surface mapped '
             'end-to-end (engine init/teardown, event post/stop, listeners, banks, aux/env, '
             'occlusion, the STU file-provider belt).')]
    )

    entity(
        'World-tick audio-entity attach/spawn runtime (0x142193e10-0x142198f00)',
        'component',
        ['the world-tick audio-entity attach/spawn runtime (pass 191 zone 1)',
         'the 0x1d90-B world-audio host pair FUN_142194310/0x142194470'],
        'The direct continuation of pass-190 zone 7: the 0x1d90-B world-audio host pair '
        'FUN_142194310/FUN_142194470 (the "cap & 0x80000000" free idiom x8); the three list-walk '
        'masters FUN_142194660/0x142195090/0x1421956f0; the stats histogram builder FUN_142194ae0 '
        '(16 flag bits counted, the 5-entry unique-id ring); the entity-install body FUN_1421966c0 '
        '(6,613 B — "the pass-190 FUN_142193090 callee belt read as bodies"); the pending-spawn '
        'queue flush FUN_1421961d0 (the pass-190 0x164-key introsort in use, the 0x30-B job '
        'closures with the XOR-8 closure-tag pages 0x143aa38c8/38d0); the look-ahead vt 0x14339FED0 '
        'ctor FUN_142196ef0; the look-ahead \'Unknown\'-page walker FUN_142197670; the audio '
        'spawn/attach master FUN_142195820 (17,078 B, the new obfuscated table probe '
        '(key ^ 0x73cc01350b9bc072) + 0x704e4dbd364c5bd3 >> 0x26 | *0x4000000 indexing the table '
        'at 0x18317a531d116c14, the NEW Newton band 0x14339feb0..fecc); and the sample-stream '
        'state machine FUN_142197b20..0x142198f00 (state +0x40: 1->3/4->5/6/7, errors 0xb/0xc, '
        'the codec table at +0xc8 with the 0x14/0x11/4 codec kinds).',
        'evidence', '0x142193e10', '0x142198f00', 191,
        'WWise audio runtime belt (0x142193..0x1421c)',
        [occ(P, '0x142193e10–0x142198f00',
             'Zone 1: "the world-tick audio-entity attach/spawn runtime + the sample-stream state '
             'machine (direct continuation of pass-190 zone 7; FUN_142193090\'s callee belt read as '
             'bodies)".')]
    )

    entity(
        'Sample-stream state machine (codec table, block-fill reader)',
        'component',
        ['the sample-stream state machine (pass 191 zone 1 tail)',
         'the FUN_142197b20-0x142198f00 stream band'],
        'The audio streaming state machine: state byte +0x40 walks 1->3/4->5/6/7 with error codes '
        '0xb/0xc; per-block source create FUN_141fc7a40; job gate FUN_141c5c4d0; the codec table at '
        '+0xc8 (0x14 u16 sample offsets, 0x11 u32 deltas with the 0x50/(x*1000) ms->sample cap, '
        '4 = the ADPCM-style {u16,u16} ratio-pair max); FUN_142197f90 the block-fill reader; '
        'FUN_142198900 the sample-index->byte seek; FUN_142198db0 the teardown; FUN_142198f00 the '
        'pack loop.',
        'evidence', '0x142197b20', '0x142198f00', 191,
        'WWise audio runtime belt (0x142193..0x1421c)',
        [occ(P, '0x142197b20–0x142198f00',
             'Zone 1 tail: "FUN_142197b20–FUN_142198f00 = the sample-stream state machine (state '
             '+0x40: 1→3/4→5/6/7, errors 0xb/0xc; per-block source create FUN_141fc7a40; job gate '
             'FUN_141c5c4d0; codec table at +0xc8 ...)".')]
    )

    entity(
        'Voice-capture (Vivox) ring object 0x2ee28-B (FUN_1421a83c0-0x1421a8ec0)',
        'component',
        ['the 0x2ee28-B voice-capture (Vivox) object (pass 191 zone 5)',
         'the Vivox output-device setup FUN_1421a8ec0'],
        'The Vivox capture ring: the 0x2ee28-B object ctor (48 kHz, 2-channel, the 96,000-sample '
        '(2-second) u16 ring at +0x0, base 0xfffe8900); FUN_1421a8b90 the WWise capture-data '
        'callback; FUN_1421a8ce0 the device-info callback (format codes 0x90/0x110/0x10); '
        'FUN_1421a8ec0 the Vivox output-device setup ("Communication"/"Vivox"/"Non_Spatial"/"System" '
        'literals, page 0x143aa42b8); and the register/unregister pair FUN_1421a8650/0x1421a8da0 '
        '(event 0xd40000000008139, "the atexit(p_Var11); _DAT_1441e2028 = &PTR_LAB_1433a1838; '
        '_Init_thread_footer magic-static pattern — the range\'s 2 atexit calls").',
        'evidence', '0x1421a83c0', '0x1421a8ec0', 191,
        'WWise audio runtime belt (0x142193..0x1421c)',
        [occ(P, '0x1421a83c0–0x1421a8ec0',
             'Zone 5: "the 0x2ee28-B voice-capture (Vivox) object: ctor (48 kHz, 2-channel, the '
             '96,000-sample (2-second) u16 ring at +0x0, base 0xfffe8900)" with the callback trio '
             'and the magic-static register pair.')]
    )

    # ================= PASS 192 =================
    P = 192
    entity(
        'STU immutable-object API and type stores (0x1421bc040-0x1421c1820)',
        'component',
        ['the STU immutable-object API opening tier (pass 192 zone 1)',
         'the \'STU\' page walker FUN_1421bc210 and the schema type-id resolver FUN_1421bc650'],
        'The STU immutable-object tier: the audio-provider cell alloc/release pair '
        'FUN_1421bc040/0x1421bc0c0; the \'STU\'-page walker FUN_1421bc210 (the type-store build, '
        'the kind table 0x143aa4b50 (==10) + flags table 0x143aa4500, the config-watch register at '
        'DAT_1441d1210); the schema type-id resolver FUN_1421bc650 (the bit-mix folding to an '
        'index <0x193 (403)); the fxhash row register FUN_1421bc930 (id*0x200000+~id -> x0x109 -> '
        'x0x15, 0x28-B rows); the \'RAPS\' (0x53504152) callback pair FUN_1421bcab0/0x1421bcbe0; '
        'the two immutable-STU creators FUN_1421bccc0/FUN_1421bd660 (the \'Failed to create '
        'immutable STU.\' pages; the third flags table 0x143aa5250 with the immutable bit '
        '(flags>>0xf)&1 and the _DAT_14414e45c == 2 LOD-mode gate); the STU field/row resolver '
        'FUN_1421bd050; the "mythic_skin_guid" family FUN_1421be320..0x1421bf860; the '
        'S-box triple-round combine FUN_1421bfcb0 (8,243 B); the observer list '
        'FUN_1421c0300/0x1421c0510; the 0xb8-key introsort FUN_1421c0b70; the per-page type-table '
        'walk FUN_1421c0f20; the STU store upsert master FUN_1421c1020; the "CompilerIDFilter" '
        'parse FUN_1421c1640; and the store shutdown master FUN_1421c1820.',
        'evidence', '0x1421bc040', '0x1421c1820', 192,
        'Generated data-schema (STU) descriptor tier',
        [occ(P, '0x1421bc040–0x1421c1820',
             'Zone 1: "the STU immutable-object API opening tier (direct continuation of pass-191 '
             'zone 8 ...)"; the record names the type tables 0x143aa4500/0x143aa4b50/0x143aa5250 '
             '(403-entry) and both immutable-STU creators with their XOR-8 pages.')]
    )

    entity(
        'teStructuredDataSerializer ser/deser pair and singleton belt (0x1421c1ca0-0x1421c6f20)',
        'component',
        ['the schema API core (pass 192 zone 2)',
         'the deserialize master FUN_1421c4250 and the serialize master FUN_1421c49f0'],
        'The T95-5 API core read as one unit: the schema-registration master FUN_1421c27f0 '
        '(19,981 B, the range max — the two 0x1000-bucket tables 0x143aa6be0/0x143aa6c08, the two '
        '80,000-B arrays, the T95-5 API\'s init entry); the STU store build master FUN_1421c1f80 '
        '(13,251 B) and the compile master FUN_1421c23a0; the two field-visit masters '
        'FUN_1421c34b0/0x1421c3780 (the \'RAPS\' header check, the field cursor with alignment at '
        'type+0xa4/offset +0xa0/flags +0xa8); the 0x78-B change-tracker ctor FUN_1421c3b80 '
        '(136 callers, vt 0x142F84598) and the dirty-bit machine FUN_1421c3c00/0x1421c3c90 '
        '(88 callers); the deserialize master FUN_1421c4250 (case 0 scalar/array by width, case 1 '
        'string with SSO interning, case 4 nested record, case 5 map/dictionary, case 8 opaque '
        'bytes, case 9 uniform array) and the serialize master FUN_1421c49f0; the ~35 '
        'magic-static singletons FUN_1421c5130..0x1421c6f20 (the range\'s 49 atexit calls; the '
        'largest FUN_1421c7780 x732, the \'teString\' pool-pair init FUN_1421c72e0 x258); and the '
        'string-array serialize FUN_1421c4cf0.',
        'evidence', '0x1421c1ca0', '0x1421c6f20', 192,
        'Generated data-schema (STU) descriptor tier',
        [occ(P, '0x1421c1ca0–0x1421c6f20',
             'Zone 2: "the schema API core: STU store build/compile + the teStructuredDataSerializer '
             'ser/deser pair + the singleton belt"; the reading-state note: "the whole schema API '
             '0x1421c1ca0-0x1421d88c0 is now read: T95-5 CLOSES".')]
    )

    entity(
        'Per-width schema field-vector kit and FNV-1a-64 field-hash generators (0x1421c6fe0-0x1421ccb00)',
        'component',
        ['the per-width vector kit + the field-hash generators (pass 192 zone 3)',
         'the ~45-strong schema field-vector clone/append/erase/resize family'],
        'The schema field-container kit: the ~45-strong field-vector clone/append/erase/resize '
        'family FUN_1421c7930..0x1421ccb00 (per-width 1/2/4/8/0xc/0x10/0x40, string, qword-pair '
        'over the 0x10-B {data,count,cap}+mode vector header; the bulk-clone masters, the '
        'erase-at-index family, the string-vector clears, the per-width resize-to-count family '
        'with the _DAT_144188150/154/158/15c null-string const bank); the FNV-1a-64 field-hash '
        'generators FUN_1421c9a30/0x1421c9d80/0x1421c9e70/0x1421ca1a0 (prime 0x100000001b3 per '
        'byte); the 0x18-stride {id,?,value,?} field lookup FUN_1421cad80; the '
        '\'CompilerIDFilter\' list walker FUN_1421cb300; the immutable-STU handle '
        'resolve-and-cache FUN_1421ccc50 (the fourth flags table 0x143aa7990, the second '
        '_DAT_14414e45c == 2 LOD-mode gate read); and the 0x38-stride 7-qword row introsort '
        'FUN_1421cce50 (11,745 B).',
        'evidence', '0x1421c6fe0', '0x1421cce50', 192,
        'Generated data-schema (STU) descriptor tier',
        [occ(P, '0x1421c6fe0–0x1421cce50',
             'Zone 3: "the per-width vector kit + the field-hash generators + the '
             'immutable-handle resolve"; the record counts the ~45-strong family and the '
             'null-string const bank 0x144188150..15c.')]
    )

    entity(
        'STU document codecs (\'DUTS\' load, Save_InitMemStream, \'RAPS\' build)',
        'component',
        ['the descriptor-walk family + the \'DUTS\' document loader + the Save_InitMemStream writer '
         '(pass 192 zone 4)',
         'the teStructuredDataSerializer document codecs'],
        'The document codecs: the type-descriptor flatten master FUN_1421cd480/0x1421cd5d0; the '
        '1,951-caller field-object create FUN_1421cd960 and the fill walk FUN_1421cd9d0; the '
        'multi-field overload dispatch FUN_1421ce2a0; the 0x21c-B loader-state ctor '
        'FUN_1421ce640; the Load master FUN_1421ced60 (7,304 B — the version/count checks with '
        'the error pages 0x143AA7FE0..8034, the deferred-load stack, the object-id->pointer '
        'fixup loop); the per-field load dispatch FUN_1421d0270 (case 0x12 = the T32 serializer '
        'sighting); the RGBA color loader FUN_1421d0750 (byte->float x _DAT_142fac4ac = 1/255.0); '
        'the \'DUTS\' (0x53545544) STU document loader FUN_1421d26d0 (the magic check, the three '
        'error pages); the Save_InitMemStream writer FUN_1421d2ab0 (5,623 B — the mem-stream '
        'create, the \'DUTS\' header + 0x10-B type rows + 4-B payload-size field); and the '
        'loader-state ctor/dtor/reset family FUN_1421d2460..0x1421d2a70.',
        'evidence', '0x1421cd450', '0x1421d2f10', 192,
        'Generated data-schema (STU) descriptor tier',
        [occ(P, '0x1421cd450–0x1421d2f10',
             'Zone 4: "the descriptor-walk family + the \'DUTS\' document loader + the '
             'Save_InitMemStream writer"; the record quotes both error-page families and the '
             '1,951-caller field-object create.')]
    )

    entity(
        'Schema serializer flatten/fixup tier and string codec (0x1421d3090-0x1421d88c0)',
        'component',
        ['the flatten/fixup serializer + the error-formatter belt + the string codec (pass 192 zone 5)',
         'the pointer-fixup pass FUN_1421d3710 and the string deserializer FUN_1421d82a0/0x1421d82e0'],
        'The serializer tail: the object-size walk master FUN_1421d3090 and the per-field size '
        'calculator FUN_1421d31d0; the pointer-fixup pass FUN_1421d3710 (8,812 B — pointers -> '
        'base-relative offsets, the shared empty-string sentinel &DAT_143aa8898, the null '
        'sentinels &DAT_1441e2150/21c8/21d8); the write master per field kind '
        'FUN_1421d3d10..0x1421d4ae0; the named-config lookup FUN_1421d4fe0 (the '
        '"CompilerIDFilter" accessor); the type content-hash FUN_1421d5370 (FNV-1a-64 + the mixer '
        '0xcaee32a7d4f6a63); the apply-with-observer masters FUN_1421d5570/0x1421d60c0; the '
        'per-field read/write primitives FUN_1421d6310..d6460; the checksum kit '
        'FUN_1426936b0/840 (T138\'s kit in schema use); the vt-band 0x1432097D0 ctor '
        'FUN_1421d6820 (317 callers, the 0x18-B value wrapper); the error-formatter belt '
        'FUN_1421d6c60..0x1421d7f60 (the diff grammar "%s: array<inline<%s>>" etc.); the '
        'hash-D-variant fxhash row lookup FUN_1421d8000 (*0x40000+~id -> x0x15 -> x0x41); the '
        'string deserializer FUN_1421d82a0/0x1421d82e0 (11-bit/28-bit length prefix) and the '
        'string serializer + compact length-prefix writer FUN_1421d8560/0x1421d85d0; the second '
        'STU store ctor/dtor FUN_1421d8650/0x1421d8700; and the second store\'s document loader '
        'FUN_1421d88c0 (7,595 B — the \'RAPS\' header write, the "__FSTREXP __FUNCTION__ Failed '
        'stream read." literal leftover).',
        'evidence', '0x1421d3090', '0x1421d88c0', 192,
        'Generated data-schema (STU) descriptor tier',
        [occ(P, '0x1421d3090–0x1421d88c0',
             'Zone 5: "the flatten/fixup serializer + the error-formatter belt + the string codec + '
             'the second store\'s \'RAPS\' document builder"; the record names the id-obfuscation '
             'codec FUN_1421d9740/0x1421d9860 (T192-2) as the second store\'s on-disk grammar.')]
    )

    entity(
        'Id-obfuscation codec (XOR + byte-reverse document ids)',
        'construct',
        ['the 64-bit id obfuscation codec (pass 192 zone 6, T192-2)',
         'the FUN_1421d9740/FUN_1421d9860 pair'],
        'The second store\'s document-id codec: x ^ (type@+0x30 duplicated) ^ store+0xc0, then '
        'byte-reverse — "stored document ids are obfuscated + reversed" (the record\'s T192-2, '
        'recorded for the docs page as the format\'s on-disk grammar; the sibling sites '
        'FUN_1421d9860 cover the pair arrays).',
        'evidence', '0x1421d9740', '0x1421d9860', 192,
        'Generated data-schema (STU) descriptor tier',
        [occ(P, '0x1421d9740–0x1421d9860',
             'Zone 6: "the 64-bit id obfuscation codec — x ^ (type@+0x30 duplicated) ^ store+0xc0, '
             'then byte-reverse (stored document ids are obfuscated + reversed)".')]
    )

    entity(
        'Entity/session runtime (0x3068-B entities, 4-state lifecycle)',
        'subsystem',
        ['the entity/session runtime (pass 192 zones 7-8, opened at 0x1421dde0)',
         'the entity lifecycle state machine master FUN_1421e1e40'],
        'The entity/session tier that consumes the schema API: 0x3068-B entities, the 4-state '
        'lifecycle machine at +0x3060 (0 pending / 1 spawn / 2 frame update / 3 destroy — the '
        'lifecycle master FUN_1421e1e40 8,297 B); the 13-entry subsystem vcall chain '
        '&DAT_1441e3da0..3e08; the generational (idx|gen)<<8|slot handle tables '
        '_DAT_143aa88a8/b8/c8 and _DAT_143aa88d8/e8/f8 (the alloc/free pair FUN_1421e1040/'
        '0x1421e1100); the entity factory FUN_1421e2760 (FUN_141baff30(0x3068, 0)) and the ctor '
        'FUN_1421f1030; the entity destroy/release pair FUN_1421e28f0/0x1421e1bd0; the full '
        'session shutdown master FUN_1421e1870 (with the teConfigVarValue leak dumps) and the '
        'session init master FUN_1421e19e0; the session event handler FUN_1421e0060; the '
        'graphics-settings/aspect poller FUN_1421e2fb0; and the aspect/FOV math FUN_1421dfb90 '
        '(the atan-style polynomial over the _DAT_142f88c08..c40 bank).',
        'evidence', '0x1421dde70', '0x1421e3b60', 192, 'Engine and runtime below the UI',
        [occ(P, '0x1421dde70–0x1421e3b60',
             'Zone 7: "the entity/session runtime + the STU value-getter belt"; the reading-state '
             'note: "The entity/session runtime opens at 0x1421dde0: 0x3068-B entities, 4-state '
             'lifecycle machine at +0x3060, the 13-entry subsystem vcall chain '
             '&DAT_1441e3da0..3e08, the generational ... handle tables ... and the '
             '_DAT_1441e3d90 object manager".')]
    )

    entity(
        'STU field access API (resolver + getter/setter belts)',
        'component',
        ['the STU field access API (pass 192 zones 7-8)',
         'the 41-caller field resolver FUN_1422544f0 + the type-tagged getter/setter belts'],
        'The field API the whole game uses: the resolver FUN_1422544f0 (the 41-caller field '
        'resolver, the top call target — body forward @~1637); the type-tagged getter belt '
        'FUN_1421e3250..0x1421e3b60 (type-6 int x35, type-8 x137, type-0xf u64 x168, type-10 '
        'string x59, the RGBA float->byte mirror, the byte getter x149, the string getter x43, '
        'the u64 getter, the enum/object getter x72); the setter mirror '
        'FUN_1421e41d0..0x1421e4a30 (type-1 bool x361, type-8 int x272, type-10 string x275, '
        'object set x224, enum set x172, the handle-with-exists-check getter x435, the +0xe '
        'offset resolve x502); the notify-post trio FUN_1421e5310/0x1421e5370/0x1421e53d0; the '
        'component attach (__RegisterWaitForSingleObject-named, 177 callers) and the '
        'component-release master FUN_1421e52a0 (7,641 B, 201 callers); the arena-string pool '
        'FUN_1421e54e0..0x1421e55e0; the size-class pool allocator FUN_1421e5880/0x1421e5a20 '
        '(0x100..0x1b classes); the component-pool get-or-create FUN_1421e6160 and the '
        'component-slot allocator FUN_1421e62b0/0x1421e6350 (52 callers); and the property '
        'quintet at the range end FUN_1421e7760..0x1421e8f90 (clone/compare/get/set/ '
        'is-default-by-kind).',
        'evidence', '0x1421e3250', '0x1421e8f90', 192,
        'Entity/session runtime (0x3068-B entities, 4-state lifecycle)',
        [occ(P, '0x1421e3250–0x1421e8f90',
             'Zones 7-8: "the STU value-getter belt" and "the STU field-setter belt + the '
             'component pool/slot kit + the property quintet"; the reading-state note: "The STU '
             'field access API the whole game uses is now mapped: the resolver FUN_1422544f0 + '
             'the type-tagged getter belt (zone 7) and setter belt (zone 8) + the notify trio + '
             'the property quintet at the range end".')]
    )

    # ================= PASS 193 =================
    P = 193
    entity(
        'Type-switched property-cell belt (pass 193 zone 1)',
        'component',
        ['the type-switched property-cell belt (pass 193 zone 1)',
         'the kind-switched release/value-copy pair FUN_1421e93f0/0x1421e97d0'],
        'The property-cell tier: the kind-switched release/value-copy pair '
        'FUN_1421e93f0/0x1421e97d0 (cases 1-0x25/0x7d over the component-slab hash); the 0x30-B '
        'property-cell zeroer FUN_1421e9c50; the map insert/lookup pair FUN_1421e9d80/0x1421e9ed0; '
        'the 0x4/0x8-stride row-array growth pair FUN_1421e9fb0/0x1421ea0b0; the boxed value '
        'out-param FUN_1421ea2c0 (the packed handles <<2|1 / 0xfffffffc00000002|u32); the slot '
        'iterator FUN_1421ea420; the 0x30-cell remove FUN_1421ea4c0; the field set-by-kind triple '
        'FUN_1421ea990..0x1421eab90 (over the DAT_143281554 0x18-stride field rows); the '
        'type-kind resolvers FUN_1421eaeb0/0x1421eaf40 ("the id->type table is 362 entries, '
        'evidence: the <0x16a bound and the *0x18 stride"); the boxed-cell add-or-replace master '
        'FUN_1421eb770 (the 0xf2ff0006/0xf2ff0007 event tags); the per-width row-array inserts '
        'FUN_1421eb9f0..0x1421ebe00; the kind-switched copy-out pair FUN_1421ec110/0x1421ec4e0; '
        'the field default-init/dtor/set-from-boxed/erase/equals family '
        'FUN_1421ec890..0x1421ed270; the +0xe30 sub-object init FUN_1421edbe0; the component '
        'attach FUN_1421ee370 and the create-from-fields FUN_1421ee500; the component release '
        'master FUN_1421ee7d0; and the destroy-and-queue FUN_1421eea00.',
        'evidence', '0x1421e93f0', '0x1421eecd0', 193,
        'Entity/session runtime (0x3068-B entities, 4-state lifecycle)',
        [occ(P, '0x1421e93f0–0x1421eecd0',
             'Zone 1: "the type-switched property-cell belt (direct continuation of pass-192 zone 8: '
             'every getter/setter/clear/compare the STU field API dispatches to, by runtime type '
             'kind)" with the 362-entry id->type table bound quoted.')]
    )

    entity(
        'Session/id-keyed map tier and 0x290000000000000 tag family (pass 193 zone 2)',
        'component',
        ['the session/id-keyed map tier + the 0x290000000000000 tag family (pass 193 zone 2)',
         'the six 0x290000000000000-tagged member walkers FUN_1421f2610..0x1421f3610'],
        'The session map tier: the boxed path resolve family FUN_1421eee50..0x1421ef2e0; the field '
        'set + notify family FUN_1421ef600..0x1421efc50; the 0x0-B entity-view ctor FUN_1421f0160 '
        '(the first tier-2 view object) and the view serialize packer FUN_1421f0280 (the 13 '
        'sub-object pack); the 0x0-B state ctor FUN_1421f0360; the UI-layout config ctor '
        'FUN_1421f0a60 (the 0x41400000 = 12.0f default grid, the XOR-8 pages 0x143aa8918/8920); '
        'the 0x0-B movie-session ctor FUN_1421f0d50; the entity ctor FUN_1421f1030 (the 0x3068-B '
        'entity\'s view/state half with the new obfuscated manager ladder '
        '(_DAT_1439aef88 + 0xb2485ad1cf871d2c ^ 0x89d3e0b8c0994abf) + 0x820b88e340ab6eb0); the '
        'entity dtor FUN_1421f1150; the entity id probe FUN_1421f1210 (the _DAT_1441e3e10 '
        'subsystem registry read as a sorted {id,...,row} table); the subsystem id->tag resolver '
        'FUN_1421f15a0 (returns 0xa88000000000000|u16); the id-keyed object map ops '
        'FUN_1421f17b0..0x1421f1af0; the six 0x290000000000000-tagged member walkers '
        'FUN_1421f2610..0x1421f3610 (the 0x290000000000000|u16 namespace, the '
        'DAT_14414cbe0-gated 0x9a<->0x9b id swap); and the popcount-keyed introsorts '
        'FUN_1421f3fb0/0x1421f4330 (the 0x5555/0x3333/0xf0f/0x101 SWAR ladder).',
        'evidence', '0x1421eed60', '0x1421f4a30', 193,
        'Entity/session runtime (0x3068-B entities, 4-state lifecycle)',
        [occ(P, '0x1421eed60–0x1421f4a30',
             'Zone 2: "the session/id-keyed map tier + the 0x290000000000000 tag family"; the '
             'record notes "the _DAT_1441e3e10 subsystem registry is a sorted {id, ..., row} '
             'table read directly here" and the 0x9a/0x9b swap flag DAT_14414cbe0.')]
    )

    entity(
        'Media/session state machine and stategraph VM (pass 193 zone 3)',
        'component',
        ['the media/session state machine + the stategraph VM (pass 193 zone 3)',
         'the stategraph/behavior-node VM FUN_1421f8d30 (range max 38,281 B)'],
        'The media/session belt: the media error dispatch FUN_1421f4a90 (the movie playback '
        'clock over _DAT_14415f7f8/_DAT_142f80e50); the id-map get-or-create quintet '
        'FUN_1421f5740..0x1421f5c70; the movie-session pack/unpack pair FUN_1421f5ee0/0x1421f5f90; '
        'the session-update masters FUN_1421f65d0/0x1421f6660 ("the session-update pipeline: '
        'prune -> stategraph -> emit -> property-apply -> rebuild"); the media state-machine '
        'dispatch quartet FUN_1421f7790..0x1421f8600 (the full media member grammar); the '
        'stategraph/behavior-node VM FUN_1421f8d30 (38,281 B, the range max — the 0x10-stride '
        'input row walk, the node-kind switch 0x56/0x59/0x5a/0x5c/0x5d/0x5f/0x68/0xf1/0xf2/0xfd/'
        '0x108..0x10b/0x113/0x135 with the NEW -0xae502812aa7333 -> *-0x3b314601e57a13ad hash '
        'variant, the 0x1441e5be0/0x1441e6020 dispatch tables); and the id-keyed UI accumulator '
        'FUN_1421faa60 (30,953 B — the UI dirty-row accumulator that feeds FUN_1421fc9d0).',
        'evidence', '0x1421f4a90', '0x1421faa60', 193,
        'Entity/session runtime (0x3068-B entities, 4-state lifecycle)',
        [occ(P, '0x1421f4a90–0x1421faa60',
             'Zone 3: "the media/session state machine + the stategraph VM (range max) + the '
             'id-keyed UI accumulator"; the record names the session-update pipeline order and '
             'the new hash variant alongside the 0x1001 class.')]
    )

    entity(
        'Session-update property-apply and rebuild pipeline (pass 193 zone 4)',
        'component',
        ['the session-update property-apply + rebuild pipeline (pass 193 zone 4)',
         'the rebuild master FUN_1421fc9d0 (37,749 B)'],
        'The pipeline belt: the float-property sync master FUN_1421fbd60 (the 0x1421e7xxx '
        'UI-property cell family read in bulk as callee bodies); the rundown-list rebuild '
        'FUN_1421fc4e0; the rebuild master FUN_1421fc9d0 (37,749 B — states "same-cursor" vs '
        '"reset", the member walk, the deferred stack, the accumulator call, the popcount sort, '
        'the rebuild\'s emit tail); the cursor/aspect state master FUN_1421fea00 (27,926 B); the '
        '0x1e8-B slot release FUN_1421ffef0; the 1/x float2 window resolver FUN_1422001c0 (the '
        'rcpss Newton _DAT_1433a4b20); the aspect->pixel resolver FUN_1422003b0 (the 16:9/9:16 '
        'letterbox math); the change-list add trio FUN_142200470..0x142200700; the 0x38-B '
        'object-mgr ctor FUN_1422008f0 (the PTR_FUN_142fbeff0 vt stamp); the 13-subsystem init '
        'cascade FUN_142200990; the movie-entity ctor FUN_142200d60 (the 0x5c60-B double arena, '
        'the XOR-8 pages 0x143aa8988/89a0, "the first 0xdead free-list poison stamps in this '
        'range"); the movie play/stop master FUN_142201030 ("the pass-192 13-entry subsystem '
        'chain read as a loop"); and the movie worker drain FUN_1422010d0.',
        'evidence', '0x1421fbd60', '0x142201200', 193,
        'Entity/session runtime (0x3068-B entities, 4-state lifecycle)',
        [occ(P, '0x1421fbd60–0x142201200',
             'Zone 4: "the session-update property-apply + rebuild pipeline"; the record reads '
             'the 0x1421e7xxx UI-property family "in bulk as callee bodies" and names the 0xdead '
             'poison + the 13-subsystem chain loop.')]
    )

    entity(
        'Movie playback state machine (\'MP-%03d\' trace system)',
        'component',
        ['the movie playback state machine (pass 193 zones 4-6)',
         'the movie playback/\'MP-%03d\' state machine (record\'s named subsystem)'],
        'The movie subsystem: the movie-entity ctor FUN_142200d60 (0x5c60-B double arena, the '
        'stream ctor with the callback pair, the 0xdead poison stamps); the frame pump '
        'FUN_142200fb0; the play/stop master FUN_142201030 (the 10-slot search, the 0x3050/0x3052/'
        '0x3059 state bytes); the update quartet FUN_142205d80..0x142206ab0 (the "Finished movie '
        'playback [Trace ID %s] without error / ... with error: %u" literals — the movie trace '
        'system); the 0x98-slot event/state ops FUN_1422051f0..0x1422055f0 (the "MP-%03d" and '
        '".%03d" name formats with FUN_141bb96d0 — the movie playback name format); the movie '
        'post master FUN_142207000 (the LOCK-guarded 0x400 barrier — the pass-154 lazy-init '
        'pattern); the movie slot change-list apply FUN_142205670; and the movie-clock resolver '
        'FUN_1422142c0 (the range end, the boxed clock post — the movie tick tail). The record '
        'names it "a self-contained subsystem: ... the movie playback closes here as a named '
        'subsystem (evidence: the trace strings + the complete state machine; inference: '
        '"movie" naming from the \'MP-\'/\'movie playback\' literals)".',
        'evidence', '0x142200d60', '0x1422142c0', 193, None,
        [occ(P, '0x142200d60', None, 1606, 1606,
             'The record: "FUN_142200d60 the movie-entity ctor (the 0x5c60-B double arena ... the '
             'first 0xdead free-list poison stamps in this range appear at FUN_142205060/'
             'FUN_14220a680: *(u16*)(p+6) = 0xdead)".'),
         occ(P, '0x1422051f0–0x142207110', None, 1607, 1608,
             'Zones 5-6: the record\'s movie-tier items — "the update quartet FUN_142205d80/0x1422064b0/'
             '0x142206350/0x142206ab0 ... the movie trace system" and "the 0x98-slot event/state '
             'ops ... \\"MP-%03d\\" the movie playback name format".')]
    )

    entity(
        'UI-layout geometry and text-measure solver tier (pass 193 zones 5, 7-8)',
        'component',
        ['the UI-layout geometry tier + the text-measure/layout-solver close (pass 193)',
         'the size distribution master FUN_1422101c0 (27,166 B)'],
        'The layout belt: the UI-layout constraint resolver family FUN_1422030b0..0x1422049b0 '
        '(the 0x34-B {float4,flags} rows at kind-0x20 slots, the layout property ids '
        '0x137..0x146); the 0x24-B float4 row solver FUN_1422024c0; the 0x48-row vector move '
        'FUN_142202a80 (9,132 B); the four z-order introsorts FUN_14220df60..0x14220eb80 '
        '(key +0x1c float with the kind-2/0xb special cases); the text-measure resolve '
        'FUN_14220f180; the 0x1c-B text-layout master FUN_14220f4f0; the text constraint re-solve '
        'FUN_142211400 and the distribute pass FUN_142211830; the row solver with overflow '
        'redistribute FUN_142211bd0 (11,616 B); the text-tree split FUN_142212370; the '
        'text-layout solver family FUN_142212730..0x142214220; and the size distribution master '
        'FUN_1422101c0 (27,166 B — the three-way distribution: scale-all via rcpss Newton, '
        'distribute by (max-cur) share, the sort + walk).',
        'evidence', '0x1422012f0', '0x1422142c0', 193, None,
        [occ(P, '0x1422012f0–0x1422049b0', None, 1607, 1607,
             'Zone 5: "the UI-layout geometry tier ... the UI-layout constraint resolver family" '
             'with the 0x137..0x146 layout property ids.'),
         occ(P, '0x14220f020–0x1422142c0', None, 1610, 1610,
             'Zone 8: "the text-measure/layout-solver close + the box-tree resize master + the '
             'range-end resolver pair"; the record names the size distribution master '
             'FUN_1422101c0 27,166 B with the three-way distribution law.')]
    )

    entity(
        'Component dispatch/accessor belt (member-id grammar, pass 193 zones 6-7)',
        'component',
        ['the component dispatch/accessor belt (pass 193 zones 6-7)',
         'the ~50-body component dispatch/accessor belt FUN_142207db0..FUN_14220aa10'],
        'The accessor belt: every one of the ~50 zone-6 bodies (FUN_142207db0..0x14220aa10) is the '
        'same shape — func_0x0001421ef080-resolved 0x1421e6350 slot, func_0x0001421e67f0 cell, '
        'boxed value, out-cell, the 0x0/0x1/0x2/0x8/0x10/0x18/0x20/0x28/0x38/0x48/0x70/0x98/0xa0 '
        'slot kinds, the 0x55/0x5e/0x60/0x61/0x62/0x65/0x66/0x67/0x99/0x100 row ids — "the '
        'member-id grammar of the entity component API"; plus the draw-list emit FUN_142208df0; '
        'the zone-7 switch belt FUN_14220b1b0/0x14220b280 (the 0x6a..0x95 row-id switch); the '
        '0xa0-slot ctor FUN_14220bab0 (the 0x41200000-class default float grid); the recursive '
        'row-layout solver with color emit FUN_14220bd70..0x14220c270; the 0x1c-B draw-list tree '
        'walk FUN_14220c380; the 0x158-slot boxed-object read FUN_14220d410 (the 0xf-nibble tag '
        'decode); the 0x10-stride resize FUN_142168660-law family; and the far-window entry '
        'FUN_142208af0 (its three non-call stamps reach 0x1422826ef — the 0x14228xxxx listener '
        'belt, pointers not coverage).',
        'evidence', '0x142205ca0', '0x14220eb80', 193, None,
        [occ(P, '0x142205ca0–0x14220eb80', None, 1608, 1609,
             'Zones 6-7: "the component dispatch/accessor belt ... every one the same shape: the '
             'member-id grammar of the entity component API; the record lists the slot-kind and '
             'row-id sets in full.')]
    )
