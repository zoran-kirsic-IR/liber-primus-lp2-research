"""I1–I3: JPEG struktura (dimenzije, kvantizacijske tablice → procijenjena kvaliteta, uzorkovanje, progresivno, markeri/komentari),
podaci nakon EOI, udio crvenih piksela po stranici. Originali: cijhho123 'liber primus images full' (kombinirano 00–74; LP2 str. n = 17+n)."""
import glob, os, io, struct, numpy as np, hashlib, collections
from PIL import Image
D = "/home/claude/ext3/cij/2014/Liber Primus/liber primus images full"
def markers(b):
    i = 2; out = []; com = []
    while i < len(b) - 1:
        if b[i] != 0xFF: break
        m = b[i+1]
        if m == 0xD9: out.append("EOI"); i += 2; break
        if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7: out.append(f"{m:02X}"); i += 2; continue
        L = struct.unpack(">H", b[i+2:i+4])[0]; seg = b[i+4:i+2+L]
        out.append(f"{m:02X}")
        if m == 0xFE: com.append(seg[:60])
        if m == 0xDA:  # skeniraj do EOI
            j = b.find(b"\xff\xd9", i + 2 + L)
            while j != -1 and j + 2 < len(b) and False: pass
            i = b.rfind(b"\xff\xd9") ; out.append("…SOS-data…"); continue
        i += 2 + L
    return out, com
def qual(img):
    q = img.quantization
    if not q: return None
    t = np.array(q[0], float)
    # IJG procjena kvalitete iz luminancijske tablice (std. tablica Annex K)
    std = np.array([16,11,10,16,24,40,51,61,12,12,14,19,26,58,60,55,14,13,16,24,40,57,69,56,14,17,22,29,51,87,80,62,18,22,37,56,68,109,103,77,24,35,55,64,81,104,113,92,49,64,78,87,103,121,120,101,72,92,95,98,112,100,103,99], float)
    s = np.mean(t / std * 100)
    return round(100 - s / 2 if s <= 100 else 5000 / s), len(q)
rows = []
for f in sorted(glob.glob(D + "/*.jpg")):
    b = open(f, "rb").read(); im = Image.open(io.BytesIO(b)); n = int(os.path.basename(f)[:2])
    eoi = b.rfind(b"\xff\xd9"); trail = len(b) - eoi - 2
    mk, com = markers(b); q = qual(im)
    sub = im.layer if hasattr(im, "layer") else None
    prog = "progressive" in im.info or im.info.get("progression", 0)
    a = np.asarray(im.convert("RGB").resize((im.width // 4, im.height // 4)), dtype=int)
    red = np.mean((a[..., 0] > 140) & (a[..., 0] - a[..., 1] > 60) & (a[..., 0] - a[..., 2] > 60))
    rows.append((n, im.size, q, len(b), trail, bool(prog), tuple(sorted(set(mk) - {"…SOS-data…"})), com, red, im.info.get("dpi"), tuple(x[1] for x in (im.layer or []))))
qs = collections.Counter(r[2] for r in rows); dims = collections.Counter(r[1] for r in rows); mks = collections.Counter(r[6] for r in rows)
print("procijenjena kvaliteta (IJG) / broj tablica:", dict(qs)); print("dimenzije:", dict(dims)); print("skupovi markera:", {k: v for k, v in mks.items()})
print("DPI:", collections.Counter(str(r[9]) for r in rows)); print("uzorkovanje:", collections.Counter(r[10] for r in rows))
print("komentari:", [(r[0], r[7]) for r in rows if r[7]][:5]); print("podaci nakon EOI:", [(r[0], r[4]) for r in rows if r[4] > 0])
print("progresivni:", [r[0] for r in rows if r[5]])
print("crveni pikseli (udio) > 0,1 %:", [(r[0], round(r[8]*100, 2)) for r in rows if r[8] > 0.001])
for r in rows:
    if r[2] != qs.most_common(1)[0][0] or r[1] != dims.most_common(1)[0][0]: print("  odstupa:", r[0], r[1], r[2], r[3])
