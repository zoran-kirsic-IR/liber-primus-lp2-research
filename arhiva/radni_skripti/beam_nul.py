# Nula za "beam LM" u _e51_check: slučajni tok iste duljine -> najbolji put (isti sken) -> beam LM. Ciklus 23, E52 kandidati.
import sys, time, numpy as np
sys.path.insert(0, "/home/user/cicada_lp2"); sys.argv=["x"]
import cicada_istrazivanje as ci
ci._e51_init("podaci/ext", None); C, BND, LM = ci._E51["C"], ci._E51["BND"], ci._E51["LM"]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
for p, L, sg, obs in [(22, 1783807, -1, -6.80), (52, 784004, -1, -7.54), (26, 508075, +1, -7.63)]:
    Cs = C[BND[p]:BND[p+1]]; t = time.time(); v = []
    for i in range(N):
        k = np.random.default_rng(700000 + i).integers(0, 29, L)
        _, se = ci._e51_scan(Cs, k, sg, LM); st, d, nr, ni = ci._e51_path(Cs, k, sg, LM, se)
        v.append(ci._beam_retry(Cs, np.resize(k[st:], 3*len(Cs)+10), sg)[1])
    v = np.array(v)
    print(f"str. {p} ({len(Cs)} runa) L={L} sg={sg:+d}: beam LM nule najboljeg puta {v.mean():.2f} ± {v.std():.2f}, min {v.min():.2f}, max {v.max():.2f}; opaženo {obs}; z {(obs-v.mean())/v.std():+.2f}; udio nule ≥ opaženo {np.mean(v>=obs):.3f} [{time.time()-t:.0f} s]", flush=True)
