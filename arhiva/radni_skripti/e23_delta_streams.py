"""E23: otisak razlika susjednih runa Δ = C_i − C_{i−1} pod φ/prostim tokom ključa (s i bez collision-retry pravila, q = 0,8075, open-liber-primus #25).
Pod tokom pₙ ili pₙ−1: Δ = ΔP ± (k_i − k_{i−1}); razlike uzastopnih prostih brojeva (razmaci) su parne i male -> Δ bi mogao biti neravnomjeran.
Uspoređuje χ²(Δ=1..28 naspram uniformnog) i broj dvojki s LP2 (χ² = 42,1; 86 dvojki)."""
import numpy as np, glob, sympy
from lp import IDX, segments, runes
rng = np.random.default_rng(3301)
P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
N = 12956; PL = np.array(list(sympy.primerange(2, 3_000_000)))
def enc(P, K, mode, q):
    out = []; j = 0; s = -1 if mode == "sub" else 1
    for p in P:
        c = (p - s * K[j]) % 29
        while out and c == out[-1] and q and rng.random() < q: j += 1; c = (p - s * K[j]) % 29
        out.append(c); j += 1
    return np.array(out)
def chi_d(C):
    d = np.bincount((C[1:] - C[:-1]) % 29, minlength=29)[1:]; e = d.sum() / 28; return ((d - e) ** 2 / e).sum(), d
S = segments()[:55]; LPc = np.concatenate([runes(s) for s in S])
x_obs, d_obs = chi_d(LPc); print(f"LP2: χ²(Δ) = {x_obs:.1f}, dvojke (globalni tok) = {np.sum(LPc[1:] == LPc[:-1])}")
for stream in ("primes", "totient"):
    for q in (0, 0.8075):
        xs, ds = [], []
        for r in range(40):
            o = int(rng.integers(0, 200)); st = int(rng.integers(0, len(P0)))
            P = np.roll(np.resize(P0, N + len(P0)), -st)[:N]
            K = (PL[o:o + 3 * N] - (1 if stream == "totient" else 0)) % 29
            C = enc(P, K, rng.choice(["sub", "add"]), q); x, _ = chi_d(C); xs.append(x); ds.append(np.sum(C[1:] == C[:-1]))
        print(f"{stream:8s} q={q:<6} χ²(Δ) = {np.mean(xs):7.1f} ± {np.std(xs):5.1f} (min {min(xs):.1f}); dvojke {np.mean(ds):.0f}")
# kontrola: isti engleski s jednoliko slučajnim ključem i retry
xs = []
for r in range(40):
    P = np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N]
    xs.append(chi_d(enc(P, rng.integers(0, 29, 3 * N), "sub", 0.8075))[0])
print(f"kontrola slučajni ključ + retry: χ²(Δ) = {np.mean(xs):.1f} ± {np.std(xs):.1f}")
