"""E43: segmentacija runa iz originalnih slika i usporedba s transkripcijom (po retcima)."""
import numpy as np
from PIL import Image
from scipy import ndimage
from lp import segments
D = "/home/claude/ext3/cij/2014/Liber Primus/liber primus images full"
def lp2_img(n): return f"{D}/{17+n:02d}.jpg"
def seg_of_page(n): return n if n <= 49 else n - 1
def transcription_lines(n):
    S = segments()[seg_of_page(n)]; lines = [[]]
    for x in S:
        if x == "/": lines.append([])
        elif isinstance(x, int): lines[-1].append(x)
    return [l for l in lines if l]
def glyphs(n, thr=110):
    a = np.asarray(Image.open(lp2_img(n)).convert("L"), dtype=int)
    ink = a < thr
    rows = ink.sum(1); on = rows > 3
    # retci: uzastopni nizovi redova s tintom
    lines, y = [], 0
    while y < len(on):
        if on[y]:
            y0 = y
            while y < len(on) and on[y]: y += 1
            if y - y0 > 25: lines.append((y0, y))
        else: y += 1
    out = []
    for (y0, y1) in lines:
        band = ink[y0:y1]; lab, nlab = ndimage.label(band)
        objs = ndimage.find_objects(lab); comps = []
        for i, sl in enumerate(objs):
            h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start; area = (lab[sl] == i + 1).sum()
            comps.append([sl[1].start, sl[1].stop, sl[0].start, sl[0].stop, area, h, w])
        comps.sort()
        # spoji komponente koje se preklapaju vodoravno (dijelovi iste rune)
        merged = []
        for c in comps:
            if merged and c[0] < merged[-1][1] - 2:
                m = merged[-1]; m[1] = max(m[1], c[1]); m[2] = min(m[2], c[2]); m[3] = max(m[3], c[3]); m[4] += c[4]
            else: merged.append(list(c))
        H = y1 - y0
        runes_ = [m for m in merged if (m[3] - m[2]) > 0.5 * H]     # visoki objekti = rune; mali = točke/separatori
        out.append(((y0, y1), runes_, merged))
    return out
if __name__ == "__main__":
    for n in (16, 17, 18, 41, 0, 5):
        g = glyphs(n); tl = transcription_lines(n)
        cnt = [len(r) for _, r, _ in g]; tc = [len(l) for l in tl]
        print(f"LP2 str. {n}: redaka slika {len(g)}, transkripcija {len(tl)}; rune po retku slika {cnt[:12]} | transkr. {tc[:12]}")
