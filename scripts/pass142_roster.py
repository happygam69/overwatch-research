#!/usr/bin/env python3
"""Read-only roster extractor for pass 142 (chunks 1197-1204).

Classifies every corpus entry in the range into the three bands seen in the read:
  dec   = per-row decoder (one arg, rebuild id @+0x58 + version @+0x40 in place)
  vfy   = verify/audit master (6-arg walk: recompute per-row digest, report mismatch)
  mmg   = merge driver (3-arg: scratch + per-row decoder call + hash-C insert/merge)
plus small one-off forms. Prints one line per function; summary counts at the end.
"""
import re
import sys

CHUNKS = list(range(1197, 1205))

def bodies():
    for c in CHUNKS:
        with open(f"chunks/chunk_{c:04d}.txt", encoding="utf-8", errors="replace") as f:
            text = f.read()
        for m in re.finditer(r"^// 0000000141a[0-9a-f]+_(FUN_141a[0-9a-f]+) .*\n"
                             r"// (141a[0-9a-f]+) \1 size=(\d+) callers=(\d+) callees=(\d+).*\n"
                             r"(?:^/\*.*?\*/\n)*?^void \1\(([^)]*)\)\n\n\{",
                             text, re.M | re.S):
            addr, size, callers, callees, sig = m.group(2), m.group(3), m.group(4), m.group(5), m.group(6)
            # body until the next entry header (or EOF)
            rest = text[m.end():]
            stop = re.search(r"^// 0000000141a[0-9a-f]+_FUN_", rest, re.M)
            body = rest[:stop.start()] if stop else rest
            yield c, addr, int(size), int(callers), int(callees), sig, body

def classify(body):
    # decode-in-place drivers call FUN_141a18xx..FUN_141a21xx / 55cd0 / 56b60.. per row
    if re.search(r"FUN_141a(?:1[89a-f]|2[01])[0-9a-f]{3}\(.*param_2,&DAT_", body) \
       and re.search(r"local_[0-9a-f]+ = FUN_141a[0-9a-f]+\(l?Var[0-9]+, ?param_2, ?&DAT_", body):
        return "mmg"
    if "func_0x0001421d6c30" in body or "func_0x0001421d6bb0" in body:
        return "vfy"
    if re.search(r"\*\((?:undefined8|longlong) ?\*\)\(param_1 \+ 0x40\) = ", body):
        return "dec"
    return "dec"  # single-row decoders write +0x40 via local_58[0]; all here do

def main():
    rows = []
    for c, addr, size, callers, callees, sig, body in bodies():
        # decoder call in mmg band: FUN_141aXXXX(lVarN,param_2,&DAT_...)
        dec = re.findall(r"FUN_(141a[0-9a-f]{6})\((?:l?Var[0-9]+|uVar[0-9]+), ?param_2, ?&DAT_", body)
        kind = classify(body)
        roots = sorted(set(re.findall(r"DAT_(143f[0-9a-f]+)", body)))
        root = "&" + roots[0] if roots else "-"
        rows.append((c, addr, size, callers, callees, kind, dec[0] if dec else "-", root,
                     len(re.findall(r"FUN_1426936b0", body))))
    for r in rows:
        print(f"{r[5]:4s} {r[1]} chunk={r[0]} size={r[2]} callers={r[3]} callees={r[4]} "
              f"dec={r[6]} root={r[7]} hashsteps={r[8]}")
    kinds = {}
    for r in rows:
        kinds[r[5]] = kinds.get(r[5], 0) + 1
    print("## summary:", " ".join(f"{k}={v}" for k, v in sorted(kinds.items())),
          f"total={len(rows)}")

if __name__ == "__main__":
    main()
