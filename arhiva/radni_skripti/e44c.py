import numpy as np, pickle
from PIL import Image
from scipy import ndimage
from lp import segments, runes, LAT
from e43 import D
from e44 import RED
Z = np.load("e43_data.npz"); X, y = Z["X"], Z["y"]
C = np.array([X[y == r].mean(0) for r in range(29)])
def red_glyph_rows(n):
    a = np.asarray(Image.open(f"{D}/{17+n:02d}.jpg").convert("RGB"), dtype=int)
    red = (a[..., 0] > 120) & (a[..., 0] - a[..., 1] > 50) & (a[..., 0] - a[..., 2] > 50)
    red = ndimage.binary_closing(red, iterations=1)
    lab, _ = ndimage.label(red); objs = ndimage.find_objects(lab)
    comps = [o for o in objs if 40 < (o[0].stop - o[0].start) <= 180]
    rows = {}
    for o in sorted(comps, key=lambda o: o[0].start):
        k = next((k for k in rows if abs(k - o[0].start) < 50), None)
        rows.setdefault(k if k is not None else o[0].start, []).append(o)
    out = []
    for k in sorted(rows):
        os_ = sorted(rows[k], key=lambda o: o[1].start); merged = []
        for o in os_:
            if merged and o[1].start < merged[-1][3] - 2: m = merged[-1]; merged[-1] = (min(m[0], o[0].start), max(m[1], o[0].stop), m[2], max(m[3], o[1].stop))
            else: merged.append((o[0].start, o[0].stop, o[1].start, o[1].stop))
        H = max(m[1] - m[0] for m in merged); g = [m for m in merged if (m[1] - m[0]) > 0.5 * H]
        seq = []
        for y0, y1, x0, x1 in g:
            cr = (red[y0:y1, x0:x1]).astype(np.uint8) * 255
            v = np.asarray(Image.fromarray(cr).resize((24, 32), Image.BILINEAR), dtype=np.float32).ravel() / 255
            d = ((C - v) ** 2).sum(1); seq.append(int(d.argmin()))
        out.append(seq)
    return out
def locate(seq, stream):
    best = (99, -1)
    for i in range(len(stream) - len(seq) + 1):
        h = sum(a != b for a, b in zip(seq, stream[i:i+len(seq)]))
        if h < best[0]: best = (h, i)
    return best
HEADS = []
for n in RED:
    st = runes(segments()[n if n <= 49 else n - 1]); toks = segments()[n if n <= 49 else n - 1]
    for seq in red_glyph_rows(n):
        if len(seq) < 3: continue
        h, i = locate(seq, st)
        print(f"str. {n:2d}: pročitano {len(seq):2d} crvenih runa: {'-'.join(LAT[x] for x in seq)}; u transkripciji na runi {i}, razlika {h}")
        if h <= max(1, len(seq) // 6): HEADS.append((n, i, len(seq)))
pickle.dump(HEADS, open("e44_heads.pkl", "wb")); print("pouzdano locirano:", HEADS)
