"""E11: 'prime-sentence' validator — key-free kriterij neovisan o engleskom LM-u.
Rečenica u LP2 = runski tok između '.' (provjereno na AN END: '.' = ⁘/⁜). Tok 0–54 spojen, rečenice mogu prelaziti stranice.
Za kandidat ključ: P = sgn*(C - K) (+atbash varijanta), mjeri udio rečenica s prostim gematrijskim zbrojem."""
import numpy as np, sympy, sys, itertools
from lp import segments, PRIMES, LAT, IDX
rng = np.random.default_rng(1033)
S = segments()
def sentence_stream(segs):
    toks = [x for s in segs for x in s if isinstance(x, int) or x == "."]
    sents, cur, pos = [], [], 0
    idx = []  # (globalna pozicija runa) po rečenici
    for x in toks:
        if x == ".":
            if cur: sents.append(cur); cur = []
        else: cur.append(pos); pos += 1
    if cur: sents.append(cur)
    return sents, pos
SENTS, N = sentence_stream(S[:55])
C = np.array([x for s in S[:55] for x in s if isinstance(x, int)])
PV = np.array(PRIMES)
PRIME = np.zeros(29 * 110, bool)
for v in range(len(PRIME)): PRIME[v] = sympy.isprime(v)
def bigprime(v):  # sumovi mogu biti veći od tablice
    return PRIME[v] if v < len(PRIME) else sympy.isprime(int(v))
def rate(plain):
    pv = PV[plain]; h = 0
    for s in SENTS: h += bigprime(int(pv[s].sum()))
    return h / len(SENTS)
print(f"rečenica={len(SENTS)}, runa={N}, duljine rečenica: medijan {np.median([len(s) for s in SENTS]):.0f}")

# --- null: uniformni slučajni plaintext (= slučajni ključ) ---
null = np.array([rate(rng.integers(0, 29, N)) for _ in range(2000)])
mu, sd = null.mean(), null.std()
print(f"NULL slučajni ključ: {mu:.4f} ± {sd:.4f}; 99.9. percentil {np.quantile(null, .999):.4f}")
print(f"identitet (ciphertext kao plaintext): {rate(C):.4f}")

# --- obitelji ključeva ---
def primes_list(n):
    out, p = [], 2
    while len(out) < n:
        if sympy.isprime(p): out.append(p)
        p += 1
    return np.array(out)
PL = primes_list(N + 3500)
FIB = [1, 2]
while len(FIB) < N + 100: FIB.append(FIB[-1] + FIB[-2])
FIB = np.array([f % 29 for f in FIB])
def w2k(w):
    w = w.replace("V", "U").replace("K", "C").replace("Q", "C"); k = []
    while w:
        for L in sorted(LAT, key=len, reverse=True):
            if w.startswith(L): k.append(LAT.index(L)); w = w[len(L):]; break
    return np.array(k)
WORDS = ["DIVINITY", "FIRFUMFERENFE", "CIRCUMFERENCE", "INTUS", "LIBERPRIMUS", "TRUTH", "INSTAR", "PRIMES",
         "TOTIENT", "CONSUMPTION", "PRESERVATION", "ADHERENCE", "SHED", "PILGRIM", "KOAN", "EMERGE", "CICADA", "MOBIUS",
         "PARABLE", "WELCOME", "WISDOM", "ANEND", "DEEPWEB", "THELOSSOFDIVINITY", "SELFRELIANCE", "ENLIGHTENMENT"]
pg_start = np.cumsum([0] + [sum(isinstance(x, int) for x in s) for s in S[:55]])[:-1]
page_pos = np.concatenate([np.arange(b - a) for a, b in zip(pg_start, list(pg_start[1:]) + [N])])
def keys():
    for s in range(29): yield f"shift{s}", np.full(N, s)
    for o in range(0, 3000, 1):
        yield f"phi_cont_o{o}", (PL[o:o+N] - 1) % 29
    for o in range(0, 300):
        yield f"phi_page_o{o}", (PL[o + page_pos] - 1) % 29
        yield f"prime_page_o{o}", PL[o + page_pos] % 29
    for o in range(0, 1000): yield f"prime_cont_o{o}", PL[o:o+N] % 29
    yield "fib_cont", FIB[:N]; yield "fib_page", FIB[page_pos]
    for w in WORDS:
        k = w2k(w)
        yield f"vig_{w}_cont", k[np.arange(N) % len(k)]
        yield f"vig_{w}_page", k[page_pos % len(k)]
results = []
for name, K in keys():
    for sgn in (1, -1):
        p = (sgn * (C - K)) % 29
        results.append((rate(p), name, sgn, 0)); results.append((rate(28 - p), name, sgn, 1))
results.sort(reverse=True)
M = len(results)
print(f"testirano konfiguracija: {M}")
for r, n, s, a in results[:12]:
    print(f"  {r:.4f}  z={(r-mu)/sd:+.2f}  {n} sgn={s:+d} atbash={a}")
# max-stat null: isti broj neovisnih slučajnih plaintexta je pesimističan; aproksimiramo Gumbel preko normal max
from scipy.stats import norm
zmax = (results[0][0] - mu) / sd
print(f"max z={zmax:.2f}; Bonferroni p ≈ {min(1, M * norm.sf(zmax)):.3f}")
