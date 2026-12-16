"""E45: usporedba tipografije/rasporeda po stranicama (iz slika): visina runa, širina runa, razmak redaka, broj runa po retku,
lijevi rub teksta. Grupe: serija LP2 0–15 naspram 16–55; sive naspram boje."""
import numpy as np
from PIL import Image
from scipy import ndimage
from multiprocessing import Pool
from e43 import D, tl
def layout(n, thr=110):
    im = Image.open(f"{D}/{17+n:02d}.jpg"); gray = len(im.quantization) == 1
    a = np.asarray(im.convert("L"), dtype=int); ink = a < thr; lab, _ = ndimage.label(ink); objs = ndimage.find_objects(lab)
    clean = ink.copy()
    for i, o in enumerate(objs):
        if (o[0].stop - o[0].start) > 140 or (o[1].stop - o[1].start) > 140: clean[o][lab[o] == i + 1] = False
    on = clean.sum(1) > 3; lines = []; y = 0
    while y < len(on):
        if on[y]:
            y0 = y
            while y < len(on) and on[y]: y += 1
            if y - y0 > 25: lines.append((y0, y))
        else: y += 1
    if len(lines) < 4: return None
    hs, ws, lefts, rights = [], [], [], []
    for y0, y1 in lines:
        band = clean[y0:y1]; lb, _ = ndimage.label(band)
        for sl in ndimage.find_objects(lb):
            h = sl[0].stop - sl[0].start
            if h > 0.5 * (y1 - y0): hs.append(h); ws.append(sl[1].stop - sl[1].start)
        cols = np.nonzero(band.any(0))[0]; lefts.append(cols.min()); rights.append(cols.max())
    pitch = np.median(np.diff([l[0] for l in lines]))
    T = tl(n); rpl = np.mean([len(t) for t in T])
    return dict(n=n, gray=gray, h=np.median(hs), w=np.median(ws), pitch=pitch, left=np.median(lefts), width=np.median(np.array(rights) - np.array(lefts)), rpl=rpl, nlines=len(lines))
if __name__ == "__main__":
    with Pool(2) as p: R = [r for r in p.map(layout, [n for n in range(56) if n != 50]) if r]
    keys = ["h", "w", "pitch", "left", "width", "rpl"]
    rng = np.random.default_rng(45)
    for title, f in (("serija 0–15 naspram 16–55", lambda r: r["n"] <= 15), ("sive naspram boje", lambda r: r["gray"])):
        A = [r for r in R if f(r)]; B = [r for r in R if not f(r)]; print(f"{title} ({len(A)}/{len(B)} stranica):")
        for k in keys:
            va, vb = np.array([r[k] for r in A]), np.array([r[k] for r in B]); d = va.mean() - vb.mean(); allv = np.concatenate([va, vb])
            nl = [(lambda p: p[:len(va)].mean() - p[len(va):].mean())(rng.permutation(allv)) for _ in range(5000)]
            print(f"   {k:6s} {va.mean():7.1f} naspram {vb.mean():7.1f}  razlika {d:+6.1f}  p = {(np.sum(np.abs(nl) >= abs(d))+1)/5001:.4f}")
    print("po stranicama (n, visina, širina, razmak redaka, lijevi rub, širina bloka):")
    for r in R: print(f"   {r['n']:2d} {'S' if r['gray'] else 'B'} {r['h']:5.0f} {r['w']:5.0f} {r['pitch']:6.0f} {r['left']:6.0f} {r['width']:6.0f}")
