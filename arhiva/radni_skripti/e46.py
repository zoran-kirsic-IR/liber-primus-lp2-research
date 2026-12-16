"""E46: koji mehanizam daje Z₃ ≈ −3 (oblik D₃ suprotan engleskom) bez narušavanja ostalih statistika?
Engleski + slučajni ključ + retry, uz mehanizam M primijenjen s vjerojatnošću ε po poziciji:
 M1 ciphertext autokey (C_i += C_{i−3}); M2 plaintext autokey (+P_{i−3}); M3 −P_{i−3}; M4 ključ ponovljen s laga 3 (K_i = K_{i−3});
 M5 ključ negiran s laga 3 (K_i = −K_{i−3}); M6 ključ = K_{i−3} − P_i + P_{i−3} (kompenzacija razlike).
Mjeri Z₃ (i Z₁, Z₂, Z₆) prema Markov nullu iz E34 i χ² učestalosti runa."""
import numpy as np, glob, warnings
warnings.filterwarnings("ignore")
import e34 as E
from lp import IDX
rng = np.random.default_rng(46)
NL = np.array([E.Tshape(E.H_pages(E.markov_pages())) for _ in range(150)]); mu, sd = NL.mean(0), NL.std(0)
P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
lens = [len(p) for p in E.pages]
def sim(mech, eps):
    N = 12956; P = np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N]; K = rng.integers(0, 29, 3 * N)
    out = []; Ku = []; j = 0
    for i, x in enumerate(P):
        k = K[j]
        if i >= 3 and rng.random() < eps:
            if mech == "M4": k = Ku[i-3]
            elif mech == "M5": k = (-Ku[i-3]) % 29
            elif mech == "M6": k = (Ku[i-3] - x + P[i-3]) % 29
        c = (x + k) % 29
        if i >= 3 and mech in ("M1", "M2", "M3") and rng.random() < eps:
            c = (c + {"M1": out[i-3], "M2": P[i-3], "M3": -P[i-3]}[mech]) % 29
        while out and c == out[-1] and rng.random() < 0.8075: j += 1; c = (x + K[j]) % 29; k = K[j]
        out.append(int(c)); Ku.append(int(k)); j += 1
    C = np.array(out); z = (E.Tshape(E.H_pages(np.split(C, np.cumsum(lens)[:-1]))) - mu) / sd
    u = np.bincount(C, minlength=29); chi = ((u - N/29) ** 2 / (N/29)).sum()
    return z[[2, 3, 6]], chi
print("LP2: Z₂, Z₃, Z₆ =", np.round(((E.Tshape(E.obsH) - mu) / sd)[[2, 3, 6]], 2).tolist(), "; unigram χ² 26,4")
for mech in ("M1", "M2", "M3", "M4", "M5", "M6"):
    for eps in (0.05, 0.15):
        R = [sim(mech, eps) for _ in range(4)]; zz = np.array([r[0] for r in R]); ch = np.mean([r[1] for r in R])
        print(f"  {mech} ε={eps:.2f}: Z₂ {zz[:,0].mean():+6.1f}  Z₃ {zz[:,1].mean():+6.1f}  Z₆ {zz[:,2].mean():+6.1f}  unigram χ² {ch:6.1f}")
