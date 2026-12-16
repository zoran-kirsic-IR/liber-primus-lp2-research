import numpy as np, sys
import e42 as E
from multiprocessing import Pool
def one(seed):
    E.rng = np.random.default_rng(seed); return E.iocs(E.markov())
if __name__ == "__main__":
    with Pool(2) as p: NL = np.array(p.map(one, range(1000, 1240)))
    NL = np.vstack([NL, E.NL]); mu, sd = NL.mean(0), NL.std(0)
    z = (E.obs - mu) / sd; fw = ((NL - mu) / sd).max(1); i = E.COMB.index((24, 30, 1, 1))
    print(f"null n={len(NL)}: max-stat {fw.mean():.2f} ± {fw.std():.2f}; LP2 z(24,30,+,+) = {z[i]:.2f}; max z = {z.max():.2f} {E.COMB[int(np.argmax(z))]}; family-wise p = {(np.sum(fw >= z.max())+1)/(len(fw)+1):.3f}")
    # polovice
    def iz(pg, comb):
        j, k, a, b = comb; h = np.zeros(29)
        for q in pg:
            if len(q) > k: h += np.bincount((q[k:] - a * q[k-j:len(q)-j] - b * q[:len(q)-k]) % 29, minlength=29)
        n = h.sum(); return (h * (h - 1)).sum() / (n * (n - 1)), n
    for nm, pg in (("str. 0–26", E.pages[:27]), ("str. 27–54", E.pages[27:])):
        o, n = iz(pg, (24, 30, 1, 1)); rng = np.random.default_rng(7)
        H1 = sum(np.bincount((q[1:] - q[:-1]) % 29, minlength=29) for q in pg); d1 = H1 / H1.sum(); nl = []
        for _ in range(400):
            sim = []
            for q in pg:
                x = np.empty(len(q), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(q) - 1, p=d1))) % 29; sim.append(x)
            nl.append(iz(sim, (24, 30, 1, 1))[0])
        print(f"   {nm}: IoC {o:.5f}, null {np.mean(nl):.5f} ± {np.std(nl):.5f}, z = {(o-np.mean(nl))/np.std(nl):+.2f}")
