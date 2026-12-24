#!/usr/bin/env python3
import argparse
import os
import struct
import subprocess
import zipfile

LIBS = {
    'libpdfmaps.so': 'mem_pdfmaps.bin',
    'libhermes.so': 'mem_libhermes.bin',
    'libreactnative.so': 'mem_libreactnative.bin',
}


def adb(*args, text=False):
    return subprocess.run(
        ['adb', *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=text,
    )


def entry_ranges(path):
    ranges = {}
    with zipfile.ZipFile(path) as z, open(path, 'rb') as f:
        for name in LIBS:
            entry = f'lib/arm64-v8a/{name}'
            info = z.getinfo(entry)
            f.seek(info.header_offset)
            hdr = f.read(30)
            nl, el = struct.unpack_from('<HH', hdr, 26)
            if info.compress_type != 0:
                raise SystemExit(f'compressed library: {entry}')
            start = info.header_offset + 30 + nl + el
            ranges[name] = (start, start + info.file_size)
    return ranges


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--package', default='com.Avenza')
    ap.add_argument('--pid')
    ap.add_argument('--out', default='work')
    ap.add_argument('--arm64', default=os.environ.get('ARM64_APK', 'com.Avenza.config.arm64_v8a.apk'))
    args = ap.parse_args()
    pid = args.pid or adb('shell', 'pidof', args.package, text=True).stdout.split()[0]
    if not pid.isdigit():
        raise SystemExit(f'bad pid: {pid}')
    ranges = entry_ranges(args.arm64)
    maps = adb('shell', 'cat', f'/proc/{pid}/maps', text=True).stdout.splitlines()
    found = {name: [] for name in LIBS}
    for line in maps:
        parts = line.split(None, 5)
        if len(parts) < 6:
            continue
        rng, perms, offset, dev, inode, path = parts
        if not perms.startswith('r'):
            continue
        start, end = (int(x, 16) for x in rng.split('-'))
        base = os.path.basename(path)
        if base in LIBS:
            found[base].append((start, end))
            continue
        if not path.endswith('/split_config.arm64_v8a.apk'):
            continue
        off = int(offset, 16)
        for name, (lo, hi) in ranges.items():
            if lo <= off < hi:
                found[name].append((start, end))
                break
    os.makedirs(args.out, exist_ok=True)
    for name, outname in LIBS.items():
        ms = found[name]
        if not ms:
            raise SystemExit(f'missing mapping: {name}')
        bias = min(start for start, _ in ms)
        outpath = os.path.join(args.out, outname)
        with open(outpath, 'wb') as f:
            for start, end in sorted(ms):
                if start % 4096 or end % 4096:
                    raise SystemExit(f'unaligned mapping: {name} {start:x}-{end:x}')
                skip = start // 4096
                seek = (start - bias) // 4096
                count = (end - start) // 4096
                data = adb(
                    'exec-out', 'dd', f'if=/proc/{pid}/mem',
                    'bs=4096', f'skip={skip}', f'count={count}',
                ).stdout
                if len(data) != count * 4096:
                    raise SystemExit(f'short read: {name} {start:x} {len(data)} != {count * 4096}')
                f.seek(seek * 4096)
                f.write(data)
        print('wrote', outpath)


if __name__ == '__main__':
    main()
