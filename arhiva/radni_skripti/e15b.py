"""E15b: što objašnjava manjak dvorunskih riječi? Modeli na engleskom toku (W&P, Emerson):
 DROP(δ): izbaci udio δ dvorunskih riječi; MERGE2(μ): dvorunska riječ se spoji sa sljedećom s vjer. μ;
 MERGEANY(μ): bilo koja granica nestane s vjer. μ. Fit χ² (duljine 1..10+) prema LP2; usporedba najboljih fitova."""
import re, numpy as np
from scipy.stats import chi2
from e15 import LP2, WP, em, dist, runify
from lagdiff import load_corpus
rng = np.random.default_rng(5)
obs, n = dist(LP2)
def chi(lens):
    c, m = dist(lens); e = c / m * n; return ((obs - e) ** 2 / e.clip(1e-9)).sum()
def drop(L, d): return [l for l in L if not (l == 2 and rng.random() < d)]
def merge2(L, mu):
    out, i = [], 0
    while i < len(L):
        if L[i] == 2 and i + 1 < len(L) and rng.random() < mu: out.append(L[i] + L[i+1]); i += 2
        else: out.append(L[i]); i += 1
    return out
def mergeany(L, mu):
    out, cur = [], L[0]
    for l in L[1:]:
        if rng.random() < mu: cur += l
        else: out.append(cur); cur = l
    return out + [cur]
for name, base in (("War&Peace", WP[:60000]), ("Emerson", em)):
    print(f"--- baza {name}: bez promjene χ²={chi(base):.1f} (df 9)")
    for mname, fn, grid in (("DROP", drop, np.linspace(0, .6, 31)), ("MERGE2", merge2, np.linspace(0, .6, 31)), ("MERGEANY", mergeany, np.linspace(0, .2, 41))):
        best = min(((np.mean([chi(fn(base, g)) for _ in range(3)]), g) for g in grid))
        c, m = dist(fn(base, best[1]))
        print(f"  {mname:8s} param={best[1]:.3f}  χ²={best[0]:6.1f}  p≈{chi2.sf(best[0], 8):.3g}  oblik: " + " ".join(f"{100*x/m:.1f}" for x in c))
print("  LP2 oblik:                                   " + " ".join(f"{100*x/n:.1f}" for x in obs))
