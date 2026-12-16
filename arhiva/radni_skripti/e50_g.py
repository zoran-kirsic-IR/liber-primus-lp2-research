import numpy as np, json, os, sys
from e50_streams import pix_streams, M, LP, C
cal = json.load(open("e49_results.json"))["cal"]; a, b, sd = cal
L1 = json.load(open("e50_local.json")); L2 = json.load(open("e50_local2.json"))
ok = [k for d in (L1, L2) for k, v in d.items() if v and v[0] < 45 and v[1] < 60]
class A_: img = None; full = False
S = M._e48_streams(A_()); CIJ = "/home/claude/ext3/cij"; PIX = {}
def stream(key):
    if key.startswith("[E48] "): nm, mp = key[6:].rsplit(" ", 1); return M._e48_map(S[nm], mp)
    if key.startswith("slika "):
        n = int(key[6:8]); nm = key[9:]
        if n not in PIX: PIX.clear(); PIX[n] = pix_streams(n)
        return PIX[n][nm]
    nm, mp = key.rsplit(" ", 1); return M._e48_map(open(os.path.join(CIJ, nm), "rb").read(), mp)
Z = []
for key in sorted(ok):
    k = stream(key)
    for sg in (-1, 1): s, o = M._e48_scan(C, k, sg, LP, back=True); Z.append(((s - (a + b * np.log(len(k)))) / sd, key, sg, len(k)))
json.dump(Z, open("e50_g.json", "w"), ensure_ascii=False)
Z.sort(reverse=True); zs = np.array([z[0] for z in Z])
print(f"lokalno ravnih tokova {len(ok)}, skenova {len(Z)}; z sredina {zs.mean():+.2f} sd {zs.std():.2f} max {zs.max():.2f} (očekivani ≈ {np.sqrt(2*np.log(len(Z))):.2f})")
for z in Z[:6]: print(f"   z {z[0]:+5.2f} {z[1][:64]} {z[2]:+d} L={z[3]}")
