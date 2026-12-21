#!/usr/bin/env python3
"""Decode the e9 rel32 tail-jump targets of the two no-entry strategy wrappers
at 0x142e79460 and 0x142e81170 (zstd#2 selectBlockCompressor targets).
Reads .text bytes from the committed image via scripts/img.py."""
import re
import sys

sys.path.insert(0, "scripts")
import img  # noqa: E402

W = [
    (0x142e79460, "fast/dfast wrapper"),
    (0x142e794c0, "second switch tree"),
    (0x142e81170, "dfast wrapper"),
    (0x142e811b0, "dfast second tree"),
    (0x142e811f0, "post-dfast stub"),
]
for base, name in W:
    blob = img.read(base, 0x90)
    print(f"== {hex(base)} ({name}) ==")
    # instruction prefix scan: find e9 xx xx xx xx where preceded by a 74/75 branch or sub
    i = 0
    while i < len(blob) - 4:
        if blob[i] == 0xE9:
            rel = int.from_bytes(blob[i + 1:i + 5], "little", signed=True)
            tgt = base + i + 5 + rel
            print(f"  {hex(base + i)}: jmp {hex(tgt)}")
            i += 5
        else:
            i += 1
