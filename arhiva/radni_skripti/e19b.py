import numpy as np
from scipy.stats import spearmanr, pearsonr
from e19 import g, dpos, dpage, pages, offs, m0_dpos, rng
order = np.argsort(-g)
print("najveći razmaci (indeks razmaka, duljina, stranice od-do, susjedni razmaci):")
for j in order[:6]:
    print(f"   #{j:2d} {g[j]:4d}  str {dpage[j]}→{dpage[j+1]}  prije {g[j-1] if j else '-'} poslije {g[j+1] if j+1 < len(g) else '-'}")
gg = g.astype(float).copy(); gg[order[:3]] = np.median(g)
v = [spearmanr(h[:-1], h[1:])[0] for h in (rng.permutation(gg) for _ in range(3000))]
s0 = spearmanr(gg[:-1], gg[1:])[0]
print(f"Spearman bez 3 najveća: {s0:+.3f}, p={(np.sum(np.array(v)>=s0)+1)/3001:.3f}")
# kratki razmaci naspram M0
sims = [np.diff(m0_dpos()) for _ in range(2000)]
for d in (5, 10, 20, 30):
    o = np.sum(g <= d); vv = np.array([np.sum(x <= d) for x in sims])
    print(f"razmaka ≤ {d:2d}: opaženo {o}, M0 {vv.mean():.2f}±{vv.std():.2f}, p(≤)={(np.sum(vv <= o)+1)/2001:.3f}")
print(f"najkraći razmak: {g.min()}; M0 medijan najkraćeg {np.median([x.min() for x in sims]):.0f}")
# T7 u M0: koliki dio M0 simulacija ima Pearson >= 0.38 i koliko je to vođeno outlierima
pr = np.array([pearsonr(x[:-1], x[1:])[0] for x in sims]); sr = np.array([spearmanr(x[:-1], x[1:])[0] for x in sims])
print(f"M0: P(Pearson ≥ 0.380) = {np.mean(pr >= 0.38):.4f}; P(Spearman ≥ 0.268) = {np.mean(sr >= 0.268):.4f}; P(oba) = {np.mean((pr>=0.38)&(sr>=0.268)):.4f}")
