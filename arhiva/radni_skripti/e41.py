"""E41: 'preuniformnost' — raspodjela runa po stranicama manje varira nego multinomni slučaj (χ² 1351 uz df 1512).
Null modeli (iste duljine stranica): (1) iid uniformno; (2) M0 = iid + redraw dvojki (q=0,813); (3) engleski + slučajni ključ + collision-retry;
(4) engleski + slučajni ključ bez retry. Statistika: χ² kontingencije stranice × rune (i sekcije × rune)."""
import numpy as np, glob
from scipy.stats import chi2_contingency
from lp import segments, runes, IDX
rng = np.random.default_rng(41)
S = segments()[:55]; lens = [len(runes(s)) for s in S]
P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
def chi(stream):
    pg = np.split(stream, np.cumsum(lens)[:-1]); M = np.array([np.bincount(p, minlength=29) for p in pg]); return chi2_contingency(M)[0]
obs = chi(np.concatenate([runes(s) for s in S]))
def gen(mode):
    N = sum(lens)
    if mode == "iid": return rng.integers(0, 29, N)
    out = []; j = 0
    if mode == "M0":
        for i in range(N):
            c = int(rng.integers(29))
            while out and c == out[-1] and rng.random() < 0.813: c = int(rng.integers(29))
            out.append(c)
        return np.array(out)
    P = np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N]; K = rng.integers(0, 29, 3 * N)
    for x in P:
        c = (x + K[j]) % 29
        if mode == "eng_retry":
            while out and c == out[-1] and rng.random() < 0.8075: j += 1; c = (x + K[j]) % 29
        out.append(int(c)); j += 1
    return np.array(out)
print(f"LP2: χ²(stranice × rune) = {obs:.1f} (df 1512)")
for mode in ("iid", "M0", "eng_retry", "eng_none"):
    v = np.array([chi(gen(mode)) for _ in range(200)])
    print(f"   {mode:10s}: {v.mean():7.1f} ± {v.std():5.1f};  P(≤ opaženo) = {(np.sum(v <= obs)+1)/201:.3f}")
