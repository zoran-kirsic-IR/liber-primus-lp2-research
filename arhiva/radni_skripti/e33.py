"""E33: kakav mora biti ključ? Simulacija: engleski otvoreni tekst (riješeni LP, ciklički pomaknut) + ključ tipa X + collision-retry (q=0,8075, troši ključ).
Statistike neovisne o ključu: χ² učestalosti runa (df 28), χ² Δ₁ (1..28, df 27), χ² Δ₂ (razlike na lagu 2, df 28), dvojke.
Uspoređuje s LP2."""
import numpy as np, sympy, glob, sys
sys.path.insert(0, "/home/claude/out")
from lp import segments, runes, IDX
from lagdiff import load_corpus
import cicada_istrazivanje as CI; CI.EXT = "/home/claude/ext"
rng = np.random.default_rng(29)
N = 12956
P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
eng = np.array([x for w in load_corpus(400000) for x in w])
def stats(C):
    u = np.bincount(C, minlength=29); eu = len(C) / 29
    d1 = np.bincount((C[1:] - C[:-1]) % 29, minlength=29)[1:]; e1 = d1.sum() / 28
    d2 = np.bincount((C[2:] - C[:-2]) % 29, minlength=29); e2 = d2.sum() / 29
    return ((u - eu) ** 2 / eu).sum(), ((d1 - e1) ** 2 / e1).sum(), ((d2 - e2) ** 2 / e2).sum(), np.mean(C[1:] == C[:-1]) * 100
LP2 = np.concatenate([runes(s) for s in segments()[:55]]); obs = stats(LP2)
def enc(P, K, q=0.8075):
    out = []; j = 0
    for p in P:
        c = (p + K[j]) % 29
        while out and c == out[-1] and rng.random() < q: j += 1; c = (p + K[j]) % 29
        out.append(int(c)); j += 1
    return np.array(out)
MF = CI._math_families(3 * N, extra=True)
def keygen(name):
    M = 3 * N
    if name == "slučajni (uniformni)": return rng.integers(0, 29, M)
    if name == "engleski running key": o = int(rng.integers(0, len(eng) - M)); return eng[o:o + M]
    if name == "LP1 running key": return np.resize(np.roll(P0, -int(rng.integers(0, len(P0)))), M)
    if name == "heksa-znamenke (0–15)": return rng.integers(0, 16, M)
    if name == "decimalne znamenke (0–9)": return rng.integers(0, 10, M)
    if name == "bajt mod 29 (pristran)": return rng.integers(0, 256, M) % 29
    if name == "ključ bez 0 (1–28)": return rng.integers(1, 29, M)
    o = int(rng.integers(0, 500)); return np.resize(MF[name][o:], M)
TYPES = ["slučajni (uniformni)", "bajt mod 29 (pristran)", "ključ bez 0 (1–28)", "engleski running key", "LP1 running key",
         "heksa-znamenke (0–15)", "decimalne znamenke (0–9)", "φ(n)", "σ(n)", "d(n)", "n²", "trokutni", "pₙ²", "svaki 3. prosti",
         "svaki 5. prosti", "svaki 7. prosti", "2ⁿ", "znamenke π", "znamenke e"]
print(f"LP2: unigram χ² {obs[0]:.1f} | Δ₁ χ² {obs[1]:.1f} | Δ₂ χ² {obs[2]:.1f} | dvojke {obs[3]:.2f} %")
print(f"{'tip ključa':28s} {'unigram':>14s} {'Δ₁':>14s} {'Δ₂':>14s} {'dvojke %':>9s}  najveći |z|")
for t in TYPES:
    X = []
    for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 12):
        P = np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N]; X.append(stats(enc(P, keygen(t))))
    X = np.array(X); m, s = X.mean(0), X.std(0) + 1e-9; z = (np.array(obs) - m) / s
    print(f"{t:28s} " + " ".join(f"{m[i]:7.1f}±{s[i]:5.1f}" for i in range(3)) + f" {m[3]:6.2f}   {np.max(np.abs(z[:3])):5.1f} ({['uni','Δ₁','Δ₂'][int(np.argmax(np.abs(z[:3])))]})")
