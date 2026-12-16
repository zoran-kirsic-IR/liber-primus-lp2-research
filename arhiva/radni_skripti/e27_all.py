"""Ciklus 13: sve kroz retry-svjestan dekoder (beam2, bez F-interruptera; kriteriji: prosti zbrojevi rečenica + LM).
Faze: null | e27 PRNG | e28 Whirlpool/HMAC | r25 hash ključevi (E25 ponovno) | r24 matematičke obitelji (E24 ponovno) | r21 LP1 running key (E21 ponovno)."""
import numpy as np, json, sys, time, hashlib, hmac, random, itertools
from multiprocessing import Pool
import e13, e13b, whirlpool
from beam2 import beam_retry
from lp import segments, PRIMES
S = segments()[:55]
toks = [x for s in S for x in s if isinstance(x, int) or x == "."]
SENTS = e13.prep(toks); C = np.array([x for x in toks if x != "."]); N = len(C); M = N + 3000
def score(d, lm): return float(e13b.prime_rate(d, SENTS)), float(lm)
# ---------------- PRNG
def glibc(seed, n):
    r = [0] * 34; r[0] = seed & 0xffffffff or 1
    for i in range(1, 31):
        r[i] = (16807 * (r[i-1] if r[i-1] < 2**31 else r[i-1] - 2**32)) % 2147483647
        if r[i] < 0: r[i] += 2147483647
    for i in range(31, 34): r[i] = r[i-31]
    out = []; k = 34
    while len(out) < n + 310:
        v = (r[k-31] + r[k-3]) & 0xffffffff; r.append(v); out.append(v >> 1); k += 1
    return np.array(out[310:310+n])
def msvc(seed, n):
    x = seed & 0xffffffff; out = []
    for _ in range(n): x = (x * 214013 + 2531011) & 0xffffffff; out.append((x >> 16) & 0x7fff)
    return np.array(out)
def minstd(seed, n):
    x = seed % 2147483647 or 1; out = []
    for _ in range(n): x = (x * 16807) % 2147483647; out.append(x)
    return np.array(out)
def java_nextint(seed, n, bound=29):
    s = (seed ^ 0x5DEECE66D) & ((1 << 48) - 1); out = []
    while len(out) < n:
        s = (s * 0x5DEECE66D + 0xB) & ((1 << 48) - 1); bits = s >> 17; val = bits % bound
        if bits - val + (bound - 1) < (1 << 31): out.append(val)
    return np.array(out)
def prng_key(gen, seed):
    if gen == "np_randint": return np.random.RandomState(seed).randint(0, 29, M)
    if gen == "np_raw32": return np.random.RandomState(seed).randint(0, 2**32, M, dtype=np.uint64).astype(np.int64) % 29
    if gen == "py_randrange": r = random.Random(seed); return np.array([r.randrange(29) for _ in range(M)])
    if gen == "py_bits32": r = random.Random(seed); return np.array([r.getrandbits(32) % 29 for _ in range(M)])
    if gen == "glibc_rand": return glibc(seed, M) % 29
    if gen == "msvc_rand": return msvc(seed, M) % 29
    if gen == "minstd": return minstd(seed, M) % 29
    if gen == "java_nextInt": return java_nextint(seed, M)
GENS = ["np_randint", "np_raw32", "py_randrange", "py_bits32", "glibc_rand", "msvc_rand", "minstd", "java_nextInt"]
HAN = bytes.fromhex("36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4")
SEEDS = list(range(300)) + [3301, 1033, 3301*1033, 13301, 33011033, 10333301, 33013301, 10331033, 809, 331, 91, 464, 175, 761,
         20120104, 20130104, 20140104, 20140105, 20140106, 20160101, 1325635200, 1357257600, 1388793600, 1388880000, 1388966400,
         int.from_bytes(HAN[:4], "big"), int.from_bytes(HAN[:4], "little"), 3301**2, 1033**2, 29]
# ---------------- hash (E25 + E28)
from e25_hash import SEEDS as HSEEDS, encodings, keyfrom
def hstream(hname, sb, mode, nbytes):
    H = (lambda b: whirlpool.new(b).digest()) if hname == "whirlpool" else (lambda b: hashlib.new(hname, b).digest())
    out = b""; i = 0; cur = sb
    while len(out) < nbytes:
        if mode == "ctr": out += H(sb + str(i).encode()); i += 1
        else: cur = H(cur); out += cur
    return np.frombuffer(out, dtype=np.uint8).astype(int)
