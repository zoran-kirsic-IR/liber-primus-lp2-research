"""E48 faza 3: ISCRPNO skeniranje SVIH pomaka (ne samo mreže) — unigramski log-vjerodostojni + DP koji dopušta
retry-pomake (0–3 po prozoru od W runa). D_k(o) = S_k(o) + max_{d=0..3} D_{k-1}(o-d). Statistika = max_o D_K(o).
Kalibracija: nulti tokovi iste duljine (slučajni) + pozitivna kontrola (LP1 engleski šifriran retry-pravilom tim tokom)."""
import numpy as np, json, sys, time
from e48_streams import streams, mapped, pE
import e27_all as E
LP = np.log(pE + 1e-9)
def scan(C, k, sg, W=30, nwin=20, start=0):
    L = len(k) - W * nwin - 100; D = None
    for w in range(nwin):
        S = np.zeros(L)
        for i in range(W):
            c = C[start + w * W + i]; T = LP[(c + sg * np.arange(29)) % 29] if sg == 1 else LP[(c - np.arange(29)) % 29]
            S += T[k[w * W + i: w * W + i + L]]
        if D is None: D = S
        else:
            M = D.copy()
            for d in (1, 2, 3): M[d:] = np.maximum(M[d:], D[:-d])
            D = S + M
    o = int(np.argmax(D)); return float(D[o]), o
def encrypt_retry(Pt, K, sg, q=0.8075, rng=None):
    rng = rng or np.random.default_rng(0); out = []; j = 0
    enc = (lambda p, k: (p + k) % 29) if sg == -1 else (lambda p, k: (p - k) % 29)
    for x in Pt:
        c = enc(x, K[j])
        while out and c == out[-1] and rng.random() < q: j += 1; c = enc(x, K[j])
        out.append(int(c)); j += 1
    return np.array(out)
if __name__ == "__main__":
    pass
    from lp import IDX
    PT = np.concatenate([np.array([IDX[c] for c in open(f"/home/claude/ext/relikd_LiberPrayground/pages/solved_{n}.txt", encoding="utf-8").read() if c in IDX])
                         for n in ["0_warning", "0_welcome", "0_wisdom", "0_koan_1", "0_loss_of_divinity", "jpg107-167", "jpg229"]])
    mode = sys.argv[1]
    if mode == "test":
        S = streams(); k = mapped(S["PGP potpisi 2012–2015 (spojeni)"], "mod"); rng = np.random.default_rng(5)
        for sg in (-1, 1):
            o = 9000; Cc = encrypt_retry(PT[:700], k[o:], sg, rng=rng)
            t = time.time(); print("kontrola", sg, scan(Cc, k, sg), "istina", o, f"{time.time()-t:.1f}s")
            print("  stvarni LP2 C:", scan(E.C, k, sg))
            for r in range(3): print("  null slučajni tok:", scan(E.C, np.random.default_rng(r).integers(0, 29, len(k)), sg))
    if mode == "all":
        from lp import segments
        SEG = segments()[:55]; BND = np.cumsum([0] + [sum(isinstance(x, int) for x in s) for s in SEG])
        S = streams(); out = []; rng = np.random.default_rng(48)
        def nullmax(L, sg, start, nwin, reps=2): return max(scan(E.C, rng.integers(0, 29, L), sg, nwin=nwin, start=start)[0] for _ in range(reps))
        names = [n for n in S if not n.startswith("MP3 od")]
        # (A) globalni model: ključ od bilo kojeg pomaka, LP2 od stranice 0
        for name in names:
            for mp in ("mod", "rej"):
                k = mapped(S[name], mp)
                if len(k) < 800: continue
                for sg in (-1, 1):
                    s, o = scan(E.C, k, sg); nm = nullmax(len(k), sg, 0, 20); out.append(("G", name, mp, sg, 0, s, o, nm, s - nm))
                    print(f"G {name[:40]:40s} {mp} {sg:+d} rezultat {s:8.1f} null {nm:8.1f} margina {s-nm:+6.1f}", flush=True)
        # (B) stranica n LP2 ↔ vlastita slika (17+n; stranice 50–54 = slike 68–72)
        for p in range(55):
            img = 17 + p if p < 50 else 18 + p; name = f"LP slika {img:02d}.jpg"; nwin = min(20, (BND[p+1] - BND[p]) // 30 - 1)
            for mp in ("mod", "rej"):
                k = mapped(S[name], mp)
                for sg in (-1, 1):
                    s, o = scan(E.C, k, sg, nwin=nwin, start=BND[p]); nm = nullmax(len(k), sg, BND[p], nwin)
                    out.append(("S", name, mp, sg, p, s, o, nm, s - nm))
            print(f"S stranica {p:2d} ↔ {name}: najveća margina {max(r[-1] for r in out[-4:]):+6.1f}", flush=True)
        # (C) svaka stranica neovisno, ključ od bilo kojeg pomaka — dugi ne-slikovni tokovi
        for name in [n for n in names if not n.startswith("LP slika")]:
            for mp in ("mod", "rej"):
                k = mapped(S[name], mp)
                if len(k) < 800: continue
                for sg in (-1, 1):
                    for p in range(55):
                        nwin = min(10, (BND[p+1] - BND[p]) // 30 - 1); s, o = scan(E.C, k, sg, nwin=nwin, start=BND[p])
                        out.append(("P", name, mp, sg, p, s, o, None, None))
                print(f"P {name[:40]:40s} {mp} gotovo", flush=True)
        json.dump(out, open("e48_scan.json", "w"), ensure_ascii=False)
