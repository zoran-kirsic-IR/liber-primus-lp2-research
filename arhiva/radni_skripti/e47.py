"""E47: LFG ključ k_i = a·k_{i−j} + b·k_{i−k} (mod 29), j<k≤100, a,b=±1 — test omjerom vjerodostojnosti (jači od IoC-a u E42).
Ako je ključ LFG (bez pomaka faze između i−k i i), V = C_i − a·C_{i−j} − b·C_{i−k} = P_i − a·P_{i−j} − b·P_{i−k}, čija je raspodjela
engleska (q_{jkab}). LLR = Σ_v h_LP2(v)·log(29·q(v)). Null: Markov (opaženi Δ₁); max-stat. Kontrole: engleski + LFG + retry."""
import numpy as np, glob, sys, time
from multiprocessing import Pool
from lp import segments, runes, IDX
from lagdiff import load_corpus
KM = 100
pages = [np.array(runes(s)) for s in segments()[:55]]
eng = np.array([x for w in load_corpus(120000) for x in w])[:400000]
COMB = [(j, k, a, b) for k in range(2, KM + 1) for j in range(1, k) for a in (1, -1) for b in (1, -1)]
LQ = np.zeros((len(COMB), 29))
for i, (j, k, a, b) in enumerate(COMB):
    q = np.bincount((eng[k:] - a * eng[k-j:len(eng)-j] - b * eng[:len(eng)-k]) % 29, minlength=29) + 0.5
    LQ[i] = np.log(29 * q / q.sum())
def llr(pg):
    out = np.zeros(len(COMB))
    for i, (j, k, a, b) in enumerate(COMB):
        h = np.zeros(29)
        for p in pg:
            if len(p) > k: h += np.bincount((p[k:] - a * p[k-j:len(p)-j] - b * p[:len(p)-k]) % 29, minlength=29)
        out[i] = (h * LQ[i]).sum() / h.sum()
    return out
H1 = sum(np.bincount((p[1:] - p[:-1]) % 29, minlength=29) for p in pages); d1 = H1 / H1.sum()
def null(seed):
    rng = np.random.default_rng(seed); sim = []
    for p in pages:
        x = np.empty(len(p), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(p) - 1, p=d1))) % 29; sim.append(x)
    return llr(sim)
def control(args):
    j, k, a, b, seed = args; rng = np.random.default_rng(seed)
    P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
    K = list(rng.integers(0, 29, k))
    while len(K) < 40000: K.append((a * K[-j] + b * K[-k]) % 29)
    Pt = np.roll(np.resize(P0, 12956 + len(P0)), -int(rng.integers(0, len(P0))))[:12956]; out = []; jj = 0
    for x in Pt:
        c = (x + K[jj]) % 29
        while out and c == out[-1] and rng.random() < 0.8075: jj += 1; c = (x + K[jj]) % 29
        out.append(int(c)); jj += 1
    pg = np.split(np.array(out), np.cumsum([len(p) for p in pages])[:-1]); return (j, k, a, b), llr(pg)[COMB.index((j, k, a, b))]
if __name__ == "__main__":
    t = time.time(); obs = llr(pages); print(f"kombinacija {len(COMB)}; LP2 izračunat za {time.time()-t:.0f}s", flush=True)
    with Pool(2) as p: NL = np.array(p.map(null, range(int(sys.argv[1]))))
    with Pool(2) as p: CT = p.map(control, [(1, 2, 1, 1, 1), (3, 7, 1, -1, 2), (5, 17, 1, 1, 3), (13, 31, -1, 1, 4), (24, 55, 1, 1, 5), (40, 97, 1, -1, 6)])
    np.save("e47_obs.npy", obs); np.save("e47_null.npy", NL)
    mu, sd = NL.mean(0), NL.std(0); z = (obs - mu) / sd; fw = ((NL - mu) / sd).max(1); i = int(np.argmax(z))
    print(f"LP2 max z = {z[i]:.2f} {COMB[i]}; null max-stat {fw.mean():.2f} ± {fw.std():.2f}; family-wise p = {(np.sum(fw >= z[i])+1)/(len(fw)+1):.3f}")
    for c, v in CT: print(f"kontrola LFG {c} + retry: z = {(v - mu[COMB.index(c)]) / sd[COMB.index(c)]:.1f}")
