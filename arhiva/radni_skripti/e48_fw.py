import numpy as np, json
import e27_all as E
from e48_scan import scan
from e48_streams import streams, mapped
from beam2 import beam_retry
from lp import segments, LAT
SEG = segments()[:55]; BND = np.cumsum([0] + [sum(isinstance(x, int) for x in s) for s in SEG])
S = streams(); PAY = [n for n in S if n.startswith("payload")]
def pagescores(kfun):  # vraća max preko 4 konfiguracije po stranici
    out = []
    for p in range(55):
        nwin = min(10, (BND[p+1] - BND[p]) // 30 - 1); out.append(max(scan(E.C, kfun(c), s, nwin=nwin, start=BND[p])[0] for c in (0, 1) for s in (-1, 1)))
    return np.array(out)
rng = np.random.default_rng(7); NUL = np.array([pagescores(lambda c: rng.integers(0, 29, 991)) for _ in range(60)])
mu, sd = NUL.mean(0), NUL.std(0)
obs = {n: (pagescores(lambda c, n=n: mapped(S[n], ("mod", "rej")[c])) - mu) / sd for n in PAY}
nz = ((NUL - mu) / sd).max(1)  # max z po nul-replikaciji (55 stranica)
for n, z in obs.items(): print(f"{n[:50]:50s} max z {z.max():.2f} (str. {z.argmax()}); null max-z po 55 str.: medijan {np.median(nz):.2f}, 95% {np.quantile(nz,.95):.2f}")
allmax = max(z.max() for z in obs.values())
# tri payloada -> max preko 3: usporedi s max od 3 nul-replike
trip = [nz[i:i+3].max() for i in range(0, 60, 3)]
print(f"obiteljski: opaženi max z {allmax:.2f}; null (max od 3×55) medijan {np.median(trip):.2f}, maks {max(trip):.2f}; p ≈ {np.mean(np.array(trip) >= allmax):.2f}")
# dekodiraj stranicu 48 najboljim pomakom
k = mapped(S["payload 2014-01-liber-primus-hash-block.bin"], "mod"); a, b = BND[48], BND[49]
best = max(((scan(E.C, mapped(S["payload 2014-01-liber-primus-hash-block.bin"], mp), s, nwin=min(10,(b-a)//30-1), start=a), mp, s) for mp in ("mod","rej") for s in (-1,1)), key=lambda x: x[0][0])
(sc, o), mp, s = best; k = mapped(S["payload 2014-01-liber-primus-hash-block.bin"], mp)
L = min(10,(b-a)//30-1)*30; o0 = max(0, o - 4)  # o je kraj puta; početak ≈ o − broj retryja
for st in range(max(0, o - 12), o + 1, 4):
    d, lm = beam_retry(E.C[a:a+L], np.resize(k[st:], L + 200), s, width=8); print(mp, s, st, f"LM {lm:.2f}", "".join(LAT[x] for x in d)[:90])
