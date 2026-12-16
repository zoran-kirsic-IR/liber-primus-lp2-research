"""E38: anomalija na lagu 3 (oblik razlika D₃ suprotan engleskom, Z = −3,3).
(a) robusnost: polovice knjige, sekcije, unutar/preko riječi; (b) može li je proizvesti sam mehanizam (engleski + slučajni ključ + retry/redraw)?
(c) je li vezana uz dvojke (pozicije oko preživjelih/izbjegnutih dvojki)."""
import numpy as np, glob, warnings
warnings.filterwarnings("ignore")
from lp import segments, runes, words, IDX
import e34 as E
rng = np.random.default_rng(38)
pages = E.pages
NL = np.array([E.Tshape(E.H_pages(E.markov_pages())) for _ in range(400)]); mu, sd = NL.mean(0), NL.std(0)
def z_of(pg): return (E.Tshape(E.H_pages(pg)) - mu) / sd
# (a) polovice i sekcije — null za podskup se skalira: koristimo zasebne Markov nullove za podskupove
def z_sub(pg, reps=300):
    H = E.H_pages(pg); d1 = H[1] / H[1].sum(); nl = []
    for _ in range(reps):
        sim = []
        for p in pg:
            x = np.empty(len(p), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(p) - 1, p=d1))) % 29; sim.append(x)
        nl.append(E.Tshape(E.H_pages(sim)))
    nl = np.array(nl); return ((E.Tshape(H) - nl.mean(0)) / nl.std(0))[3]
print(f"cijela knjiga: Z₃ = {z_of(pages)[3]:.2f}")
print(f"prva polovica (str. 0–26): Z₃ = {z_sub(pages[:27]):.2f}; druga (27–54): Z₃ = {z_sub(pages[27:]):.2f}")
print(f"parne stranice: {z_sub(pages[0::2]):.2f}; neparne: {z_sub(pages[1::2]):.2f}")
# unutar/preko riječi na lagu 3
S = segments()[:55]; inside = np.zeros(29); across = np.zeros(29)
for s in S:
    r = np.array(runes(s)); wid = np.array([k for k, w in enumerate(words(s)) for _ in w])
    d = (r[3:] - r[:-3]) % 29; same = wid[3:] == wid[:-3]
    inside += np.bincount(d[same], minlength=29); across += np.bincount(d[~same], minlength=29)
for nm, h in (("unutar riječi", inside), ("preko granica", across)):
    x = (h / h.sum() - 1/29) * (E.E[3] - 1/29); print(f"  {nm}: n={int(h.sum())}, T₃ = {x[1:].sum():+.2e}")
# (b) mehanizam: engleski + slučajni ključ + retry (troši ključ) / redraw
P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
lens = [len(p) for p in pages]
def sim(mode):
    P = np.roll(np.resize(P0, 12956 + len(P0)), -int(rng.integers(0, len(P0))))[:12956]; K = rng.integers(0, 29, 40000); out = []; j = 0
    for x in P:
        c = (x + K[j]) % 29
        if mode == "retry":
            while out and c == out[-1] and rng.random() < 0.8075: j += 1; c = (x + K[j]) % 29
        elif mode == "redraw":
            while out and c == out[-1] and rng.random() < 0.8075: c = int(rng.integers(29))
        out.append(int(c)); j += 1
    return np.split(np.array(out), np.cumsum(lens)[:-1])
for mode in ("none", "retry", "redraw"):
    zz = np.array([z_of(sim(mode))[2:6] for _ in range(25)])
    print(f"(b) engleski + slučajni ključ + {mode:6s}: Z₂..Z₅ = {np.round(zz.mean(0),2).tolist()} ± {np.round(zz.std(0),2).tolist()}")
