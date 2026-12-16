import numpy as np, sys
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as M
M.EXT = "/home/claude/ext"
from e49_scan import scan2, enc_var
eng = np.array([x for w in M.corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
P0 = np.concatenate(M._lp1_sections()); rng = np.random.default_rng(3)
k = rng.integers(0, 29, 300000)
segs = M.segments()[:55]; C = np.array([x for s in segs for x in M.runes(s)])
for stall in (0.0, 0.03, 0.08):
    Cc = enc_var(P0[:700], k[123456:], -1, stall=stall, rng=rng)
    for back in (False, True):
        s1, o = scan2(Cc, k, -1, LP, back=back); s0, _ = scan2(C, k, -1, LP, back=back)
        print(f"stall {stall:.2f} back={back}: kontrola {s1:.1f} (o={o}) LP2 {s0:.1f} margina {s1-s0:+.0f}")
