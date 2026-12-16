"""E8: Test 'per-word short periodic key' via unutar-riječi lag-k razlika.
Hipoteza H8(p): svaka riječ LP2 šifrirana je vlastitim ključem perioda p (ključ različit za svaku riječ).
Tada je D_k = (C_{i+k}-C_i) mod 29 unutar riječi = (P_{i+k}-P_i) mod 29 za k = p, 2p..., pa
histogram D_k mora nalikovati engleskom (runskom) histogramu plaintext razlika na lagu k.
Pod OTP/no-repeat modelima D_k (k>=2) je ~uniforman.
Statistika T_k = Σ_d (obs_k[d]/n_k - 1/29) * (eng_k[d] - 1/29)  (projekcija viška na engleski otisak),
normalizirana: Z_k = T_k / sd_null(T_k).  Null = Markovljev lanac s opaženim Δ1 histogramom, iste duljine riječi."""
import numpy as np, sys
from lp import segments, words, IDX
rng = np.random.default_rng(3301)
K = range(1, 11)
W = [w for s in segments()[:55] for w in words(s)]
lens = [len(w) for w in W]

def eng_profile(word_iter, kmax=10):
    H = np.zeros((kmax + 1, 29))
    for w in word_iter:
        for k in range(1, min(kmax, len(w) - 1) + 1):
            a = np.array(w[:-k]); b = np.array(w[k:])
            np.add.at(H[k], (b - a) % 29, 1)
    return H / H.sum(1, keepdims=True).clip(1)

def load_corpus(n=400000):
    out = []
    for line in open("/home/claude/ext/relikd_LiberPrayground/data/baseline-rune-words.txt", encoding="utf-8"):
        w = [IDX[c] for c in line.strip() if c in IDX]
        if w: out.append(w)
        if len(out) >= n: break
    return out

def hist(words_, kmax=10):
    H = np.zeros((kmax + 1, 29))
    for w in words_:
        w = np.asarray(w)
        for k in range(1, min(kmax, len(w) - 1) + 1):
            np.add.at(H[k], (w[k:] - w[:-k]) % 29, 1)
    return H

def T(H, E):
    n = H.sum(1, keepdims=True).clip(1)
    return ((H / n - 1 / 29) * (E - 1 / 29)).sum(1)

def markov_words(lens, d1p):
    out = []
    for L in lens:
        w = np.empty(L, int); w[0] = rng.integers(29)
        steps = rng.choice(29, size=L - 1, p=d1p)
        w[1:] = (w[0] + np.cumsum(steps)) % 29
        out.append(w)
    return out

if __name__ == "__main__":
    corpus = load_corpus()
    E = eng_profile(corpus)
    print("engleski P(D_k=0), k=1..10:", np.round(E[1:, 0], 4).tolist())
    Hobs = hist(W); Tobs = T(Hobs, E)
    d1 = Hobs[1] / Hobs[1].sum()
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    Tn = np.array([T(hist(markov_words(lens, d1)), E) for _ in range(R)])
    mu, sd = Tn.mean(0), Tn.std(0)
    Z = (Tobs - mu) / sd
    maxnull = ((Tn[:, 2:] - mu[2:]) / sd[2:]).max(1)   # max preko k=2..10
    for k in K:
        print(f"k={k:2d} n={int(Hobs[k].sum()):5d} D0={int(Hobs[k][0]):4d} T={Tobs[k]:+.2e} Z={Z[k]:+.2f}  p1={(np.sum(Tn[:,k]>=Tobs[k])+1)/(R+1):.4f}")
    zmax = Z[2:].max(); print(f"max Z (k=2..10) = {zmax:.2f}; korigirani p (max-stat) = {(np.sum(maxnull>=zmax)+1)/(R+1):.4f}")
    np.save("E_profile.npy", E)
