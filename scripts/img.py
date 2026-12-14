#!/usr/bin/env python3
"""Raw image bytes from the client image only. stdlib only.

The client image (`image/Overwatch_clean.exe`, 65 MB) lives in this repo. Records
quote raw bytes at VAs -- XOR-8 pages, pointer/float tables, the whole `.pdata`
unwind table -- and every script reads them through `read()` below, straight out
of the image. The PE header is parsed from the image itself, so there is no
separate `pe.json` and no slice store to keep in sync.

usage (from work/flood/):
    python scripts/img.py stats       # image path, identity, section table
    python scripts/img.py selftest    # decode the pages pass 77 quoted

`OW_IMAGE` overrides the default path (`image/Overwatch_clean.exe`). Read-only.
"""
import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
STORE = os.path.join(ROOT, "image")
IMAGE = os.environ.get("OW_IMAGE", os.path.join(STORE, "Overwatch_clean.exe"))

# The two artifacts of this build. They are byte-identical everywhere except `.text`: in
# the retail exe `.text` is encrypted (7.98 bits/byte), .rdata/.data/.pdata are plaintext.
# So the retail exe can serve every data-section read; code bytes must come from the clean
# (unpacked memory) image.
CLEAN_SHA = "e02f89fd1df5512b329498780db9f99164f6bb676ea9ecdf1feffa74d63e5037"
SHIPPED_SHA = "e4472f75a11f035c5854f8eed41c1388878b517ec4f64258316bdcc132e49cd5"

_pe = None
_image = False          # False = not loaded yet, None = absent
_sha = False            # False = not computed yet, None = no image
_warned = False


def image():
    """Whole image bytes, or None if the file is absent."""
    global _image
    if _image is False:
        try:
            with open(IMAGE, "rb") as fh:
                _image = fh.read()
        except OSError:
            _image = None
    return _image


def pe():
    """{'name', 'base', 'size', 'sha256', 'sections': [[name, va, vsize, rawsize, rawoff], ...]}

    The section table is parsed from the image itself -- no `pe.json` is needed.
    """
    global _pe
    if _pe is None:
        d = image()
        if d is None:
            raise SystemExit("no image at %s -- place Overwatch_clean.exe in image/ "
                             "(or set OW_IMAGE)" % IMAGE)
        peoff = struct.unpack_from("<I", d, 0x3C)[0]
        nsec = struct.unpack_from("<H", d, peoff + 6)[0]
        optsz = struct.unpack_from("<H", d, peoff + 20)[0]
        magic = struct.unpack_from("<H", d, peoff + 24)[0]
        base = struct.unpack_from("<Q" if magic == 0x20B else "<I", d,
                                  peoff + 24 + (0x18 if magic == 0x20B else 0x1C))[0]
        off = peoff + 24 + optsz
        secs = []
        for _ in range(nsec):
            name = d[off:off + 8].rstrip(b"\0").decode("ascii", "replace")
            vsz, va, rsz, raw = struct.unpack_from("<IIII", d, off + 8)
            secs.append([name, base + va, vsz, min(rsz, vsz or rsz), raw])
            off += 40
        _pe = {"name": os.path.basename(IMAGE), "base": base, "size": len(d),
               "sha256": hashlib.sha256(d).hexdigest(), "sections": secs}
    return _pe


def sections():
    return [tuple(s) for s in pe()["sections"]]


def section_at(va):
    for s in sections():
        if s[1] <= va < s[1] + max(s[2], s[3]):
            return s
    return None


def section(name):
    """(va, virtual_size, file_size, raw_offset) or None."""
    for s in sections():
        if s[0] == name:
            return s[1:]
    return None


def sha():
    """sha256 of the reachable image (cached), or None."""
    global _sha
    if _sha is False:
        d = image()
        _sha = hashlib.sha256(d).hexdigest() if d else None
    return _sha


