"""E17a: ograničenja za hipoteze o redoslijedu čitanja (transpozicija / navigacija).
(1) IoC i raspodjela runa NE ovise o redoslijedu -> čista transpozicija (+ monoalfabetska supstitucija) isključena ako je IoC ravan.
(2) Potiskivanje dvojki OVISI o redoslijedu -> mjeri se preko strukturnih granica: riječ, rečenica, redak, stranica.
    Ako je potiskivanje prisutno i preko prijeloma retka i stranice, vidljivi redoslijed = redoslijed kojim je generator radio."""
import numpy as np, collections
from scipy.stats import binomtest
from lp import segments, runes
from lagdiff import load_corpus
S = segments()
U = [x for s in S[:55] for x in runes(s)]
def ioc(seq):
    c = np.bincount(seq, minlength=29); n = c.sum(); return (c*(c-1)).sum()/(n*(n-1))
eng = [x for w in load_corpus(200000) for x in w]
print(f"(1) IoC LP2 0–54 = {ioc(U):.5f}; uniformno = {1/29:.5f}; runski engleski (W&P) = {ioc(eng):.5f}; LP1 riješeni ~ isto")
pi = [ioc(runes(s)) for s in S[:55]]
rng = np.random.default_rng(1)
null_max = [max(ioc(rng.integers(0, 29, len(runes(s)))) for s in S[:55]) for _ in range(500)]
print(f"    najveći IoC stranice {max(pi):.4f} (str. {int(np.argmax(pi))}); null max {np.mean(null_max):.4f}±{np.std(null_max):.4f}")
# (2) dvojke po tipu granice
cls = collections.Counter(); dbl = collections.Counter(); delta = collections.defaultdict(lambda: np.zeros(29, int))
prev = None; between = set()
for si, s in enumerate(S[:55]):
    between.add("%") if prev is not None else None
    for x in s:
        if isinstance(x, int):
            if prev is not None:
                if "%" in between: k = "stranica"
                elif "/" in between and between & {"-", "."}: k = "redak+riječ"
                elif "/" in between: k = "redak (unutar riječi)"
                elif "." in between: k = "rečenica"
                elif between & {"-"}: k = "riječ"
                elif between: k = "ostalo(" + "".join(sorted(between)) + ")"
                else: k = "unutar riječi"
                cls[k] += 1; dbl[k] += prev == x; delta[k][(x - prev) % 29] += 1
            prev = x; between = set()
        else: between.add(x)
print("(2) dvojke po tipu prijelaza:")
for k in sorted(cls, key=lambda k: -cls[k]):
    n, m = cls[k], dbl[k]
    p = binomtest(m, n, 1/29, alternative="less").pvalue if n else 1
    print(f"    {k:24s} {m:3d}/{n:5d} = {m/n:.4f}   p(manje od 1/29) = {p:.2e}")
# granice stranica: također bez filtra? alternativni poredak stranica (obrnuti) kao kontrola
