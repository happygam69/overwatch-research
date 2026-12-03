#!/usr/bin/env python3
"""fam_1134_1141.py — d4f70 argument-family scan for chunks 1142-1149 (pass 135).

Extracts, from the raw chunk text, the 6th argument (arg position 6, after
`&DAT_..., page, hash, 0, offset`) of every `func_0x0001421d4f70(...)` call,
plus the 7th (type) and 8th (width) arguments, and tabulates the families.
"""
import re
import collections
import sys

CHUNKS = range(1142, 1150)
# d4f70(&DAT_..., &DAT_..., HASH, 0, OFFSET, SIXTH, TYPE, WIDTH)
# SIXTH is the token right after the offset token; offsets may be decimal
# (200, 400) or hex (0x68, 0xc0).
CALL_RE = re.compile(
    r"func_0x0001421d4f70\(\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+?),\s*"
    r"([^,]+?),\s*(?:([^,]+?),\s*)?([^)]+)\)"
)

sixth = collections.Counter()
typearg = collections.Counter()
width = collections.Counter()
n_calls = 0
for c in CHUNKS:
    path = f"chunks/chunk_{c}.txt"
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    for m in CALL_RE.finditer(text):
        n_calls += 1
        sixth[m.group(6).strip()] += 1
        if m.group(7):
            typearg[m.group(7).strip()] += 1
        width[m.group(8).strip()] += 1

print(f"calls matched: {n_calls}")
print("6th-arg family (count|flags bitfield):")
for k, v in sixth.most_common():
    print(f"  {k} x{v}")
print("7th-arg (type) family:")
for k, v in typearg.most_common():
    if k != "uVar1":
        print(f"  {k} x{v}")
print(f"  uVar1 x{typearg['uVar1']}")
print("8th-arg (width) family:")
for k, v in width.most_common():
    print(f"  {k} x{v}")

# Locate every non-2 width row (function + call) — the width family widened
# in passes 131-132 (4/8/0 beside the constant 2 of passes 95-130).
CALL_RE2 = re.compile(
    r"func_0x0001421d4f70\(\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+?),\s*"
    r"([^,]+?),\s*([^,]+?),\s*([^)]+)\)"
)
print("non-2 width rows:")
for c in CHUNKS:
    with open(f"chunks/chunk_{c}.txt", encoding="utf-8", errors="replace") as f:
        cur = None
        for ln in f:
            m2 = re.match(r"// ([0-9a-f]+)_FUN_", ln)
            if m2:
                cur = m2.group(1)
            m = CALL_RE2.search(ln)
            if m and m.group(8).strip() != "2":
                print(f"  chunk {c} FUN_{cur} w={m.group(8).strip()}: {ln.strip()[:150]}")
