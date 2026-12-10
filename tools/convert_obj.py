"""Convert an OBJ model into the compact binary the simulator loads (models/*.bin).

Layout (little-endian): 'LTN1', vertex count (u32), index count (u32),
positions (float32 x3), normals (int8 x3, padded to 4 bytes), indices (uint16).
Usage: python tools/convert_obj.py model.obj models/lightning.bin
"""
import struct, sys
import numpy as np

def convert(src, dst):
    V, N, keys, verts, norms, idx = [], [], {}, [], [], []
    for line in open(src, encoding='utf-8', errors='ignore'):
        t = line.split()
        if not t: continue
        if t[0] == 'v': V.append([float(x) for x in t[1:4]])
        elif t[0] == 'vn': N.append([float(x) for x in t[1:4]])
        elif t[0] == 'f':
            corner = []
            for c in t[1:]:
                p = c.split('/'); vi = int(p[0]) - 1; ni = int(p[2]) - 1 if len(p) > 2 and p[2] else -1
                k = (vi, ni)
                if k not in keys:
                    keys[k] = len(verts); verts.append(V[vi]); norms.append(N[ni] if ni >= 0 else [0, 1, 0])
                corner.append(keys[k])
            for i in range(1, len(corner) - 1): idx += [corner[0], corner[i], corner[i + 1]]
    P = np.array(verts, np.float32); Nn = np.array(norms, np.float32)
    Nn /= np.maximum(1e-9, np.linalg.norm(Nn, axis=1, keepdims=True))
    assert len(P) < 65536, 'too many vertices for 16-bit indices'
    n8 = np.round(Nn * 127).astype(np.int8).tobytes(); n8 += b'\0' * (-len(n8) % 4)
    with open(dst, 'wb') as f:
        f.write(b'LTN1' + struct.pack('<II', len(P), len(idx)))
        f.write(P.tobytes()); f.write(n8); f.write(np.array(idx, np.uint16).tobytes())
    print(f'{dst}: {len(P)} vertices, {len(idx) // 3} triangles, bounds {P.min(0)} .. {P.max(0)}')

if __name__ == '__main__':
    convert(sys.argv[1], sys.argv[2])
