"""E14b: M0 = iid uniform + 'redraw' dvojke s vjerojatnošću q (riječ-slijep filtar na toku stranice), stvarna struktura stranica/riječi.
Kalibrira zajedničku vjerojatnost: lag-5 unutar riječi, kontrast unutar−preko, nagib po duljini, T7, i ko-lokaciju dvojki i lag-5 podudarnosti."""
import numpy as np
from lp import segments, runes, words
rng = np.random.default_rng(3301)
S = segments()[:55]
pages = [runes(s) for s in S]
wid = []                                  # id riječi po runi (po stranici)
for s in S:
    ids = []; [ids.extend([k]*len(w)) for k, w in enumerate(words(s))]; wid.append(np.array(ids))
wlen = [np.array([len(w) for w in words(s) for _ in w]) for s in S]
def stats(pg):
    w5 = a5 = nw = na = 0; long_m = long_n = short_m = short_n = 0; dpos = []; off = 0; l5pos = []
    for p, wi, wl in zip(pg, wid, wlen):
        p = np.asarray(p)
        eq = p[5:] == p[:-5]; same = wi[5:] == wi[:-5]
        w5 += (eq & same).sum(); nw += same.sum(); a5 += (eq & ~same).sum(); na += (~same).sum()
        lg = same & (wl[:-5] >= 10); sh = same & (wl[:-5] <= 7)
        long_m += (eq & lg).sum(); long_n += lg.sum(); short_m += (eq & sh).sum(); short_n += sh.sum()
        d = np.nonzero(p[1:] == p[:-1])[0] + 1; dpos += list(d + off)
        l5pos += list(np.nonzero(eq & same)[0] + off); off += len(p)
    g = np.diff(dpos); t7 = np.corrcoef(g[:-1], g[1:])[0, 1]
    # ko-lokacija: srednja udaljenost dvojke do najbliže lag-5 podudarnosti unutar riječi
    l5 = np.array(sorted(l5pos)); dp = np.array(dpos)
    co = np.mean(np.min(np.abs(dp[:, None] - l5[None, :]), 1)) if len(l5) else np.nan
    return dict(n_dbl=len(dpos), w5=w5/nw, contrast=w5/nw - a5/na, slope=long_m/long_n - short_m/short_n, t7=t7, coloc=co)
obs = stats(pages); print("opaženo:", {k: round(float(v), 4) for k, v in obs.items()})
def m0(q):
    out = []
    for p in pages:
        x = rng.integers(0, 29, len(p))
        for i in range(1, len(x)):
            while x[i] == x[i-1] and rng.random() < q: x[i] = rng.integers(29)
        out.append(x)
    return out
q = 0.813
sims = [stats(m0(q)) for _ in range(1000)]
for k in obs:
    v = np.array([s[k] for s in sims])
    pr = (np.sum(v >= obs[k]) + 1) / (len(v) + 1); pl = (np.sum(v <= obs[k]) + 1) / (len(v) + 1)
    print(f"  {k:9s} M0: {v.mean():.4f} ± {v.std():.4f}  p(≥)={pr:.4f} p(≤)={pl:.4f}")
