"""Packt die Synty-Modelle und -Texturen in eine verschleierte Datei assets/pack.bin.
Die Einzeldateien (assets/m, assets/tex) bleiben nur lokal und kommen nicht ins öffentliche Repository."""
import json, base64, struct, gzip, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 0x5A17C3E9

def to_glb(js):
    g = json.loads(js)
    bufs = g.get('buffers', [])
    assert len(bufs) == 1, 'erwartet einen Buffer'
    uri = bufs[0]['uri']
    data = base64.b64decode(uri.split(',', 1)[1])
    del bufs[0]['uri']
    bufs[0]['byteLength'] = len(data)
    j = json.dumps(g, separators=(',', ':')).encode()
    j += b' ' * ((4 - len(j) % 4) % 4)
    data += b'\0' * ((4 - len(data) % 4) % 4)
    total = 12 + 8 + len(j) + 8 + len(data)
    return (struct.pack('<III', 0x46546C67, 2, total) + struct.pack('<II', len(j), 0x4E4F534A) + j
            + struct.pack('<II', len(data), 0x004E4942) + data)

def xor(b):
    out = bytearray(b); s = KEY
    for i in range(0, len(out), 4):
        s = (s * 1664525 + 1013904223) & 0xFFFFFFFF
        for k in range(4):
            if i + k < len(out): out[i + k] ^= (s >> (8 * k)) & 255
    return bytes(out)

def main():
    entries = []
    for f in sorted(os.listdir(os.path.join(ROOT, 'assets/m'))):
        if f.endswith('.json'):
            entries.append(('assets/m/' + f, to_glb(open(os.path.join(ROOT, 'assets/m', f), encoding='utf-8').read())))
    for f in sorted(os.listdir(os.path.join(ROOT, 'assets/tex'))):
        entries.append(('assets/tex/' + f, open(os.path.join(ROOT, 'assets/tex', f), 'rb').read()))
    idx, off = {}, 0
    for p, d in entries:
        idx[p] = [off, len(d)]; off += len(d)
    ij = json.dumps(idx, separators=(',', ':')).encode()
    raw = struct.pack('<I', len(ij)) + ij + b''.join(d for _, d in entries)
    packed = xor(gzip.compress(raw, 9))
    open(os.path.join(ROOT, 'assets/pack.bin'), 'wb').write(packed)
    print(len(entries), 'Dateien,', round(len(raw) / 1e6, 1), 'MB roh,', round(len(packed) / 1e6, 1), 'MB gepackt')

if __name__ == '__main__':
    main()
