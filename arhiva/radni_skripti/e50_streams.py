import numpy as np, sys
from PIL import Image
sys.path.insert(0, "/home/claude/out"); import cicada_istrazivanje as M
M.EXT = "/home/claude/ext"
IMG = "/home/claude/ext3/cij/2014/Liber Primus/liber primus images full/"
def b5(bits):
    v = bits[:len(bits) // 5 * 5].reshape(-1, 5) @ (1 << np.arange(4, -1, -1)); return v[v < 29].astype(np.int64)
def pix_streams(n):
    im = np.asarray(Image.open(f"{IMG}{n:02d}.jpg").convert("RGB")); g = np.asarray(Image.open(f"{IMG}{n:02d}.jpg").convert("L"))
    rgb = im.reshape(-1)
    return {"RGB mod29": (rgb % 29).astype(np.int64), "RGB rej": (rgb[rgb < 232] % 29).astype(np.int64), "siva mod29": (g.reshape(-1) % 29).astype(np.int64),
            "RGB LSB b5": b5(rgb & 1), "siva LSB b5": b5(g.reshape(-1) & 1), "R LSB b5": b5(im[..., 0].reshape(-1) & 1), "RGB bit1 b5": b5((rgb >> 1) & 1)}
eng = np.array([x for w in M.corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
pD = np.bincount((eng[1:] - eng[:-1]) % 29, minlength=29) / (len(eng) - 1); conv = lambda x, y: sum(x[i] * np.roll(y, i) for i in range(29))
segs = M.segments()[:55]; C = np.array([x for s in segs for x in M.runes(s)]); N = len(C); BND = np.cumsum([0] + [len(M.runes(s)) for s in segs])
def filt(k):
    q = conv(pE, np.bincount(k, minlength=29) / len(k)); xu = 28 + N * 29 * ((q - 1/29) ** 2).sum()
    qd = conv(pD, np.bincount((k[1:] - k[:-1]) % 29, minlength=29) / (len(k) - 1))[1:]; qd /= qd.sum(); return xu, 27 + (N - 141) * 28 * ((qd - 1/28) ** 2).sum()
if __name__ == "__main__":
    for n in (0, 20, 32, 50, 74):
        for nm, k in pix_streams(n).items(): print(n, f"{nm:12s} L={len(k):9d} unigram {filt(k)[0]:9.1f} Δ {filt(k)[1]:8.1f}")
