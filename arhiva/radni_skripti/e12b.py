"""E12b: shape test (E8) ograničen na duge riječi (>=9), gdje je lag-5 višak najveći."""
import numpy as np
from lagdiff import load_corpus, hist
from lp import segments, words
rng = np.random.default_rng(5)
W = [w for s in segments()[:55] for w in words(s) if len(w) >= 9]
lens = [len(w) for w in W]
cw = load_corpus(); half = len(cw)//2
E = hist(cw[:half]); E /= E.sum(1, keepdims=True).clip(1)
pool = {}
for w in cw[half:]:
    if len(w) >= 9: pool.setdefault(len(w), []).append(w)
Hall = hist([w for s in segments()[:55] for w in words(s)]); d1 = Hall[1]/Hall[1].sum()
def Ts(H): X=(H/H.sum(1,keepdims=True).clip(1)-1/29)*(E-1/29); return X[:,1:].sum(1)
def markov():
    o=[]
    for L in lens:
        w=np.empty(L,int); w[0]=rng.integers(29); w[1:]=(w[0]+np.cumsum(rng.choice(29,L-1,p=d1)))%29; o.append(w)
    return o
def plant(f):
    o=[]
    for L in lens:
        c0=pool.get(L) or pool[max(k for k in pool if k<=L)]; p=np.array(c0[rng.integers(len(c0))])[:L]
        if len(p)<L: p=np.concatenate([p,rng.integers(0,29,L-len(p))])
        k=np.resize(rng.integers(0,29,5),L) if rng.random()<f else rng.integers(0,29,L)
        c=(p+k)%29
        for i in range(1,L):
            while c[i]==c[i-1] and rng.random()<0.813: c[i]=rng.integers(29)
        o.append(c)
    return o
N=np.array([Ts(hist(markov())) for _ in range(600)]); mu,sd=N.mean(0),N.std(0)
H=hist(W); print(f"duge riječi: {len(W)}, lag5 parova {int(H[5].sum())}, D5=0 {int(H[5][0])} ({H[5][0]/H[5].sum():.3f})")
print("Z_shape k=1..10:", np.round((Ts(H)-mu)/sd,2)[1:].tolist())
for f in (0.5,1.0):
    z=[((Ts(hist(plant(f)))-mu)/sd)[5] for _ in range(40)]; print(f"  plant f={f}: Z_shape(5)={np.mean(z):+.2f}±{np.std(z):.2f}")
