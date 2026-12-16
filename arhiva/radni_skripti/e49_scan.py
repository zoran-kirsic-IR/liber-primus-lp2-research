import numpy as np
def scan2(C, k, sg, LP, W=30, nwin=20, start=0, back=True):
    """Kao E48, ali DP dopušta pomak ključa d ∈ {−1,0,1,2,3} po prozoru (−1 = ključ stoji, npr. F-interrupter)."""
    L = len(k) - W * nwin - 100; D = None
    for w in range(nwin):
        Sx = np.zeros(L); base = w * W
        for i in range(W):
            c = C[start + base + i]; Sx += LP[(c + sg * np.arange(29)) % 29][k[base + i: base + i + L]]
        if D is not None:
            Mx = D.copy()
            for d in (1, 2, 3): Mx[d:] = np.maximum(Mx[d:], D[:-d])
            if back: Mx[:-1] = np.maximum(Mx[:-1], D[1:])
            Sx += Mx
        D = Sx
    o = int(np.argmax(D)); return float(D[o]), o
def enc_var(Pt, K, sg, q=0.8075, stall=0.0, rng=None):
    rng = rng or np.random.default_rng(0); out = []; j = 0
    enc = (lambda p, k: (p + k) % 29) if sg == -1 else (lambda p, k: (p - k) % 29)
    for x in Pt:
        c = enc(x, K[j])
        while out and c == out[-1] and rng.random() < q: j += 1; c = enc(x, K[j])
        out.append(int(c))
        if rng.random() >= stall: j += 1
    return np.array(out)
