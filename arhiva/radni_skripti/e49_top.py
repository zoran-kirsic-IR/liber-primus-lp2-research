import numpy as np, sys
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as M
M.EXT = "/home/claude/ext"
eng = np.array([x for w in M.corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
segs = M.segments()[:55]; C = np.array([x for s in segs for x in M.runes(s)])
R = "/home/claude/ext3/cij/"; rng = np.random.default_rng(491)
for f, mp, sg in (("2012/additional media/images/vjuNp.jpg", "rej", -1), ("2012/additional media/images/The posters/Poster2012Seul.jpg", "mod", 1), ("2015/images/Necrome.jpg", "rej", 1)):
    k = M._e48_map(open(R + f, "rb").read(), mp); s, o = M._e48_scan(C, k, sg, LP, back=True)
    nul = np.array([M._e48_scan(C, rng.integers(0, 29, len(k)), sg, LP, back=True)[0] for _ in range(400)])
    p = (np.sum(nul >= s) + 1) / 401
    print(f"{f.split('/')[-1]:22s} L={len(k)} rezultat {s:.1f}; null 400: {nul.mean():.1f}±{nul.std():.1f} max {nul.max():.1f}; p = {p:.4f}; × 478 testova → {min(1, p*478):.2f}")
