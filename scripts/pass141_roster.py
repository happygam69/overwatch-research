#!/usr/bin/env python3
"""Pass-141 roster extractor: pulls the per-body facts from chunks 1189-1196.

Three rosters, each entry read from the body's own decompiled text:
  1. delta serializers (chunks 1189-1191 + FUN_1419ff1b0): stride, per-row
     serializer, error root
  2. rebuild/merge masters (FUN_141a01180..FUN_141a189c0): stride, per-row
     decoder, error root
  3. per-row decoders (FUN_141a18dc0..): size, nested calls of interest
Stdout only; read-only."""
import re
import sys

CHUNKS = range(1189, 1197)


def bodies(path):
    """Yield (addr, size_line, text) per function in a chunk file."""
    cur = None
    buf = []
    with open(path) as fh:
        for line in fh:
            m = re.match(r'^// (?:0000(\w+))_FUN_(\w+)  \((\d+) B\)', line)
            if m:
                if cur:
                    yield cur, buf
                cur = (m.group(2), m.group(3))
                buf = [line]
            elif cur:
                buf.append(line)
                if line.startswith('}') and len(buf) > 5:
                    # end of a top-level function body (column 0 brace)
                    yield cur, buf
                    cur = None
    if cur:
        yield cur, buf


def main():
    out = []
    for n in CHUNKS:
        path = 'chunks/chunk_%04d.txt' % n
        for (addr, size), text in bodies(path):
            body = ''.join(text)
            # keyed-set delta serializer: (set, writer, err, errArg) grammar,
            # calls a FUN_141a[bc]... row serializer after writing the id
            m = re.search(r'FUN_(141a\w+)\(lVar\w+,param_2,param_3\);', body)
            ser = m.group(1) if m else None
            m = re.search(r'func_0x0001421d6bd0\(param_3,(?:uVar\w+|1),param_4?,&DAT_(\w+),0\);', body) or \
                re.search(r'func_0x0001421d6bd0\(param_3,1,0,&DAT_(\w+),0\);', body)
            root = m.group(1) if m else None
            # stride: additive qword form or multiplicative byte form
            stride = None
            m = re.search(r'plVar2\d? = plVar2\d?(?: \+ 0x(\w+))?(?: \+ (?:99|0x(\w+)))?;', body)
            m2 = re.search(r'plVar\d+ = plVar\d+ \+ (0x\w+|\d+);\n', body)
            m3 = re.search(r'\* (0x\w+|\d+) \+ \*plVar\d+;', body)
            m4 = re.search(r'\+ \(longlong\)\(?[a-z]*\)?[a-zA-Z\d]* \* (0x\w+|\d+);', body)
            # rebuild master: decoder call local_80 = FUN_141a1xxxx(...)
            mdec = re.search(r'FUN_(141a\w+)\(lVar\w+ ?,uVar\w+ ?,&DAT_(\w+)\);', body)
            if ser and 'func_0x0001421d6a90' in body and '_DAT_143f' in body:
                continue  # row driver handled separately
            if mdec and 'FUN_141950130' in body:
                mstr = re.search(r'uVar15 = uVar15 \+ (0x\w+|\d+);', body)
                if not mstr:
                    mstr = re.search(r'uVar8 = local_b8 \+ (0x\w+|\d+);', body)
                stride = mstr.group(1) if mstr else '?'
                if stride.isdigit():
                    stride = '0x%x' % int(stride)
                out.append('MASTER %s size=%s stride=%s dec=FUN_%s root=%s' % (
                    addr, size, stride, mdec.group(1), mdec.group(2)))
                continue
            if ser and root:
                # stride: same-var qword-typed pointer increment (x8), or the
                # multiplicative byte form (longlong)idx * stride + base
                madds = [m.group(2) for m in
                         re.finditer(r'plVar(\d+) = plVar\1 \+ (0x\w+|\d+);', body)]
                madds = [s for s in madds if int(s, 0) != 1]
                madd = madds[0] if madds else None
                mmul = re.search(r'(?:pl|l)Var\d+ = (?:pl|l)Var\d+ \+ \(longlong\)\w+ \* (0x\w+|\d+)', body)
                if madd:
                    q = int(madd, 0)
                    stride = '0x%x' % (q * 8)
                elif mmul:
                    stride = mmul.group(1)
                    if stride.isdigit():
                        stride = '0x%x' % int(stride)
                else:
                    stride = '?'
                out.append('DSER  %s size=%s stride=%s ser=FUN_%s root=%s' % (
                    addr, size, stride, ser, root))
                continue
            if root and 'FUN_1406264c0' in body and '0xbb' in body:
                mcell = re.search(r'_DAT_(\w+);', body)
                mcell2 = re.search(r'_DAT_(\w+) != 0', body)
                cell = (mcell2 or mcell).group(1) if (mcell2 or mcell) else '?'
                out.append('DRIVER %s size=%s cell=%s/%s ser=%s root=%s' % (
                    addr, size, cell,
                    (mcell.group(1) if mcell else cell), ser, root))
                continue
            # decoder: rebuilds row version at +0x40, canary-checked
            if 'func_0x0001421d6880' in body and ('+ 0x40' in body):
                nested = sorted(set(re.findall(r'FUN_(141a\w+)\(param_1 \+ (0x\w+|\d+)', body)))
                idsrc = re.findall(r'FUN_(141a5\w+)\(\)', body)
                out.append('DEC   %s size=%s nested=%s id_far=%s' % (
                    addr, size, ','.join('%s@+%s' % t for t in nested) or '-',
                    ','.join(idsrc) or '-'))
                continue
            # checksum accumulators / reserves / resize / other small bodies
            if 'FUN_142693840' in body:
                out.append('CKSUM %s size=%s' % (addr, size))
            elif 'func_0x000141c23490' in body and 'FUN_141baff30' in body:
                out.append('RSRV  %s size=%s' % (addr, size))
            elif 'FUN_141c23430' in body:
                out.append('RESZ  %s size=%s' % (addr, size))
            else:
                out.append('OTHER %s size=%s' % (addr, size))
    print('\n'.join(out))
    print('total %d entries' % len(out))


if __name__ == '__main__':
    sys.exit(main())
