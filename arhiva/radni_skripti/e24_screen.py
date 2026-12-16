"""E24: E13b screen (F-odluke engleskim beamom; prosti zbrojevi rečenica + LM) za obitelji koje PROLAZE Δ-filtar (E23b)."""
import numpy as np, sympy, json, time, sys
from multiprocessing import Pool
import e13, e13b
from lp import segments
S = segments()[:55]
toks = [x for s in S for x in s if isinstance(x, int) or x == "."]
SENTS = e13.prep(toks); C = np.array([x for x in toks if x != "."]); N = len(C)
M = N + 520
PR = np.array(list(sympy.primerange(2, 3_000_000)))
pi_d = np.array([int(c) for c in str(sympy.N(sympy.pi, M + 30)).replace(".", "")[:M]])
e_d = np.array([int(c) for c in str(sympy.N(sympy.E, M + 30)).replace(".", "")[:M]])
nn = np.arange(1, M + 1)
FAM = {"phi_n": np.array([int(sympy.totient(i)) for i in nn]) % 29, "sigma_n": np.array([int(sympy.divisor_sigma(i)) for i in nn]) % 29,
       "d_n": np.array([int(sympy.divisor_count(i)) for i in nn]) % 29, "n2": (nn ** 2) % 29, "tri": (nn * (nn + 1) // 2) % 29,
       "p2": (PR[:M].astype(object) ** 2 % 29).astype(int), "p_every3": PR[:3*M:3] % 29, "p_every5": PR[:5*M:5] % 29,
       "p_every7": PR[:7*M:7] % 29, "pow2": np.array([pow(2, int(i), 29) for i in nn]), "pi_digits": pi_d, "e_digits": e_d}
def run(job):
    fam, o, sg = job; K = FAM[fam][o:o + N + 10]
    d, lm = e13b.beam_dec(C, (-sg * K) % 29, -1, width=8)
    return (float(e13b.prime_rate(d, SENTS)), float(lm), fam, o, sg)
if __name__ == "__main__":
    J = [(f, o, sg) for f in FAM for o in (range(28) if f == "pow2" else range(500)) for sg in (-1, 1)]
    print("poslova", len(J), flush=True); t = time.time()
    with Pool(2) as p: R = p.map(run, J, chunksize=16)
    json.dump(R, open("e24_results.json", "w")); print(f"gotovo za {time.time()-t:.0f}s", flush=True)
