"""E9 robustnost: (a) bez A WARNING, (b) rečenice + klauze (⁚ također razdjelnik), (c) Wilson CI po sekciji."""
import re, numpy as np, sympy
from anatomy import sents, val, corpus, rng, FILES, IDX
from statsmodels.stats.proportion import proportion_confint as ci
def rate(S): return np.mean([sympy.isprime(sum(val(w) for w in s)) for s in S]), len(S)
def null(S, R=2000):
    nw=[len(s) for s in S]; out=[]
    for _ in range(R):
        h=0
        for n in nw:
            st=rng.integers(0,len(corpus)-n); h+=sympy.isprime(sum(val(w) for w in corpus[st:st+n]))
        out.append(h/len(S))
    return np.array(out)
noW=[s for k,v in sents.items() if k!="0_warning" for s in v]
r,n=rate(noW); N=null(noW); print(f"(a) bez WARNING: {r:.3f} (n={n}) null {N.mean():.3f}±{N.std():.3f} p={(np.sum(N>=r)+1)/(len(N)+1):.4f}")
# (b) klauze
cl=[]
for f in FILES:
    t=open(f,encoding="utf-8").read().replace("\n","")
    for s in re.split("[⁘⁜⁚]",t):
        ws=[[IDX[c] for c in w if c in IDX] for w in re.split('[•"\'\\s,.]',s)]; ws=[w for w in ws if w]
        if ws: cl.append(ws)
r,n=rate(cl); N=null(cl); print(f"(b) klauze: {r:.3f} (n={n}) null {N.mean():.3f}±{N.std():.3f} p={(np.sum(N>=r)+1)/(len(N)+1):.4f}")
for k,v in sents.items():
    h=sum(sympy.isprime(sum(val(w) for w in s)) for s in v); lo,hi=ci(h,len(v),method="wilson")
    print(f"   {k:20s} {h:2d}/{len(v):2d}  95% CI [{lo:.2f},{hi:.2f}]")
