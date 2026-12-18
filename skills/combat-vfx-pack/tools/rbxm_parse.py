"""Minimal Roblox binary (.rbxm) parser -> JSON tree. Usage: python3 rbxm_parse.py in.rbxm out.json"""
import struct, sys, json
import lz4.block, zstandard

def decompress(data, ulen):
    if ulen == 0:
        return data
    if data[:4] == b'\x28\xb5\x2f\xfd':
        return zstandard.ZstdDecompressor().decompress(data, max_output_size=ulen)
    return lz4.block.decompress(data, uncompressed_size=ulen)

def parse_attrs(raw):
    out = {}
    try:
        p = 0
        def u32():
            nonlocal p; v = struct.unpack('<I', raw[p:p+4])[0]; p += 4; return v
        def f(fmt, k):
            nonlocal p; v = struct.unpack(fmt, raw[p:p+k]); p += k; return v
        n = u32()
        for _ in range(n):
            ln = u32(); key = raw[p:p+ln].decode(); p += ln
            t = raw[p]; p += 1
            if t == 0x02: ln = u32(); v = raw[p:p+ln].decode('utf-8', 'replace'); p += ln
            elif t == 0x03: v = bool(raw[p]); p += 1
            elif t == 0x05: v = round(f('<f', 4)[0], 4)
            elif t == 0x06: v = round(f('<d', 8)[0], 4)
            elif t == 0x0F: v = [round(x*255) for x in f('<3f', 12)]
            elif t == 0x10: v = [round(x, 3) for x in f('<2f', 8)]
            elif t == 0x11: v = [round(x, 3) for x in f('<3f', 12)]
            elif t == 0x1B: v = [round(x, 3) for x in f('<2f', 8)]
            else: out['_unparsed'] = key; break
            out[key] = v
    except Exception:
        pass
    return out

class R:
    def __init__(s, b): s.b, s.p = b, 0
    def take(s, n): v = s.b[s.p:s.p+n]; s.p += n; return v
    def u8(s): return s.take(1)[0]
    def u32(s): return struct.unpack('<I', s.take(4))[0]
    def str(s): return s.take(s.u32())
    def deinterleave(s, n, w):
        raw = s.take(n*w)
        return [bytes(raw[j*n+i] for j in range(w)) for i in range(n)]
    def ints(s, n):
        out = []
        for b in s.deinterleave(n, 4):
            v = struct.unpack('>I', b)[0]
            out.append((v >> 1) ^ -(v & 1))
        return out
    def floats(s, n):
        out = []
        for b in s.deinterleave(n, 4):
            v = struct.unpack('>I', b)[0]
            v = ((v >> 1) | (v << 31)) & 0xffffffff
            out.append(round(struct.unpack('<f', struct.pack('<I', v))[0], 4))
        return out
    def refs(s, n):
        out, acc = [], 0
        for d in s.ints(n): acc += d; out.append(acc)
        return out

def parse(path):
    b = open(path, 'rb').read()
    assert b[:8] == b'<roblox!'
    p = 32
    classes, inst, parent = {}, {}, {}
    while p < len(b):
        name = b[p:p+4]; clen, ulen = struct.unpack('<II', b[p+4:p+12]); p += 16
        raw = b[p:p+(clen or ulen)]; p += clen or ulen
        d = R(decompress(raw, ulen if clen else 0))
        if name == b'INST':
            cid = d.u32(); cname = d.str().decode(); d.u8(); n = d.u32()
            ids = d.refs(n); classes[cid] = (cname, ids)
            for r in ids: inst[r] = {'Class': cname, 'props': {}}
        elif name == b'PROP':
            cid = d.u32(); pname = d.str().decode(); t = d.u8()
            ids = classes[cid][1]; n = len(ids); vals = None
            try:
                if t == 0x01:
                    raws = [d.str() for _ in range(n)]
                    if pname == 'AttributesSerialize':
                        vals = [parse_attrs(x) for x in raws]; pname = 'Attributes'
                    else:
                        vals = [x.decode('utf-8', 'replace') for x in raws]
                elif t == 0x02: vals = [bool(x) for x in d.take(n)]
                elif t == 0x03: vals = d.ints(n)
                elif t == 0x04: vals = d.floats(n)
                elif t == 0x05: vals = [round(struct.unpack('<d', d.take(8))[0], 4) for _ in range(n)]
                elif t == 0x0C:
                    r_, g_, b_ = d.floats(n), d.floats(n), d.floats(n)
                    vals = [[round(r_[i]*255), round(g_[i]*255), round(b_[i]*255)] for i in range(n)]
                elif t == 0x0D:
                    x, y = d.floats(n), d.floats(n); vals = [[x[i], y[i]] for i in range(n)]
                elif t == 0x0E:
                    x, y, z = d.floats(n), d.floats(n), d.floats(n); vals = [[x[i], y[i], z[i]] for i in range(n)]
                elif t == 0x12:
                    vals = [struct.unpack('>I', x)[0] for x in d.deinterleave(n, 4)]
                elif t == 0x15:
                    vals = []
                    for _ in range(n):
                        k = d.u32(); vals.append([[round(v, 3) for v in struct.unpack('<3f', d.take(12))] for _ in range(k)])
                elif t == 0x16:
                    vals = []
                    for _ in range(n):
                        k = d.u32(); pts = []
                        for _ in range(k):
                            tt, r_, g_, b_, _e = struct.unpack('<5f', d.take(20))
                            pts.append([round(tt, 3), round(r_*255), round(g_*255), round(b_*255)])
                        vals.append(pts)
                elif t == 0x17:
                    vals = [[round(v, 3) for v in struct.unpack('<2f', d.take(8))] for _ in range(n)]
                elif t == 0x22:
                    kinds = d.ints(n); k = d.u32(); uris = [d.str().decode() for _ in range(k)]
                    it = iter(uris); vals = [next(it, None) if kd == 1 else None for kd in kinds]
                    pname = pname.replace('Content', '')
                elif t == 0x10:
                    vals = []
                    for _ in range(n):
                        rid = d.u8()
                        if rid == 0: d.take(36)
                    x, y, z = d.floats(n), d.floats(n), d.floats(n); vals = [[x[i], y[i], z[i]] for i in range(n)]
                    pname = 'Position' if pname == 'CFrame' else pname + 'Pos'
                elif t == 0x1A:
                    r_, g_, b_ = d.take(n), d.take(n), d.take(n); vals = [[r_[i], g_[i], b_[i]] for i in range(n)]
                elif t == 0x1B:
                    vals = []
                    for x in d.deinterleave(n, 8):
                        v = struct.unpack('>Q', x)[0]; vals.append((v >> 1) ^ -(v & 1))
                elif t == 0x1D:  # SharedString index: skip
                    vals = None
                elif t == 0x13:
                    vals = d.refs(n)
            except Exception:
                vals = None
            if vals is not None:
                for r, v in zip(ids, vals): inst[r]['props'][pname] = v
        elif name == b'PRNT':
            d.u8(); n = d.u32(); ch = d.refs(n); pa = d.refs(n)
            for c, pr in zip(ch, pa): parent[c] = pr
        elif name == b'END\x00':
            break
    kids = {}
    for c, pr in parent.items(): kids.setdefault(pr, []).append(c)
    def build(r):
        node = inst[r]; node['Name'] = node['props'].pop('Name', '')
        node['children'] = [build(c) for c in kids.get(r, [])]
        return node
    return [build(r) for r in kids.get(-1, [])]

if __name__ == '__main__':
    tree = parse(sys.argv[1])
    json.dump(tree, open(sys.argv[2], 'w'), indent=1)
