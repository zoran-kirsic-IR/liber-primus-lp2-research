"""E49b: svaka stranica neovisno, ključ od bilo kojeg pomaka (prošireni DP), za artefakte Cicada OS 2013 + MP3-ove."""
import numpy as np, os, json, sys
from multiprocessing import Pool
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as M
M.EXT = "/home/claude/ext"
from e49_scan import scan2
OS_ = "/home/claude/ext3/cij/2013/additional files/Cicada OS/cicados/"
eng = np.array([x for w in M.corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
segs = M.segments()[:55]; C = np.array([x for s in segs for x in M.runes(s)]); BND = np.cumsum([0] + [len(M.runes(s)) for s in segs])
NW = [min(10, (BND[p+1] - BND[p]) // 30 - 1) for p in range(55)]
FILES = {"761.MP3": OS_ + "AUDIO/761.MP3", "_560.00": OS_ + "DATA/_560.00", "560.17": OS_ + "DATA/560.17", "folly": OS_ + "tmp/folly",
         "Interconnectedness MP3": "/home/claude/ext/Dukotah_cicada3301/corpus/A-primary-artifacts/2014/signed_interconnectedness_decoded.bin"}
def job(j):
    kind, name, mp, sg, rep = j
    k = M._e48_map(open(FILES[name], "rb").read(), mp) if kind == "obs" else np.random.default_rng(rep).integers(0, 29, name)
    return j, [scan2(C, k, sg, LP, nwin=NW[p], start=BND[p])[0] for p in range(55)]
if __name__ == "__main__":
    J = [("obs", n, mp, sg, 0) for n in FILES for mp in ("mod", "rej", "b5") for sg in (-1, 1)]
    J += [("null", L, "-", sg, r) for L in (3000, 1000000) for sg in (-1, 1) for r in range(3 if L == 3000 else 1)]
    with Pool(2) as p: R = p.map(job, J, chunksize=1)
    json.dump([(list(j), v) for j, v in R], open("e49_pages.json", "w"))
    nul = [(j[1], np.array(v)) for j, v in R if j[0] == "null"]
    lo = np.mean([v for L, v in nul if L == 3000], 0); hi = np.mean([v for L, v in nul if L == 1e6], 0)
    slope = (hi - lo) / np.log(1e6 / 3000); mu = lambda L: lo + slope * np.log(L / 3000)
    sd = np.std(np.concatenate([v - mu(L) for L, v in nul]))
    print(f"per-page null: nagib {slope.mean():.2f}/ln L, sd {sd:.1f}")
    best = []
    for j, v in R:
        if j[0] != "obs": continue
        L = len(M._e48_map(open(FILES[j[1]], "rb").read(), j[2])); z = (np.array(v) - mu(L)) / sd
        best.append((z.max(), int(z.argmax()), j[1], j[2], j[3]))
    best.sort(reverse=True)
    for b in best[:6]: print(f"   max z {b[0]:+.2f} (str. {b[1]}) {b[2]} {b[3]} {b[4]:+d}")
    print(f"testova {len(best)*55}; očekivani max N(0,1) ≈ {np.sqrt(2*np.log(len(best)*55)):.2f}")
