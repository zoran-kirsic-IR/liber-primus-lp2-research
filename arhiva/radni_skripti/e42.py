"""E42: linearne rekurencije 2. reda kao generator ključa: k_i = a·k_{i−j} + b·k_{i−k} (mod 29), a, b ∈ {+1, −1}, 1 ≤ j < k ≤ 40
(lagged Fibonacci; uključuje Fibonacci (j=1,k=2) i Lucas). Tada je C_i − a·C_{i−j} − b·C_{i−k} = P_i − a·P_{i−j} − b·P_{i−k}: kombinacija
otvorenog teksta s neravnomjernom raspodjelom → IoC te kombinacije > 1/29 (i uz retry, za dijelove bez pomaka faze).
Statistika: IoC kombinacije unutar stranica. Null: Markov (opaženi Δ₁), max-stat. Kontrola: engleski + LFG ključ + retry."""
import numpy as np, glob, itertools
from lp import segments, runes, IDX
rng = np.random.default_rng(42)
pages = [np.array(runes(s)) for s in segments()[:55]]; KM = 40
COMB = [(j, k, a, b) for j in range(1, KM) for k in range(j + 1, KM + 1) for a in (1, -1) for b in (1, -1)]
def iocs(pg):
    out = np.zeros(len(COMB)); 
    hs = {}
    for idx, (j, k, a, b) in enumerate(COMB):
        h = np.zeros(29)
        for p in pg:
            if len(p) > k: h += np.bincount((p[k:] - a * p[k-j:len(p)-j] - b * p[:len(p)-k]) % 29, minlength=29)
        n = h.sum(); out[idx] = (h * (h - 1)).sum() / (n * (n - 1))
    return out
obs = iocs(pages)
H1 = sum(np.bincount((p[1:] - p[:-1]) % 29, minlength=29) for p in pages); d1 = H1 / H1.sum()
def markov():
    out = []
    for p in pages:
        x = np.empty(len(p), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(p) - 1, p=d1))) % 29; out.append(x)
    return out
NL = np.array([iocs(markov()) for _ in range(60)]); mu, sd = NL.mean(0), NL.std(0)
z = (obs - mu) / sd; i = int(np.argmax(z))
fw = ((NL - mu) / sd).max(1)
print(f"{len(COMB)} kombinacija; LP2 max z = {z[i]:.2f} za (j,k,a,b) = {COMB[i]}; IoC {obs[i]:.5f}; null max-stat {fw.mean():.2f} ± {fw.std():.2f} (max {fw.max():.2f})")
print("Fibonacci (1,2,+,+):", round(float(z[COMB.index((1, 2, 1, 1))]), 2))
P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
lens = [len(p) for p in pages]
for (j, k, a, b) in ((1, 2, 1, 1), (3, 7, 1, -1), (5, 17, 1, 1), (24, 55, 1, 1) if False else (13, 31, -1, 1)):
    K = list(rng.integers(0, 29, k))
    while len(K) < 40000: K.append((a * K[-j] + b * K[-k]) % 29)
    K = np.array(K); Pt = np.roll(np.resize(P0, 12956 + len(P0)), -int(rng.integers(0, len(P0))))[:12956]; out = []; jj = 0
    for x in Pt:
        c = (x + K[jj]) % 29
        while out and c == out[-1] and rng.random() < 0.8075: jj += 1; c = (x + K[jj]) % 29
        out.append(int(c)); jj += 1
    zc = (iocs(np.split(np.array(out), np.cumsum(lens)[:-1])) - mu) / sd
    print(f"kontrola LFG ({j},{k},{a:+d},{b:+d}) + retry: z na pravoj kombinaciji = {zc[COMB.index((j, k, a, b))]:.1f}")
