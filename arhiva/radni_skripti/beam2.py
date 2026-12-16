"""Dekoder bez F-interruptera, s modelom 'collision-retry' koji TROŠI ključ (open-liber-primus #25):
šifrant: c = enc(p, K[j]); ako c == C_prev (uz vjer. q), j += 1 i ponovno; nakon izlaza j += 1.
Dekoder: na poziciji i opcija A: p = dec(C_i, K[j]), j+1; opcija B (samo ako je konzistentna): p = dec(C_i, K[j+1]) uz enc(p, K[j]) == C_{i-1}, j+2.
Odluke donosi engleski quadgram beam."""
import numpy as np
from known import QL, FLOOR
from lp import LAT
def beam_retry(C, K, sg=-1, width=8, retry=True):
    dec = (lambda c, k: (c - k) % 29) if sg == -1 else (lambda c, k: (c + k) % 29)
    enc = (lambda p, k: (p + k) % 29) if sg == -1 else (lambda p, k: (p - k) % 29)
    beams = [(0.0, 0, "", None)]; prev = None
    for i, x in enumerate(C):
        nb = []
        for sc, j, t, node in beams:
            opts = [(int(dec(x, K[j])), j + 1)]
            if retry and prev is not None:
                for r in range(1, 4):                      # 1–3 uzastopna ponavljanja
                    pB = int(dec(x, K[j + r]))
                    if all(enc(pB, K[j + t]) == prev for t in range(r)): opts.append((pB, j + r + 1))
            for q, j2 in opts:
                t2 = t + LAT[q]; s2 = sc
                for k in range(max(3, len(t)), len(t2)): s2 += QL.get(t2[k-3:k+1], FLOOR)
                nb.append((s2, j2, t2[-3:], (node, q)))
        nb.sort(key=lambda b: b[0], reverse=True); beams = nb[:width]; prev = x
    sc, _, _, node = beams[0]; out = []
    while node: node, q = node; out.append(q)
    return np.array(out[::-1]), sc / len(C)
def encrypt_retry(P, K, sg=-1, q=0.8075, rng=None):
    rng = rng or np.random.default_rng(0)
    enc = (lambda p, k: (p + k) % 29) if sg == -1 else (lambda p, k: (p - k) % 29)
    out = []; j = 0
    for p in P:
        c = enc(p, K[j])
        while out and c == out[-1] and rng.random() < q: j += 1; c = enc(p, K[j])
        out.append(int(c)); j += 1
    return np.array(out)
if __name__ == "__main__":
    import glob, time
    from lp import IDX
    P0 = np.resize(np.array([IDX[c] for f in sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt")) for c in open(f, encoding="utf-8").read() if c in IDX]), 12956)
    rng = np.random.default_rng(1); K = rng.integers(0, 29, 30000)
    for sg in (-1, 1):
        C = encrypt_retry(P0, K, sg, rng=rng); t = time.time()
        d, lm = beam_retry(C, K, sg); d0, lm0 = beam_retry(C, K, sg, retry=False)
        print(f"kontrola sg={sg}: dvojke {np.mean(C[1:]==C[:-1]):.4f}; retry-dekoder točno {np.mean(d==P0):.3f} LM {lm:.2f} ({time.time()-t:.1f}s); stari dekoder bez retry točno {np.mean(d0==P0):.3f} LM {lm0:.2f}")
    d, lm = beam_retry(C, rng.integers(0, 29, 30000), 1); print(f"slučajni ključ: LM {lm:.3f}")
