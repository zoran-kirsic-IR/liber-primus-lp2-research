"""E49: svi artefakti 2012–2017 iz cijhho123/cicada3301 (sparse) + Dukotah tokovi; iscrpni sken s proširenim DP (d ∈ −1…3)."""
import numpy as np, os, glob, json, sys, time
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as M
M.EXT = "/home/claude/ext"
from e49_scan import scan2
CIJ = "/home/claude/ext3/cij"
eng = np.array([x for w in M.corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
pD = np.bincount((eng[1:] - eng[:-1]) % 29, minlength=29) / (len(eng) - 1)
segs = M.segments()[:55]; C = np.array([x for s in segs for x in M.runes(s)]); N = len(C)
conv = lambda x, y: sum(x[i] * np.roll(y, i) for i in range(29))
def filt(k):
    q = conv(pE, np.bincount(k, minlength=29) / len(k)); xu = 28 + N * 29 * ((q - 1/29) ** 2).sum()
    qd = conv(pD, np.bincount((k[1:] - k[:-1]) % 29, minlength=29) / (len(k) - 1))[1:]; qd /= qd.sum(); return xu, 27 + (N - 141) * 28 * ((qd - 1/28) ** 2).sum()
SKIP = (".docx", ".pdf", ".md", ".srt", ".xlsx", ".py", ".txt")
files = []
for d in ["2012", "2013", "2014/additional images", "2015", "2016", "2017", "EXTRA WIKI PAGES"]:
    for f in glob.glob(os.path.join(CIJ, d, "**", "*"), recursive=True):
        if os.path.isfile(f) and not f.lower().endswith(SKIP) and "MTS" not in f and not f.endswith(".mp4") and os.path.getsize(f) >= 1500: files.append(f)
for f in glob.glob(os.path.join(CIJ, "2012", "**", "*.txt"), recursive=True) + glob.glob(os.path.join(CIJ, "2013", "**", "*.txt"), recursive=True): files.append(f)
files = sorted(set(files)); print("datoteka:", len(files), f"{sum(os.path.getsize(f) for f in files)/1e6:.1f} MB", flush=True)
S = {os.path.relpath(f, CIJ): open(f, "rb").read() for f in files}
class A_: img = None; full = False
for k_, v in M._e48_streams(A_()).items():
    if not k_.startswith("LP slika"): S["[Dukotah] " + k_] = v
# kalibracija nule: max rezultat slučajnog toka u ovisnosti o duljini
rng = np.random.default_rng(49); cal = {}
for L in (2000, 10000, 50000, 250000, 1000000, 4000000):
    for sg in (-1, 1): cal[(L, sg)] = [scan2(C, rng.integers(0, 29, L), sg, LP)[0] for _ in range(6 if L < 1e6 else 3)]
xs = np.log([L for L, sg in cal for _ in cal[(L, sg)]]); ys = np.concatenate([cal[k] for k in cal])
b, a = np.polyfit(xs, ys, 1); res = ys - (a + b * xs); sd = res.std()
print(f"null max ≈ {a:.1f} + {b:.2f}·ln L; ostatak sd {sd:.1f}", flush=True)
out = []; t0 = time.time()
for nm, raw in S.items():
    for mp in ("mod", "rej", "b5"):
        k = M._e48_map(raw, mp)
        if len(k) < 1500: continue
        xu, xd = filt(k); ok = xu < 45 and xd < 60
        if not ok: out.append((nm, mp, len(k), xu, xd, None, None)); continue
        for sg in (-1, 1):
            s, o = scan2(C, k, sg, LP); z = (s - (a + b * np.log(len(k)))) / sd; out.append((nm, mp, len(k), xu, xd, sg, float(z)))
print(f"sken gotov za {time.time()-t0:.0f} s", flush=True)
json.dump({"cal": [a, b, sd], "out": out}, open("e49_results.json", "w"), ensure_ascii=False)
sc = [r for r in out if r[6] is not None]; rej = [r for r in out if r[6] is None]
print(f"tokova (datoteka×preslikavanje): {len(out)}; prošlo filtar {len(set((r[0], r[1]) for r in sc))}, odbijeno {len(rej)}; skenova {len(sc)}")
for r in sorted(sc, key=lambda r: -r[6])[:8]: print(f"   z {r[6]:+5.2f}  {r[0][:60]} {r[1]} {r[5]:+d} (L={r[2]})")
zs = np.array([r[6] for r in sc]); print(f"z: max {zs.max():.2f}, sredina {zs.mean():.2f}, sd {zs.std():.2f}; očekivani max N(0,1) za {len(zs)} ≈ {np.sqrt(2*np.log(len(zs))):.2f}")
