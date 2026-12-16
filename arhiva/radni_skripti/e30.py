"""E30: sekcija 0 (LP2 str. 0–2, 729 runa, jedina s viškom ᚠ) — kombinirani dekoder: F-interrupteri (izlaz F, ključ stoji)
+ collision-retry koji troši ključ (r = 0..3). Kriterij: LM (beam, po runi) i prosti zbrojevi 9 rečenica; null = slučajni ključevi."""
import numpy as np, json, sys, time, itertools, sympy
from multiprocessing import Pool
from known import QL, FLOOR
from lp import segments, LAT, PRIMES, IDX
import e13
S = segments()[:3]
toks = [x for s in S for x in s if isinstance(x, int) or x == "."]
SENTS = e13.prep(toks); C = np.array([x for x in toks if x != "."]); N = len(C)
PT = np.array([sympy.isprime(v) for v in range(40000)]); PV = np.array(PRIMES)
def beam3(C, K, sg=-1, width=16, finter=True, retry=True):
    dec = (lambda c, k: (c - k) % 29) if sg == -1 else (lambda c, k: (c + k) % 29)
    enc = (lambda p, k: (p + k) % 29) if sg == -1 else (lambda p, k: (p - k) % 29)
    beams = [(0.0, 0, "", None)]; prev = None
    for x in C:
        nb = []
        for sc, j, t, node in beams:
            opts = [(int(dec(x, K[j])), j + 1)]
            if finter and x == 0: opts.append((0, j))
            if retry and prev is not None:
                for r in range(1, 4):
                    q = int(dec(x, K[j + r]))
                    if all(enc(q, K[j + u]) == prev for u in range(r)): opts.append((q, j + r + 1))
            for q, j2 in opts:
                t2 = t + LAT[q]; s2 = sc
                for k in range(max(3, len(t)), len(t2)): s2 += QL.get(t2[k-3:k+1], FLOOR)
                nb.append((s2, j2, t2[-3:], (node, q)))
        nb.sort(key=lambda b: b[0], reverse=True); beams = nb[:width]; prev = x
    sc, _, _, node = beams[0]; out = []
    while node: node, q = node; out.append(q)
    return np.array(out[::-1]), sc / len(C)
def prime_rate(d): pv = PV[d]; return float(np.mean([PT[int(pv[s].sum())] for s in SENTS]))
# ---- ključevi
PR = np.array(list(sympy.primerange(2, 400000)))
from e21_keys import LP1P, LP1C
import e27_all as E27
E27.M = N + 200
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as CI; CI.EXT = "/home/claude/ext"
MF = CI._math_families(N + 800, extra=True)
WORDS = ["DIVINITY", "FIRFUMFERENFE", "CIRCUMFERENCE", "INTUS", "LIBERPRIMUS", "TRUTH", "INSTAR", "PRIMES", "TOTIENT", "CONSUMPTION",
         "PRESERVATION", "ADHERENCE", "SHED", "PILGRIM", "KOAN", "EMERGE", "CICADA", "MOBIUS", "PARABLE", "WELCOME", "WISDOM", "ANEND",
         "DEEPWEB", "THELOSSOFDIVINITY", "SELFRELIANCE", "ENLIGHTENMENT", "VASUDEVA", "ATMAN", "BRAHMAN"]
def w2k(w):
    w = w.replace("V", "U").replace("K", "C").replace("Q", "C"); k = []
    while w:
        for L in sorted(LAT, key=len, reverse=True):
            if w.startswith(L): k.append(LAT.index(L)); w = w[len(L):]; break
    return np.array(k)
def key(job):
    kind = job[0]; M = N + 200
    if kind == "rand": return np.random.default_rng(job[1]).integers(0, 29, M)
    if kind == "phi": return (PR[job[1]:job[1] + M] - 1) % 29
    if kind == "prime": return PR[job[1]:job[1] + M] % 29
    if kind == "math": return MF[job[1]][job[2]:job[2] + M]
    if kind == "lp1": src = {"plain": LP1P, "prime": PV[LP1P], "cipher": LP1C}[job[1]] % 29; return src[(np.arange(M) + job[2]) % len(src)]
    if kind == "word": k = w2k(job[1]); return k[(np.arange(M) + job[2]) % len(k)]
    if kind == "hash": return E27.hkey(*job[1:6])
    if kind == "prng": return E27.prng_key(job[1], job[2])
def run(job):
    d, lm = beam3(C, key(job), job[-1]); return (lm, prime_rate(d), *job)
def jobs():
    J = [("rand", r, sg) for r in range(300) for sg in (-1, 1)]
    J += [(k, o, sg) for k in ("phi", "prime") for o in range(3000) for sg in (-1, 1)]
    J += [("math", f, o, sg) for f in MF for o in range(0, 500) for sg in (-1, 1)]
    J += [("lp1", f, o, sg) for f, L in (("plain", len(LP1P)), ("prime", len(LP1P)), ("cipher", len(LP1C))) for o in range(L) for sg in (-1, 1)]
    J += [("word", w, o, sg) for w in WORDS for o in range(len(w2k(w))) for sg in (-1, 1)]
    from e25_hash import SEEDS as HS, encodings
    J += [("hash", si, enc, h, mode, mp, sg) for si, sd in enumerate(HS) for enc, _ in encodings(sd)
          for h, mode, mp, sg in itertools.product(["sha512", "sha256", "sha1", "md5", "sha3_512", "blake2b", "whirlpool"], ("ctr", "chain"), ("mod", "rej", "hex"), (-1, 1))]
    J += [("prng", g, s, sg) for g in E27.GENS for s in E27.SEEDS for sg in (-1, 1)]
    return J
if __name__ == "__main__":
    if sys.argv[1] == "control":
        rng = np.random.default_rng(9)
        for trial in range(6):
            st = int(rng.integers(0, len(LP1P) - N)); P0 = LP1P[st:st + N]; sg = int(rng.choice([-1, 1]))
            K = rng.integers(0, 29, N + 200) if trial % 2 else (PR[trial*50:trial*50 + N + 200] - 1) % 29
            enc = (lambda p, k: (p + k) % 29) if sg == -1 else (lambda p, k: (p - k) % 29)
            out, j = [], 0
            for p in P0:
                if p == 0: out.append(0); continue
                c = enc(p, K[j])
                while out and c == out[-1] and rng.random() < 0.8075: j += 1; c = enc(p, K[j])
                out.append(int(c)); j += 1
            d, lm = beam3(np.array(out), K, sg)
            print(f"kontrola {trial} ({'slučajni' if trial % 2 else 'φ'} ključ, sg {sg:+d}): F u tekstu {int(np.sum(P0==0))}, točno {np.mean(d == P0):.3f}, LM {lm:.2f}")
        sys.exit()
    J = jobs(); print("poslova", len(J), flush=True); t = time.time()
    with Pool(2) as p: R = p.map(run, J, chunksize=32)
    json.dump(R, open("e30_results.json", "w")); print(f"gotovo za {time.time()-t:.0f}s", flush=True)
