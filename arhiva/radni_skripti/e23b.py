import numpy as np
from e23_delta_streams import enc, chi_d, P0, PL, N, rng, x_obs
print("totient tok s retry (q=0,8075), ovisno o početnom pomaku (indeks prostog broja):")
for o in (0, 1000, 10_000, 50_000, 100_000, 150_000):
    xs = []
    for r in range(15):
        P = np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N]
        xs.append(chi_d(enc(P, (PL[o:o + 3 * N] - 1) % 29, "sub", 0.8075))[0])
    g = np.diff(PL[o:o + N]); gm = np.bincount(g % 29, minlength=29) / len(g)
    print(f"  pomak {o:7d} (p≈{PL[o]:>8d}, srednji razmak {g.mean():5.1f}): χ²(Δ) = {np.mean(xs):6.1f} ± {np.std(xs):4.1f}; najčešći razmak mod 29: {np.argmax(gm)} ({gm.max():.2f})   [LP2: {x_obs:.1f}]")