def hkey(si, enc, h, mode, mp):
    sb = dict(encodings(HSEEDS[si]))[enc]; return keyfrom(hstream(h, sb, mode, 2 * M + 400), mp, M)
HM = ["3301", "1033", "DIVINITY", "CIRCUMFERENCE", "INTUS", "LIBERPRIMUS", "PARABLE", "INSTAR", "CICADA", "PILGRIM"]
def hmac_key(k, m, h, mp):
    out = b""; i = 0
    while len(out) < 2 * M + 400: out += hmac.new(k.encode(), (m + str(i)).encode(), h).digest(); i += 1
    return keyfrom(np.frombuffer(out, dtype=np.uint8).astype(int), mp, M)
# ---------------- math + LP1
def math_fams():
    import cicada_mod as cm
    return cm
def run(job):
    kind = job[0]
    if kind == "rand": K = np.random.default_rng(job[1]).integers(0, 29, M); sg = job[2]
    elif kind == "prng": _, gen, seed, sg = job; K = prng_key(gen, seed)
    elif kind == "hash": _, si, enc, h, mode, mp, sg = job; K = hkey(si, enc, h, mode, mp)
    elif kind == "hmac": _, k, m, h, mp, sg = job; K = hmac_key(k, m, h, mp)
    elif kind == "fam": _, f, o, sg = job; K = FAM[f][o:o + M]
    d, lm = beam_retry(C, K, sg, width=8)
    return (*score(d, lm), *job)
FAM = {}
if __name__ == "__main__":
    stage = sys.argv[1]
    if stage == "null": J = [("rand", r, sg) for r in range(150) for sg in (-1, 1)]
    elif stage == "e27": J = [("prng", g, s, sg) for g in GENS for s in SEEDS for sg in (-1, 1)]
    elif stage == "e28":
        J = [("hash", si, enc, "whirlpool", mode, mp, sg) for si, sd in enumerate(HSEEDS) for enc, _ in encodings(sd) for mode in ("ctr", "chain") for mp in ("mod", "rej", "hex") for sg in (-1, 1)]
        J += [("hmac", k, m, h, mp, sg) for k in HM for m in HM if k != m for h in ("sha512", "sha256") for mp in ("mod", "rej") for sg in (-1, 1)]
    elif stage == "r25":
        J = [("hash", si, enc, h, mode, mp, sg) for si, sd in enumerate(HSEEDS) for enc, _ in encodings(sd)
             for h, mode, mp, sg in itertools.product(["sha512", "sha256", "sha1", "md5", "sha3_512", "blake2b"], ("ctr", "chain"), ("mod", "rej", "hex"), (-1, 1))]
    elif stage in ("r24", "r21"):
        from e21_keys import LP1P, LP1C
        if stage == "r24":
            sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as CI; CI.EXT = "/home/claude/ext"
            names = {"φ(n)": "phi_n", "σ(n)": "sigma_n", "d(n)": "d_n", "n²": "n2", "trokutni": "tri", "pₙ²": "p2", "svaki 3. prosti": "p_every3",
                     "svaki 5. prosti": "p_every5", "svaki 7. prosti": "p_every7", "2ⁿ": "pow2", "znamenke π": "pi_digits", "znamenke e": "e_digits"}
            for k, v in CI._math_families(M + 600).items(): FAM[names[k]] = v
        else:
            FAM["lp1plain"] = np.resize(LP1P % 29, len(LP1P) + M); FAM["lp1cipher"] = np.resize(LP1C % 29, len(LP1C) + M)
        if stage == "r24": J = [("fam", f, o, sg) for f in FAM for o in (range(28) if f == "pow2" else range(0, 500, 2)) for sg in (-1, 1)]
        else: J = [("fam", f, o, sg) for f, L in (("lp1plain", len(LP1P)), ("lp1cipher", len(LP1C))) for o in range(0, L, 2) for sg in (-1, 1)]
    print(stage, "poslova", len(J), flush=True); t = time.time()
    with Pool(2) as p: R = p.map(run, J, chunksize=16)
    json.dump(R, open(f"c13_{stage}.json", "w")); print(f"{stage} gotovo za {time.time()-t:.0f}s", flush=True)
