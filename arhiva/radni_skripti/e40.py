"""E40: grupe stranica iz METAPODATAKA SLIKA (neovisno o tekstu): LP2 kodirane u boji (2 kvantizacijske tablice, 4:2:2) naspram sivih (1 tablica).
Uz to 'serija A' = LP2 0–15 (sve u boji) naspram 16–55. Razlikuju li se po statistici runa? Null: slučajni skup stranica iste veličine."""
import numpy as np, io, glob, os
from PIL import Image
from scipy.stats import chi2_contingency
from lp import segments, runes, words
D = "/home/claude/ext3/cij/2014/Liber Primus/liber primus images full"
gray = []
for n in range(0, 56):
    im = Image.open(f"{D}/{17+n:02d}.jpg"); gray.append(len(im.quantization) == 1)
segpage = [p for p in range(56) if p != 50]            # seg k -> LP2 stranica
isgray = np.array([gray[p] for p in segpage]); print("sive LP2 stranice:", [p for p in range(56) if gray[p]], "| str. 50 (brojevi, bez runa):", "siva" if gray[50] else "boja")
S = segments()[:55]; PR = [np.array(runes(s)) for s in S]; WS = [words(s) for s in S]
def stats(sel):
    A = [i for i in range(55) if sel[i]]; B = [i for i in range(55) if not sel[i]]
    dbl = lambda ix: sum(np.sum(PR[i][1:] == PR[i][:-1]) for i in ix) / sum(len(PR[i]) - 1 for i in ix)
    fr = lambda ix: np.mean(np.concatenate([PR[i] for i in ix]) == 0)
    def lagw(ix, k):
        m = n = 0
        for i in ix:
            for w in WS[i]:
                for j in range(len(w) - k): n += 1; m += w[j] == w[j+k]
        return m / max(n, 1)
    two = lambda ix: np.mean([len(w) == 2 for i in ix for w in WS[i]])
    uni = lambda ix: np.bincount(np.concatenate([PR[i] for i in ix]), minlength=29)
    dl = lambda ix: sum(np.bincount((PR[i][1:] - PR[i][:-1]) % 29, minlength=29) for i in ix)[1:]
    return {"dvojke": dbl(A) - dbl(B), "udio ᚠ": fr(A) - fr(B), "lag-5 u riječi": lagw(A, 5) - lagw(B, 5),
            "dvorunske riječi": two(A) - two(B), "unigram χ²": chi2_contingency([uni(A), uni(B)])[0], "Δ χ²": chi2_contingency([dl(A), dl(B)])[0]}
rng = np.random.default_rng(40)
for title, sel in (("sive naspram boje", isgray), ("serija LP2 0–15 naspram 16–55", np.array([segpage[i] <= 15 for i in range(55)]))):
    o = stats(sel); nl = [stats(rng.permutation(sel)) for _ in range(1000)]
    print(f"{title} ({int(sel.sum())} / {55 - int(sel.sum())} stranica):")
    for k, v in o.items():
        x = np.array([n[k] for n in nl]); p = (np.sum(np.abs(x - x.mean()) >= abs(v - x.mean())) + 1) / 1001
        print(f"   {k:18s} {v:+9.4f}  null {x.mean():+.4f} ± {x.std():.4f}  p = {p:.3f}")
