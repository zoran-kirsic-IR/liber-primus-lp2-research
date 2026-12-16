"""E25: ključ izveden iz kriptografske hash funkcije.
Sjemenke (unaprijed popisane), kodiranja (ASCII velika/mala slova, runski UTF-8), hash funkcije (sha512, sha256, sha1, md5, sha3_512, blake2b),
načini: CTR = H(seed || str(i)), CHAIN = H(H(...H(seed))) (spoj blokova); preslikavanje bajta: b mod 29 ili odbacivanje b ≥ 232; heksa-znamenke (0–15).
Dekodiranje: E13b (F-odluke engleskim beamom; prosti zbrojevi rečenica + LM). Kontrola: riješeni tekst šifriran jednim takvim ključem."""
import numpy as np, hashlib, json, sys, time, itertools
from multiprocessing import Pool
import e13, e13b
from lp import segments, runes, ALPHA, LAT
S = segments()[:55]
toks = [x for s in S for x in s if isinstance(x, int) or x == "."]
SENTS = e13.prep(toks); C = np.array([x for x in toks if x != "."]); N = len(C)
HASH_AN_END = "36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4"
SEEDS = ["3301", "1033", "DIVINITY", "CIRCUMFERENCE", "FIRFUMFERENFE", "INTUS", "LIBER PRIMUS", "LIBERPRIMUS", "PARABLE", "AN END",
         "INSTAR", "EMERGENCE", "KOAN", "WELCOME PILGRIM", "A WARNING", "SOME WISDOM", "THE LOSS OF DIVINITY", "AN INSTRUCTION",
         "CICADA", "CICADA3301", "PRIMES", "TOTIENT", "TRUTH", "SELF", "PILGRIM", "SHED", "MOBIUS", "DEEP WEB", "WISDOM", "ENLIGHTENMENT",
         HASH_AN_END]
def runify(s):
    s = s.upper().replace("V", "U").replace("K", "C").replace("Q", "C").replace("Z", "S").replace(" ", ""); out = ""
    while s:
        for L in sorted(LAT, key=len, reverse=True):
            if s.startswith(L): out += ALPHA[LAT.index(L)]; s = s[len(L):]; break
        else: s = s[1:]
    return out
def encodings(seed):
    yield "UP", seed.upper().encode(); yield "low", seed.lower().encode()
    if seed != HASH_AN_END and not seed.isdigit(): yield "rune", runify(seed).encode("utf-8")
    if seed == HASH_AN_END: yield "raw", bytes.fromhex(seed)
def stream(hname, seed_b, mode, nbytes):
    H = lambda b: hashlib.new(hname, b).digest(); out = b""; i = 0; cur = seed_b
    while len(out) < nbytes:
        if mode == "ctr": out += H(seed_b + str(i).encode()); i += 1
        else: cur = H(cur); out += cur
    return np.frombuffer(out, dtype=np.uint8).astype(int)
def keyfrom(raw, mapping, n):
    if mapping == "mod": k = raw % 29
    elif mapping == "rej": k = raw[raw < 232] % 29
    else: k = np.ravel(np.column_stack([raw >> 4, raw & 15]))      # heksa-znamenke 0..15
    return k[:n]
HASHES = ["sha512", "sha256", "sha1", "md5", "sha3_512", "blake2b"]
def jobs():
    for seed in SEEDS:
        for enc, sb in encodings(seed):
            for h, mode, mp, sg in itertools.product(HASHES, ("ctr", "chain"), ("mod", "rej", "hex"), (-1, 1)):
                yield (SEEDS.index(seed), enc, h, mode, mp, sg)
def getkey(job):
    si, enc, h, mode, mp, sg = job; sb = dict(encodings(SEEDS[si]))[enc]
    raw = stream(h, sb, mode, 2 * N + 400); return keyfrom(raw, mp, N + 20)
def run(job):
    K = getkey(job); d, lm = e13b.beam_dec(C, (-job[5] * K) % 29, -1, width=8)
    return (float(e13b.prime_rate(d, SENTS)), float(lm), *job)
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "control":
        from e21_keys import LP1P
        P0 = np.resize(LP1P, N); job = (2, "UP", "sha512", "ctr", "rej", -1); K = getkey(job); c, j = [], 0
        for x in P0:
            if x == 0: c.append(0)
            else: c.append((x + K[j]) % 29); j += 1
        d, lm = e13b.beam_dec(np.array(c), K, -1, width=8); print(f"kontrola (DIVINITY/sha512/ctr/rej): točno {np.mean(d==P0):.3f}, LM {lm:.3f}")
        cc = np.array(c); dd = np.bincount((cc[1:] - cc[:-1]) % 29, minlength=29)[1:]; e = dd.sum()/28
        print(f"   Δ χ² šifre s hash ključem: {((dd-e)**2/e).sum():.1f} (LP2 41,4)"); sys.exit()
    J = list(jobs()); print("poslova", len(J), flush=True); t = time.time()
    with Pool(2) as p: R = p.map(run, J, chunksize=16)
    json.dump(R, open("e25_results.json", "w")); print(f"gotovo za {time.time()-t:.0f}s", flush=True)
