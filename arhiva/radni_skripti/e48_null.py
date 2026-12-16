import numpy as np, json
from multiprocessing import Pool
import e27_all as E
from beam2 import beam_retry
from e48_scan import scan, encrypt_retry
from e48_streams import streams, mapped
from lp import segments, IDX
SEG = segments()[:55]; BND = np.cumsum([0] + [sum(isinstance(x, int) for x in s) for s in SEG])
def pjob(r):
    k = np.random.default_rng(1000 + r).integers(0, 29, 30000); sg = 1 if r % 2 else -1; parts = []; lms = []
    for a, b in zip(BND[:-1], BND[1:]):
        dd, l = beam_retry(E.C[a:b], k[:b - a + 400], sg, width=8); parts.append(dd); lms.append(l * (b - a))
    return E.score(np.concatenate(parts), sum(lms) / E.N)
if __name__ == "__main__":
    with Pool(2) as p: R = p.map(pjob, range(120))
    pr = np.array([r[0] for r in R]); lm = np.array([r[1] for r in R])
    print(f"null P-modela (n=120): prosti {pr.mean():.3f}±{pr.std():.3f} max {pr.max():.3f}; LM {lm.mean():.3f}±{lm.std():.3f} max {lm.max():.3f}")
    res = json.load(open("e48_results.json")); P = [x for x in res if x[4] == "P"]
    for x in sorted(P, key=lambda x: -x[1])[:3]: print(f"  stvarni P: LM {x[1]:.3f} z={(x[1]-lm.mean())/lm.std():.2f}  prosti {x[0]:.3f} z={(x[0]-pr.mean())/pr.std():.2f}  {x[2][:35]} {x[3]} {x[6]:+d}")
    print(f"  max stvarni P prosti z={(max(x[0] for x in P)-pr.mean())/pr.std():.2f}; broj P testova {len(P)}")
    # sken P: null za stranice 35 i 48 s tokovima duljine ~991
    S = streams()
    for page, name in ((35, "payload 2014-01-liber-primus-hash-block-outguess-01.bin"), (48, "payload 2014-01-liber-primus-hash-block.bin")):
        nwin = min(10, (BND[page+1] - BND[page]) // 30 - 1); rng = np.random.default_rng(page)
        nul = [scan(E.C, rng.integers(0, 29, 991), s, nwin=nwin, start=BND[page])[0] for s in (-1, 1) for _ in range(100)]
        obs = [scan(E.C, mapped(S[name], mp), s, nwin=nwin, start=BND[page])[0] for mp in ("mod", "rej") for s in (-1, 1)]
        print(f"  sken P str. {page}: stvarno max {max(obs):.1f}; null 200: mean {np.mean(nul):.1f} sd {np.std(nul):.1f} max {max(nul):.1f}; empirijski p = {np.mean(np.array(nul) >= max(obs)):.3f}")
    # pozitivna kontrola za nwin=10 na stranici 35
    PT = np.array([IDX[c] for c in open("/home/claude/ext/relikd_LiberPrayground/pages/solved_0_loss_of_divinity.txt", encoding="utf-8").read() if c in IDX])
    k = mapped(S["PGP potpisi 2012–2015 (spojeni)"], "mod"); Cc = E.C.copy(); a = BND[35]
    Cc[a:a + 320] = encrypt_retry(PT[:320], k[5000:], -1, rng=np.random.default_rng(1))
    print("  pozitivna kontrola nwin=10:", scan(Cc, k, -1, nwin=10, start=a)[0], "vs isti tok na pravom C:", scan(E.C, k, -1, nwin=10, start=a)[0])
