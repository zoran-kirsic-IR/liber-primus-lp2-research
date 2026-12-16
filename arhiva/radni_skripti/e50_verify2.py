import numpy as np, json, os, sys
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as M
M.EXT = "/home/claude/ext"
from e50_streams import LP, C, BND
from lp import LAT
CIJ = "/home/claude/ext3/cij"; top = json.load(open("e50_pages_top.json"))[:4]; rng = np.random.default_rng(5051)
for z, p, nm, mp, sg, L in top:
    k = M._e48_map(open(os.path.join(CIJ, nm), "rb").read(), mp); nw = (BND[p+1] - BND[p]) // 30 - 1
    out = []
    for w in (6, nw):
        s, o = M._e48_scan(C, k, sg, LP, nwin=w, start=BND[p], back=True)
        nul = np.array([M._e48_scan(C, rng.integers(0, 29, len(k)), sg, LP, nwin=w, start=BND[p], back=True)[0] for _ in range(100)])
        out.append(f"{w} prozora: z {(s-nul.mean())/nul.std():+.1f}")
    s, o = M._e48_scan(C, k, sg, LP, nwin=6, start=BND[p], back=True); st = max(0, o - 6 * 30 + 1 - 3)
    d, lm = M._beam_retry(C[BND[p]:BND[p] + 180], np.resize(k[st:], 600), sg)
    print(f"{nm.split('/')[-1][:24]:24s} str.{p} ({(BND[p+1]-BND[p])} runa): " + " | ".join(out) + f"\n    dekodirano (LM {lm:.2f}): " + "".join(LAT[x] for x in d)[:110], flush=True)
