# Regresija beam LM ~ ocjena skena u nuli (str. 22, L = 1.783.807, sg = -1); predviđanje na opaženoj ocjeni -715,2.
import sys, numpy as np
NN = int(sys.argv[1]); sys.path.insert(0, "/home/user/cicada_lp2"); sys.argv=["x"]
import cicada_istrazivanje as ci
ci._e51_init("podaci/ext", None); C, BND, LM = ci._E51["C"], ci._E51["BND"], ci._E51["LM"]
p, L, sg, obs_s, obs_b = 22, 1783807, -1, -715.2, -6.80
Cs = C[BND[p]:BND[p+1]]; S, B = [], []
for i in range(NN):
    k = np.random.default_rng(800000 + i).integers(0, 29, L)
    s, se = ci._e51_scan(Cs, k, sg, LM); st, d, nr, ni = ci._e51_path(Cs, k, sg, LM, se)
    S.append(s); B.append(ci._beam_retry(Cs, np.resize(k[st:], 3*len(Cs)+10), sg)[1])
S, B = np.array(S), np.array(B); a, b = np.polyfit(S, B, 1); r = np.corrcoef(S, B)[0,1]; res = B - (a*S + b)
print(f"n={len(S)}: sken {S.mean():.1f} ± {S.std():.1f} (max {S.max():.1f}); beam {B.mean():.2f} ± {B.std():.2f}; r = {r:.2f}; nagib {a:.4f}/nat")
print(f"predviđeni beam LM na opaženoj ocjeni {obs_s}: {a*obs_s+b:.2f} (rezidualni sd {res.std():.2f}); opaženo {obs_b} → rezidual z {(obs_b-(a*obs_s+b))/res.std():+.2f}")
# isti put, ali drugi slučajni nastavak? ne; dodatno: beam LM uz pravi ključ (kontrola) iz §70: -4,44
