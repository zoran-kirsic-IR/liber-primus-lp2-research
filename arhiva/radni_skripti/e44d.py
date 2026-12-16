"""E44d: naslovi (crveni inicijal + crvene rune) kao zasebni kratki tekstovi: ključ kreće od početka naslova.
Obitelji: Cezar/Atbash (58), tematske riječi kao Vigenère (±), φ/p tok od pomaka 0–299 (±), slučajni null. Kriterij: quadgram LM po slovu.
Usporedba: najbolji rezultat svakog naslova naspram nulla iste duljine (slučajni ključevi)."""
import numpy as np, pickle, sympy, re
from lp import segments, runes, LAT
from known import QL, FLOOR
HEADS = pickle.load(open("e44_heads.pkl", "rb"))
PR = np.array(list(sympy.primerange(2, 100000)))
WORDS = ["DIVINITY", "FIRFUMFERENFE", "CIRCUMFERENCE", "INTUS", "LIBERPRIMUS", "TRUTH", "INSTAR", "PRIMES", "TOTIENT", "PILGRIM", "KOAN",
         "EMERGE", "CICADA", "MOBIUS", "PARABLE", "WELCOME", "WISDOM", "ANEND", "DEEPWEB", "SHED", "SELF", "CONSUMPTION", "PRESERVATION", "ADHERENCE"]
def w2k(w):
    w = w.replace("V", "U").replace("K", "C"); k = []
    while w:
        for L in sorted(LAT, key=len, reverse=True):
            if w.startswith(L): k.append(LAT.index(L)); w = w[len(L):]; break
    return np.array(k)
def lm(p):
    t = "".join(LAT[x] for x in p); return sum(QL.get(t[i:i+4], FLOOR) for i in range(len(t) - 3)) / max(1, len(t) - 3)
def keys(n):
    for s in range(29):
        yield f"shift{s}", np.full(n, s), 0; yield f"atbash+{s}", np.full(n, s), 1
    for w in WORDS:
        k = w2k(w); yield f"vig_{w}", k[np.arange(n) % len(k)], 0
    for o in range(300):
        yield f"phi_o{o}", (PR[o:o+n] - 1) % 29, 0; yield f"p_o{o}", PR[o:o+n] % 29, 0
rng = np.random.default_rng(44)
print(f"{'stranica/početak/duljina':26s} {'najbolji LM':>11s}  {'null max (isti broj pokušaja)':>30s}  ključ / tekst")
for (pg, i0, L) in HEADS:
    st = np.array(runes(segments()[pg if pg <= 49 else pg - 1]))
    c = st[max(0, i0 - 1): i0 + L] if i0 == 1 else st[i0: i0 + L]          # s inicijalom ako je naslov na početku stranice
    n = len(c); best = (-99, None, None)
    nk = 0
    for name, K, atb in keys(n):
        for sg in (-1, 1):
            p = (c + sg * K) % 29
            if atb: p = (28 - c + sg * K) % 29
            v = lm(p); nk += 1
            if v > best[0]: best = (v, name + f" sg{sg:+d}", "".join(LAT[x] for x in p))
    nl = [max(lm(rng.integers(0, 29, n)) for _ in range(nk)) for _ in range(20)]
    print(f"str. {pg:2d} runa {i0:3d} n={n:2d}       {best[0]:8.3f}      {np.mean(nl):8.3f} ± {np.std(nl):.3f}      {best[1]}  {best[2][:40]}")
