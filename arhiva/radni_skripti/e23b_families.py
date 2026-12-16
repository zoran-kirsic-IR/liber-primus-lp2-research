"""E23b: koje obitelji ključnih tokova uopće mogu dati ravan Δ kao LP2 (χ² = 41,4)?
Analitički: Δ = ΔP + Δk (mod 29), uz neovisnost raspodjela ΔP (engleski Runeglish, susjedne rune) i Δk (susjedni elementi ključa).
Očekivani χ²(Δ=1..28) ≈ 27 + λ, λ = T·28·Σ_d (q_d − 1/28)², q = konvolucija normirana na d ≠ 0, T = 12.815 prijelaza.
Validacija analitike simulacijom za φ (E23: ≈ 120) i slučajni ključ (≈ 27)."""
import numpy as np, sympy, math, glob
from lp import IDX
from e23_delta_streams import enc, chi_d, P0
rng = np.random.default_rng(7)
N = 12956; T = 12815
# engleski ΔP iz velikog korpusa (runski W&P) + riješeni LP tekst
from lagdiff import load_corpus
eng = np.array([x for w in load_corpus(300000) for x in w])
pdP = np.bincount((eng[1:] - eng[:-1]) % 29, minlength=29) / (len(eng) - 1)
PR = np.array(list(sympy.primerange(2, 4_000_000)))
def conv(a, b):
    out = np.zeros(29)
    for i in range(29): out += a[i] * np.roll(b, i)
    return out
def lam(K):
    K = np.asarray(K) % 29; dk = np.bincount((K[1:] - K[:-1]) % 29, minlength=29) / (len(K) - 1)
    out = []
    for s in (1, -1):                                   # P = C ∓ K  =>  Δ = ΔP ± Δk
        q = conv(pdP, dk if s == 1 else np.roll(dk[::-1], 1)); qq = q[1:] / q[1:].sum()
        out.append(27 + T * 28 * ((qq - 1/28) ** 2).sum())
    return min(out), dk
n = np.arange(1, N + 2, dtype=object)
def fib(m):
    a, b, o = 0, 1, []
    for _ in range(m): o.append(a % 29); a, b = b, a + b
    return np.array(o)
def lucas(m):
    a, b, o = 2, 1, []
    for _ in range(m): o.append(a % 29); a, b = b, a + b
    return np.array(o)
tot = [int(sympy.totient(i)) for i in range(1, N + 2)]
sig = [int(sympy.divisor_sigma(i)) for i in range(1, N + 2)]
dn = [int(sympy.divisor_count(i)) for i in range(1, N + 2)]
pin = np.searchsorted(PR, np.arange(1, N + 2), side="right")
pi_digits = str(sympy.N(sympy.pi, N + 50)).replace(".", "")[:N + 1]
e_digits = str(sympy.N(sympy.E, N + 50)).replace(".", "")[:N + 1]
def base29_digits(x, m):
    # znamenke broja x u bazi 29 (razlomljeni dio)
    from mpmath import mp, mpf, floor
    mp.dps = int(m * math.log10(29)) + 30; v = mpf(x) - floor(mpf(x)); out = []
    for _ in range(m): v *= 29; d = int(floor(v)); out.append(d); v -= d
    return np.array(out)
from mpmath import mp; mp.dps = 50
F = {
  "pₙ (prosti)": PR[:N+1], "pₙ − 1 (φ prostih)": PR[:N+1] - 1, "pₙ od p≈10⁶": PR[78498:78498+N+1],
  "svaki 2. prosti": PR[:2*N+2:2], "svaki 3. prosti": PR[:3*N+3:3], "svaki 5. prosti": PR[:5*N+5:5], "svaki 7. prosti": PR[:7*N+7:7],
  "pₙ² ": PR[:N+1].astype(object) ** 2, "razmaci prostih gₙ": np.diff(PR[:N+2]), "indeks prostog π(n)": pin,
  "Fibonacci": fib(N + 1), "Lucas": lucas(N + 1), "n (progresivni Cezar)": np.arange(N + 1), "n²": np.arange(N + 1) ** 2,
  "trokutni n(n+1)/2": np.arange(N + 1) * np.arange(1, N + 2) // 2, "φ(n)": np.array(tot), "σ(n)": np.array(sig), "d(n)": np.array(dn),
  "2ⁿ mod 29": np.array([pow(2, i, 29) for i in range(N + 1)]), "3301ⁿ mod 29": np.array([pow(3301, i, 29) for i in range(N + 1)]),
  "znamenke π (baza 10)": np.array([int(c) for c in pi_digits]), "znamenke e (baza 10)": np.array([int(c) for c in e_digits]),
  "π u bazi 29": base29_digits(sympy.pi.evalf(50), N + 1) if False else None,
  "LP1 tekst (running key)": np.resize(np.array([IDX[c] for f in sorted(glob.glob('/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt')) for c in open(f, encoding='utf-8').read() if c in IDX]), N + 1),
  "engleski tekst (W&P running key)": eng[100000:100000 + N + 1],
  "slučajni ključ (kontrola)": rng.integers(0, 29, N + 1),
}
F = {k: v for k, v in F.items() if v is not None}
print(f"LP2 opaženo: χ² = 41,4.   Engleski ΔP: P(ΔP=0) = {pdP[0]:.3f}")
rows = []
for k, K in F.items():
    l, dk = lam(np.array([int(x) for x in K]) if K.dtype == object else K)
    rows.append((l, k, dk.max(), int(np.argmax(dk))))
rows.sort()
print(f"{'obitelj':34s} očekivani χ²   najčešći Δk (udio)")
for l, k, m, a in rows: print(f"{k:34s} {l:9.1f}      {a:2d} ({m:.2f})   {'SPOJIVO' if l < 60 else 'ODBAČENO' if l > 90 else 'granično'}")
# validacija analitike simulacijom (bez retry)
for k in ("pₙ − 1 (φ prostih)", "Fibonacci", "slučajni ključ (kontrola)"):
    K = F[k] % 29; xs = []
    for r in range(10):
        st = int(rng.integers(0, len(P0))); Pt = np.roll(np.resize(P0, N + len(P0)), -st)[:N]
        xs.append(chi_d((Pt + K[:N]) % 29)[0])
    print(f"   simulacija {k}: χ² = {np.mean(xs):.1f} ± {np.std(xs):.1f}")
