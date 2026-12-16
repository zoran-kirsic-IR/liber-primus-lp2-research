"""E32: test slobode metode 27×27 (2retooz, objavljeni opis): ključ = čvor od 3 susjedne ćelije (8 smjerova), središte opcionalno φ,
rotacija lijevo za (Σ μ(φ(k_i))) mod 3, P = C − K (ključ ponavljan); ciphertext = ravni niz od L ćelija u 8 smjerova.
Broji koliko parova (čvor, niz) daje englesku riječ duljine L — na stvarnoj matrici i na ispremiješanim matricama (null).
Ne pokreće njihov kod; implementacija prema njihovom README/Report 00 i provjerena na primjeru WEATHER."""
import numpy as np, sympy, collections, sys
from lp import segments, runes, LAT
from lagdiff import load_corpus
S = segments(); G0 = np.array([x for s in S[:3] for x in runes(s)]).reshape(27, 27)
DIRS = [(0, 1), (1, 0), (1, 1), (1, -1), (0, -1), (-1, 0), (-1, -1), (-1, 1)]
phi = {n: int(sympy.totient(n)) for n in range(1, 29)}; mu = {n: int(sympy.mobius(n)) for n in range(1, 29)}
def keys(G):
    out = []
    for r in range(27):
        for c in range(27):
            for dr, dc in DIRS:
                r2, c2 = r + 2*dr, c + 2*dc
                if not (0 <= r2 < 27 and 0 <= c2 < 27): continue
                a, b, cc = G[r, c], G[r+dr, c+dc], G[r2, c2]
                for tr in (0, 1):
                    k = [a, phi[b] if (tr and b > 0) else b, cc]
                    if 0 in k: continue
                    p = sum(mu[phi[x]] for x in k) % 3; out.append(tuple(k[p:] + k[:p]))
    return sorted(set(out)), len(out)
def segs(G, L):
    out = []
    for r in range(27):
        for c in range(27):
            for dr, dc in DIRS:
                re, ce = r + (L-1)*dr, c + (L-1)*dc
                if 0 <= re < 27 and 0 <= ce < 27: out.append([G[r + i*dr, c + i*dc] for i in range(L)])
    return np.array(out)
# rječnik: najčešćih 5000 riječi runskog W&P po duljini
cnt = collections.Counter(tuple(w) for w in load_corpus(400000))
DICT = collections.defaultdict(set)
for w, _ in cnt.most_common(5000): DICT[len(w)].add(sum(x * 29**i for i, x in enumerate(w)))
def hits(G, L):
    K, nraw = keys(G); Sg = segs(G, L); code = 29 ** np.arange(L); D = np.array(sorted(DICT[L]))
    h = 0
    for k in K:
        kk = np.array([k[i % 3] for i in range(L)]); P = (Sg - kk) % 29
        h += np.isin(P @ code, D).sum()
    return h, len(K), len(Sg)
# provjera na primjeru WEATHER: red 14 (1-indeksirano), čvor stupci 4–6, ciphertext stupci 14–18
k_raw = [G0[13, 3], G0[13, 4], G0[13, 5]]; k = [k_raw[0], phi[k_raw[1]], k_raw[2]]; p = sum(mu[phi[x]] for x in k) % 3; k = k[p:] + k[:p]
ct = G0[13, 13:18]; print("provjera WEATHER:", "".join(LAT[(c - k[i % 3]) % 29] for i, c in enumerate(ct)), "| čvor", [LAT[x] for x in k_raw])
rng = np.random.default_rng(1)
print(f"rječnik: {[(L, len(DICT[L])) for L in range(2, 8)]}")
for L in (3, 4, 5, 6):
    h0, nk, ns = hits(G0, L)
    hs = [hits(rng.permutation(G0.ravel()).reshape(27, 27), L)[0] for _ in range(5)]
    exp = nk * ns * len(DICT[L]) / 29 ** L
    print(f"L={L}: ključeva {nk}, nizova {ns}; engleskih riječi (stvarna matrica) {h0}; ispremiješane matrice {np.mean(hs):.0f} ± {np.std(hs):.0f}; analitički očekivano {exp:.0f}")
