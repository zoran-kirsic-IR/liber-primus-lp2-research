import numpy as np, json, sys
from e50_streams import pix_streams, filt, M, LP, C, BND
from e49_scan import enc_var
R = json.load(open("e50_pix.json")); best = min((x for x in R["siva LSB b5"] if x[2]), key=lambda x: x[2]); n = best[0]
k = pix_streams(n)["siva LSB b5"]; P0 = np.concatenate(M._lp1_sections()); rng = np.random.default_rng(50)
chi = lambda Cc: ((np.bincount(Cc, minlength=29) - len(Cc) / 29) ** 2 / (len(Cc) / 29)).sum()
Pt = np.resize(P0, 12956); X = []
for _ in range(10):
    o = int(rng.integers(0, len(k) - 20000)); X.append(chi(enc_var(np.roll(Pt, -int(rng.integers(len(P0)))), k[o:], -1, rng=rng)))
print(f"(a) najravnija slika {n:02d} (siva LSB b5): analitički očekivani unigram χ² {best[2]:.1f}; simulirano šifriranje LP1 tim tokom: {np.mean(X):.1f} ± {np.std(X):.1f}; LP2 = {chi(C):.1f}")
# (b) krivulja snage skena po duljini otvorenog teksta (broj prozora)
kk = rng.integers(0, 29, 100000)
for nw in (3, 4, 6, 10, 20):
    nul = [M._e48_scan(C, rng.integers(0, 29, 100000), -1, LP, nwin=nw, start=BND[p], back=True)[0] for p in (3, 20, 40) for _ in range(10)]
    hits = []
    for t in range(10):
        p = (3, 20, 40)[t % 3]; Cc = C.copy(); Cc[BND[p]:BND[p] + 30 * nw + 60] = enc_var(np.roll(P0, -int(rng.integers(len(P0))))[:30 * nw + 60], kk[50000:], -1, rng=rng)
        hits.append(M._e48_scan(Cc, kk, -1, LP, nwin=nw, start=BND[p], back=True)[0])
    nm, ns = np.mean(nul), np.std(nul)
    print(f"(b) {nw:2d} prozora ({30*nw:3d} runa): kontrola z = {(np.mean(hits)-nm)/ns:5.1f} (min {(min(hits)-nm)/ns:5.1f}); nul max z u 30 = {(max(nul)-nm)/ns:.1f}")
