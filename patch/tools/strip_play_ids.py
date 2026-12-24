#!/usr/bin/env python3
import struct
import sys
import zipfile

ANDROID_NS = 'http://schemas.android.com/apk/res/android'

REMOVE_META_DATA = {
    'com.android.vending.derived.apk.id',
    'com.android.vending.splits',
    'com.android.vending.splits.required',
    'com.android.stamp.source',
    'com.android.stamp.type',
}
REMOVE_PERMISSIONS = {
    'com.google.android.gms.permission.AD_ID',
    'android.permission.ACCESS_ADSERVICES_AD_ID',
    'android.permission.ACCESS_ADSERVICES_ATTRIBUTION',
    'com.google.android.finsky.permission.BIND_GET_INSTALL_REFERRER_SERVICE',
}


class StringPool:
    def __init__(self, buf, off):
        self.buf = buf
        self.off = off
        typ, hsize, size = struct.unpack_from('<HHI', buf, off)
        assert typ == 0x0001, hex(typ)
        count, style_count, flags, strings_start, styles_start = struct.unpack_from('<IIIII', buf, off + 8)
        self.count = count
        self.flags = flags
        self.utf8 = bool(flags & 0x100)
        self.strings_start = off + strings_start
        self.offsets = [off + strings_start + struct.unpack_from('<I', buf, off + hsize + i * 4)[0]
                        for i in range(count)]

    def get(self, idx):
        if idx == 0xffffffff:
            return None
        pos = self.offsets[idx]
        buf = self.buf
        if self.utf8:
            n = buf[pos]
            pos += 1
            if n & 0x80:
                n = ((n & 0x7f) << 8) | buf[pos]
                pos += 1
            m = buf[pos]
            pos += 1
            if m & 0x80:
                m = ((m & 0x7f) << 8) | buf[pos]
                pos += 1
            return buf[pos:pos + m].decode('utf-8', 'replace')
        n = struct.unpack_from('<H', buf, pos)[0]
        pos += 2
        if n & 0x8000:
            n = ((n & 0x7fff) << 16) | struct.unpack_from('<H', buf, pos)[0]
            pos += 2
        return buf[pos:pos + n * 2].decode('utf-16le', 'replace')


def parse_axml(data):
    typ, hsize, size = struct.unpack_from('<HHI', data, 0)
    assert (typ, hsize) == (0x0003, 8), (hex(typ), hsize)
    assert size == len(data)
    chunks = []
    off = hsize
    pool = None
    while off < size:
        ctype, chsize, csize = struct.unpack_from('<HHI', data, off)
        assert csize >= chsize >= 8
        if ctype == 0x0001 and pool is None:
            pool = StringPool(data, off)
        chunks.append((off, csize, ctype))
        off += csize
    assert off == size
    assert pool is not None
    return pool, chunks


def start_element(data, pool, off):
    _, hsize, csize = struct.unpack_from('<HHI', data, off)
    assert hsize == 16
    ns_idx, name_idx, attr_start, attr_size, attr_count, id_idx, class_idx, style_idx = \
        struct.unpack_from('<IIHHHHHH', data, off + 16)
    attrs = []
    aoff = off + 16 + attr_start
    for _ in range(attr_count):
        ans, aname, raw, vsize, res0, dtype, vdata = struct.unpack_from('<IIIHBBI', data, aoff)
        attrs.append({
            'ns': pool.get(ans), 'name': pool.get(aname),
            'raw': pool.get(raw), 'dtype': dtype, 'data': vdata,
            'value': pool.get(vdata) if dtype == 0x03 else None,
        })
        aoff += attr_size
    return pool.get(name_idx), attrs


def attr_value(attrs, name):
    for a in attrs:
        if a['name'] == name:
            v = a['value'] if a['value'] is not None else a['raw']
            return v
    return None


def strip_manifest(data):
    pool, chunks = parse_axml(data)
    drop = []
    removed = []
    i = 0
    while i < len(chunks):
        off, csize, ctype = chunks[i]
        if ctype == 0x0102:
            name, attrs = start_element(data, pool, off)
            target = None
            if name == 'meta-data':
                v = attr_value(attrs, 'name')
                if v in REMOVE_META_DATA:
                    target = f'meta-data:{v}'
            elif name == 'uses-permission':
                v = attr_value(attrs, 'name')
                if v in REMOVE_PERMISSIONS:
                    target = f'uses-permission:{v}'
            if target:
                depth = 1
                j = i
                while j < len(chunks):
                    o2, s2, t2 = chunks[j]
                    if j > i:
                        if t2 == 0x0102:
                            depth += 1
                        elif t2 == 0x0103:
                            depth -= 1
                    if t2 == 0x0103 and depth == 0:
                        break
                    j += 1
                if j >= len(chunks):
                    raise SystemExit(f'unterminated element while stripping {target}')
                child_count = sum(1 for k in range(i + 1, j) if chunks[k][2] == 0x0102)
                if child_count:
                    raise SystemExit(f'refusing to strip non-leaf element {target}')
                for k in range(i, j + 1):
                    o, s, _ = chunks[k]
                    drop.append((o, s))
                removed.append(target)
                i = j + 1
                continue
        i += 1
    if not drop:
        return data, removed
    out = bytearray()
    cursor = 0
    for o, s in sorted(drop):
        assert o >= cursor
        out += data[cursor:o]
        cursor = o + s
    out += data[cursor:]
    struct.pack_into('<I', out, 4, len(out))
    return bytes(out), removed


def patch_apk(src, dst):
    with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, 'w') as zo:
        changed = False
        for info in zi.infolist():
            data = zi.read(info)
            if info.filename == 'AndroidManifest.xml':
                new, removed = strip_manifest(data)
                if removed:
                    print(f'{src}: removed {", ".join(removed)}')
                if new != data:
                    data = new
                    changed = True
            ni = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            ni.compress_type = info.compress_type
            ni.external_attr = info.external_attr
            ni.internal_attr = info.internal_attr
            ni.create_system = info.create_system
            zo.writestr(ni, data)
    return changed


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('usage: strip_play_ids.py <in.apk> <out.apk>')
    patch_apk(sys.argv[1], sys.argv[2])
