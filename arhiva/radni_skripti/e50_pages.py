"""E50b: svaka stranica neovisno, bilo koji pomak, prošireni DP, nwin=6 (180 runa), za SVE tokove koji su prošli filtar u E49."""
import numpy as np, os, glob, json, sys
from multiprocessing import Pool
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as M
M.EXT = "/home/claude/ext"
CIJ = "/home/claude/ext3/cij"
eng = np.array([x for w in M.corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
segs = M.segments()[:55]; C = np.array([x for s in segs for x in M.runes(s)]); BND = np.cumsum([0] + [len(M.runes(s)) for s in segs])
NW = [min(6, (BND[p+1] - BND[p]) // 30 - 1) for p in range(55)]
R = json.load(open("e49_results.json"))["out"]; KEEP = sorted(set((r[0], r[1]) for r in R if r[6] is not None))
def raw(nm):
    if nm.startswith("[Dukotah] "):
        class A_: img = None; full = False
        return M._e48_streams(A_())[nm[10:]]
    return open(os.path.join(CIJ, nm), "rb").read()
def job(j):
    if j[0] == "null": _, L, sg, r = j; k = np.random.default_rng(r * 7 + L).integers(0, 29, L)
    else: _, nm, mp, sg = j; k = M._e48_map(raw(nm), mp)
    return j, len(k), [M._e48_scan(C, k, sg, LP, nwin=NW[p], start=BND[p], back=True)[0] for p in range(55)]
if __name__ == "__main__":
    J = [("null", L, sg, r) for L in (3000, 100000, 3000000) for sg in (-1, 1) for r in range(3 if L < 1e6 else 1)]
    J += [("obs", nm, mp, sg) for nm, mp in KEEP for sg in (-1, 1)]
    J.sort(key=lambda j: -(j[1] if j[0] == "null" else 1e9))  # velike prvo
    with Pool(2) as p: out = p.map(job, J, chunksize=1)
    json.dump([(list(j), L, v) for j, L, v in out], open("e50_pages.json", "w"), ensure_ascii=False); print("gotovo", len(out))
