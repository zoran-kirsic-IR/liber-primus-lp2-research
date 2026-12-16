"""Neovisni loader Liber Primus LP2 transkripcije (krisyotam runes-text.txt, git blob 43bfeb6b)."""
import hashlib
ALPHA = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
LAT = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
PRIMES = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
IDX = {r:i for i,r in enumerate(ALPHA)}
SRC = "/home/claude/ext/krisyotam_cicada3301/liber-primus/runes-text.txt"

def segments(path=SRC):
    """Vraća listu segmenata; svaki segment = lista tokena (int indeks ili str separator)."""
    t = open(path, encoding="utf-8").read()
    segs = []
    for s in t.split("%"):
        toks = [IDX[c] if c in IDX else c for c in s if c != "\n"]
        segs.append(toks)
    return segs

def runes(seg):
    return [x for x in seg if isinstance(x, int)]

def words(seg):
    """Riječi = maksimalni nizovi runa odvojeni bilo kojim ne-runskim znakom (osim '/', prijelom retka unutar riječi)."""
    out, cur = [], []
    for x in seg:
        if isinstance(x, int): cur.append(x)
        elif x == "/": continue
        else:
            if cur: out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def tr(idx): return "".join(LAT[i] for i in idx)

if __name__ == "__main__":
    S = segments()
    print("segmenata:", len(S), "zadnji prazan?", len(runes(S[-1])))
    lens = [len(runes(s)) for s in S]
    print("duljine 0-9:", lens[:10], "| 55,56:", lens[55:58])
    unsolved = [i for s in S[:55] for i in runes(s)]
    print("neriješenih runa:", len(unsolved))
    print("sha256:", hashlib.sha256(",".join(map(str, unsolved)).encode()).hexdigest())
    print("prva 24:", unsolved[:24])
