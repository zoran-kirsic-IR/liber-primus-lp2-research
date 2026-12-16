"""E13c: screen LP2 seg 0–54 — F-odluke engleskim beamom, kriterij = udio prostih rečenica (+ LM score)."""
import numpy as np, sys, time, json
from multiprocessing import Pool
import e13, e13b
from lp import segments
S = segments()[:55]
toks = [x for s in S for x in s if isinstance(x, int) or x == "."]
SENTS = e13.prep(toks); C = np.array([x for x in toks if x != "."]); N = len(C); PL = e13.PL
starts = np.cumsum([0] + [sum(isinstance(x, int) for x in s) for s in S])[:-1]
def run(job):
    fam, o, sgn, atb = job
    if fam == "phi": K = (PL[o:o+N+10] - 1) % 29
    elif fam == "prime": K = PL[o:o+N+10] % 29
    elif fam == "rand": K = np.random.default_rng(o).integers(0, 29, N + 10)
    if fam == "phi_page":   # reset ključa na svakoj stranici: dekodiraj stranicu po stranicu
        parts = []
        for a, b in zip(starts, list(starts[1:]) + [N]):
            Kp = (PL[o:o+(b-a)+10] - 1) % 29
            d, _ = e13b.beam_dec(C[a:b], Kp, sgn); parts.append(d)
        d = np.concatenate(parts); lm = np.nan
    else:
        d, lm = e13b.beam_dec(C, K, sgn)
    if atb: d = 28 - d
    return (float(e13b.prime_rate(d, SENTS)), float(lm), fam, o, sgn, atb)
if __name__ == "__main__":
    jobs = [("rand", r, -1, 0) for r in range(300)]
    jobs += [(f, o, s, a) for f, rng_ in (("phi", range(3000)), ("prime", range(1000)), ("phi_page", range(100)))
             for o in rng_ for s in (-1, 1) for a in (0, 1)]
    t = time.time()
    with Pool(2) as p: res = p.map(run, jobs, chunksize=20)
    json.dump(res, open("e13c_results.json", "w"))
    print(f"gotovo {len(res)} za {time.time()-t:.0f}s")
