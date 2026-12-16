"""E18c: fallback modeli mijenjaju samo ~3 % pozicija -> dekoder primarne operacije s ispravnim ključem i dalje čita tekst.
Kontrola: riješeni tekst (ponovljen do duljine LP2), φ ključ, fallback pri dvojki: (a) dvostruki ključ, (b) redraw, (c) Beaufort."""
import numpy as np, glob, sympy
from lp import IDX, LAT
from known import QL, FLOOR
rng = np.random.default_rng(5)
P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
P = np.resize(P0, 12956)
pl = np.array([p for p in sympy.primerange(2, 200000)]); K = (pl[:len(P)] - 1) % 29
def ioc(p): c = np.bincount(p, minlength=29); n = c.sum(); return (c*(c-1)).sum()/(n*(n-1))
def lm(p):
    t = "".join(LAT[x] for x in p[:4000]); return sum(QL.get(t[i:i+4], FLOOR) for i in range(len(t)-3))/(len(t)-3)
for name in ("dvostruki ključ", "redraw", "Beaufort"):
    C = np.empty(len(P), int); fb = 0
    for i, (p, k) in enumerate(zip(P, K)):
        c = (p + k) % 29
        if i and c == C[i-1]:
            fb += 1
            c = {"dvostruki ključ": (p + 2*k) % 29, "redraw": int(rng.integers(29)), "Beaufort": (k - p) % 29}[name]
        C[i] = c
    d = (C - K) % 29
    print(f"{name:16s}: fallbackova {fb} ({fb/len(P):.3%}), dvojke {np.mean(C[1:]==C[:-1]):.4f}; V-dekoder točno {np.mean(d==P):.3f}, IoC {ioc(d):.4f}, LM {lm(d):.2f} (čisto {lm(P):.2f}, šum ≈ −7,5)")
