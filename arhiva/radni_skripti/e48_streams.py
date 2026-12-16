"""E48: ključni tokovi iz Cicadinih artefakata 2012–2017 (Dukotah korpus A + originalne LP slike).
Preslikavanja bajta: 'mod' (b mod 29), 'rej' (odbaci b ≥ 232). Analitički E33/E23b filtar: očekivani χ² učestalosti runa i Δ za
engleski otvoreni tekst + taj ključ (konvolucija). Prolaze tokovi spojivi s LP2 (unigram 26,4; Δ 41,4)."""
import numpy as np, glob, os, re, base64, json
from lagdiff import load_corpus
A = "/home/claude/ext/Dukotah_cicada3301/corpus/A-primary-artifacts"
IMG = "/home/claude/ext3/cij/2014/Liber Primus/liber primus images full"
def pgp_sigs(path):
    t = open(path, errors="ignore").read(); out = []
    for blk in re.findall(r"-----BEGIN PGP SIGNATURE-----(.*?)-----END PGP SIGNATURE-----", t, re.S):
        body = "".join(l for l in blk.strip().splitlines() if l and ":" not in l and not l.startswith("="))
        try: raw = base64.b64decode(body)
        except Exception: continue
        # izvuci zadnji MPI (RSA potpis) — zadnjih ~512 B paketa
        out.append(raw[-512:] if len(raw) > 520 else raw)
    return out
def streams():
    S = {}
    b = open(f"{A}/2014/signed_interconnectedness_decoded.bin", "rb").read(); S["MP3 Interconnectedness"] = b
    i = b.find(b"\xff\xfb"); S["MP3 od prvog okvira"] = b[i:]
    for f in sorted(glob.glob(f"{A}/signed-payloads/*.bin")): S["payload " + os.path.basename(f)] = open(f, "rb").read()
    for f in sorted(glob.glob(f"{A}/2016-2017/*.gif") + glob.glob(f"{A}/2017-*/*.gif")): S["GIF " + os.path.basename(f)] = open(f, "rb").read()
    sig_all = b""
    for f in sorted(glob.glob(f"{A}/ibotpeaches/messages/*/*.asc") + glob.glob(f"{A}/ibotpeaches/messages/*/*/*.asc")):
        for s in pgp_sigs(f): sig_all += s
    S["PGP potpisi 2012–2015 (spojeni)"] = sig_all
    for f in sorted(glob.glob(IMG + "/*.jpg")):
        b = open(f, "rb").read(); j = b.find(b"\xff\xda"); L = int.from_bytes(b[j+2:j+4], "big")
        S[f"LP slika {os.path.basename(f)}"] = b[j + 2 + L: b.rfind(b"\xff\xd9")]
    pr = "/home/claude/ext/Dukotah_cicada3301/liber-primus/analysis/round18/L5-payload/payload_resolved.bin"
    S["2048-bitni podaci (E35)"] = open(pr, "rb").read()
    return S
def mapped(b, mp):
    a = np.frombuffer(b, dtype=np.uint8).astype(int); return a % 29 if mp == "mod" else a[a < 232] % 29
eng = np.array([x for w in load_corpus(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng)
pdP = np.bincount((eng[1:] - eng[:-1]) % 29, minlength=29) / (len(eng) - 1)
def conv(a, b): return sum(a[i] * np.roll(b, i) for i in range(29))
def filt(k, N=12956):
    pk = np.bincount(k, minlength=29) / len(k); q = conv(pE, pk); xu = 28 + N * 29 * ((q - 1/29) ** 2).sum()
    dk = np.bincount((k[1:] - k[:-1]) % 29, minlength=29) / (len(k) - 1); qd = conv(pdP, dk)[1:]; qd /= qd.sum(); xd = 27 + 12815 * 28 * ((qd - 1/28) ** 2).sum()
    return xu, xd
if __name__ == "__main__":
    S = streams(); keep = []
    print(f"{'izvor':44s} {'bajtova':>9s} {'map':>4s} {'unigram':>8s} {'Δ':>6s}")
    for name, b in S.items():
        for mp in ("mod", "rej"):
            k = mapped(b, mp); xu, xd = filt(k); ok = xu < 45 and xd < 60
            if not name.startswith("LP slika") or not ok: print(f"{name[:44]:44s} {len(b):9d} {mp:>4s} {xu:8.1f} {xd:6.1f} {'✔' if ok else '✘'}")
            if ok: keep.append((name, mp))
    lp = [k for k in keep if k[0].startswith("LP slika")]
    print(f"LP slike koje prolaze filtar: {len(lp)//1} od {2*75} (ime, preslikavanje)")
    json.dump(keep, open("e48_keep.json", "w"), ensure_ascii=False)
    print("ukupno tokova za dekodiranje:", len(keep))
