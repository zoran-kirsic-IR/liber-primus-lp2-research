import numpy as np
import e17b as E
rng=np.random.default_rng(12)
for o in range(1764,1773):
    K=E.PL[o:o+E.N+10]%29; print(o, f"{E.ioc(E.dec(K,-1,0)):.5f}", end="  ")
print()
K=E.PL[1768:1768+E.N+10]%29; obs=E.ioc(E.dec(K,-1,0))
v=np.array([E.ioc((rng.permutation(E.C)-K[:E.N])%29) for _ in range(3000)])
print(f"perm null n=3000: {v.mean():.5f}±{v.std():.5f}, max {v.max():.5f}, p={(np.sum(v>=obs)+1)/3001:.4f}")
# max preko svih 3000 prime offseta pod permutacijom (family-wise), 100 permutacija
fw=[]
for _ in range(100):
    Cp=rng.permutation(E.C); fw.append(max(E.ioc((Cp-E.PL[o:o+E.N]%29)%29) for o in range(3000)))
fw=np.array(fw); print(f"family-wise max (prime_cont, sgn -1, 3000 pomaka) pod permutacijom: {fw.mean():.5f}±{fw.std():.5f}, max {fw.max():.5f}; p={(np.sum(fw>=obs)+1)/101:.3f}")
p=E.dec(K,-1,0); c=np.bincount(p,minlength=29); print("najčešće rune:", [(E.LAT[i], int(c[i])) for i in np.argsort(-c)[:5]], "očekivano", round(E.N/29))
