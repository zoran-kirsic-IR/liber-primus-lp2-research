import numpy as np, sys
sys.argv = ["x"]
import e22_reset as E
from e21_keys import LP1P
P0 = np.resize(LP1P, E.N)
def enc_units(units, kf):
    out = []
    for u, (a, b) in enumerate(units):
        K = kf(u, b - a + 20); j = 0
        for x in P0[a:b]:
            if x == 0: out.append(0)
            else: out.append((x + K[j]) % 29); j += 1
    return np.array(out)
for var, fam, o in (("page", "cipher", 77), ("sect", "cipher", 500), ("align", "plain", 3)):
    if var == "align":
        secs = E.SECK[fam]; kf = lambda u, n: secs[u % len(secs)][(np.arange(n) + o) % len(secs[u % len(secs)])]
    else:
        K0 = E.FAM[fam]; kf = lambda u, n: K0[(np.arange(n) + o) % len(K0)]
    units = E.UNITS["page"] if var == "page" else E.UNITS["sect"]
    E.C = enc_units(units, kf)
    d = E.decode_units(units, kf, -1)
    print(f"kontrola {var}/{fam}/o={o}: točno {np.mean(d == P0):.3f}")
