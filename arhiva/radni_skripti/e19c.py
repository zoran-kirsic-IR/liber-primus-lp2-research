"""E19c: je li T7 'pustinja dvojki'? (a) scan test: tri uzastopna razmaka zbroja ≥ 1649 u M0;
(b) homogenost stope dvojki po unaprijed definiranim cjelinama: '$'-sekcije i '&'-segmenti iz transkripcije."""
import numpy as np
from scipy.stats import chi2
from lp import segments, runes
from e19 import g, dpos, m0_dpos, rng, pages
S = segments()[:55]
obs3 = max(g[i:i+3].sum() for i in range(len(g)-2))
v = np.array([max(x[i:i+3].sum() for i in range(len(x)-2)) for x in (np.diff(m0_dpos()) for _ in range(2000))])
print(f"(a) max zbroj 3 uzastopna razmaka: opaženo {obs3}, M0 {v.mean():.0f}±{v.std():.0f}, p(≥)={(np.sum(v>=obs3)+1)/2001:.4f}")
def units(mark):
    """vraća listu jedinica; svaka = lista (pozicije runa u globalnom toku) — dijeli tok na mjestu oznake."""
    out, cur, pos = [], [], 0
    for s in S:
        for x in s:
            if isinstance(x, int): cur.append(pos); pos += 1
            elif x in mark and cur: out.append(cur); cur = []
    if cur: out.append(cur)
    return out
stream = np.array([x for p in pages for x in p])
pagestart = set(np.cumsum([0] + [len(p) for p in pages])[:-1])
def rate_table(U):
    rows = []
    for u in U:
        tr = [i for i in u[1:] if i not in pagestart and i-1 in set(u)]
        n = len(tr); m = sum(stream[i] == stream[i-1] for i in tr); rows.append((n, m))
    return np.array(rows)
for name, mark in (("$-sekcije", "$"), ("&-segmenti", "&$")):
    R = rate_table(units(mark)); n, m = R[:, 0], R[:, 1]; p0 = m.sum()/n.sum(); e = n*p0
    X = ((m-e)**2/e).sum(); df = len(R)-1
    # Monte Carlo p (mali očekivani brojevi)
    sim = [((rng.binomial(n, p0)-e)**2/e).sum() for _ in range(20000)]
    print(f"(b) {name}: {len(R)} jedinica; χ²={X:.1f} df={df}; MC p={(np.sum(np.array(sim)>=X)+1)/20001:.4f}")
    if name == "$-sekcije":
        for k, (a, b) in enumerate(R): print(f"     sekcija {k}: {b:2d}/{a:5d} = {b/a:.4f}")
