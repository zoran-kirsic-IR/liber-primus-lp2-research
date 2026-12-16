import numpy as np, sys
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as M
M.EXT = "/home/claude/ext"
eng = np.array([x for w in M.corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
segs = M.segments()[:55]; C = np.array([x for s in segs for x in M.runes(s)]); BND = np.cumsum([0] + [len(M.runes(s)) for s in segs])
OS_ = "/home/claude/ext3/cij/2013/additional files/Cicada OS/cicados/"; rng = np.random.default_rng(492)
for f, mp, sg, p, reps in ((OS_ + "tmp/folly", "rej", 1, 30, 400), ("/home/claude/ext/Dukotah_cicada3301/corpus/A-primary-artifacts/2014/signed_interconnectedness_decoded.bin", "rej", -1, 44, 60)):
    k = M._e48_map(open(f, "rb").read(), mp); nw = min(10, (BND[p+1] - BND[p]) // 30 - 1)
    s, o = M._e48_scan(C, k, sg, LP, nwin=nw, start=BND[p], back=True)
    nul = np.array([M._e48_scan(C, rng.integers(0, 29, len(k)), sg, LP, nwin=nw, start=BND[p], back=True)[0] for _ in range(reps)])
    pv = (np.sum(nul >= s) + 1) / (reps + 1); zz = (s - nul.mean()) / nul.std()
    print(f"{f.split('/')[-1][:30]:30s} str. {p}: {s:.1f}; null {reps}: {nul.mean():.1f}±{nul.std():.1f} max {nul.max():.1f}; z {zz:.2f}; p ≤ {pv:.4f}; × 1650 → {min(1, pv*1650):.2f}", flush=True)
