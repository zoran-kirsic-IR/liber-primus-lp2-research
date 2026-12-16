import numpy as np, json, time
from multiprocessing import Pool
import e27_all as E
a = np.load("payload_bytes.npy")
MAPS = {"mod": a % 29, "rej": a[a < 232] % 29, "hex": np.ravel(np.column_stack([a >> 4, a & 15]))}
MAPS.update({k + "_rev": v[::-1].copy() for k, v in list(MAPS.items())})
def run(job):
    m, o, sg = job; base = MAPS[m]; K = base[(np.arange(E.M) + o) % len(base)]
    d, lm = E.beam_retry(E.C, K, sg, width=8); return (*E.score(d, lm), m, o, sg)
if __name__ == "__main__":
    J = [(m, o, sg) for m, v in MAPS.items() for o in range(len(v)) for sg in (-1, 1)]
    print("poslova", len(J), flush=True); t = time.time()
    with Pool(2) as p: R = p.map(run, J, chunksize=16)
    json.dump(R, open("e35d.json", "w")); print(f"gotovo {time.time()-t:.0f}s", flush=True)
