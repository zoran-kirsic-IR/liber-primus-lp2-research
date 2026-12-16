"""E20: razlikuju li se 'pustinjske' stranice (seg 4–8 i 11–18) od ostatka po statistikama koje NISU korištene za njihov odabir?
Null: blok-permutacija — dva nepreklapajuća slučajna bloka od 5 i 8 susjednih stranica.
Dodatno (unaprijed definirano): stranice s crvenim inicijalom (drop-cap, Dukotah R22-D) naspram ostalih."""
import numpy as np
from scipy.stats import chi2_contingency
from lp import segments, runes, words
rng = np.random.default_rng(1033)
S = segments()[:55]
PR = [runes(s) for s in S]; WS = [words(s) for s in S]
def stats(sel):
    sel = set(sel); A = [i for i in range(55) if i in sel]; B = [i for i in range(55) if i not in sel]
    def delta(ix):
        h = np.zeros(29)
        for i in ix:
            r = np.array(PR[i]); np.add.at(h, (r[1:] - r[:-1]) % 29, 1)
        return h
    def uni(ix): return np.bincount([x for i in ix for x in PR[i]], minlength=29)
    def lagw(ix, k):
        m = n = 0
        for i in ix:
            for w in WS[i]:
                for j in range(len(w) - k): n += 1; m += w[j] == w[j + k]
        return m / max(n, 1)
    def wl(ix): L = [len(w) for i in ix for w in WS[i]]; return np.mean(L), np.mean(np.array(L) == 2)
    def sent(ix): return sum(sum(1 for x in S[i] if x == ".") for i in ix) / sum(len(PR[i]) for i in ix) * 100
    def dbl(ix): return sum(np.sum(np.array(PR[i][1:]) == np.array(PR[i][:-1])) for i in ix) / sum(len(PR[i]) - 1 for i in ix)
    dA, dB = delta(A), delta(B)
    return {"dvojke (kontrola odabira)": dbl(A) - dbl(B),
            "Δ(1..28) χ²": chi2_contingency([dA[1:], dB[1:]])[0],
            "unigram χ²": chi2_contingency([uni(A), uni(B)])[0],
            "lag-5 unutar riječi": lagw(A, 5) - lagw(B, 5),
            "lag-2..4 unutar riječi": sum(lagw(A, k) for k in (2, 3, 4)) - sum(lagw(B, k) for k in (2, 3, 4)),
            "srednja duljina riječi": wl(A)[0] - wl(B)[0],
            "udio dvorunskih riječi": wl(A)[1] - wl(B)[1],
            "točke na 100 runa": sent(A) - sent(B)}
D = list(range(4, 9)) + list(range(11, 19))
obs = stats(D)
def rand_blocks():
    while True:
        a = rng.integers(0, 51); b = rng.integers(0, 48)
        A = set(range(a, a + 5)); B = set(range(b, b + 8))
        if not A & B: return sorted(A | B)
null = [stats(rand_blocks()) for _ in range(1000)]
print("pustinja (seg 4–8, 11–18) naspram ostatka; blok-permutacijski null (1000):")
for k, v in obs.items():
    x = np.array([n[k] for n in null])
    p = (np.sum(np.abs(x - x.mean()) >= abs(v - x.mean())) + 1) / (len(x) + 1)
    print(f"   {k:26s} {v:+9.4f}   null {x.mean():+.4f}±{x.std():.4f}   p(dvostrano)={p:.3f}")
# drop-cap (crveni inicijal) stranice — originalna numeracija -> segment
dc_pages = [0, 3, 6, 7, 8, 15, 23, 27, 33, 39, 40, 53, 54]
seg = [p if p <= 49 else p - 1 for p in dc_pages]
obs2 = stats(seg)
def rand_set(): return sorted(rng.choice(55, len(seg), replace=False))
null2 = [stats(rand_set()) for _ in range(1000)]
print(f"stranice s crvenim inicijalom (seg {seg}) naspram ostalih; null = slučajni skup istog broja stranica:")
for k, v in obs2.items():
    x = np.array([n[k] for n in null2])
    p = (np.sum(np.abs(x - x.mean()) >= abs(v - x.mean())) + 1) / (len(x) + 1)
    print(f"   {k:26s} {v:+9.4f}   null {x.mean():+.4f}±{x.std():.4f}   p={p:.3f}")
