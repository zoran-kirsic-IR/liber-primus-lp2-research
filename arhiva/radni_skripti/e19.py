"""E19: struktura 86 preživjelih dvojki.
(1) T7 robusnost: Pearson, Spearman, Kendall, bez najvećih razmaka, log-razmaci, samo unutar stranica.
(2) periodičnost položaja dvojki: pozicija mod L (L=2..60), globalno i unutar stranice (bi li preživljavanje ovisilo o fazi periodičnog ključa).
(3) grupiranje: parovi dvojki na udaljenosti ≤ d naspram M0.
(4) položaj u retku i stranici."""
import numpy as np
from scipy.stats import spearmanr, kendalltau, pearsonr, chisquare
from lp import segments, runes
rng = np.random.default_rng(29)
S = segments()[:55]
pages = [runes(s) for s in S]; offs = np.cumsum([0] + [len(p) for p in pages])
dpos, dpage, dinpage = [], [], []
for pi, p in enumerate(pages):
    for i in range(1, len(p)):
        if p[i] == p[i-1]: dpos.append(offs[pi] + i); dpage.append(pi); dinpage.append(i)
dpos = np.array(dpos); g = np.diff(dpos)
def t7(g): return pearsonr(g[:-1], g[1:])[0]
print(f"(1) T7 Pearson {t7(g):+.3f}; Spearman {spearmanr(g[:-1], g[1:])[0]:+.3f}; Kendall {kendalltau(g[:-1], g[1:])[0]:+.3f}; log-razmaci {t7(np.log(g)):+.3f}")
# permutacijski p za Spearman
sp = spearmanr(g[:-1], g[1:])[0]; ps = [spearmanr(h[:-1], h[1:])[0] for h in (rng.permutation(g) for _ in range(5000))]
print(f"    Spearman permutacijski p = {(np.sum(np.array(ps) >= sp)+1)/5001:.4f}")
big = np.argsort(-g)[:3]
gg = g.astype(float).copy(); 
for b in big: gg[b] = np.median(g)
print(f"    bez 3 najveća razmaka (zamijenjena medijanom): Pearson {t7(gg):+.3f}; najveći razmaci {sorted(g)[-5:]}")
# samo parovi razmaka koji ne prelaze stranicu
same = [i for i in range(len(g) - 1) if dpage[i] == dpage[i+1] == dpage[i+2]]
print(f"    samo unutar stranice ({len(same)} parova): Pearson {pearsonr(g[same], g[np.array(same)+1])[0]:+.3f}")
# lag-2,3 autokorelacija razmaka
for L in (2, 3, 4): print(f"    autokorelacija razmaka lag {L}: {pearsonr(g[:-L], g[L:])[0]:+.3f}")
# (2) periodičnost
def mod_test(pos, L):
    c = np.bincount(pos % L, minlength=L); return chisquare(c).statistic, chisquare(c).pvalue
res = []
for L in range(2, 61):
    for nm, pos in (("globalno", dpos), ("u stranici", np.array(dinpage))):
        st, p = mod_test(pos, L); res.append((p, L, nm))
res.sort()
print("(2) najmanji p (pozicija mod L):", [(f"{p:.4f}", L, nm) for p, L, nm in res[:4]], f"— testova {len(res)}, Bonferroni prag 0,05/{len(res)} = {0.05/len(res):.5f}")
# (3) grupiranje naspram M0
def m0_dpos():
    out = []
    for pi, p in enumerate(pages):
        x = rng.integers(0, 29, len(p))
        for i in range(1, len(x)):
            while x[i] == x[i-1] and rng.random() < 0.813: x[i] = rng.integers(29)
        out += list(offs[pi] + np.nonzero(x[1:] == x[:-1])[0] + 1)
    return np.array(out)
def pairs_within(pos, d): return sum(np.sum((pos[j+1:] - pos[j]) <= d) for j in range(len(pos)))
sims = [m0_dpos() for _ in range(1000)]
for d in (5, 20, 50, 100, 300):
    o = pairs_within(dpos, d); v = np.array([pairs_within(s, d) for s in sims])
    print(f"(3) parova dvojki unutar {d:3d} runa: opaženo {o:3d}, M0 {v.mean():.1f}±{v.std():.1f}, p(≥)={(np.sum(v >= o)+1)/1001:.3f}")
# disperzija po stranicama
cnt = np.bincount(dpage, minlength=55); exp = np.array([len(p)-1 for p in pages]) * 86 / sum(len(p)-1 for p in pages)
print(f"    disperzija po stranicama χ² = {((cnt-exp)**2/exp).sum():.1f} (df 54); max stranica {int(np.argmax(cnt))} s {cnt.max()} (očekivano {exp[np.argmax(cnt)]:.1f})")
# (4) položaj u retku
line_pos = []
for s in S:
    k = 0; prev = None
    for x in s:
        if x == "/": k = 0; continue
        if isinstance(x, int):
            if prev is not None and x == prev: line_pos.append(k)
            prev = x; k += 1
print(f"(4) položaj dvojke u retku (indeks druge rune): medijan {np.median(line_pos):.0f}, na početku retka (k=0): {sum(1 for k in line_pos if k == 0)}")
