"""E14c: predviđanje 'running key' modela (engleski plaintext + engleski ključni tekst, neporavnati):
P(C_i = C_{i+k}) = Σ_d pP_k(d)·pK_k(−d), pP_k = razlike unutar plaintext riječi (ili preko granica), pK_k = razlike u kontinuiranom toku ključa."""
import numpy as np
from lagdiff import load_corpus
from lp import segments, words, runes
cw = load_corpus(300000)
stream = np.array([x for w in cw[150000:] for x in w])     # ključni tekst (druga polovica)
PW = cw[:150000]
def within(k):
    h = np.zeros(29)
    for w in PW:
        w = np.asarray(w)
        if len(w) > k: np.add.at(h, (w[k:] - w[:-k]) % 29, 1)
    return h / h.sum()
def across(k):   # parovi u plaintext toku koji prelaze granicu riječi
    s = np.array([x for w in PW for x in w]); ids = np.concatenate([[i]*len(w) for i, w in enumerate(PW)])
    m = ids[k:] != ids[:-k]; d = (s[k:] - s[:-k]) % 29
    return np.bincount(d[m], minlength=29) / m.sum()
def keyd(k): return np.bincount((stream[k:] - stream[:-k]) % 29, minlength=29) / (len(stream) - k)
S = segments()[:55]; W = [w for s in S for w in words(s)]
print(" k  pred_unutar  obs_unutar | pred_preko obs_preko")
for k in range(1, 9):
    pk = keyd(k); neg = pk[(-np.arange(29)) % 29]
    pw, pa = within(k) @ neg, across(k) @ neg
    m = sum(w[i] == w[i+k] for w in W for i in range(len(w) - k)); n = sum(max(0, len(w) - k) for w in W)
    cm = cn = 0
    for s in S:
        r = runes(s); wi = [j for j, w in enumerate(words(s)) for _ in w]
        for i in range(len(r) - k):
            if wi[i] != wi[i+k]: cn += 1; cm += r[i] == r[i+k]
    print(f"{k:2d}  {pw:.4f}      {m/n:.4f}     |  {pa:.4f}     {cm/cn:.4f}")
