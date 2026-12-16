"""E48 faza 2: retry-dekoder nad tokovima koji prođu analitički filtar.
Modeli: G = jedan ključ preko cijelog LP2 od pomaka o (kratki tokovi ponavljaju se ciklički);
        P = ključ kreće ispočetka na svakoj stranici (o = 0). Predznak ±. Kriteriji: prosti zbrojevi rečenica + LM."""
import numpy as np, json, sys
from multiprocessing import Pool
import e27_all as E, e13b
from beam2 import beam_retry
from e48_streams import streams, mapped
from lp import segments
SEG = segments()[:55]
BND = np.cumsum([0] + [sum(isinstance(x, int) for x in s) for s in SEG])
ST = {}
def init():
    global ST
    S = streams(); keep = json.load(open("e48_keep.json"))
    for name, mp in keep: ST[(name, mp)] = mapped(S[name], mp)
def key(k, o, n):
    if len(k) >= o + n: return k[o:o + n]
    return np.resize(np.roll(k, -o), n)
def job(j):
    name, mp, model, o, sg = j; k = ST[(name, mp)]
    if model == "G": d, lm = beam_retry(E.C, key(k, o, E.M), sg, width=8)
    else:
        parts = []; lms = []
        for a, b in zip(BND[:-1], BND[1:]):
            dd, l = beam_retry(E.C[a:b], key(k, 0, b - a + 400), sg, width=8); parts.append(dd); lms.append(l * (b - a))
        d = np.concatenate(parts); lm = sum(lms) / E.N
    return (*E.score(d, lm), name, mp, model, int(o), sg)
if __name__ == "__main__":
    init(); jobs = []
    for (name, mp), k in ST.items():
        L = len(k); offs = sorted(set([0] + list(np.linspace(0, max(L - E.N, 0), 200).astype(int)))) if L > E.N else list(range(0, L, max(1, L // 40)))
        for sg in (-1, 1):
            jobs.append((name, mp, "P", 0, sg))
            for o in offs: jobs.append((name, mp, "G", o, sg))
    print("poslova:", len(jobs), flush=True)
    with Pool(2, initializer=init) as p: R = p.map(job, jobs, chunksize=8)
    json.dump(R, open("e48_results.json", "w"), ensure_ascii=False); print("gotovo", len(R))
