import numpy as np
from PIL import Image
from scipy import ndimage
from lp import LAT
from e43 import D
from e44 import RED, red_lines, tlines
def text_lines(n, thr=110):
    a = np.asarray(Image.open(f"{D}/{17+n:02d}.jpg").convert("RGB"), dtype=int)
    red = (a[..., 0] > 140) & (a[..., 0] - a[..., 1] > 60) & (a[..., 0] - a[..., 2] > 60); ink = (a.mean(2) < thr) | red
    lab, _ = ndimage.label(ink); objs = ndimage.find_objects(lab); clean = ink.copy()
    for i, o in enumerate(objs):
        if (o[0].stop - o[0].start) > 140 or (o[1].stop - o[1].start) > 140: clean[o][lab[o] == i + 1] = False
    on = clean.sum(1) > 3; lines = []; y = 0
    while y < len(on):
        if on[y]:
            y0 = y
            while y < len(on) and on[y]: y += 1
            if y - y0 > 25: lines.append((y0, y))
        else: y += 1
    return lines
def fmt(tokens):
    s = ""
    for t in tokens:
        if isinstance(t, int): s += {0: "F"}.get(t, LAT[t])
        elif t == "-": s += " "
        elif t == ".": s += ". "
        else: s += t
    return s
HEAD = {}
for n in RED:
    lines = text_lines(n); L = tlines(n); big, rows = red_lines(n)
    for y, k in rows:
        if k < 3: continue
        li = int(np.argmin([abs((l0 + l1) / 2 - (y + 55)) for l0, l1 in lines]))
        if len(lines) != len(L): note = f"(retci slika {len(lines)} ≠ transkripcija {len(L)})"
        else: note = ""
        toks = L[li] if li < len(L) else []
        cnt = 0; head = []
        for t in toks:
            head.append(t)
            if isinstance(t, int):
                cnt += 1
                if cnt == k: break
        HEAD[(n, li)] = head
        runes_ = [t for t in head if isinstance(t, int)]
        print(f"str. {n:2d} redak {li+1:2d}: {k:2d} crvenih runa → {fmt(head)}  {note}")
import pickle; pickle.dump(HEAD, open("e44_heads.pkl", "wb"))
