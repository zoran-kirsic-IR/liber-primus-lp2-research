"""E44: crvene rune (naslovi) na LP2 stranicama s crvenom tintom: broj crvenih runa po retku → pozicije u transkripciji."""
import numpy as np
from PIL import Image
from scipy import ndimage
from lp import segments, LAT
from e43 import D
RED = [0, 3, 6, 7, 8, 15, 23, 27, 33, 39, 40, 53, 54]
def red_lines(n):
    a = np.asarray(Image.open(f"{D}/{17+n:02d}.jpg").convert("RGB"), dtype=int)
    red = (a[..., 0] > 140) & (a[..., 0] - a[..., 1] > 60) & (a[..., 0] - a[..., 2] > 60)
    ink = (a.sum(2) < 330) | red
    lab, _ = ndimage.label(red); objs = ndimage.find_objects(lab)
    comps = [(o[0].start, o[0].stop, o[1].start, o[1].stop) for o in objs if (o[0].stop - o[0].start) > 40]
    big = [c for c in comps if c[1] - c[0] > 180]            # veliki inicijal
    small = [c for c in comps if c[1] - c[0] <= 180]
    # grupiraj male crvene rune u retke po y
    small.sort(key=lambda c: (c[0] // 60, c[2])); rows = {}
    for c in small:
        key = min(rows, key=lambda k: abs(k - c[0]), default=None)
        if key is None or abs(key - c[0]) > 50: rows[c[0]] = [c]
        else: rows[key].append(c)
    out = []
    for y in sorted(rows):
        cs = sorted(rows[y], key=lambda c: c[2]); merged = []
        for c in cs:
            if merged and c[2] < merged[-1][3] - 2: merged[-1] = (merged[-1][0], max(merged[-1][1], c[1]), merged[-1][2], max(merged[-1][3], c[3]))
            else: merged.append(c)
        out.append((y, len(merged)))
    return big, out
def tlines(n):
    S = segments()[n if n <= 49 else n - 1]; L = [[]]
    for x in S:
        if x == "/": L.append([])
        else: L[-1].append(x)
    return L
if __name__ == "__main__":
    for n in RED:
        big, rows = red_lines(n); L = tlines(n)
        # pretpostavka: crvene rune su prve u retku na kojem se nalaze; redak u transkripciji određujemo redoslijedom (prvi crveni red = prvi redak odlomka)
        txt = []
        for (y, k) in rows:
            # nađi redak transkripcije po y: procjena iz razmaka redaka 188 px i prvog retka
            txt.append((y, k))
        print(f"str. {n:2d}: veliki inicijal {len(big)}; crveni retci (y, broj runa): {txt}")
