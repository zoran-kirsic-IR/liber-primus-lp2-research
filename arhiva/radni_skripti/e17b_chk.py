import numpy as np
import e17b as E
rng=np.random.default_rng(11)
for name,o,sgn,fs in (("prime",1768,-1,0),("vigKOAN",None,1,1)):
    K = E.PL[o:o+E.N+10]%29 if name=="prime" else E.w2k("KOAN")[np.arange(E.N+10)%4]
    obs=E.ioc(E.dec(K,sgn,fs))
    Csave=E.C.copy(); vals=[]
    for _ in range(300):
        E.C=rng.permutation(Csave); E.isF=E.C==0; E.jF=np.cumsum(~E.isF)-(~E.isF); vals.append(E.ioc(E.dec(K,sgn,fs)))
    E.C=Csave; E.isF=E.C==0; E.jF=np.cumsum(~E.isF)-(~E.isF)
    v=np.array(vals); print(f"{name}: opaženo {obs:.5f}; null s ISTIM ključem i permutiranim ciphertextom {v.mean():.5f}±{v.std():.5f}; z={(obs-v.mean())/v.std():+.2f}")
