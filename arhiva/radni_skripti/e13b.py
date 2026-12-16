"""E13b: F-odluke donosi engleski quadgram beam (ne zna ništa o prostim brojevima),
zatim se na dobivenom tekstu NEOVISNO mjeri udio prostih rečenica. Nema prenaučenosti prostog kriterija."""
import numpy as np, sys, time
from multiprocessing import Pool
import e13
from known import QL, FLOOR
from lp import LAT, PRIMES, segments
PV = np.array(PRIMES); PT = e13.PT; PL = e13.PL
LATS = LAT
def beam_dec(C, K, sgn=-1, width=8):
    beams = [(0.0, 0, "", [])]   # score, j, tail(3 slova), plain
    for x in C:
        nb = []
        for sc, j, t, pl in beams:
            p = int((x + sgn * K[j]) % 29)
            opts = [(p, j + 1)]
            if x == 0: opts.append((0, j))
            for q, j2 in opts:
                t2 = t + LATS[q]; s2 = sc
                for k in range(max(3, len(t)), len(t2)): s2 += QL.get(t2[k-3:k+1], FLOOR)
                nb.append((s2, j2, t2[-3:], pl + [q]) if False else (s2, j2, t2[-3:], (pl, q)))
        nb.sort(key=lambda b: b[0], reverse=True); beams = nb[:width]
    sc, j, t, node = beams[0]
    out = []
    while node: node, q = node; out.append(q)
    return np.array(out[::-1]), sc / len(C)
def prime_rate(plain, sents):
    pv = PV[plain]; return np.mean([PT[int(pv[s].sum())] for s in sents])
if __name__ == "__main__":
    rng = np.random.default_rng(29)
    toks = e13.solved_tokens(); sents = e13.prep(toks); plain = np.array([x for x in toks if x != "."])
    n = len(plain); K = (PL[:n + 10] - 1) % 29; C = e13.encrypt_phi(plain, K)
    t = time.time(); d, lm = beam_dec(C, K)
    print(f"KONTROLA pravi ključ: prime-rate {prime_rate(d, sents):.3f}, točnih runa {np.mean(d == plain):.4f}, LM {lm:.3f}, {time.time()-t:.2f}s")
    nul = []
    for _ in range(30):
        d, lm = beam_dec(C, rng.integers(0, 29, n + 10)); nul.append(prime_rate(d, sents))
    print(f"KONTROLA slučajni ključevi: {np.mean(nul):.3f} ± {np.std(nul):.3f} (max {max(nul):.3f})")
