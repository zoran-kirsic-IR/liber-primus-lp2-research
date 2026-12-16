"""E34: periodički ključ (bilo kojeg sadržaja, period p ≤ 60) uz collision-retry koji troši ključ.
Retry pomiče fazu ključa (~2,8 % pozicija), pa klasični periodic-IoC test ne vidi periodičnost. Ali parovi (i, i+p) bez retry između
zadržavaju C_{i+p} − C_i = P_{i+p} − P_i (engleski oblik razlika), za udio ≈ (1 − 0,028)^p parova.
Test bez ključa: T_shape(p) = projekcija viška globalne raspodjele D_p (bez ćelije 0) na engleski profil razlika na lagu p.
Null: Markov s opaženom Δ₁ raspodjelom (isti kao E8, ali globalni tok). Pozitivna kontrola: engleski + periodički slučajni ključ + retry."""
import numpy as np, glob
from lp import segments, runes, IDX
from lagdiff import load_corpus
rng = np.random.default_rng(34)
KMAX = 60
pages = [np.array(runes(s)) for s in segments()[:55]]
eng = np.array([x for w in load_corpus(400000) for x in w])
def prof(stream, kmax=KMAX):
    H = np.zeros((kmax + 1, 29))
    for k in range(1, kmax + 1): H[k] = np.bincount((stream[k:] - stream[:-k]) % 29, minlength=29)
    return H / H.sum(1, keepdims=True)
E = prof(eng[:2_000_000])
def H_pages(pg, kmax=KMAX):
    H = np.zeros((kmax + 1, 29))
    for p in pg:
        for k in range(1, min(kmax, len(p) - 1) + 1): H[k] += np.bincount((p[k:] - p[:-k]) % 29, minlength=29)
    return H
def Tshape(H): X = (H / H.sum(1, keepdims=True).clip(1) - 1/29) * (E - 1/29); return X[:, 1:].sum(1)
obsH = H_pages(pages); d1 = obsH[1] / obsH[1].sum()
def markov_pages():
    out = []
    for p in pages:
        x = np.empty(len(p), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(p) - 1, p=d1))) % 29; out.append(x)
    return out
NL = np.array([Tshape(H_pages(markov_pages())) for _ in range(300)]); mu, sd = NL.mean(0), NL.std(0)
z = (Tshape(obsH) - mu) / sd
print("LP2 Z_shape(p), p=2..60:", np.round(z[2:], 1).tolist())
print(f"max Z = {z[2:].max():.2f} (p={int(np.argmax(z[2:]))+2}); null max-stat 95. percentil ≈ {np.quantile(((NL[:,2:]-mu[2:])/sd[2:]).max(1), .95):.2f}")
# pozitivna kontrola
P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
def enc(P, K, q=0.8075):
    out = []; j = 0
    for x in P:
        c = (x + K[j % len(K)]) % 29
        while out and c == out[-1] and rng.random() < q: j += 1; c = (x + K[j % len(K)]) % 29
        out.append(int(c)); j += 1
    return np.array(out)
lens = [len(p) for p in pages]
for per in (8, 16, 25, 40, 60):
    zs = []
    for _ in range(5):
        K = rng.integers(0, 29, per); P = np.roll(np.resize(P0, 12956 + len(P0)), -int(rng.integers(0, len(P0))))[:12956]
        C = enc(P, K); pg = np.split(C, np.cumsum(lens)[:-1]); zs.append(((Tshape(H_pages(pg)) - mu) / sd)[per])
    print(f"kontrola: periodički ključ p={per} + retry → Z_shape(p) = {np.mean(zs):.1f} ± {np.std(zs):.1f}")
