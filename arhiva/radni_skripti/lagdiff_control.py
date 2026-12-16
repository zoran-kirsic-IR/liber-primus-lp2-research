"""Pozitivna kontrola i 'shape' test za H8 (per-word period-5 ključ)."""
import numpy as np
from lagdiff import load_corpus, eng_profile, hist, markov_words, W, lens
rng = np.random.default_rng(1033)
corpus = load_corpus()
E = np.load("E_profile.npy")
# disjunktni dijelovi korpusa: profil iz prve polovice, plant iz druge
half = len(corpus)//2
E = eng_profile(corpus[:half]); pool = {}
for w in corpus[half:]: pool.setdefault(len(w), []).append(w)
def T_full(H):  n=H.sum(1,keepdims=True).clip(1); return ((H/n-1/29)*(E-1/29)).sum(1)
def T_shape(H): n=H.sum(1,keepdims=True).clip(1); X=(H/n-1/29)*(E-1/29); return X[:,1:].sum(1)  # bez d=0
def plant(f, period=5):
    out=[]
    for L in lens:
        cand=pool.get(L) or pool[max(k for k in pool if k<=L)]
        p=np.array(cand[rng.integers(len(cand))])[:L]
        if len(p)<L: p=np.concatenate([p, rng.integers(0,29,L-len(p))])
        if rng.random()<f: k=np.resize(rng.integers(0,29,period),L)
        else:
            k=rng.integers(0,29,L)
        c=(p+k)%29
        # anti-repeat filter (OTP grana): redraw doublet s vjer. 0.813
        for i in range(1,L):
            while c[i]==c[i-1] and rng.random()<0.813: c[i]=rng.integers(29)
        out.append(c)
    return out
Hobs=hist(W); d1=Hobs[1]/Hobs[1].sum()
R=600
null=[hist(markov_words(lens,d1)) for _ in range(R)]
NF=np.array([T_full(h) for h in null]); NS=np.array([T_shape(h) for h in null])
z=lambda t,N: (t-N.mean(0))/N.std(0)
print("STVARNI LP2:  Z_full(k=5)=%.2f  Z_shape(k=5, bez d=0)=%.2f" % (z(T_full(Hobs),NF)[5], z(T_shape(Hobs),NS)[5]))
print("Z_shape svi k:", np.round(z(T_shape(Hobs),NS)[1:],2).tolist())
for f in (0.0, 0.25, 0.5, 0.67, 1.0):
    zs=[];zf=[];d0=[]
    for _ in range(40):
        H=hist(plant(f)); zf.append(z(T_full(H),NF)[5]); zs.append(z(T_shape(H),NS)[5]); d0.append(H[5][0])
    zs=np.array(zs); zf=np.array(zf)
    print(f"plant f={f:.2f}: D5=0 count ~{np.mean(d0):.0f} | Z_full={zf.mean():+.2f}±{zf.std():.2f} | Z_shape={zs.mean():+.2f}±{zs.std():.2f} | P(Z_shape<=obs)")
