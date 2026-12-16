"""E12: karakterizacija lag-5 viška unutar riječi (eksplorativno)."""
import numpy as np, collections
from lp import segments, runes, words
from scipy.stats import binomtest, chi2_contingency
S = segments()[:55]
W = [(pi, w) for pi, s in enumerate(S) for w in words(s)]
m5 = [(pi, len(w), i, w[i]) for pi, w in W for i in range(len(w) - 5) if w[i] == w[i+5]]
n5 = [(pi, len(w), i) for pi, w in W for i in range(len(w) - 5)]
print(f"unutar riječi: {len(m5)}/{len(n5)} = {len(m5)/len(n5):.4f}; binom vs 1/29 p={binomtest(len(m5),len(n5),1/29,'greater').pvalue:.2e}")
# preko granica riječi (globalni tok unutar stranice, parovi koji prelaze granicu)
cm = cn = 0
for s in S:
    r = runes(s); wid = []; k = 0
    for w in words(s): wid += [k]*len(w); k += 1
    for i in range(len(r) - 5):
        if wid[i] != wid[i+5]: cn += 1; cm += r[i] == r[i+5]
print(f"preko granica: {cm}/{cn} = {cm/cn:.4f}")
print("chi2 unutar vs preko:", chi2_contingency([[len(m5), len(n5)-len(m5)], [cm, cn-cm]])[1])
# po početnoj poziciji i
pos = collections.Counter(min(i, 4) for *_, i, _ in m5); posn = collections.Counter(min(i, 4) for *_, i in n5)
print("po poziciji i (4=4+):", {k: f"{pos[k]}/{posn[k]}={pos[k]/posn[k]:.3f}" for k in sorted(posn)})
# po duljini riječi
L = collections.Counter(min(l, 10) for _, l, *_ in m5); Ln = collections.Counter(min(l, 10) for _, l, _ in n5)
print("po duljini (10=10+):", {k: f"{L[k]}/{Ln[k]}={L[k]/Ln[k]:.3f}" for k in sorted(Ln)})
# 'rub-na-rub': i=0 i i+5=len-1 (riječi duljine 6)
# po vrijednosti rune
v = collections.Counter(x for *_, x in m5); print("vrijednosti runa (top):", v.most_common(6), "χ² uniformnost p=",
      chi2_contingency([[v[k] for k in range(29)], [len(m5)/29]*29])[1] if False else "")
from scipy.stats import chisquare
print("χ² uniformnost vrijednosti:", chisquare([v[k] for k in range(29)]).pvalue)
# po stranicama: disperzija
pm = collections.Counter(pi for pi, *_ in m5); pn = collections.Counter(pi for pi, *_ in n5)
obs = np.array([pm[p] for p in range(55)]); exp = np.array([pn[p] for p in range(55)]) * len(m5)/len(n5)
print(f"disperzija po stranicama: χ²={((obs-exp)**2/exp.clip(1e-9)).sum():.1f} df=54")
# prva vs druga polovica knjige, i stranice 0-2
for a, b in ((0, 27), (27, 55)):
    mm = sum(pm[p] for p in range(a, b)); nn = sum(pn[p] for p in range(a, b)); print(f"  stranice {a}-{b-1}: {mm}/{nn}={mm/nn:.4f}")
# druge kombinacije: lag-5 unutar riječi uvjetovano na lag-1 duplikat u blizini?
