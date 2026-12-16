"""E22: varijante E21 — ključ kreće ispočetka na svakoj jedinici LP2.
V1 reset po stranici (55 jedinica), V2 reset po $-sekciji (8 jedinica): ključ = LP1 tekst (otvoreni / prosta vrijednost / ciphertext), pomak o isti za svaku jedinicu.
V3 poravnanje: LP2 $-sekcija k koristi LP1 sekciju k (ciklički unutar sekcije), pomaci 0..149; varijante: redoslijed izravan/obrnut, otvoreni/prosta vrijednost.
F-odluke = engleski beam (E13b), kriteriji = udio prostih rečenica + LM."""
import numpy as np, json, sys, time
from multiprocessing import Pool
from lp import segments, runes, PRIMES
import e13, e13b
from e21_keys import LP1P, LP1C, ORDER, solved
S = segments()[:55]
toks = [x for s in S for x in s if isinstance(x, int) or x == "."]
SENTS = e13.prep(toks); C = np.array([x for x in toks if x != "."]); N = len(C)
# jedinice
pstart = np.cumsum([0] + [len(runes(s)) for s in S])[:-1].tolist()
sstart, pos = [0], 0
for s in S:
    for x in s:
        if isinstance(x, int): pos += 1
        elif x == "$" and pos not in sstart: sstart.append(pos)
sstart = sorted(set(p for p in sstart if p < N))
def bounds(st): st = list(st); return list(zip(st, st[1:] + [N]))
UNITS = {"page": bounds(pstart), "sect": bounds(sstart)}
FAM = {"plain": LP1P % 29, "prime": np.array(PRIMES)[LP1P] % 29, "cipher": LP1C % 29}
SECP = [np.array(solved(n)) for n in ORDER]
SECK = {"plain": [x % 29 for x in SECP], "prime": [np.array(PRIMES)[x] % 29 for x in SECP]}
def decode_units(units, keyfn, sg):
    parts = []
    for u, (a, b) in enumerate(units):
        K = keyfn(u, b - a + 20); d, _ = e13b.beam_dec(C[a:b], (-sg * K) % 29, -1, width=8); parts.append(d)
    d = np.concatenate(parts)
    return d
def score(d):
    t = "".join(e13b.LATS[x] for x in d[:6000])
    from known import QL, FLOOR
    lm = sum(QL.get(t[i:i+4], FLOOR) for i in range(len(t) - 3)) / (len(t) - 3)
    return float(e13b.prime_rate(d, SENTS)), lm
def run(job):
    var, fam, o, sg, extra = job
    if var in ("page", "sect"):
        K0 = FAM[fam]; kf = lambda u, n: K0[(np.arange(n) + o) % len(K0)]
    elif var == "align":
        secs = SECK[fam][::-1] if extra == "rev" else SECK[fam]
        kf = lambda u, n: secs[u % len(secs)][(np.arange(n) + o) % len(secs[u % len(secs)])]
    else:  # rand null s istom strukturom jedinica
        r = np.random.default_rng(o); kf = lambda u, n: r.integers(0, 29, n)
    d = decode_units(UNITS["sect"] if var in ("sect", "align", "rand_sect") else UNITS["page"], kf, sg)
    return (*score(d), var, fam, o, sg, extra)
if __name__ == "__main__":
    print(f"jedinice: stranica {len(UNITS['page'])}, sekcija {len(UNITS['sect'])} (početci {sstart}); LP1 sekcije duljina {[len(x) for x in SECP]}")
    J = [("rand_page", "-", r, -1, "") for r in range(100)] + [("rand_sect", "-", r, -1, "") for r in range(100)]
    for fam in ("plain", "prime", "cipher"):
        L = len(FAM[fam])
        for o in range(L):
            for sg in (-1, 1): J += [("page", fam, o, sg, ""), ("sect", fam, o, sg, "")]
    for fam in ("plain", "prime"):
        for o in range(150):
            for sg in (-1, 1):
                for ex in ("dir", "rev"): J.append(("align", fam, o, sg, ex))
    print("poslova:", len(J)); t = time.time()
    with Pool(2) as p: R = p.map(run, J, chunksize=16)
    json.dump(R, open("e22_results.json", "w")); print(f"gotovo za {time.time()-t:.0f}s")
