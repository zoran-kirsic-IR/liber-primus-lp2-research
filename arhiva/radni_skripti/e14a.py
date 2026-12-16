"""E14a: test per-word BIJEKCIJE (bilo koja supstitucija po riječi, ne samo pomak).
Pod H: C_i = σ_w(P_i), σ_w slučajna permutacija po riječi => C_i = C_{i+k} ⇔ P_i = P_{i+k} (unutar riječi),
a D_k nema engleski oblik (zato E8 to ne bi vidio). Predviđanje: stopa jednakosti na lagu k = engleska stopa
(za istu raspodjelu duljina riječi i položaja). Mješavina: rate_k = f·eng_k + (1-f)/29, isti f za sve k>=2."""
import numpy as np
from scipy.stats import chi2
from lagdiff import load_corpus
from lp import segments, words
W = [w for s in segments()[:55] for w in words(s)]
cw = load_corpus()
byL = {}
for w in cw: byL.setdefault(len(w), []).append(w)
# engleska stopa P(P_i = P_{i+k}) uvjetovano na duljinu riječi L i položaj i, ponderirano LP2 sastavom
def eng_rate(k):
    num = den = 0.0
    for w in W:
        L = len(w)
        if L <= k: continue
        ref = byL.get(L)
        if not ref: continue
        arr = np.array(ref[:20000])
        r = (arr[:, :-k] == arr[:, k:]).mean(0)    # po položaju i
        num += r.sum(); den += L - k
    return num / den
print(" k   n     obs     eng     f_hat")
rows = []
for k in range(2, 9):
    m = sum(w[i] == w[i+k] for w in W for i in range(len(w) - k)); n = sum(max(0, len(w) - k) for w in W)
    e = eng_rate(k); f = (m/n - 1/29) / (e - 1/29)
    rows.append((k, n, m, e)); print(f"{k:2d} {n:5d}  {m/n:.4f}  {e:.4f}  {f:+.2f}")
# MLE zajedničkog f i LR test homogenosti
def ll(f, rows):
    s = 0
    for k, n, m, e in rows:
        p = np.clip(f*e + (1-f)/29, 1e-9, 1); s += m*np.log(p) + (n-m)*np.log(1-p)
    return s
fs = np.linspace(-0.5, 1, 1501); L0 = [ll(f, rows) for f in fs]; fh = fs[int(np.argmax(L0))]
Lsep = sum(max(ll(f, [r]) for f in fs) for r in rows)
LR = 2*(Lsep - max(L0)); print(f"zajednički f̂={fh:.2f}; LR homogenosti={LR:.2f}, df={len(rows)-1}, p={chi2.sf(LR, len(rows)-1):.4f}")
print(f"LR f=0 naspram f̂: {2*(max(L0)-ll(0,rows)):.2f} (df 1)")
# Dvojke (k=1): pod bijekcijom bi plaintext dvojke prešle u ciphertext
m1 = sum(w[i] == w[i+1] for w in W for i in range(len(w)-1)); n1 = sum(len(w)-1 for w in W)
print(f"k=1: LP2 {m1/n1:.4f}, engleski {eng_rate(1):.4f}  (bijekcija bi očuvala engleske dvojke)")
