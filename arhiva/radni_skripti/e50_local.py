"""Lokalni filtar: postoji li ijedan prozor od 13.000 runa ključa (korak 1000) koji bi dao LP2-ravan šifrat?"""
import numpy as np, json, os, sys
from e50_streams import pix_streams, M, pE, pD, conv, N
def local_min(k, W=13000, step=1000):
    if len(k) < W: return None
    oh = np.zeros((len(k) + 1, 29)); np.add.at(oh, (np.arange(1, len(k) + 1), k), 1); cu = np.cumsum(oh, 0)
    d = (k[1:] - k[:-1]) % 29; ohd = np.zeros((len(d) + 1, 29)); np.add.at(ohd, (np.arange(1, len(d) + 1), d), 1); cd = np.cumsum(ohd, 0)
    best = (1e9, 1e9, -1)
    for s in range(0, len(k) - W + 1, step):
        pk = (cu[s + W] - cu[s]) / W; q = conv(pE, pk); xu = 28 + N * 29 * ((q - 1/29) ** 2).sum()
        dk = (cd[s + W - 1] - cd[s]) / (W - 1); qd = conv(pD, dk)[1:]; qd /= qd.sum(); xd = 27 + (N - 141) * 28 * ((qd - 1/28) ** 2).sum()
        if xu + xd / 2 < best[0] + best[1] / 2: best = (xu, xd, s)
    return best
if __name__ == "__main__":
    out = {}
    for n in range(75):
        for nm, k in pix_streams(n).items():
            if nm.startswith("RGB mod") or nm.startswith("siva mod"): k = k[:3000000]  # veliki: prvih 3M dovoljno za orijentaciju
            b = local_min(k); out[f"slika {n:02d} {nm}"] = b
    R = json.load(open("e49_results.json"))["out"]; CIJ = "/home/claude/ext3/cij"
    for r in R:
        if r[6] is None and not r[0].startswith("[Dukotah]"):
            k = M._e48_map(open(os.path.join(CIJ, r[0]), "rb").read(), r[1]); out[f"{r[0]} {r[1]}"] = local_min(k)
    json.dump(out, open("e50_local.json", "w"), ensure_ascii=False)
    ok = {k: v for k, v in out.items() if v and v[0] < 45 and v[1] < 60}
    print(f"tokova: {len(out)}; s barem jednim LP2-ravnim prozorom: {len(ok)}")
    for k, v in sorted(ok.items(), key=lambda x: x[1][0])[:30]: print(f"   {k[:70]:70s} unigram {v[0]:5.1f} Δ {v[1]:5.1f} @ {v[2]}")
