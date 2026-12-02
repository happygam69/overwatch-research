#!/usr/bin/env python3
"""One-off: d4f70 6th-arg (count|flags) and d4f30 6th-arg (flags) families,
chunks 1086-1093, plus d4f70 8th-arg (width) family. For pass 128 record."""
import re
from collections import Counter

CH = [f"chunks/chunk_{n:04d}.txt" for n in range(1086, 1094)]
body = "".join(open(p, encoding="utf-8", errors="replace").read() for p in CH)

# d4f70(&row,&page,hash,0,OFFSET,CNTFLAGS,type[,width]) — printed args vary; take
# the 3 args after the fixed 0 as cnt/typetail by splitting on commas.
d70 = Counter()
w70 = Counter()
for m in re.finditer(r"func_0x0001421d4f70\(([^;]*?)\);", body):
    args = [a.strip() for a in m.group(1).split(",")]
    if len(args) >= 8:
        d70[args[5]] += 1          # 6th arg = count|flags
        w70[args[7]] += 1          # 8th arg = width
d30 = Counter()
for m in re.finditer(r"func_0x0001421d4f30\(([^;]*?)\);", body):
    args = [a.strip() for a in m.group(1).split(",")]
    if len(args) >= 7:
        d30[args[5]] += 1          # 6th arg = flags
print("d4f70 6th-arg (count|flags):", dict(d70.most_common()))
print("d4f70 8th-arg (width):", dict(w70.most_common()))
print("d4f30 6th-arg (flags):", dict(d30.most_common()))
