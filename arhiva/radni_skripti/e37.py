"""E37: slabo odstupanje Δ₁ (Δ=2, 9 iznad; 17 ispod) — po sekcijama i u neovisnoj transkripciji (relikd)."""
import numpy as np, glob, re
from scipy.stats import chi2
from lp import segments, runes, IDX
K = np.concatenate([runes(s) for s in segments()[:55]])
files = sorted([f for f in glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/p*.txt") if not re.search(r"p5[67]", f)],
               key=lambda f: int(re.search(r"/p(\d+)", f).group(1)))
R = np.array([IDX[c] for f in files for c in open(f, encoding="utf-8").read() if c in IDX])
print("relikd datoteke:", [f.split('/')[-1] for f in files], "| runa", len(R), "(krisyotam", len(K), ")")
if len(R) == len(K): print("  razlika u runama:", int(np.sum(R != K)))
def dh(x): return np.bincount((x[1:] - x[:-1]) % 29, minlength=29)
for name, x in (("krisyotam", K), ("relikd", R)):
    h = dh(x)[1:]; e = h.sum() / 28; X = ((h - e) ** 2 / e).sum()
    print(f"{name}: χ²(Δ=1..28)={X:.1f} p={chi2.sf(X,27):.3f}; Δ=2: {h[1]}, Δ=9: {h[8]}, Δ=17: {h[16]} (očekivano {e:.0f})")
# po $-sekcijama (krisyotam)
sec = [[]]
for s in segments()[:55]:
    for t in s:
        if isinstance(t, int): sec[-1].append(t)
        elif t == "$" and sec[-1]: sec.append([])
print("po sekcijama: z(Δ=2), z(Δ=9), z(Δ=17)")
sec = [r for r in sec if len(r) > 1]
for k, r in enumerate(sec):
    h = dh(np.array(r)); n = h[1:].sum(); e = n / 28; sd = np.sqrt(e * (1 - 1/28))
    print(f"  sekcija {k}: n={n:5d}  " + "  ".join(f"{(h[d]-e)/sd:+.1f}" for d in (2, 9, 17)))
# heterogenost Δ raspodjele između sekcija
M = np.array([dh(np.array(r))[1:] for r in sec]); E = M.sum(1, keepdims=True) * M.sum(0, keepdims=True) / M.sum()
X = ((M - E) ** 2 / E).sum(); df = (M.shape[0] - 1) * 27
print(f"heterogenost Δ raspodjele po sekcijama: χ²={X:.1f}, df={df}, p={chi2.sf(X, df):.3f}")
