"""Neovisna reprodukcija statistike: duplikati, razlike, razmak-5, T7."""
import random, statistics as st
from lp import segments, runes, words
import numpy as np
S = segments()[:55]
pages = [runes(s) for s in S]
# 1) duplikati unutar stranica
trans = sum(len(p) - 1 for p in pages)
dbl = sum(1 for p in pages for a, b in zip(p, p[1:]) if a == b)
stream = [x for p in pages for x in p]
dbl_global = [i for i in range(1, len(stream)) if stream[i] == stream[i-1]]
print(f"prijelazi unutar stranica={trans} duplikati={dbl} ({dbl/trans:.5%}); globalni tok: {len(dbl_global)} duplikata / {len(stream)-1}")
# 2) razlike
d = np.zeros(29, int)
for p in pages:
    for a, b in zip(p, p[1:]): d[(b - a) % 29] += 1
print("Δ histogram:", d.tolist())
nz = d[1:]; exp = nz.sum() / 28
print(f"chi2 (Δ=1..28, df=27) = {((nz-exp)**2/exp).sum():.3f}")
# 3) razmak unutar riječi
W = [w for s in S for w in words(s)]
print("riječi:", len(W), "runa u riječima:", sum(map(len, W)))
for lag in range(1, 11):
    m = sum(1 for w in W for i in range(len(w) - lag) if w[i] == w[i + lag])
    n = sum(max(0, len(w) - lag) for w in W)
    print(f"  lag {lag:2d}: {m:4d}/{n:5d} = {m/n:.4f}")
# 4) T7: lag-1 Pearson autokorelacija razmaka između duplikata (globalni tok)
def t7(pos):
    g = np.diff(pos); return np.corrcoef(g[:-1], g[1:])[0, 1], len(g)
r, ng = t7(dbl_global); print(f"T7 globalni tok: r1={r:+.4f} nad {ng} razmaka")
# T7 permutacijski null: permutiraj redoslijed razmaka (čuva multiskup razmaka)
rng = np.random.default_rng(3301)
g = np.diff(dbl_global); hits = 0; R = 20000
for _ in range(R):
    h = rng.permutation(g); hits += np.corrcoef(h[:-1], h[1:])[0, 1] >= r
print(f"T7 permutacijski p (jednostrano, plus-one) = {(hits+1)/(R+1):.5f}")
