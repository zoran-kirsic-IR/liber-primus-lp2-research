"""E9: Matematička anatomija riješenih stranica — jesu li gematrijski zbrojevi (prosti) rečenica/riječi
prosti brojevi češće nego u neutralnom runskom engleskom? Pravilo fiksirano unaprijed:
 rečenica = tekst između ⁘ ili ⁜; riječ = između • ⁚ " ⁘ ⁜ i kraja retka; vrijednost = Σ PRIMES[rune]."""
import glob, re, numpy as np, sympy
from lp import IDX, PRIMES, LAT
from lagdiff import load_corpus
rng = np.random.default_rng(29)
FILES = sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt"))
def parse(f):
    t = open(f, encoding="utf-8").read().replace("\n", "")
    sents = [s for s in re.split("[⁘⁜]", t) if any(c in IDX for c in s)]
    out = []
    for s in sents:
        ws = [[IDX[c] for c in w if c in IDX] for w in re.split('[•⁚"\'\\s,.]', s)]
        out.append([w for w in ws if w])
    return out
val = lambda w: sum(PRIMES[i] for i in w)
sents = {f.split("solved_")[1][:-4]: parse(f) for f in FILES}
S = [s for v in sents.values() for s in v]
Wd = [w for s in S for w in s]
obs_s = np.mean([sympy.isprime(sum(val(w) for w in s)) for s in S])
obs_w = np.mean([sympy.isprime(val(w)) for w in Wd])
print("datoteke:", {k: len(v) for k, v in sents.items()})
print(f"rečenica={len(S)}, prostih zbrojeva={obs_s:.3f}; riječi={len(Wd)}, prostih={obs_w:.3f}")
for k, v in sents.items():
    print(f"  {k:22s} rečenice prost: {sum(sympy.isprime(sum(val(w) for w in s)) for s in v)}/{len(v)}")
corpus = load_corpus(200000)
cw = np.array([sympy.isprime(val(w)) for w in corpus[:100000]])
print(f"korpus (War&Peace runski) riječi prostih: {cw.mean():.3f}")
# null za rečenice: pseudo-rečenice iz uzastopnih korpusnih riječi s istim brojem riječi
nw = [len(s) for s in S]; R = 4000; null = np.empty(R)
for r in range(R):
    hits = 0
    for n in nw:
        st = rng.integers(0, len(corpus) - n); hits += sympy.isprime(sum(val(w) for w in corpus[st:st+n]))
    null[r] = hits / len(S)
p = (np.sum(null >= obs_s) + 1) / (R + 1)
print(f"null rečenice: {null.mean():.3f}±{null.std():.3f}; opaženo {obs_s:.3f}; p(jednostrano)={p:.4f}")
# binomni test za riječi vs korpus
from scipy.stats import binomtest
print("riječi binom p:", binomtest(int(round(obs_w*len(Wd))), len(Wd), cw.mean(), alternative="greater").pvalue)
