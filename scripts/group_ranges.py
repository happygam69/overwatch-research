"""Group ranges/*.md into contiguous, balanced groups of roughly a target size.

Usage:
    python scripts/group_ranges.py [--target-kib 800] [--out ranges_groups]
                                  [--move] [--force]

Files are sorted by name (which is .text address order) and kept whole.
The group count is ceil(total / target); the boundaries are chosen by dynamic
programming to minimize sum of squared deviations from the average group size,
so every group lands near the target instead of leaving a tiny tail group.
"""
import argparse
import json
import math
import os
import shutil
import sys


def partition(sizes, target_bytes):
    total = sum(sizes)
    n = len(sizes)
    k = max(1, math.ceil(total / target_bytes))
    if k > n:
        raise SystemExit('target too small: %d groups requested for %d files' % (k, n))

    pref = [0]
    for s in sizes:
        pref.append(pref[-1] + s)

    INF = float('inf')
    dp = [[INF] * (n + 1) for _ in range(k + 1)]
    prev = [[-1] * (n + 1) for _ in range(k + 1)]
    dp[0][0] = 0

    # cost = (k * group_size - total)^2 -> exact integer, same minimizer as
    # squared deviation from the mean group size.
    for g in range(1, k + 1):
        for i in range(g, n - (k - g) + 1):
            best = INF
            bj = -1
            for j in range(g - 1, i):
                if dp[g - 1][j] == INF:
                    continue
                group_size = pref[i] - pref[j]
                cost = dp[g - 1][j] + (k * group_size - total) ** 2
                if cost < best:
                    best = cost
                    bj = j
            dp[g][i] = best
            prev[g][i] = bj

    bounds = []
    i = n
    for g in range(k, 0, -1):
        j = prev[g][i]
        if j < 0:
            raise SystemExit('no feasible partition')
        bounds.append((j, i))
        i = j
    bounds.reverse()
    return bounds


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='ranges')
    ap.add_argument('--out', default='ranges_groups')
    ap.add_argument('--target-kib', type=float, default=800)
    ap.add_argument('--move', action='store_true', help='move files instead of copying')
    ap.add_argument('--force', action='store_true', help='replace an existing output dir')
    args = ap.parse_args()

    target_bytes = int(round(args.target_kib * 1024))
    names = sorted(
        n for n in os.listdir(args.src)
        if os.path.isfile(os.path.join(args.src, n))
    )
    if not names:
        raise SystemExit('no files in %s' % args.src)
    sizes = [os.path.getsize(os.path.join(args.src, n)) for n in names]
    bounds = partition(sizes, target_bytes)

    if os.path.exists(args.out):
        if not args.force:
            raise SystemExit('%s already exists (use --force to replace)' % args.out)
        shutil.rmtree(args.out)
    os.makedirs(args.out)

    manifest = {
        'source': os.path.abspath(args.src).replace('\\', '/'),
        'target_bytes': target_bytes,
        'total_bytes': sum(sizes),
        'file_count': len(names),
        'group_count': len(bounds),
        'groups': [],
    }
    for idx, (a, b) in enumerate(bounds, 1):
        group_name = 'group_%02d' % idx
        group_dir = os.path.join(args.out, group_name)
        os.makedirs(group_dir)
        files = names[a:b]
        for name in files:
            src = os.path.join(args.src, name)
            dst = os.path.join(group_dir, name)
            if args.move:
                shutil.move(src, dst)
            else:
                shutil.copy2(src, dst)
        size = sum(sizes[a:b])
        manifest['groups'].append({
            'name': group_name,
            'size_bytes': size,
            'size_kib': round(size / 1024.0, 1),
            'file_count': len(files),
            'first_file': files[0],
            'last_file': files[-1],
            'files': files,
        })
        print('%s: %2d files, %7d B = %6.1f KiB  (%s .. %s)' % (
            group_name, len(files), size, size / 1024.0, files[0], files[-1]))

    with open(os.path.join(args.out, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)
    sizes_out = [g['size_bytes'] for g in manifest['groups']]
    print('TOTAL: %d files, %d B = %.1f KiB -> %d groups, avg %.1f KiB (min %.1f, max %.1f)' % (
        len(names), sum(sizes), sum(sizes) / 1024.0, len(bounds),
        sum(sizes) / 1024.0 / len(bounds),
        min(sizes_out) / 1024.0, max(sizes_out) / 1024.0))


if __name__ == '__main__':
    main()
