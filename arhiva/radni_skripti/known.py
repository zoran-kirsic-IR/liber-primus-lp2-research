"""Neovisna reprodukcija poznatih rješenja (LP1 iz scream314 liber_primus.md, LP2 seg 55/56 iz krisyotam)."""
import re, math, collections
from lp import ALPHA, IDX, LAT, PRIMES, segments, runes
QG = {}
for line in open("/home/claude/ext/Dukotah_cicada3301/liber-primus/data/english_quadgrams.txt"):
    q, c = line.split(); QG[q] = int(c)
TOT = sum(QG.values()); FLOOR = math.log10(0.01 / TOT)
QL = {q: math.log10(c / TOT) for q, c in QG.items()}
def score(txt):
    t = re.sub("[^A-Z]", "", txt)
    if len(t) < 4: return 0.0
    return sum(QL.get(t[i:i+4], FLOOR) for i in range(len(t) - 3)) / (len(t) - 3)

def lp1_pages(path="/home/claude/ext/scream314_cicada3301/liber_primus.md"):
    pages, cur, name, inrunes = {}, [], None, False
    for line in open(path, encoding="utf-8"):
        if line.startswith("## "):
            if name and cur: pages[name] = cur
            name, cur, inrunes = line[3:].strip(), [], False
        elif line.strip() == "Runes:": inrunes = True
        elif inrunes and line.startswith("    "):
            cur += [IDX[c] for c in line if c in IDX]
        elif inrunes and line.strip() and not line.startswith("    "): inrunes = False
        if line.startswith("# LP2"): break
    if name and cur: pages[name] = cur
    return pages

def primes_gen():
    p = 2
    while True:
        if all(p % d for d in range(2, int(p**.5) + 1)): yield p
        p += 1

def decode_stream(c, keyfn, skipF, sign=-1):
    """c: indeksi; keyfn(j)->ključ za j-ti potrošeni element; skipF: skup pozicija ᚠ koje su interrupteri."""
    out, j = [], 0
    for i, x in enumerate(c):
        if i in skipF: out.append(0); continue
        out.append((x + sign * keyfn(j)) % 29); j += 1
    return out

def beam_F(c, keyfn, sign=-1, width=64):
    """Beam search: je li svaki ᚠ interrupter. Inkrementalni quadgram score."""
    beams = [(0.0, (), 0, "")]  # (score, skips, j, tail-translit)
    for i, x in enumerate(c):
        nb = []
        for sc, skips, j, t in beams:
            opts = [((x + sign * keyfn(j)) % 29, j + 1, skips)]
            if x == 0: opts.append((0, j, skips + (i,)))
            for p, j2, sk2 in opts:
                t2 = t + LAT[p]; s2 = sc
                for k in range(len(t), len(t2)):
                    if k >= 3: s2 += QL.get(t2[k-3:k+1], FLOOR)
                nb.append((s2, sk2, j2, t2))
        nb.sort(key=lambda b: b[0], reverse=True)
        beams = nb[:width]
    best = beams[0]
    return set(best[1]), best[3]

def show(name, txt, skips=None):
    print(f"[{name}] score={score(txt):.3f} skips={sorted(skips) if skips is not None else '-'}\n   {txt[:110]}")

if __name__ == "__main__":
    P = lp1_pages()
    print("LP1 sekcije:", {k: len(v) for k, v in P.items()})
    for name, c in P.items():
        best = None
        for atb in (0, 1):
            base = [28 - x for x in c] if atb else c
            for s in range(29):
                t = "".join(LAT[(x - s) % 29] for x in base)
                sc = score(t)
                if not best or sc > best[0]: best = (sc, atb, s, t)
        print(f"{name:28s} n={len(c):4d} best simple: atbash={best[1]} shift={best[2]} score={best[0]:.3f} {best[3][:60]}")
    # Vigenère stranice
    for name, word in (("03.jpg", "DIVINITY"), ("14.jpg - 107.jpg", "FIRFUMFERENFE")):
        key = []
        w = word.replace("V", "U")
        while w:
            for L in sorted(LAT, key=len, reverse=True):
                if w.startswith(L): key.append(LAT.index(L)); w = w[len(L):]; break
        c = P[name]
        for sign in (-1, +1):
            sk, t = beam_F(c, lambda j: key[j % len(key)], sign)
            show(f"{name} {word} key={key} sign={sign}", t, sk)
    # LP2 seg 55 (AN END) totient
    S = segments(); c = runes(S[55])
    pg = primes_gen(); tot = [next(pg) - 1 for _ in range(200)]
    for sign in (-1, +1):
        sk, t = beam_F(c, lambda j: tot[j] % 29, sign)
        show(f"LP2 seg55 φ(p) sign={sign}", t, sk)
    t = "".join(LAT[x] for x in runes(S[56])); show("LP2 seg56 direct", t)
