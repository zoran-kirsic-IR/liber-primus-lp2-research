"""E11b: φ/prime kontinuirani ključevi s pravilom 'svaki ciphertext ᚠ = interrupter' (ključ ne napreduje, izlaz F)."""
import numpy as np, sympy
from scipy.stats import norm
import e11_primescreen as E
from lp import PRIMES
C = E.C; N = E.N; PL = E.PL
isF = (C == 0); jidx = np.cumsum(~isF) - (~isF)   # indeks ključa za svaku poziciju
def dec(K, sgn, atb):
    p = (sgn * (C - K[jidx])) % 29
    if atb: p = 28 - p
    p[isF] = 0
    return p
# kontrola na riješenom tekstu (E11 kontrola 2 s F-skip dekoderom)
import e11_control as CC
k = (PL[:len(CC.plain)] - 1) % 29
cf = CC.c; jf = np.cumsum(cf != 0) - (cf != 0)
pf = (cf - k[jf]) % 29; pf[cf == 0] = 0
pv = np.array(PRIMES)[pf]
print(f"kontrola: riješeni tekst, φ + F-skip dekoder: {np.mean([sympy.isprime(int(pv[s].sum())) for s in CC.sents]):.3f}")
res = []
for o in range(3000):
    for nm, K in (("phi", (PL[o:o+N] - 1) % 29), ("prime", PL[o:o+N] % 29)):
        for sgn in (1, -1):
            for atb in (0, 1):
                res.append((E.rate(dec(K, sgn, atb)), nm, o, sgn, atb))
res.sort(reverse=True)
print(f"konfiguracija: {len(res)}")
for r in res[:8]: print(f"  {r[0]:.4f} z={(r[0]-E.mu)/E.sd:+.2f} {r[1:]}")
z = (res[0][0] - E.mu) / E.sd; print(f"Bonferroni p ≈ {min(1, len(res)*norm.sf(z)):.3f}")
