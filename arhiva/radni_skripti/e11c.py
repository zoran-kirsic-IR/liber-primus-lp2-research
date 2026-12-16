import numpy as np, e11_primescreen as E
from e11b_fskip import dec
C,N,PL=E.C,E.N,E.PL
for o in (463,464,468):
    for nm,K in (("phi",(PL[o:o+N]-1)%29),("prime",PL[o:o+N]%29)):
        naive=[E.rate(((s*(C-K))%29) if not a else 28-((s*(C-K))%29)) for s in (1,-1) for a in (0,1)]
        fs=[E.rate(dec(K,s,a)) for s in (1,-1) for a in (0,1)]
        print(o,nm,"naive",np.round(naive,3),"fskip",np.round(fs,3))
