"""E15: raspodjela duljina riječi (u runama) LP2 vs registri: War&Peace (relikd), Emerson Self-Reliance, LP1 riješeni tekst.
Engleski -> Runeglish deterministički (E10 pravilo: najdulje podudaranje, ING/NG->ᛝ, IO/IA->ᛡ, K/Q->C, V->U, Z->S)."""
import re, glob, collections, numpy as np
from scipy.stats import chi2_contingency
from lp import segments, words, IDX, LAT
from lagdiff import load_corpus
TOK = sorted(set(LAT + ["ING", "IO", "K", "Q", "V", "Z"]), key=len, reverse=True)
MAP = {**{l: i for i, l in enumerate(LAT)}, "ING": 21, "IO": 27, "K": 5, "Q": 5, "V": 1, "Z": 15}
def runify(word):
    w, out = word.upper(), 0
    while w:
        for t in TOK:
            if w.startswith(t): out += 1; w = w[len(t):]; break
        else: w = w[1:]
    return out
def dist(lens):
    c = collections.Counter(min(l, 10) for l in lens); n = len(lens)
    return np.array([c[k] for k in range(1, 11)]), n
LP2 = [len(w) for s in segments()[:55] for w in words(s)]
WP = [len(w) for w in load_corpus(200000)]
em = [runify(w) for w in re.findall(r"[A-Za-z]+", open("/home/claude/ext/Dukotah_cicada3301/liber-primus/data/keys/self_reliance.txt").read())]
lp1 = []
for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")):
    for w in re.split('[•⁚"\'⁘⁜\\s,.]', open(f, encoding="utf-8").read()):
        r = [c for c in w if c in IDX]
        if r: lp1.append(len(r))
D = {"LP2": LP2, "War&Peace": WP, "Emerson": em, "LP1 riješeni": lp1}
print("duljina:     " + " ".join(f"{k:>5d}" for k in range(1, 10)) + "   10+  srednja")
for k, v in D.items():
    c, n = dist(v); print(f"{k:12s} " + " ".join(f"{100*x/n:5.1f}" for x in c) + f"   {np.mean(v):.2f}  (n={n})")
for k in ("War&Peace", "Emerson", "LP1 riješeni"):
    a, _ = dist(LP2); b, _ = dist(D[k]); print(f"LP2 vs {k}: χ² p = {chi2_contingency([a, b])[1]:.2e}")
# provjera runify na LP1: duljine iz latinične transliteracije moraju se poklopiti
