"""E43: neovisna provjera transkripcije iz originalnih slika.
1) ukloni velike komponente (ilustracije, ukrasni križevi, veliki inicijali); 2) retci iz projekcije; 3) glifovi = spojene komponente
(vodoravno preklapanje) visine > 0,5 retka; 4) prihvati samo retke gdje broj glifova = broj runa u transkripciji;
5) glif → 32×32 binarna sličica; klasifikacija najbližim centroidom naučenim na DRUGIM stranicama (leave-one-page-out);
6) neslaganja s transkripcijom i provjera 86 dvojki."""
import numpy as np, json, sys
from PIL import Image
from scipy import ndimage
from multiprocessing import Pool
from lp import segments, LAT
D = "/home/claude/ext3/cij/2014/Liber Primus/liber primus images full"
def tl(n):
    S = segments()[n if n <= 49 else n - 1]; L = [[]]
    for x in S:
        if x == "/": L.append([])
        elif isinstance(x, int): L[-1].append(x)
    return [l for l in L if l]
def page_glyphs(n, thr=110):
    a = np.asarray(Image.open(f"{D}/{17+n:02d}.jpg").convert("L"), dtype=int); ink = a < thr
    lab, nl = ndimage.label(ink); objs = ndimage.find_objects(lab)
    hs = np.array([o[0].stop - o[0].start for o in objs]); ws = np.array([o[1].stop - o[1].start for o in objs])
    big = (hs > 140) | (ws > 140)                              # tipična runa ≈ 55–70 px visine
    clean = ink.copy()
    for i in np.nonzero(big)[0]: clean[objs[i]][lab[objs[i]] == i + 1] = False
    on = clean.sum(1) > 3; lines = []; y = 0
    while y < len(on):
        if on[y]:
            y0 = y
            while y < len(on) and on[y]: y += 1
            if y - y0 > 25: lines.append((y0, y))
        else: y += 1
    res = []
    for y0, y1 in lines:
        band = clean[y0:y1]; lb, _ = ndimage.label(band); comps = []
        for i, sl in enumerate(ndimage.find_objects(lb)):
            comps.append([sl[1].start, sl[1].stop, sl[0].start, sl[0].stop])
        comps.sort(); merged = []
        for c in comps:
            if merged and c[0] < merged[-1][1] - 2:
                m = merged[-1]; m[1] = max(m[1], c[1]); m[2] = min(m[2], c[2]); m[3] = max(m[3], c[3])
            else: merged.append(list(c))
        H = y1 - y0; g = [m for m in merged if (m[3] - m[2]) > 0.5 * H]
        crops = []
        for x0, x1, a0, a1 in g:
            cr = band[a0:a1, x0:x1].astype(np.uint8) * 255
            crops.append(np.asarray(Image.fromarray(cr).resize((24, 32), Image.BILINEAR), dtype=np.float32) / 255)
        res.append(crops)
    return res
def page_data(n):
    G = page_glyphs(n); T = tl(n); out = []
    if len(G) != len(T): return n, [], len(T), 0
    ok = 0
    for li, (g, t) in enumerate(zip(G, T)):
        if len(g) == len(t):
            ok += 1
            for ci, (im, lab) in enumerate(zip(g, t)): out.append((n, li, ci, lab, im))
    return n, out, len(T), ok
if __name__ == "__main__":
    pages = [n for n in range(56) if n != 50]
    with Pool(2) as p: R = p.map(page_data, pages)
    data = [d for _, out, _, _ in R for d in out]
    print(f"stranice s istim brojem redaka: {sum(1 for r in R if r[3] or r[1])}/{len(R)}; prihvaćenih redaka {sum(r[3] for r in R)}/{sum(r[2] for r in R)}; glifova {len(data)}")
    X = np.array([d[4].ravel() for d in data]); y = np.array([d[3] for d in data]); pg = np.array([d[0] for d in data])
    pred = np.empty(len(y), int); dist2 = np.empty(len(y))
    for n in np.unique(pg):
        tr = pg != n; C = np.array([X[tr & (y == r)].mean(0) if np.any(tr & (y == r)) else np.full(X.shape[1], 9.) for r in range(29)])
        te = np.nonzero(pg == n)[0]; d = ((X[te, None, :] - C[None]) ** 2).sum(2); o = np.sort(d, 1)
        pred[te] = d.argmin(1); dist2[te] = o[:, 1] - o[:, 0]
    acc = np.mean(pred == y); print(f"slaganje klasifikatora s transkripcijom (leave-one-page-out): {acc:.4f}")
    bad = np.nonzero(pred != y)[0]
    conf = [(int(pg[i]), int(data[i][1]) + 1, int(data[i][2]) + 1, LAT[y[i]], LAT[pred[i]], round(float(dist2[i]), 1)) for i in bad]
    conf.sort(key=lambda t: -t[5])
    print(f"neslaganja: {len(bad)}; najsigurnija (stranica, redak, položaj, transkripcija → slika, margina):")
    for c in conf[:15]: print("  ", c)
    json.dump({"acc": float(acc), "n": int(len(y)), "disagree": conf}, open("e43_result.json", "w"))
    # matrica zamjena
    from collections import Counter
    print("najčešće zamjene:", Counter((c[3], c[4]) for c in conf).most_common(8))
    np.savez("e43_data.npz", X=X, y=y, pg=pg, li=np.array([d[1] for d in data]), ci=np.array([d[2] for d in data]), pred=pred, margin=dist2)
