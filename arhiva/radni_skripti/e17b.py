"""E17b: ako je redoslijed (navigacija) primijenjen na OTVORENI tekst prije šifriranja, ispravan ključ i dalje daje
engleski unigram otisak (IoC ≈ 0,061) bez obzira na redoslijed. Screen ključnih obitelji kriterijem IoC (neovisan o redoslijedu)."""
import numpy as np, sympy, glob
from lp import segments, runes, IDX, LAT
from e11_primescreen import PL, FIB, WORDS, w2k  # isti skup obitelji kao E11
S = segments()[:55]; C = np.array([x for s in S for x in runes(s)]); N = len(C)
starts = np.cumsum([0] + [len(runes(s)) for s in S])[:-1]
pp = np.concatenate([np.arange(b - a) for a, b in zip(starts, list(starts[1:]) + [N])])
def ioc(p):
    c = np.bincount(p, minlength=29); n = c.sum(); return (c*(c-1)).sum()/(n*(n-1))
isF = C == 0; jF = np.cumsum(~isF) - (~isF)
def dec(K, sgn, fskip):
    if fskip:
        p = (C + sgn*K[jF]) % 29; p[isF] = 0; return p
    return (C + sgn*K[:N]) % 29
# kontrola: riješeni tekst NASUMIČNO PREMJEŠTEN, φ-šifriran (bez i s interrupterima)
rng = np.random.default_rng(7)
pl = []
for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")):
    pl += [IDX[c] for c in open(f, encoding="utf-8").read() if c in IDX]
pl = rng.permutation(np.array(pl)); n = len(pl); K = (PL[:n+10] - 1) % 29
c0 = (pl + K[:n]) % 29
c1, j = [], 0
for x in pl:
    if x == 0: c1.append(0)
    else: c1.append((x + K[j]) % 29); j += 1
c1 = np.array(c1); jf = np.cumsum(c1 != 0) - (c1 != 0)
pf = (c1 - K[jf]) % 29; pf[c1 == 0] = 0
print(f"kontrola (premješteni riješeni tekst): bez interruptera {ioc((c0-K[:n])%29):.4f}; s interrupterima naivno {ioc((c1-K[:n])%29):.4f}, F-skip {ioc(pf):.4f}; slučajni ključ {ioc((c0-rng.integers(0,29,n))%29):.4f}")
null = np.array([ioc((C + rng.integers(0, 29, N)) % 29) for _ in range(2000)]); mu, sd = null.mean(), null.std()
print(f"null (slučajni ključ, LP2): {mu:.5f} ± {sd:.5f}")
def keys():
    for o in range(3000): yield f"phi_cont_o{o}", (PL[o:o+N+10] - 1) % 29
    for o in range(3000): yield f"prime_cont_o{o}", PL[o:o+N+10] % 29
    for o in range(300):
        yield f"phi_page_o{o}", np.r_[(PL[o + pp] - 1) % 29, np.zeros(10, int)]
        yield f"prime_page_o{o}", np.r_[PL[o + pp] % 29, np.zeros(10, int)]
    yield "fib_cont", np.r_[FIB[:N], np.zeros(10, int)]; yield "fib_page", np.r_[FIB[pp], np.zeros(10, int)]
    for w in WORDS:
        k = w2k(w); yield f"vig_{w}_cont", k[np.arange(N+10) % len(k)]; yield f"vig_{w}_page", np.r_[k[pp % len(k)], np.zeros(10, int)]
res = []
for name, K in keys():
    for sgn in (1, -1):
        for fs in (0, 1):
            if fs and "page" in name: continue
            res.append((ioc(dec(K, sgn, fs)), name, sgn, fs))
res.sort(reverse=True)
print(f"konfiguracija: {len(res)}; najbolje:")
for r in res[:5]: print(f"   IoC={r[0]:.5f} z={(r[0]-mu)/sd:+.2f} {r[1:]}")
print(f"cilj za ispravan ključ ≈ 0,061 (z ≈ {(0.061-mu)/sd:+.0f})")
# ispravak: zasebni null za F-skip dekoder (postavljanje svih ᚠ na 0 samo po sebi diže IoC)
nullF = np.array([ioc(dec(rng.integers(0, 29, N + 10), 1, 1)) for _ in range(2000)]); muF, sdF = nullF.mean(), nullF.std()
r0 = [r for r in res if r[3] == 0]; r1 = [r for r in res if r[3] == 1]
print(f"BEZ interruptera: {len(r0)} konf., najbolji IoC={r0[0][0]:.5f} z={(r0[0][0]-mu)/sd:+.2f} {r0[0][1:3]}; Bonferroni p≈{min(1,len(r0)*np.mean(null>=r0[0][0]) if False else 1):.0f}")
from scipy.stats import norm
print(f"   Bonferroni (normal) p ≈ {min(1, len(r0)*norm.sf((r0[0][0]-mu)/sd)):.3f}")
print(f"F-SKIP: null {muF:.5f} ± {sdF:.5f}; {len(r1)} konf., najbolji IoC={r1[0][0]:.5f} z={(r1[0][0]-muF)/sdF:+.2f} {r1[0][1:3]}; Bonferroni p ≈ {min(1, len(r1)*norm.sf((r1[0][0]-muF)/sdF)):.3f}")
print(f"   kontrola F-skip na premještenom riješenom tekstu: 0,0374 naspram njegova nulla ≈ {np.mean([ioc(np.where(c1==0,0,(c1-rng.integers(0,29,n))%29)) for _ in range(200)]):.4f}")
