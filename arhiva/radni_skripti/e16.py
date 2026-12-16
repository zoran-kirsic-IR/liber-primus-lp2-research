"""E16: MERGE2 potpis — ako je dio riječi duljine 5–9 nastao spajanjem dvorunske riječi sa sljedećom,
parovi (i, i+k) koji prelaze granicu na položaju 2 (i ≤ 1 < i+k... tj. i∈{0,1}, i+k≥2) trebali bi imati stopu
jednakosti kao parovi preko granica riječi (niža), a ostali parovi u istim riječima kao unutar riječi (viša)."""
import numpy as np
from lp import segments, runes, words
S = segments()[:55]; W = [w for s in S for w in words(s)]
def rates(Ls, ks):
    st = [0, 0]; ns = [0, 0]
    for w in W:
        if len(w) not in Ls: continue
        for k in ks:
            for i in range(len(w) - k):
                g = 1 if (i <= 1 and i + k >= 2) else 0
                ns[g] += 1; st[g] += w[i] == w[i + k]
    return st, ns
for ks in ((2,), (3,), (4,), (2, 3, 4)):
    st, ns = rates(range(5, 10), ks)
    a, b = st[1] / ns[1], st[0] / ns[0]
    se = np.sqrt(a*(1-a)/ns[1] + b*(1-b)/ns[0])
    print(f"lag {ks}: preko pozicije 2: {st[1]}/{ns[1]}={a:.4f} | ostali parovi: {st[0]}/{ns[0]}={b:.4f} | razlika {a-b:+.4f} (z={(a-b)/se:+.2f})")
# referentne stope preko/unutar granica (cijela knjiga), lag 2-4
cm = cn = 0
for s in S:
    r = runes(s); wi = [j for j, w in enumerate(words(s)) for _ in w]
    for k in (2, 3, 4):
        for i in range(len(r) - k):
            if wi[i] != wi[i+k]: cn += 1; cm += r[i] == r[i+k]
print(f"referenca preko granica riječi (lag 2–4): {cm/cn:.4f}; razlika unutar−preko u cijeloj knjizi ≈ +0,005; uz μ≈0,3 spojenih → očekivani učinak ≈ −0,001 do −0,002 (premalo za detekciju)")
