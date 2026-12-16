"""E11 kontrole: (1) implementacija: rate() na riješenom tekstu sa sentence-markerima; (2) osjetljivost na F-desinkronizaciju."""
import glob, re, numpy as np, sympy
from lp import IDX, PRIMES
import e11_primescreen as E
rng = np.random.default_rng(7)
# (1) riješeni tekst pretvoren u isti format ('.' između rečenica)
toks = []
for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")):
    t = open(f, encoding="utf-8").read().replace("\n", "")
    for ch in t:
        if ch in IDX: toks.append(IDX[ch])
        elif ch in "⁘⁜": toks.append(".")
segs = [toks]
sents, n = E.sentence_stream(segs)
plain = np.array([x for x in toks if x != "."])
pv = np.array(PRIMES)[plain]
r = np.mean([sympy.isprime(int(pv[s].sum())) for s in sents])
print(f"(1) riješeni tekst kroz E11 kod: {r:.3f} nad {len(sents)} rečenica (očekivano ≈0.44)")
# (2) F-desinkronizacija: šifriraj riješeni tekst φ-ključem s F-interrupterima, dešifriraj ignorirajući interruptere
PL = E.PL
k = (PL[:len(plain)] - 1) % 29
c, j = [], 0
for x in plain:
    if x == 0: c.append(0)          # interrupter: F ostaje F, ključ ne napreduje
    else: c.append((x + k[j]) % 29); j += 1
c = np.array(c)
naive = (c - k[:len(c)]) % 29       # dekoder bez F-pravila
pvn = np.array(PRIMES)[naive]
r2 = np.mean([sympy.isprime(int(pvn[s].sum())) for s in sents])
first_F = int(np.argmax(plain == 0))
print(f"(2) isti tekst, φ-ključ s F-interrupterima, naivni dekoder: {r2:.3f}; prvi F na poziciji {first_F} od {len(plain)}; udio F u tekstu {np.mean(plain==0):.3f}")
