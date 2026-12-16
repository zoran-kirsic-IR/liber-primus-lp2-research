"""E13: F-svjestan prime-sentence dekoder (DP po rečenicama; stanje = broj interruptera do početka rečenice).
Za ključ K i ciphertext C: na svakom ciphertext ᚠ dekoder bira 'interrupter' (izlaz F=2, ključ ne napreduje) ili 'obično'.
Cilj = broj rečenica s prostim zbrojem. Sloboda izbora napuhuje null -> kalibracija slučajnim ključevima na ISTOM ciphertextu."""
import numpy as np, sympy, itertools, glob, sys, time
from lp import segments, PRIMES, IDX
PV = np.array(PRIMES)
PT = np.zeros(40000, bool)
for v in range(40000): PT[v] = sympy.isprime(v)
MMAX = 64            # najviše interruptera ukupno (skraćeno radi brzine; LP1 WELCOME ima 7 u ~260 runa)
FMAX = 8             # najviše ᚠ po rečenici u kojima se bira (ostali = obični)

def prep(toks):
    sents, cur, pos = [], [], 0
    for x in toks:
        if x == ".":
            if cur: sents.append(np.array(cur)); cur = []
        else: cur.append(pos); pos += 1
    if cur: sents.append(np.array(cur))
    return sents

def dp_score(C, K, sents, sgn=-1, atb=0, mmax=MMAX):
    """C: ciphertext (np int), K: keystream (len >= len(C)), vraća max broj prostih rečenica."""
    NEG = -10**9
    best = np.full(mmax + 1, NEG); best[0] = 0
    ms = np.arange(mmax + 1)[:, None]
    for s in sents:
        c = C[s]; fpos = np.nonzero(c == 0)[0][:FMAX]
        new = np.full(mmax + 1, NEG)
        for r in range(len(fpos) + 1):
            for sub in itertools.combinations(fpos, r):
                inter = np.zeros(len(s), bool); inter[list(sub)] = True
                shift = np.cumsum(inter) - inter                    # interrupteri prije pozicije unutar rečenice
                kp = s[None, :] - ms - shift[None, :]              # pozicija ključa za svaki start-offset m
                kp = np.clip(kp, 0, None)
                p = (c[None, :] + sgn * K[kp]) % 29
                if atb: p = 28 - p
                p[:, inter] = 0
                ok = PT[PV[p].sum(1)].astype(int)
                cand = best + ok
                cand[best == NEG] = NEG
                # pomak kraja: m + r
                if r <= mmax:
                    tgt = cand[:mmax + 1 - r]
                    new[r:] = np.maximum(new[r:], tgt)
        best = new
    return best.max()

def primes(n):
    out, p = [], 2
    while len(out) < n:
        if sympy.isprime(p): out.append(p)
        p += 1
    return np.array(out)
PL = primes(20000)

def solved_tokens():
    toks = []
    for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")):
        for ch in open(f, encoding="utf-8").read():
            if ch in IDX: toks.append(IDX[ch])
            elif ch in "⁘⁜": toks.append(".")
    return toks

def encrypt_phi(plain, K):
    c, j = [], 0
    for x in plain:
        if x == 0: c.append(0)
        else: c.append((x + K[j]) % 29); j += 1
    return np.array(c)

if __name__ == "__main__":
    rng = np.random.default_rng(3301)
    toks = solved_tokens(); sents = prep(toks); plain = np.array([x for x in toks if x != "."])
    n = len(plain); K = (PL[:n + 10] - 1) % 29
    C = encrypt_phi(plain, K)
    t = time.time()
    print(f"KONTROLA: riješeni tekst ({len(sents)} rečenica, {n} runa, {np.sum(plain==0)} F), φ-šifriran s interrupterima")
    print(f"  pravi ključ, E13 DP:       {dp_score(C, K, sents)}/{len(sents)}   ({time.time()-t:.1f}s)")
    print(f"  pravi ključ, naivno (m=0): {dp_score(C, K, sents, mmax=0)}/{len(sents)}")
    nul = [dp_score(C, rng.integers(0, 29, n + 10), sents) for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 40)]
    print(f"  slučajni ključevi (DP):    {np.mean(nul):.1f} ± {np.std(nul):.1f}, max {max(nul)}")
    # krivi φ pomak (blizak) kao test specifičnosti
    for o in (1, 2, 10, 463):
        print(f"  φ pomak o={o}: {dp_score(C, (PL[o:o+n+10]-1)%29, sents)}")
