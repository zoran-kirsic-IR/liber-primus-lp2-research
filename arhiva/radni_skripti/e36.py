"""E36: §13 test 'DIVINITY → 376 mod 29 = 28 (ᛠ)'. Unaprijed definiran popis: naslovi poglavlja i potvrđeni ključevi.
Pitanje: daju li gematrijski zbrojevi tih riječi neki ostatak mod 29 (ili prost zbroj, emirp) češće nego slučajne engleske riječi iste duljine?"""
import numpy as np, sympy, collections
from lp import LAT, PRIMES
from lagdiff import load_corpus
def runify(s):
    s = s.upper().replace("V", "U").replace("K", "C").replace("Q", "C").replace("Z", "S"); out = []
    for w in s.split():
        while w:
            for L in sorted(LAT, key=len, reverse=True):
                if w.startswith(L): out.append(LAT.index(L)); w = w[len(L):]; break
            else: w = w[1:]
    return out
LIST = ["A WARNING", "WELCOME", "SOME WISDOM", "A KOAN", "THE LOSS OF DIVINITY", "AN INSTRUCTION", "AN END", "PARABLE", "INTUS",
        "DIVINITY", "CIRCUMFERENCE", "FIRFUMFERENFE", "LIBER PRIMUS", "WELCOME PILGRIM", "INSTAR", "EMERGENCE", "TOTIENT", "PRIMES"]
g = lambda r: sum(PRIMES[i] for i in r)
emirp = lambda n: sympy.isprime(n) and sympy.isprime(int(str(n)[::-1])) and str(n) != str(n)[::-1]
vals = [(w, g(runify(w))) for w in LIST]
print("riječ: zbroj, mod 29, prost, emirp")
for w, v in vals: print(f"  {w:22s} {v:5d}  {v % 29:2d} ({LAT[v % 29]:2s})  {'P' if sympy.isprime(v) else ' '} {'E' if emirp(v) else ''}")
m = collections.Counter(v % 29 for _, v in vals); print("ostaci mod 29:", dict(m), "| koliko = 28:", m[28], "od", len(vals))
# null: slučajni nizovi riječi iz korpusa s istom duljinom u runama
cw = load_corpus(200000); byL = collections.defaultdict(list)
for w in cw: byL[len(w)].append(w)
rng = np.random.default_rng(3); lens = [len(runify(w)) for w in LIST]
def sim():
    vs = []
    for L in lens:
        cand = byL.get(L) or byL[max(k for k in byL if k <= L)]; vs.append(g(cand[rng.integers(len(cand))]))
    return vs
S = [sim() for _ in range(20000)]
for name, f in (("broj = 28 (ᛠ)", lambda vs: sum(v % 29 == 28 for v in vs)), ("broj prostih", lambda vs: sum(sympy.isprime(v) for v in vs)),
                ("broj emirpova", lambda vs: sum(emirp(v) for v in vs)), ("max ponavljanje ostatka", lambda vs: max(collections.Counter(v % 29 for v in vs).values()))):
    ob = f([v for _, v in vals]); nl = np.array([f(x) for x in S[:4000]])
    print(f"  {name:24s} opaženo {ob}  null {nl.mean():.2f} ± {nl.std():.2f}  p(≥) = {(np.sum(nl >= ob)+1)/(len(nl)+1):.3f}")
