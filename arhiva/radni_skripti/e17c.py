"""E17c: 'Brojevi su smjer' za KLJUČ — pokazivač u tablicu prostih brojeva kreće se za gematrijsku vrijednost prethodne rune.
k_i = T[ptr_i] mod 29, T ∈ {p_n, p_n − 1}; ptr_{i+1} = ptr_i ± step(r), r = prethodna rune (ciphertext ili otvoreni tekst),
step ∈ {prosta vrijednost rune, indeks+1}; varijanta 'F mijenja smjer' (r = ᚠ okreće predznak koraka). P = C ∓ K.
Kriteriji: IoC (neovisan o redoslijedu) i quadgram LM. Pozitivna kontrola: riješeni tekst šifriran istim pravilom."""
import numpy as np, glob, itertools, time
from lp import segments, runes, PRIMES, LAT, IDX
from known import QL, FLOOR
PV = np.array(PRIMES)
lim = 16_000_000; sv = np.ones(lim, bool); sv[:2] = False
for i in range(2, int(lim**.5) + 1):
    if sv[i]: sv[i*i::i] = False
PT = np.nonzero(sv)[0]                     # ~1M prostih
TAB = {"p": PT % 29, "phi": (PT - 1) % 29}
STEP = {"prime": PV, "idx1": np.arange(1, 30)}
def ioc(p):
    c = np.bincount(p, minlength=29); n = c.sum(); return (c*(c-1)).sum()/(n*(n-1))
QA = {}
def lm(p):
    t = "".join(LAT[x] for x in p[:3000]); return sum(QL.get(t[i:i+4], FLOOR) for i in range(len(t)-3)) / (len(t)-3)
def run(C, start, tab, step, drv, flip, sgn, enc=False):
    T = TAB[tab]; st = STEP[step]; ptr = start; d = 1; out = np.empty(len(C), int); prev = None
    for i, x in enumerate(C):
        if prev is not None:
            if flip and prev == 0: d = -d
            ptr = (ptr + d * st[prev]) % len(T)
        k = T[ptr]
        y = (x + k) % 29 if enc else (x + sgn * k) % 29
        out[i] = y
        prev = (y if drv == "C" else x) if enc else (x if drv == "C" else y)
    return out
# kontrola
pl = []
for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")):
    pl += [IDX[c] for c in open(f, encoding="utf-8").read() if c in IDX]
pl = np.array(pl)
for drv in ("C", "P"):
    c = run(pl, 1033, "phi", "prime", drv, 1, -1, enc=True)
    d = run(c, 1033, "phi", "prime", drv, 1, -1)
    print(f"kontrola drv={drv}: ciphertext IoC {ioc(c):.4f}, dvojke {np.mean(c[1:]==c[:-1]):.4f}; dekodirano IoC {ioc(d):.4f}, točno {np.mean(d==pl):.3f}, LM {lm(d):.3f}")
C = np.array([x for s in segments()[:55] for x in runes(s)])
rng = np.random.default_rng(3)
nullI = [ioc((C + rng.integers(0, 29, len(C))) % 29) for _ in range(500)]
print(f"null IoC {np.mean(nullI):.5f} ± {np.std(nullI):.5f}; engleski ≈ 0,061")
t = time.time(); res = []
starts = list(range(0, 400)) + [463, 464, 1033, 3301]
for tab, step, drv, flip, sgn in itertools.product(TAB, STEP, ("C", "P"), (0, 1), (-1, 1)):
    for s0 in starts:
        p = run(C, s0, tab, step, drv, flip, sgn); res.append((ioc(p), s0, tab, step, drv, flip, sgn))
res.sort(reverse=True)
print(f"konfiguracija {len(res)} za {time.time()-t:.0f}s; najbolji IoC:")
for r in res[:5]: print(f"   {r[0]:.5f} {r[1:]}")
best = res[0]; p = run(C, *best[1:]); print(f"   LM najboljeg: {lm(p):.3f}  (engleski ≈ −4,5; šum ≈ −8,9)")
