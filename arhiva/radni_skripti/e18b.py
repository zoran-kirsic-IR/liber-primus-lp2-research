"""E18b: dinamički izbor operacije — prethodna vidljiva runa (ili otvorena) bira operaciju; ključ φ ili p kontinuirano.
Operacije (dešifriranje): V: P=C−k, B: P=k−C, AV: P=28−(C−k). Selektori: idx mod m, prosta vrijednost mod m, 'ᚠ prebacuje'."""
import numpy as np, glob, itertools, time, sympy
from lp import segments, runes, PRIMES, IDX
PV = np.array(PRIMES)
OPS = {"V": lambda c, k: (c - k) % 29, "B": lambda c, k: (k - c) % 29, "AV": lambda c, k: (28 - (c - k)) % 29}
ENC = {"V": lambda p, k: (p + k) % 29, "B": lambda p, k: (k - p) % 29, "AV": lambda p, k: ((28 - p) + k) % 29}
SETS = [("V", "B"), ("V", "AV"), ("V", "B", "AV")]
def selector(name, m):
    if name == "idx": return lambda prev: np.asarray(prev) % m
    if name == "prime": return lambda prev: PV[np.asarray(prev)] % m
def ioc(p):
    c = np.bincount(p, minlength=29); n = c.sum(); return (c*(c-1)).sum()/(n*(n-1))
pl = np.array([p for p in sympy.primerange(2, 400000)])
def dec_C(C, K, ops, sel):
    """C-driven: operacija za poziciju i ovisi o C[i-1] (za i=0: op 0). sel 'toggle' = stanje se mijenja na svakom ᚠ."""
    m = len(ops)
    if sel == "toggle": idx = np.r_[0, np.cumsum(C[:-1] == 0)] % m
    else: idx = np.r_[0, selector(*sel)(C[:-1])] % m
    out = np.empty(len(C), int)
    for j, o in enumerate(ops):
        msk = idx == j; out[msk] = OPS[o](C[msk], K[:len(C)][msk])
    return out
def dec_P(C, K, ops, sel):
    m = len(ops); out = np.empty(len(C), int); prev = None; st = 0
    for i, c in enumerate(C):
        if prev is None: j = 0
        elif sel == "toggle": st += prev == 0; j = st % m
        else: j = int(selector(*sel)(prev)) % m
        out[i] = OPS[ops[j]](c, K[i]); prev = out[i]
    return out
def enc(P, K, ops, sel, drv):
    m = len(ops); out = np.empty(len(P), int); prevC = prevP = None; st = 0
    for i, p in enumerate(P):
        prev = prevC if drv == "C" else prevP
        if prev is None: j = 0
        elif sel == "toggle": st += prev == 0; j = st % m
        else: j = int(selector(*sel)(prev)) % m
        out[i] = ENC[ops[j]](p, K[i]); prevC, prevP = out[i], p
    return out
SELS = [("idx", 2), ("idx", 3), ("prime", 3), ("prime", 4), "toggle"]
if __name__ == "__main__":
    P0 = np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX])
    K0 = (pl[:len(P0)] - 1) % 29
    for drv in ("C", "P"):
        c = enc(P0, K0, ("V", "B", "AV"), ("idx", 3), drv)
        d = dec_C(c, K0, ("V", "B", "AV"), ("idx", 3)) if drv == "C" else dec_P(c, K0, ("V", "B", "AV"), ("idx", 3))
        print(f"kontrola drv={drv}: dvojke u ciphertextu {np.mean(c[1:]==c[:-1]):.4f}, dekodirano točno {np.mean(d==P0):.3f}, IoC {ioc(d):.4f}")
    C = np.array([x for s in segments()[:55] for x in runes(s)]); N = len(C)
    rng = np.random.default_rng(1); nl = [ioc((C + rng.integers(0, 29, N)) % 29) for _ in range(300)]
    print(f"null IoC {np.mean(nl):.5f} ± {np.std(nl):.5f}")
    t = time.time(); res = []
    for tab in ("phi", "p"):
        for o in range(1000):
            K = ((pl[o:o+N] - 1) if tab == "phi" else pl[o:o+N]) % 29
            for ops in SETS:
                for sel in SELS:
                    res.append((ioc(dec_C(C, K, ops, sel)), "C", tab, o, ops, sel))
                    if o < 60: res.append((ioc(dec_P(C, K, ops, sel)), "P", tab, o, ops, sel))
    res.sort(key=lambda r: -r[0])
    print(f"konfiguracija {len(res)} za {time.time()-t:.0f}s; najbolji:")
    for r in res[:5]: print(f"   {r[0]:.5f} {r[1:]}")