def build():
    """'clean' (full image), 'shipped' (retail exe: data sections only), or None."""
    s = sha()
    if s is None:
        return None
    if s == SHIPPED_SHA:
        return "shipped"
    if s == CLEAN_SHA:
        return "clean"
    return None


def _warn_shipped():
    global _warned
    if not _warned:
        _warned = True
        sys.stderr.write("img: image is the retail Overwatch.exe -- .text is encrypted there, "
                         "data sections only (use the clean image for code bytes)\n")


def read(va, n):
    """n file-backed bytes at va from the image; None if unmapped/out of range."""
    if n <= 0:
        return b""
    d = image()
    if d is None:
        raise SystemExit("no image at %s -- place Overwatch_clean.exe in image/ "
                         "(or set OW_IMAGE)" % IMAGE)
    b = build()
    if b is None:
        raise SystemExit("image at %s is sha256 %s..., neither Overwatch_clean.exe (%s...) "
                         "nor Overwatch.exe (%s...) -- point OW_IMAGE at the right build"
                         % (IMAGE, (sha() or "")[:16], CLEAN_SHA[:16], SHIPPED_SHA[:16]))
    s = section_at(va)
    if s is None or va - s[1] + n > s[3]:
        return None
    if b == "shipped" and s[0] == ".text":
        _warn_shipped()
        return None
    o = s[4] + va - s[1]
    return d[o:o + n]


def cstring(va, limit=96):
    """NUL-terminated printable ASCII at va, or None."""
    raw = read(va, limit)
    if raw is None:
        return None
    end = raw.find(b"\0")
    if end < 0:
        return None
    raw = raw[:end]
    return raw.decode("ascii") if raw and all(9 <= b <= 0x7E for b in raw) else None


SELFTEST = [(0x143872f70, "This console command is configured incorrectly"),
            (0x143872fe0, "This console command does not take arguments"),
            (0x143873020, "Values for entity %s, instance %d"),
            (0x143873060, "[%d]: (No output variable)"),
            (0x143873088, "[%d]: %s"),
            (0x1438730a0, "Expected at least %d argument%s")]


def cmd_selftest(argv):
    """The image must still yield the pages pass 77 quoted."""
    bad = 0
    for va, want in SELFTEST:
        raw = read(va, 0x10)
        if raw is None:
            print("MISSING page 0x%x -- check the image at %s" % (va, IMAGE))
            bad += 1
            continue
        key = raw[:8]
        n = struct.unpack_from("<Q", raw, 8)[0] & 0xFFFFFF
        ct = read(va + 0xC, n)
        text = bytes(b ^ key[i & 7] for i, b in enumerate(ct or b"")) if ct else b""
        ok = text.startswith(want.encode()) and len(text) == n
        print("%s 0x%x  %r" % ("ok  " if ok else "FAIL", va, text[:60]))
        bad += not ok
    pd = section(".pdata")
    print("%s .pdata table %d records"
          % ("ok  " if read(pd[0], 12) else "FAIL",
             (pd[2] // 12) if read(pd[0], 12) else 0))
    print("-- selftest %s" % ("passed" if not bad else "%d failure(s)" % bad))
    return 1 if bad else 0


def cmd_stats(argv):
    d = image()
    print("image path  %s" % IMAGE)
    if d is None:
        print("image       MISSING -- place Overwatch_clean.exe in image/ (or set OW_IMAGE)")
        return 0
    print("image       present  %d B" % len(d))
    print("build       %s" % (build() or "UNKNOWN"))
    print("sha256      %s" % sha())
    for name, va, vsz, rsz, raw in sections():
        if va:
            print("  %-8s 0x%x  %d B (raw %d B @ 0x%x)" % (name, va, vsz, rsz, raw))
    return 0


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("stats")
    sub.add_parser("selftest")
    a = ap.parse_args(argv)
    if a.cmd == "selftest":
        return cmd_selftest(a)
    return cmd_stats(a)


if __name__ == "__main__":
    sys.exit(main())
