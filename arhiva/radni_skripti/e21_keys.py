"""E21: novi izvori ključa (unaprijed popisani) kroz E13b instrument:
F-odluke = engleski quadgram beam (širina 8); kriteriji = udio prostih rečenica (neovisno) + LM.
K1 LP1 otvoreni tekst kao running key (ciklički), K2 LP1 ciphertext kao running key, K3 LP1 otvoreni tekst -> prosta vrijednost mod 29,
K4 kvadrat SOME WISDOM (gematrijske vrijednosti, red/stupac), K5 tablica sa str. 15 (spiralni red i redovi), K6 znamenke 3301/1033."""
import numpy as np, glob, json, sys, time, sympy
from multiprocessing import Pool
from lp import segments, runes, IDX, PRIMES, LAT
import e13, e13b
from known import lp1_pages
S = segments()[:55]
toks = [x for s in S for x in s if isinstance(x, int) or x == "."]
SENTS = e13.prep(toks); C = np.array([x for x in toks if x != "."]); N = len(C)
ORDER = ["0_warning", "0_welcome", "0_wisdom", "0_koan_1", "0_loss_of_divinity", "jpg107-167", "jpg229"]
def solved(name):
    f = glob.glob(f"/home/claude/ext/relikd_LiberPrayground/pages/solved_{name}.txt")[0]
    return [IDX[c] for c in open(f, encoding="utf-8").read() if c in IDX]
LP1P = np.array([x for n in ORDER for x in solved(n)])
lp1c = lp1_pages(); LP1C = np.array([x for k in lp1c for x in lp1c[k]])
def gsum(word): return sum(PRIMES[IDX[c]] for c in word if c in IDX)
SQ = [["272","138","ᛋᚻᚪᛞᚩᚹᛋ","131","151"],["ᚫᚦᛖᚱᛠᛚ","ᛒᚢᚠᚠᛖᚱᛋ","ᚢᚩᛁᛞ","ᚳᚪᚱᚾᚪᛚ","18"],["226","ᚩᛒᛋᚳᚢᚱᚪ","ᚠᚩᚱᛗ","245","ᛗᚩᛒᛁᚢᛋ"],
      ["18","ᚪᚾᚪᛚᚩᚷ","ᚢᚩᛁᛞ","ᛗᚩᚢᚱᚾᚠᚢᛚ","ᚫᚦᛖᚱᛠᛚ"],["151","131","ᚳᚪᛒᚪᛚ","138","272"]]
SQV = np.array([[int(x) if x.isdigit() else gsum(x) for x in r] for r in SQ])
FIBSP = [3299,3298,3296,3294,3288,3278,3258,3222,3152,3038,2838,2472,1820,708,1206,4516]
FIBROW = [3258,3222,3152,3038,3278,3299,3298,2838,3288,3294,3296,2472,4516,1206,708,1820]
def cyc(seq, o): seq = np.asarray(seq) % 29; return seq[(np.arange(N + 20) + o) % len(seq)]
def jobs():
    J = []
    for o in range(len(LP1P)):
        for sg in (-1, 1): J += [("K1_lp1plain", o, sg), ("K3_lp1prime", o, sg)]
    for o in range(len(LP1C)):
        for sg in (-1, 1): J.append(("K2_lp1cipher", o, sg))
    for o in range(25):
        for sg in (-1, 1): J += [("K4_sq_row", o, sg), ("K4_sq_col", o, sg)]
    for o in range(16):
        for sg in (-1, 1): J += [("K5_fib_spiral", o, sg), ("K5_fib_rows", o, sg)]
    for o in range(4):
        for sg in (-1, 1): J += [("K6_3301", o, sg), ("K6_1033", o, sg)]
    return J
def key(fam, o):
    return {"K1_lp1plain": lambda: cyc(LP1P, o), "K3_lp1prime": lambda: cyc(np.array(PRIMES)[LP1P], o),
            "K2_lp1cipher": lambda: cyc(LP1C, o), "K4_sq_row": lambda: cyc(SQV.ravel(), o), "K4_sq_col": lambda: cyc(SQV.T.ravel(), o),
            "K5_fib_spiral": lambda: cyc(FIBSP, o), "K5_fib_rows": lambda: cyc(FIBROW, o),
            "K6_3301": lambda: cyc([3, 3, 0, 1], o), "K6_1033": lambda: cyc([1, 0, 3, 3], o)}[fam]()
def run(job):
    fam, o, sg = job; K = key(fam, o)
    Kd = (-sg * K) % 29          # beam_dec računa P = C + sgn*K s sgn=-1 => P = C - Kd; sg=-1: P=C-K, sg=+1: P=C+K
    d, lm = e13b.beam_dec(C, Kd, -1, width=8)
    return (float(e13b.prime_rate(d, SENTS)), float(lm), fam, o, sg)
if __name__ == "__main__":
    print(f"LP1 otvoreni {len(LP1P)}, LP1 cipher {len(LP1C)}; kvadrat redovi zbroj {SQV.sum(1).tolist()}, stupci {SQV.sum(0).tolist()}")
    if len(sys.argv) > 1 and sys.argv[1] == "control":
        # kontrola: riješeni tekst (ponovljen do N) šifriran running keyem LP1C s interrupterima; dekodiraj istim putem
        P0 = np.resize(np.array([x for n in ORDER + ["0_an_end" if False else "p57_parable"] for x in solved(n)] if False else LP1P), N)
        K = cyc(LP1C, 123); c, j = [], 0
        for x in P0:
            if x == 0: c.append(0)
            else: c.append((x + K[j]) % 29); j += 1
        d, lm = e13b.beam_dec(np.array(c), K, -1, width=8)
        print(f"kontrola running key: točno {np.mean(d == P0):.3f}, LM {lm:.3f}")
        sys.exit()
    J = jobs(); print("poslova:", len(J)); t = time.time()
    with Pool(2) as p: R = p.map(run, J, chunksize=16)
    json.dump(R, open("e21_results.json", "w")); print(f"gotovo za {time.time()-t:.0f}s")
