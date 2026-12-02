#!/usr/bin/env python3
"""Flag/count census for pass 129 (chunks 1094-1101), after pass 128's
scripts/fam_1086_1093.py. Scans the raw chunk text for d4f30/d4f70 calls and
prints the flag family (d4f30 6th arg) and the count|flags family (d4f70 6th
arg), plus the d4f70 width family."""
import re
import sys
from collections import Counter

CHUNKS = list(range(1094, 1102))
BASE = "chunks/chunk_%04d.txt"

d4f30_flags = Counter()
d4f70_counts = Counter()
d4f70_widths = Counter()
d4f30_calls = 0
d4f70_calls = 0

# func_0x0001421d4f30(&DAT_x,&DAT_y,HASH,0,OFF,FLAG,TYPE)
pat30 = re.compile(
    r"func_0x0001421d4f30\(&DAT_[0-9a-f]+,&DAT_[0-9a-f]+,(0x[0-9a-f]+),"
    r"(?:(-0x[0-9a-f]+|0x[0-9a-f]+),)*?(-0x[0-9a-f]+|0x[0-9a-f]+),"
    r"(?:(-0x[0-9a-f]+|0x[0-9a-f]+),)?")
# simpler: split args
arg30 = re.compile(r"func_0x0001421d4f30\(([^;]*?)\);")
arg70 = re.compile(r"func_0x0001421d4f70\(([^;]*?)\);")

def fields(s):
    out = []
    depth = 0
    cur = ""
    for ch in s:
        if ch == "," and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out

for c in CHUNKS:
    text = open(BASE % c, encoding="utf-8", errors="replace").read()
    for m in arg30.finditer(text):
        a = fields(m.group(1))
        # d4f30(&row,&page,hash,0,offset,flags,type)
        if len(a) >= 7:
            d4f30_calls += 1
            d4f30_flags[a[5]] += 1
    for m in arg70.finditer(text):
        a = fields(m.group(1))
        # d4f70(&row,&page,hash,0,offset,flags|count,type[,count])
        if len(a) >= 8:
            d4f70_calls += 1
            d4f70_counts[a[5]] += 1
            d4f70_widths[a[6]] += 1
        elif len(a) == 7:
            d4f70_calls += 1
            d4f70_counts[a[5]] += 1

print("d4f30 x%d; flags:" % d4f30_calls)
for k, v in sorted(d4f30_flags.items(), key=lambda kv: -kv[1]):
    print("  %-12s x%d" % (k, v))
print("d4f70 x%d; 6th-arg (count|flags) family:" % d4f70_calls)
for k, v in sorted(d4f70_counts.items(), key=lambda kv: -kv[1]):
    print("  %-12s x%d" % (k, v))
print("d4f70 width (7th arg) family (7-arg form only):")
for k, v in sorted(d4f70_widths.items(), key=lambda kv: -kv[1]):
    print("  %-12s x%d" % (k, v))
