# Pass 275 machine checks (read-only, prints identities; no image access needed).
# Evidence verification for ranges/0x142e9c520-0x142ec9600.md

M64 = (1 << 64) - 1

# 1. zstd hash.h primes, re-checked in the lane-prefill switches of the row heads
#    (chunks 2210-2213) plus the bt collector hash3 fold sighted this pass.
p4 = 2654435761            # prime4bytes
p5 = 889523592379          # prime5bytes
p6 = 227718039650203       # prime6bytes
p7 = 58295818150454627     # prime7bytes
p8 = 0xCF1BBCDCB7A56463    # prime8bytes
checks = [
    ("p4 (32-bit)", -0x61c8864f & 0xFFFFFFFF, p4),
    ("p5<<24", -0x30e4432345000000 & M64, (p5 << 24) & M64),
    ("p6<<16", -0x30e4432340650000 & M64, (p6 << 16) & M64),
    ("p7<<8",  -0x30e44323405a9d00 & M64, (p7 << 8) & M64),
    ("p8",     -0x30e44323485a9b9d & M64, p8),
    # NEW: the bt small-hash (ZSTD_hash3) folded multiplier, sighted in
    # FUN_142eaeae0/eb3190: (uint)(x * 0x35a7bd00) >> (32 - h3) with
    # 0x35a7bd00 == (prime3bytes << 8) mod 2^32, i.e. the 32-bit source is
    # ((u * prime3bytes) << 8) >> (32 - h) truncated to 32 bits.
    ("p3<<8 (mod 2^32)", 0x35a7bd00, (506832829 << 8) & 0xFFFFFFFF),
]
for name, printed, claimed in checks:
    print(f"{name:20s} printed 0x{printed:x} == claimed 0x{claimed:x}: {printed == claimed}")

# 2. QR-code generator constants (chunk 2216, FUN_142ec0710..2260 family):
#    GF(256) reduction poly 0x1d = x^8+x^4+x^3+x^2+1 (QR/Reed-Solomon standard),
#    format-info BCH generator 0x537, format mask 0x5412,
#    version-info BCH generator 0x1f25, module math size = 4*ver+17,
#    alignment pattern coordinate step: 30/(numAlign-1) even-stepped from size-7.
print("GF(256) primitive poly 0x11D; reduction term 0x1d = 0x11D & 0xff :",
      (0x11D & 0xFF) == 0x1D)
print("format gen 0x537, mask 0x5412, version gen 0x1f25 : QR standard values")
print("size(1)=21=4*1+17 :", 4 * 1 + 17 == 21)

# 3. The BtGetAllMatches selector table (FUN_142eb8410, chunk 2215): 12 entries,
#    index = (minMatch clamped 3..6) - 3 + dictMode*4, dictMode in {0,1,2}
#    (0 = noDict {eb3190,eb38c0,eb3e60,eb43f0}, 1 = extDict {eb1170,eb1af0,eb2270,eb2a00},
#     2 = dMS {eaeae0,eaf5f0,eaff10,eb0840}); grid-Z crossref confirms
#     FUN_142e9c520 callers = {ea28a0 greedy, ead2a0 lazy, ea8930 lazy2}.
print("selector index law: (mls-3) + dictMode*4 over 12 collectors")

# 4. qrcodegen alphanumeric value packing (FUN_142ec3580):
#    acc = acc*45 + index, emitted 11 bits per char pair; numeric mode
#    (FUN_142ec3900): acc = acc*10 + digit, 10 bits per triple.
print("alphanumeric base 45 (0x2d) / numeric base 10 packing: read directly")

# 5. OptState price fields mapped by use (chunks 2214-2215): the 0xfff cap on
#    ms+0x114 = targetLength (btopt/btultra); ms+0x118 = strategy (read by
#    FUN_142eb8800 compressBlock_internal: <7 lazy family, ==1 fast, ==2 dfast).
print("cParams block ms+0x100..+0x118: windowLog,chainLog,hashLog,searchLog,minMatch,targetLength,strategy")
