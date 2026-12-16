"""E31: E22 varijante (reset ključa po stranici / po $-sekciji; poravnanje LP1↔LP2 sekcija) ponovljene retry-dekoderom (bez F-interruptera)."""
import numpy as np, json, sys, time
from multiprocessing import Pool
import e13b
from beam2 import beam_retry
import e22_reset as E
def run(job):
    var, fam, o, sg, ex = job
    if var in ("page", "sect"):
        K0 = E.FAM[fam]; kf = lambda u, n: K0[(np.arange(n) + o) % len(K0)]
    elif var == "align":
        secs = E.SECK[fam][::-1] if ex == "rev" else E.SECK[fam]
        kf = lambda u, n: secs[u % len(secs)][(np.arange(n) + o) % len(secs[u % len(secs)])]
    else:
        r = np.random.default_rng(o); kf = lambda u, n: r.integers(0, 29, n)
    units = E.UNITS["sect"] if var in ("sect", "align", "rand_sect") else E.UNITS["page"]
    d = np.concatenate([beam_retry(E.C[a:b], kf(u, b - a + 500), sg)[0] for u, (a, b) in enumerate(units)])
    return (*E.score(d), var, fam, o, sg, ex)
if __name__ == "__main__":
    J = [("rand_page", "-", r, -1, "") for r in range(100)] + [("rand_sect", "-", r, -1, "") for r in range(100)]
    for fam in ("plain", "cipher"):
        for o in range(0, len(E.FAM[fam]), 3):
            for sg in (-1, 1): J += [("page", fam, o, sg, ""), ("sect", fam, o, sg, "")]
    for fam in ("plain", "prime"):
        for o in range(150):
            for sg in (-1, 1): J += [("align", fam, o, sg, ex) for ex in ("dir", "rev")]
    print("poslova", len(J), flush=True); t = time.time()
    with Pool(2) as p: R = p.map(run, J, chunksize=16)
    json.dump(R, open("e31_results.json", "w")); print(f"gotovo za {time.time()-t:.0f}s", flush=True)
