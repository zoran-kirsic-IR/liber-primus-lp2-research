"""E18a: 'fallback' model (operacija se mijenja da se izbjegne dvojka) — test neovisan o ključu.
Šifrant: C = P + k; ako bi C == C_prev, koristi zamjensku operaciju g. Preusmjereni događaji (≈ 445 − 86 = 359)
padaju na Δ = g − C_prev s raspodjelom koja ovisi o g i o raspodjeli otvorenog teksta. Uspoređujemo s opaženim Δ(1..28)."""
import numpy as np, sympy
from scipy.stats import chi2
from lp import segments, runes, PRIMES
from lagdiff import load_corpus
S = segments()[:55]
D = np.zeros(29)
for s in S:
    r = np.array(runes(s)); np.add.at(D, (r[1:] - r[:-1]) % 29, 1)
obs = D[1:]; T = obs.sum(); R0 = 445.4 - 86
eng = np.bincount([x for w in load_corpus(200000) for x in w], minlength=29); pe = eng / eng.sum()
pl = np.array([p for p in sympy.primerange(2, 200000)])
phi = (pl - 1) % 29; pk = np.bincount(phi, minlength=29) / len(phi); pdk = np.bincount((phi[1:] - phi[:-1]) % 29, minlength=29) / (len(phi) - 1)
def pat_from_P(f):        # Δ = f(P), P ~ engleski
    q = np.zeros(29)
    for p in range(29): q[f(p) % 29] += pe[p]
    return q
U = np.ones(29) / 28; U[0] = 0
M = {"redraw (uniformno)": U,
     "Beaufort: Δ=−2P": pat_from_P(lambda p: -2 * p),
     "Atbash+ključ: Δ=28−2P": pat_from_P(lambda p: 28 - 2 * p),
     "sljedeći φ element: Δ=k₊₁−k": pdk,
     "dvostruki ključ: Δ=k (φ)": pk,
     "P+1: Δ=P+1 (otvoreni tekst +1)": pat_from_P(lambda p: p + 1)}
for s_ in (1, 2, 3): M[f"konstantni pomak s={s_}"] = np.eye(29)[s_]
def chi(pat, R):
    pat = pat[1:] / pat[1:].sum(); e = (T - R) / 28 + R * pat; return ((obs - e) ** 2 / e).sum()
print(f"opaženo Δ(1..28): χ² naspram uniformnog = {chi(U, 0):.2f} (df 27, p={chi2.sf(chi(U,0),27):.3f})")
print(f"{'model':36s} χ²(R=359)   p        najbolji R   χ²(R̂)")
for name, pat in M.items():
    c = chi(pat, R0); Rs = np.linspace(0, 400, 401); cs = [chi(pat, r) for r in Rs]; rb = Rs[int(np.argmin(cs))]
    print(f"{name:36s} {c:9.1f}  {chi2.sf(c, 27):.1e}   {rb:5.0f}      {min(cs):.1f}")
# najveći pojedinačni višak u opaženom: koje Δ
print("najveći Δ:", sorted(((int(obs[d-1]), d) for d in range(1, 29)), reverse=True)[:4], "očekivano", round(T/28))
