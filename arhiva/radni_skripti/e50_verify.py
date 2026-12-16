import numpy as np, json, os, sys
from scipy.stats import gumbel_r
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as M
M.EXT = "/home/claude/ext"
from e50_streams import LP, C, BND
CIJ = "/home/claude/ext3/cij"; top = json.load(open("e50_pages_top.json"))[:6]; rng = np.random.default_rng(5050)
for z, p, nm, mp, sg, L in top:
    k = M._e48_map(open(os.path.join(CIJ, nm), "rb").read(), mp); nw = min(6, (BND[p+1] - BND[p]) // 30 - 1)
    s, o = M._e48_scan(C, k, sg, LP, nwin=nw, start=BND[p], back=True)
    nul = np.array([M._e48_scan(C, rng.integers(0, 29, len(k)), sg, LP, nwin=nw, start=BND[p], back=True)[0] for _ in range(300)])
    g = gumbel_r.fit(nul); pt = gumbel_r.sf(s, *g); emp = (np.sum(nul >= s) + 1) / 301
    print(f"{nm.split('/')[-1][:28]:28s} str.{p:2d} {mp} {sg:+d}: {s:.1f} vs null {nul.mean():.1f}±{nul.std():.1f} (max {nul.max():.1f}); emp p ≤ {emp:.4f}; Gumbel p = {pt:.2e}; × 26.290 = {min(1, pt*26290):.2f}; višak {s-nul.mean():+.1f} (ključ ≈ +90)", flush=True)
