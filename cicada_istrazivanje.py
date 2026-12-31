#!/usr/bin/env python3
"""
CICADA 3301 / LIBER PRIMUS — istraživački ciklusi 1–36 (2026-12-04 … 2026-12-23), jedna reproducibilna datoteka.
Zapis rezultata: research_ledger.md (§0–§87+). Pravila rada za Claude Code: CLAUDE.md.

Pripremi izvore (javni GitHub repozitoriji, samo čitanje):  python priprema_podataka.py
  → podaci/ext/{krisyotam_cicada3301, scream314_cicada3301, relikd_LiberPrayground, Dukotah_cicada3301}
  → podaci/ext3/cij (cijhho123/cicada3301, sparse: originalne LP slike + artefakti 2012–2017)
  pip install -r requirements.txt   (numpy sympy scipy statsmodels whirlpool pillow)

Pokretanje:  python cicada_istrazivanje.py --ext podaci/ext {all|data|known|stats|e8|…|e47|e48|e49|e50} [--reps N] [--full] [--img MAPA]
  (Windows: postavi PYTHONUTF8=1 ili pokreni s  python -X utf8 …)

  data  : učitavanje LP2 transkripcije, provjera SHA-256 (023312066d...1585)
  known : neovisna reprodukcija poznatih rješenja (DIVINITY, FIRFUMFERENFE, φ(p) AN END, PARABLE, Atbash/shift)
  stats : 86 duplikata, Δ-histogram, chi², lag-k unutar riječi, T7 (+ permutacijski p)
  e8    : test hipoteze H8 — per-word periodički ključ (lag-5 signal) s pozitivnom kontrolom
  e9    : anatomija — jesu li gematrijski zbrojevi rečenica u riješenom tekstu prosti češće od slučaja
  e10   : dosljednost pravopisa digrafskih runa u riješenom tekstu
  e11   : 'prime-sentence' validator: kalibracija + screen ključnih obitelji na LP2 0–54
  e13   : F-svjestan prime-sentence test (F-odluke engleskim beamom, kriterij = prosti zbrojevi rečenica); --full = cijeli screen (~12 min, 2 jezgre)
  e14   : modeli za lag-5/T7: per-word bijekcija, M0 (iid + redraw dvojki), running key
  e15   : raspodjela duljina riječi LP2 vs registri; modeli DROP/MERGE2/MERGEANY
  e17   : hipoteza redoslijeda čitanja / navigacije: IoC, dvojke preko granica redaka i stranica, IoC screen, ključ s gematrijskim pokazivačem
  e18   : dinamički izbor operacije: fallback-otisak u Δ, screen (V/B/AV × selektori), robusnost dekodera, dvojke po runi
  e19   : struktura 86 preživjelih dvojki: robusnost T7, periodičnost, grupiranje, 'pustinja', homogenost po sekcijama
  e20   : 'pustinja' (seg 4–8, 11–18) i stranice s crvenim inicijalom naspram ostatka (blok-permutacija)
  e16   : MERGE2 potpis na položaju 2 u riječima duljine 5–9
  e21   : novi izvori ključa (LP1 running key, kvadrat SOME WISDOM, tablica str. 15, 3301/1033) kroz E13b; --full ≈ 18 min
  e22   : E21 s resetom ključa po stranici / po $-sekciji i poravnanje LP1 sekcija s LP2 sekcijama; --full ≈ 27 min
  e23   : otisak Δ pod tokovima pₙ / pₙ−1 (s i bez collision-retry pravila) naspram LP2
  e23b  : analitički Δ-filtar za 25 obitelji matematičkih nizova (koje mogu dati ravan Δ kao LP2)
  e24   : E13b screen obitelji koje prolaze Δ-filtar; --full ≈ 8 min
  e25   : ključ iz hash funkcija (31 sjemenka, 6 funkcija, CTR/chain, mod/odbacivanje/heksa) kroz E13b; --full ≈ 5 min
  e26   : učestalost ᚠ (test F-interruptera i množenja), heterogenost ᚠ po sekcijama
  retry : kontrola dekodera koji modelira collision-retry pravilo koje troši ključ
  e27   : generatori slučajnih brojeva (MT19937 numpy/Python, glibc, MSVC, minstd, Java) kroz retry-dekoder
  e28   : Whirlpool i HMAC ključevi kroz retry-dekoder
  e29   : ponovljeni screenovi (hash, matematičke obitelji, LP1 running key) kroz retry-dekoder
  e30   : sekcija 0 (str. 0–2) zasebno: F-interrupteri + collision-retry zajedno, sve obitelji ključeva; --full ≈ 20 min
  e31   : E22 varijante (reset po stranici/sekciji, poravnanje) retry-dekoderom; --full ≈ 20 min
  e32   : test slobode metode 27×27 (str. 0–2): broj engleskih riječi dostupnih bilo kojim čvorom/nizom, stvarna matrica naspram drugih isječaka LP2
  e33   : kakav mora biti ključ: unigram/Δ₁/Δ₂/dvojke pod 19 tipova ključa (engleski tekst + collision-retry) naspram LP2
  e34   : periodički ključ (p ≤ 60) uz collision-retry: test oblika globalnih razlika na lagu p + pozitivne kontrole
  e35   : 2048-bitni podaci (payload_resolved.bin): statistika, cijeli broj, RSA potpis Cicadinim ključem, ključ za LP2
  e36   : test 'DIVINITY → ᛠ' na unaprijed odabranim riječima
  e37   : odstupanje Δ₁ po sekcijama i u relikd transkripciji
  e38   : lag-3 anomalija: polovice, parnost, unutar/preko riječi, može li je dati retry/redraw mehanizam, autokey otisci
  img   : originalne slike: hashevi, JPEG struktura (kvaliteta, tablice, boja/sivo), podaci nakon EOI, crvena tinta
  e40   : statistika runa po grupama iz metapodataka slika (boja/sivo; serija LP2 0–15 / 16–55)
  e41   : 'preuniformnost' raspodjele runa po stranicama naspram null modela
  e42   : linearne rekurencije 2. reda (lagged Fibonacci) kao ključ: IoC kombinacije C_i − a·C_{i−j} − b·C_{i−k}, j<k≤40, uz kontrole s retry
  e43   : neovisna provjera transkripcije iz slika (segmentacija runa + klasifikator naučen na drugim stranicama)
  e44   : crveni naslovi: čitanje crvenih runa iz slike, lociranje u transkripciji, naslovi kao zasebni kratki tekstovi
  e45   : tipografija/raspored po stranicama (visina/širina runa, razmak redaka, rubovi) po serijama izrade
  e46   : modeli za lag-3 anomaliju (autokey, ponavljanje/negacija ključa na lagu 3…)
  e47   : lagged-Fibonacci ključ j<k≤100 testom omjera vjerodostojnosti (--full: 100 lagova, inače 30)
  e12   : karakterizacija lag-5 viška (unutar/preko riječi, duljina, pozicija, lag-k autokey IoC)
  e48   : Cicadini artefakti (Dukotah korpus) kao ključni tok: analitički filtar, iscrpni sken svih pomaka, stranica↔slika, payloadi; --full + beam
  e49   : svi artefakti 2012–2017 (cij) + prošireni DP (ključ smije stati); --full = svaka stranica za 5 velikih izvora (≈ 45 min)
  e50   : pikseli LP slika, lokalni filtar (13.000 runa), sken 328 lokalno ravnih tokova, krivulja snage; --full = sve stranice neovisno (≈ 2 h)
  e51   : Viterbi po runi (točno retry pravilo) + runski kvadrigram u skenu po stranicama: krivulja snage, payloadi po stranicama (≈ 10 min, 4 jezgre); --full = 478 tokova × 55 str. + vlastite slike (≈ 2–4 h)
  e52   : E51 sken po stranicama za 328 lokalno ravnih tokova iz E50(3): kontrola na stvarnom toku + pikselni tokovi (≈ 35 min); --full = svih 328 (≈ 4–5 h)
  e53   : Viterbi s LP1 F-interrupterima: krivulja snage, payloadi × 55 str., sekcija 0 × 478 ravnih tokova (≈ 30 min); --full = 478 × 55 str. (≈ 3 h)
  e54   : snaga E51 skena pod Dukotahovom konstrukcijom V-DELETE (+ prijelaz „brisanje”); granica KEYSKIP (≈ 10 min)
  e55   : preregistrirani sken afinih pravila c[i+k] ≡ a·c[i] + b unutar riječi (lag 1–12) s nulom, polovicama i kontrolom (≈ 2 min; --reps 10000)
  e56   : kombinirani Viterbi (retry + F-interrupteri + V-DELETE brisanje): kontrole, payloadi, sekcija 0 (≈ 40 min); --full = 478 tokova × 55 str. (≈ 4–5 h)
  e58   : Cicada OS DATA/560.13 (118,8 MB, podaci/dl560/) kao ključ: filtar, kontrola, provjera max-stabilnosti nule, model G (str. 0–2) (≈ 30 min); --full = svaka stranica (≈ 7 h)
  e59   : E57 × 560.13: kompozicije (Atbash, Beaufort, Atbash+3, ključ unatrag, NOT) s ključem 560.13 na prvih 64 rune svake stranice: kontrole, max-stabilnost (≈ 30 min); --full = nula po kompoziciji + 1430 skenova (≈ 12 h)
  e60   : kovarijacija lag-3/5/6 unutar riječi (zajednički mehanizam?): po stranicama i po riječima, nula slučajnog teksta + permutacija, kontrole (≈ 5 min); --full = 5000 nula
  e61   : E57 kompozicije × lokalno ravni tokovi E50(3): kontrole na stvarnom nestacionarnom toku, 21 pikselni tok LP slika × 55 str.; --full = svih 328 tokova (kontrolne točke)
  e62   : V-SILENT (ključ mod 36, tihi simboli) × izvori, model S na prvih 64 rune: kontrole, max-stabilnost, nula, payloadi (≈ 35 min); --full = 87 globalno ravnih izvora (≈ 14 h)
  e63   : V-SILENT × stranica ↔ vlastita LP slika (≈ 30 min); --full = + 560.13 (m36/r36 ±, 220 skenova od 10⁸, kontrole od pomaka 12821; ≈ 52 h)
  e64   : V-SILENT × bajtovi svih 75 LP slika × 55 str. (300 skenova, kontrole i kandidati kao E62; ≈ 20 h, kontrolne točke)
  e65   : V-NULL i V-BACK (Dukotah C9): krivulja snage E65/E51, nula, payloadi (≈ 30 min); --full = + 478 globalno ravnih tokova
  e66   : tekući ključ pod KEYSKIP — simulacija χ² i analitička granica IoC ključa neovisna o dekoderu (< 1 min)
  e67   : V-SILENT × 21 pikselni tok LP slika (E50(3)) × 55 str. (kontrolne točke e67; ≈ 3 h)
  e68   : tekući ključ na drugim jezicima (UDHR, latinica): očekivani χ² za sve parove jezika + KEYSKIP simulacija (< 2 min)
  e69   : provjera C jezgri (E62, E51/E56, E65) naspram numpy inačica: jednakost ocjena i ubrzanje (< 1 min; BEZ_C=1 isključuje C)
  e70   : snaga E51 i višejezičnog kvadrigrama za otvoreni tekst na 29 jezika (UDHR, KEYSKIP; ≈ 5–10 min)
  e71   : kao e70 za E56 (V-DELETE), E65 (V-BACK) i E62 (V-SILENT) (≈ 5–15 min)
  e72   : višejezični kvadrigram (leave-one-out) za E56 i E62 na 29 jezika (≈ 15–30 min)
  e73   : kalibrirana nula za V-SILENT kandidata s neravnomjernim (pikselnim) ključem: isti ključ na 200 slučajnih šifrata (≈ 10 min)
  e74   : V-BACK × 560.13 po stranicama (kontrole, max-stabilnost; --full: 330 testova, ≈ 5 h u C-u). E51_LM=multi: višejezični LM za E51-obitelj (npr. e56)
  e75   : V-DELETE (E56) × 560.13 po stranicama (kontrole, max-stabilnost; --full: 330 testova, ≈ 7–8 h u C-u)
  e76   : V-BACK × 328 lokalno ravnih tokova (kontrole; --full: sken, nula E65 V-BACK s CK_SUFIKS=_g5)
  e77   : V-SILENT × bajtovi lokalno ravnih tokova (kontrole; --full: sken; za §123 E62_LM=multi E62_N=120 CK_SUFIKS=_m120)
  e78   : V-TWOLAYER — test snage (Viterbi nad poravnanjem × pomakom)
  e79   : V-TWOLAYER × payloadi (990 testova, cijele stranice; ≈ 30 min)
  e80   : provjera C jezgre V-TWOLAYER naspram numpy i brzina (≈ 2 min)
  e81   : V-TWOLAYER × vlastite LP slike (330) i 21 pikselni tok (2.310), cijele stranice (kontrola; --full ≈ 4–5 h)
  e82   : veliki V-TWOLAYER skenovi: E82_SET=src (87 izvora) | lp (75 LP slika) | 560 (560.13); --full (≈ 15 h / 22 h / 2,5 dana); E82_MP=b5 (zadano mod,rej)
  e83   : dodatna provjera najboljeg kandidata E82 (§132): A stranica × svi ključevi, B ključ × sve stranice, C (--full) nula istog ključa
  e84   : snaga V-TWOLAYER (E78) za 29 jezika (UDHR), 120 / 262 rune, engleski i višejezični LM (≈ 1,5 h)
  e85   : V-TWOLAYER × lokalno ravni tokovi E50(3) bez LP slika mod/rej (kontrole; --full: sken + nula istog ključa za 5 najboljih, ≈ 2–3 dana)
  e86   : dodatna provjera kandidata E82 560 (str. 44 rej −1): put V-TWOLAYER (_e78_path; --full: nule 2·10⁶/2·10⁷, položaj i tekst, ≈ 3 h)
  e87   : kontrole UDHR na 29 jezika u punom 560.13 (KEYSKIP, V-BACK, V-SILENT; p preko L × N iz 24 nule; --full: 29 jezika × n 120/160/200/262, §136)
  pregled: dokument LIBER_PRIMUS_PREGLED.md — sve riješene stranice (rune, metoda, ključ, otvoreni tekst izračunat ovdje) i 55 neriješenih (rune, izravna latinica)
  e88   : Runda 55 (Dukotah C31): mreža dvostupanjskih postupaka bez parametra — D, unigram χ², profil razlika naspram LP2; kontrola lažni LP2 (§139; --full R = 200)
  e89   : hash s AN END: SHA-512 / SHA3-512 / BLAKE2b lokalnog korpusa i tekstnih prikaza LP-a; BTC/ETH adrese polovica hasha (bez provjere na lancu) (§139)
  e90   : C26 (Dukotah) Faza 1: generator knjiga s ponovljenim ključem, kalibracija, LLR po runi (zajednički n-gram, pravi/nepoznat hod), potrebni L (§141; --full 120 knjiga, red 4)
  e93   : Runda 57 (Dukotah C33): riječno indeksirani retci (U2b, U3 ρ1, WORDNET, FREQRANK, SENSE, R47-L2) pod izmiješanim duljinama riječi (b′); dekoder segmentacije + keyskip (C jezgra), Faza 0, kontrole, nula blok-maksimuma, sken (§143; --full)
  e94   : Runda 57 Faza 2: G3 (cw/dw, A1/A2; str. 0–5, CS/CE) i R14 W1–W4 (55 str.) pod b′; DP (riječ, položaj u riječi, pomak), C jezgra, Faza 0, kontrole, nula slučajnih funkcija g, sken (§145; --full)
  e95   : Runda 57 Faza 3: R44 7-gram — vjerojatnost istog tiskanog uzorka razmaka na oba mjesta pod b′ (Monte Carlo 10⁶ miješanja; §143)
  e57   : kompozicije šifre (Atbash, Beaufort, Atbash+3, NOT bajtova, ključ unatrag) kao sken preoblikovanog šifrata: kontrola, payloadi; --full = 478 tokova × 55 str. × kompozicije
"""
import argparse, glob, hashlib, math, os, re, sys
import numpy as np
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

ALPHA = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
LAT = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
PRIMES = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
IDX = {r: i for i, r in enumerate(ALPHA)}
EXT = "ext"
P = lambda *a: os.path.join(EXT, *a)

# ---------------------------------------------------------------- podaci
def segments():
    """LP2 transkripcija (krisyotam runes-text.txt, git blob 43bfeb6b): '%' = granica stranice.
    Segment 0-49 = stranica 0-49, 50-54 = 51-55, 55 = AN END (56), 56 = PARABLE (57)."""
    t = open(P("krisyotam_cicada3301", "liber-primus", "runes-text.txt"), encoding="utf-8").read()
    return [[IDX[c] if c in IDX else c for c in s if c != "\n"] for s in t.split("%")]

def runes(seg): return [x for x in seg if isinstance(x, int)]

def words(seg):
    """Riječ = niz runa između ne-runskih znakova; '/' (prijelom retka) ne prekida riječ."""
    out, cur = [], []
    for x in seg:
        if isinstance(x, int): cur.append(x)
        elif x != "/" and cur: out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def cmd_data(_):
    S = segments(); U = [i for s in S[:55] for i in runes(s)]
    h = hashlib.sha256(",".join(map(str, U)).encode()).hexdigest()
    print(f"segmenata={len(S)}  neriješenih runa={len(U)}  sha256={h}")
    print("  OK (podudara se s Dukotah PROBLEM.json)" if h.startswith("023312066df4") else "  NEPODUDARANJE!")

# ---------------------------------------------------------------- jezični model
_QL = None
def qmodel():
    global _QL
    if _QL is None:
        qg = {}
        for line in open(P("Dukotah_cicada3301", "liber-primus", "data", "english_quadgrams.txt"), encoding="utf-8"):
            q, c = line.split(); qg[q] = int(c)
        tot = sum(qg.values())
        _QL = ({q: math.log10(c / tot) for q, c in qg.items()}, math.log10(0.01 / tot))
    return _QL

def score(txt):
    QL, FL = qmodel(); t = re.sub("[^A-Z]", "", txt)
    return sum(QL.get(t[i:i+4], FL) for i in range(len(t) - 3)) / max(1, len(t) - 3)

def beam_F(c, keyfn, sign=-1, width=64):
    """Vigenère-tip dešifriranje s nepoznatim F-interrupterima: za svaki ciphertext ᚠ beam bira
    'interrupter' (izlaz F, ključ ne napreduje) ili 'običan znak'. P = C + sign*K (mod 29)."""
    QL, FL = qmodel(); beams = [(0.0, (), 0, "")]
    for i, x in enumerate(c):
        nb = []
        for sc, sk, j, t in beams:
            opts = [((x + sign * keyfn(j)) % 29, j + 1, sk)]
            if x == 0: opts.append((0, j, sk + (i,)))
            for p, j2, sk2 in opts:
                t2 = t + LAT[p]; s2 = sc
                for k in range(max(3, len(t)), len(t2)): s2 += QL.get(t2[k-3:k+1], FL)
                nb.append((s2, sk2, j2, t2))
        beams = sorted(nb, key=lambda b: b[0], reverse=True)[:width]
    return beams[0][1], beams[0][3]

def lp1_pages():
    pages, cur, name, inr = {}, [], None, False
    for line in open(P("scream314_cicada3301", "liber_primus.md"), encoding="utf-8"):
        if line.startswith("# LP2"): break
        if line.startswith("## "):
            if name and cur: pages[name] = cur
            name, cur, inr = line[3:].strip(), [], False
        elif line.strip() == "Runes:": inr = True
        elif inr and line.startswith("    "): cur += [IDX[c] for c in line if c in IDX]
        elif inr and line.strip(): inr = False
    if name and cur: pages[name] = cur
    return pages

def word_to_key(w):
    w = w.replace("V", "U"); k = []
    while w:
        for L in sorted(LAT, key=len, reverse=True):
            if w.startswith(L): k.append(LAT.index(L)); w = w[len(L):]; break
        else: raise ValueError(w)
    return k

def cmd_known(_):
    Pg = lp1_pages()
    print("Jednostavne transformacije (najbolji atbash/shift po quadgram scoreu):")
    for name in ("05.jpg", "06.jpg", "09.jpg", "10.jpg - index.1.jpg", "13.jpg - index.4.jpg", "16.jpg - 229.jpg"):
        c = Pg[name]; best = max(((score("".join(LAT[((28 - x if a else x) - s) % 29] for x in c)), a, s)
                                  for a in (0, 1) for s in range(29)))
        t = "".join(LAT[((28 - x if best[1] else x) - best[2]) % 29] for x in c)
        print(f"  {name:22s} atbash={best[1]} shift={best[2]:2d} score={best[0]:.2f}  {t[:50]}")
    print("Vigenère s F-interrupter beam searchom (P = C - K):")
    for name, w in (("03.jpg", "DIVINITY"), ("14.jpg - 107.jpg", "FIRFUMFERENFE")):
        k = word_to_key(w); sk, t = beam_F(Pg[name], lambda j: k[j % len(k)])
        print(f"  {w:14s} key={k} skips={sorted(sk)} score={score(t):.2f}\n     {t[:90]}")
    S = segments(); pr, p = [], 2
    while len(pr) < 200:
        if all(p % d for d in range(2, int(p**.5) + 1)): pr.append(p)
        p += 1
    sk, t = beam_F(runes(S[55]), lambda j: (pr[j] - 1) % 29)
    print(f"  LP2 56 φ(p)=p-1  skips={sorted(sk)} score={score(t):.2f}\n     {t}")
    print(f"  LP2 57 direktno: {''.join(LAT[x] for x in runes(S[56]))[:80]}")

# ---------------------------------------------------------------- statistika
def cmd_stats(a):
    S = segments()[:55]; pages = [runes(s) for s in S]
    tr = sum(len(p) - 1 for p in pages); db = sum(x == y for p in pages for x, y in zip(p, p[1:]))
    print(f"duplikati unutar stranica: {db}/{tr} = {db/tr:.4%} (uniformno 3.448%)")
    d = np.zeros(29, int)
    for p in pages:
        for x, y in zip(p, p[1:]): d[(y - x) % 29] += 1
    nz = d[1:]; e = nz.sum() / 28
    print("Δ:", d.tolist(), f"\nchi² Δ=1..28 = {((nz-e)**2/e).sum():.3f} (df 27)")
    W = [w for s in S for w in words(s)]; print(f"riječi={len(W)}")
    for lag in range(1, 11):
        m = sum(w[i] == w[i+lag] for w in W for i in range(len(w) - lag)); n = sum(max(0, len(w) - lag) for w in W)
        print(f"  lag {lag:2d} unutar riječi: {m:4d}/{n:5d} = {m/n:.4f}")
    st = [x for p in pages for x in p]; pos = [i for i in range(1, len(st)) if st[i] == st[i-1]]
    g = np.diff(pos); r = np.corrcoef(g[:-1], g[1:])[0, 1]
    rng = np.random.default_rng(3301); R = a.reps * 10
    hits = sum(np.corrcoef(h[:-1], h[1:])[0, 1] >= r for h in (rng.permutation(g) for _ in range(R)))
    print(f"T7: r1={r:+.4f} nad {len(g)} razmaka; permutacijski p={(hits+1)/(R+1):.5f}")

# ---------------------------------------------------------------- E8
def corpus_words(n=400000):
    out = []
    for line in open(P("relikd_LiberPrayground", "data", "baseline-rune-words.txt"), encoding="utf-8"):
        w = [IDX[c] for c in line.strip() if c in IDX]
        if w: out.append(w)
        if len(out) >= n: break
    return out

def lag_hist(ws, kmax=10):
    H = np.zeros((kmax + 1, 29))
    for w in ws:
        w = np.asarray(w)
        for k in range(1, min(kmax, len(w) - 1) + 1): np.add.at(H[k], (w[k:] - w[:-k]) % 29, 1)
    return H

def cmd_e8(a):
    """H8: svaka riječ ima vlastiti ključ perioda 5 => D5 unutar riječi ima engleski oblik.
    T_shape = projekcija viška D_k (bez ćelije d=0) na engleski profil razlika. Null: Markov s opaženim Δ1."""
    rng = np.random.default_rng(1033)
    S = segments()[:55]; W = [w for s in S for w in words(s)]; lens = [len(w) for w in W]
    cw = corpus_words(); half = len(cw) // 2
    E = lag_hist(cw[:half]); E /= E.sum(1, keepdims=True).clip(1)
    pool = {}
    for w in cw[half:]: pool.setdefault(len(w), []).append(w)
    def T(H, shape):
        X = (H / H.sum(1, keepdims=True).clip(1) - 1/29) * (E - 1/29)
        return X[:, 1:].sum(1) if shape else X.sum(1)
    Hobs = lag_hist(W); d1 = Hobs[1] / Hobs[1].sum()
    def markov():
        out = []
        for L in lens:
            w = np.empty(L, int); w[0] = rng.integers(29); w[1:] = (w[0] + np.cumsum(rng.choice(29, L-1, p=d1))) % 29
            out.append(w)
        return out
    def plant(f):
        out = []
        for L in lens:
            c0 = pool.get(L) or pool[max(k for k in pool if k <= L)]
            p = np.array(c0[rng.integers(len(c0))])[:L]
            if len(p) < L: p = np.concatenate([p, rng.integers(0, 29, L - len(p))])
            k = np.resize(rng.integers(0, 29, 5), L) if rng.random() < f else rng.integers(0, 29, L)
            c = (p + k) % 29
            for i in range(1, L):
                while c[i] == c[i-1] and rng.random() < 0.813: c[i] = rng.integers(29)
            out.append(c)
        return out
    null = [lag_hist(markov()) for _ in range(a.reps)]
    NF = np.array([T(h, 0) for h in null]); NS = np.array([T(h, 1) for h in null])
    z = lambda t, N: (t - N.mean(0)) / N.std(0)
    zf, zs = z(T(Hobs, 0), NF), z(T(Hobs, 1), NS)
    print("LP2 stvarno, k=1..10  Z_full :", np.round(zf[1:], 2).tolist())
    print("LP2 stvarno, k=1..10  Z_shape:", np.round(zs[1:], 2).tolist())
    for f in (0.0, 0.25, 0.5, 0.67, 1.0):
        res = np.array([(z(T(H, 1), NS)[5], H[5][0]) for H in (lag_hist(plant(f)) for _ in range(40))])
        print(f"  plant f={f:.2f}: D5=0 ≈{res[:,1].mean():5.1f}  Z_shape(k=5)={res[:,0].mean():+.2f}±{res[:,0].std():.2f}")
    print(f"  Opaženo: D5=0 = {int(Hobs[5][0])}, Z_shape(k=5) = {zs[5]:+.2f}")

# ---------------------------------------------------------------- E9
def cmd_e9(a):
    import sympy
    rng = np.random.default_rng(29)
    val = lambda w: sum(PRIMES[i] for i in w)
    def parse(f, seps="⁘⁜"):
        t = open(f, encoding="utf-8").read().replace("\n", ""); out = []
        for s in re.split(f"[{seps}]", t):
            ws = [[IDX[c] for c in w if c in IDX] for w in re.split('[•⁚"\'\\s,.]', s)]; ws = [w for w in ws if w]
            if ws: out.append(ws)
        return out
    files = sorted(glob.glob(P("relikd_LiberPrayground", "pages", "solved_*.txt")))
    secs = {os.path.basename(f)[7:-4]: parse(f) for f in files}
    cw = corpus_words(200000)
    def test(Ss, label):
        obs = np.mean([sympy.isprime(sum(val(w) for w in s)) for s in Ss]); nw = [len(s) for s in Ss]; nl = []
        for _ in range(a.reps):
            h = 0
            for n in nw:
                st = rng.integers(0, len(cw) - n); h += sympy.isprime(sum(val(w) for w in cw[st:st+n]))
            nl.append(h / len(Ss))
        nl = np.array(nl)
        print(f"{label:28s} n={len(Ss):3d} prostih={obs:.3f}  null={nl.mean():.3f}±{nl.std():.3f}  p={(np.sum(nl>=obs)+1)/(len(nl)+1):.4f}")
    allS = [s for v in secs.values() for s in v]
    test(allS, "sve rečenice")
    test([s for k, v in secs.items() if k != "0_warning" for s in v], "bez A WARNING")
    test([s for f in files for s in parse(f, "⁘⁜⁚")], "rečenice+klauze (⁚)")
    Wd = [w for s in allS for w in s]
    print(f"riječi: prostih {np.mean([sympy.isprime(val(w)) for w in Wd]):.3f} vs korpus {np.mean([sympy.isprime(val(w)) for w in cw[:100000]]):.3f}")
    for k, v in secs.items():
        print(f"   {k:20s} {sum(sympy.isprime(sum(val(w) for w in s)) for s in v):2d}/{len(v):2d}")

# ---------------------------------------------------------------- E10
def cmd_e10(a):
    import collections
    PAIRS = {("T","H"),("E","O"),("N","G"),("O","E"),("A","E"),("I","A"),("I","O"),("E","A")}
    DIG = {2, 12, 21, 22, 25, 27, 28}
    merged, split = collections.Counter(), collections.Counter()
    for f in sorted(glob.glob(P("relikd_LiberPrayground", "pages", "solved_*.txt"))):
        for w in re.split('[•⁚"\'⁘⁜\\s,.]', open(f, encoding="utf-8").read().replace("\n", "")):
            r = [IDX[c] for c in w if c in IDX]; L = [LAT[i] for i in r]
            for x in r:
                if x in DIG: merged[LAT[x]] += 1
            for x, y in zip(L, L[1:]):
                if (x, y) in PAIRS: split[x + y] += 1
    print("digrafske rune (spojeno):", dict(merged)); print("odvojeni parovi slova:", dict(split) or "nijedan")

# ---------------------------------------------------------------- E11
def _primes(n):
    import sympy
    out, p = [], 2
    while len(out) < n:
        if sympy.isprime(p): out.append(p)
        p += 1
    return np.array(out)

def _sentences(toks):
    sents, cur, pos = [], [], 0
    for x in toks:
        if x == ".":
            if cur: sents.append(cur); cur = []
        elif isinstance(x, int): cur.append(pos); pos += 1
    if cur: sents.append(cur)
    return sents

def cmd_e11(a):
    import sympy
    from scipy.stats import norm
    rng = np.random.default_rng(1033); PV = np.array(PRIMES)
    S = segments()[:55]
    SENTS = _sentences([x for s in S for x in s if isinstance(x, int) or x == "."])
    C = np.array([x for s in S for x in s if isinstance(x, int)]); N = len(C)
    PT = np.array([sympy.isprime(v) for v in range(4000)])
    def rate(p, sents=SENTS):
        pv = PV[p]; return np.mean([PT[v] if (v := int(pv[s].sum())) < 4000 else sympy.isprime(v) for s in sents])
    null = np.array([rate(rng.integers(0, 29, N)) for _ in range(a.reps)]); mu, sd = null.mean(), null.std()
    print(f"LP2 rečenica (između '.'): {len(SENTS)}; null (slučajni ključ) {mu:.4f} ± {sd:.4f}")
    # kontrola: riješeni tekst istim kodom
    toks = []
    for f in sorted(glob.glob(P("relikd_LiberPrayground", "pages", "solved_*.txt"))):
        for ch in open(f, encoding="utf-8").read():
            if ch in IDX: toks.append(IDX[ch])
            elif ch in "⁘⁜": toks.append(".")
    ss = _sentences(toks); pl = np.array([x for x in toks if x != "."])
    print(f"kontrola: riješeni tekst {rate(pl, ss):.3f} ({len(ss)} rečenica)")
    PL = _primes(N + 3500); k = (PL[:len(pl)] - 1) % 29; c, j = [], 0
    for x in pl:
        if x == 0: c.append(0)
        else: c.append((x + k[j]) % 29); j += 1
    print(f"kontrola: isti tekst φ-šifriran s F-interrupterima, naivni dekoder: {rate((np.array(c) - k) % 29, ss):.3f}")
    FIB = [1, 2]
    while len(FIB) < N: FIB.append(FIB[-1] + FIB[-2])
    FIB = np.array([f % 29 for f in FIB])
    starts = np.cumsum([0] + [sum(isinstance(x, int) for x in s) for s in S])[:-1]
    pp = np.concatenate([np.arange(b - a) for a, b in zip(starts, list(starts[1:]) + [N])])
    WORDS = ["DIVINITY", "FIRFUMFERENFE", "CIRCUMFERENCE", "INTUS", "LIBERPRIMUS", "TRUTH", "INSTAR", "PRIMES",
             "TOTIENT", "CONSUMPTION", "PRESERVATION", "ADHERENCE", "SHED", "PILGRIM", "KOAN", "EMERGE", "CICADA",
             "MOBIUS", "PARABLE", "WELCOME", "WISDOM", "ANEND", "DEEPWEB", "THELOSSOFDIVINITY", "SELFRELIANCE", "ENLIGHTENMENT"]
    def keys():
        for s in range(29): yield f"shift{s}", np.full(N, s)
        for o in range(3000): yield f"phi_cont_o{o}", (PL[o:o+N] - 1) % 29
        for o in range(1000): yield f"prime_cont_o{o}", PL[o:o+N] % 29
        for o in range(300):
            yield f"phi_page_o{o}", (PL[o + pp] - 1) % 29; yield f"prime_page_o{o}", PL[o + pp] % 29
        yield "fib_cont", FIB[:N]; yield "fib_page", FIB[pp]
        for w in WORDS:
            kk = np.array(word_to_key(w.replace("K", "C")))
            yield f"vig_{w}_cont", kk[np.arange(N) % len(kk)]; yield f"vig_{w}_page", kk[pp % len(kk)]
    res = []
    for name, K in keys():
        for sg in (1, -1):
            p = (sg * (C - K)) % 29
            res += [(rate(p), name, sg, 0), (rate(28 - p), name, sg, 1)]
    res.sort(reverse=True); z = (res[0][0] - mu) / sd
    print(f"screen: {len(res)} konfiguracija; najbolje:")
    for r in res[:5]: print(f"   {r[0]:.4f} z={(r[0]-mu)/sd:+.2f} {r[1]} sgn={r[2]:+d} atbash={r[3]}")
    print(f"   Bonferroni p ≈ {min(1, len(res) * norm.sf(z)):.3f}")

# ---------------------------------------------------------------- E12
def cmd_e12(a):
    import collections
    from scipy.stats import chi2_contingency
    S = segments()[:55]
    W = [(pi, w) for pi, s in enumerate(S) for w in words(s)]
    m5 = [(len(w), i) for _, w in W for i in range(len(w) - 5) if w[i] == w[i+5]]
    n5 = [(len(w), i) for _, w in W for i in range(len(w) - 5)]
    cm = cn = 0
    for s in S:
        r = runes(s); wid = [k for k, w in enumerate(words(s)) for _ in w]
        for i in range(len(r) - 5):
            if wid[i] != wid[i+5]: cn += 1; cm += r[i] == r[i+5]
    print(f"lag5 unutar riječi {len(m5)}/{len(n5)}={len(m5)/len(n5):.4f}; preko granica {cm}/{cn}={cm/cn:.4f}; "
          f"χ² p={chi2_contingency([[len(m5), len(n5)-len(m5)], [cm, cn-cm]])[1]:.4f}")
    L = collections.Counter(min(l, 10) for l, _ in m5); Ln = collections.Counter(min(l, 10) for l, _ in n5)
    print("po duljini riječi:", {k: f"{L[k]}/{Ln[k]}={L[k]/Ln[k]:.3f}" for k in sorted(Ln)})
    Q = collections.Counter(min(i, 4) for _, i in m5); Qn = collections.Counter(min(i, 4) for _, i in n5)
    print("po poziciji i:", {k: f"{Q[k]}/{Qn[k]}={Q[k]/Qn[k]:.3f}" for k in sorted(Qn)})
    io = []
    for k in range(1, 61):
        h = np.zeros(29)
        for s in S:
            r = np.array(runes(s)); np.add.at(h, (r[k:] - r[:-k]) % 29, 1)
        io.append(((h * (h - 1)).sum() / (h.sum() * (h.sum() - 1)), k))
    io.sort(reverse=True)
    print("IoC razlika D_k (k=1..60), top3:", [(k, round(v, 5)) for v, k in io[:3]], "(engleski ≈0.06, uniformno 0.0345)")

# ---------------------------------------------------------------- E13
def _beam_dec(C, K, width=8):
    """P = C - K; na ciphertext ᚠ beam bira interrupter. Vraća (plaintext indeksi, LM/runa)."""
    QL, FL = qmodel(); beams = [(0.0, 0, "", None)]
    for x in C:
        nb = []
        for sc, j, t, node in beams:
            opts = [(int((x - K[j]) % 29), j + 1)] + ([(0, j)] if x == 0 else [])
            for q, j2 in opts:
                t2 = t + LAT[q]; s2 = sc
                for k in range(max(3, len(t)), len(t2)): s2 += QL.get(t2[k-3:k+1], FL)
                nb.append((s2, j2, t2[-3:], (node, q)))
        beams = sorted(nb, key=lambda b: b[0], reverse=True)[:width]
    sc, _, _, node = beams[0]; out = []
    while node: node, q = node; out.append(q)
    return np.array(out[::-1]), sc / len(C)

_E13 = {}
def _e13_job(job):
    fam, o = job; d = _E13
    C, N, PL, SENTS, PT = d["C"], d["N"], d["PL"], d["SENTS"], d["PT"]
    K = {"phi": (PL[o:o+N+10] - 1) % 29, "prime": PL[o:o+N+10] % 29,
         "rand": np.random.default_rng(o).integers(0, 29, N + 10)}[fam]
    pl, lm = _beam_dec(C, K); pv = np.array(PRIMES)[pl]
    return float(np.mean([PT[int(pv[s].sum())] for s in SENTS])), lm, fam, o

def cmd_e13(a):
    import sympy
    from multiprocessing import Pool
    PT = np.array([sympy.isprime(v) for v in range(40000)]); PV = np.array(PRIMES)
    toks = []
    for f in sorted(glob.glob(P("relikd_LiberPrayground", "pages", "solved_*.txt"))):
        for ch in open(f, encoding="utf-8").read():
            if ch in IDX: toks.append(IDX[ch])
            elif ch in "⁘⁜": toks.append(".")
    ss = _sentences(toks); pl = np.array([x for x in toks if x != "."]); n = len(pl)
    PL = _primes(20000); K = (PL[:n + 10] - 1) % 29; c, j = [], 0
    for x in pl:
        if x == 0: c.append(0)
        else: c.append((x + K[j]) % 29); j += 1
    d, lm = _beam_dec(np.array(c), K)
    rate = lambda q, S_: np.mean([PT[int(PV[q][s].sum())] for s in S_])
    print(f"kontrola (riješeni tekst, φ + interrupteri): prime-rate {rate(d, ss):.3f}, točnih runa {np.mean(d == pl):.4f}, LM {lm:.3f}")
    S = segments()[:55]; tk = [x for s in S for x in s if isinstance(x, int) or x == "."]
    _E13.update(C=np.array([x for x in tk if x != "."]), SENTS=_sentences(tk), PL=PL, PT=PT)
    _E13["N"] = len(_E13["C"])
    jobs = [("rand", r) for r in range(min(a.reps, 300))]
    jobs += [("phi", o) for o in range(3000 if a.full else 200)] + [("prime", o) for o in range(1000 if a.full else 100)]
    with Pool(2) as pool: R = pool.map(_e13_job, jobs, chunksize=20)
    nl = np.array([r[0] for r in R if r[2] == "rand"]); mu, sd = nl.mean(), nl.std()
    X = sorted([r for r in R if r[2] != "rand"], reverse=True)
    print(f"LP2 null (slučajni ključevi kroz beam): {mu:.4f} ± {sd:.4f}; testirano {len(X)} ključeva (P = C − K)")
    for r in X[:5]: print(f"   {r[0]:.4f} z={(r[0]-mu)/sd:+.2f} LM={r[1]:.3f} {r[2]} o={r[3]}")
    print(f"   najbolji LM: {max(r[1] for r in X):.3f} (null max {max(r[1] for r in R if r[2]=='rand'):.3f}; pravi ključ na kontroli ≈ −4,7)")

# ---------------------------------------------------------------- E14
def cmd_e14(a):
    from scipy.stats import chi2
    S = segments()[:55]; W = [w for s in S for w in words(s)]; cw = corpus_words(300000)
    byL = {}
    for w in cw: byL.setdefault(len(w), []).append(w)
    def eng_rate(k):
        num = den = 0.0
        for w in W:
            L = len(w)
            if L <= k or L not in byL: continue
            arr = np.array(byL[L][:20000]); num += (arr[:, :-k] == arr[:, k:]).mean(0).sum(); den += L - k
        return num / den
    print("(a) per-word bijekcija: stopa jednakosti na lagu k, LP2 vs engleski (bijekcija bi ih izjednačila)")
    rows = []
    for k in range(1, 9):
        m = sum(w[i] == w[i+k] for w in W for i in range(len(w) - k)); n = sum(max(0, len(w) - k) for w in W)
        e = eng_rate(k); rows.append((k, n, m, e)); print(f"   k={k} LP2 {m/n:.4f} engl {e:.4f} f̂={(m/n-1/29)/(e-1/29):+.2f}")
    def ll(f, R): return sum(m*np.log(np.clip(f*e+(1-f)/29, 1e-9, 1)) + (n-m)*np.log(1-np.clip(f*e+(1-f)/29, 1e-9, 1)) for _, n, m, e in R)
    fs = np.linspace(-0.5, 1, 1501); R2 = rows[1:]; L0 = [ll(f, R2) for f in fs]
    LR = 2 * (sum(max(ll(f, [r]) for f in fs) for r in R2) - max(L0))
    print(f"   k=2..8: zajednički f̂={fs[int(np.argmax(L0))]:.2f}, LR homogenosti={LR:.2f} df={len(R2)-1} p={chi2.sf(LR, len(R2)-1):.4f}")
    # (b) M0
    rng = np.random.default_rng(3301); pages = [runes(x) for x in S]
    wid = [np.array([k for k, w in enumerate(words(x)) for _ in w]) for x in S]
    wl = [np.array([len(w) for w in words(x) for _ in w]) for x in S]
    def st(pg):
        w5 = a5 = nw = na = lm = ln = sm = sn = 0; dpos = []; off = 0
        for p_, wi, L in zip(pg, wid, wl):
            p_ = np.asarray(p_); eq = p_[5:] == p_[:-5]; same = wi[5:] == wi[:-5]
            w5 += (eq & same).sum(); nw += same.sum(); a5 += (eq & ~same).sum(); na += (~same).sum()
            lg = same & (L[:-5] >= 10); sh = same & (L[:-5] <= 7)
            lm += (eq & lg).sum(); ln += lg.sum(); sm += (eq & sh).sum(); sn += sh.sum()
            dpos += list(np.nonzero(p_[1:] == p_[:-1])[0] + 1 + off); off += len(p_)
        g = np.diff(dpos)
        return dict(dvojke=len(dpos), lag5_unutar=w5/nw, kontrast=w5/nw - a5/na, nagib_duljina=lm/ln - sm/sn, T7=np.corrcoef(g[:-1], g[1:])[0, 1])
    obs = st(pages); sims = []
    for _ in range(a.reps):
        out = []
        for p_ in pages:
            x = rng.integers(0, 29, len(p_))
            for i in range(1, len(x)):
                while x[i] == x[i-1] and rng.random() < 0.813: x[i] = rng.integers(29)
            out.append(x)
        sims.append(st(out))
    print(f"(b) M0 (iid + redraw 0,813), {a.reps} simulacija:")
    for k in obs:
        v = np.array([x[k] for x in sims])
        print(f"   {k:14s} opaženo {obs[k]:.4f}  M0 {v.mean():.4f}±{v.std():.4f}  p(≥)={(np.sum(v >= obs[k])+1)/(len(v)+1):.4f}")
    # (c) running key
    stream = np.array([x for w in cw[150000:] for x in w]); PW = cw[:150000]
    print("(c) running key (engl. plaintext + engl. ključni tekst): predviđena stopa jednakosti unutar riječi")
    for k in (1, 2, 5):
        pk = np.bincount((stream[k:] - stream[:-k]) % 29, minlength=29) / (len(stream) - k)
        h = np.zeros(29)
        for w in PW:
            w = np.asarray(w)
            if len(w) > k: np.add.at(h, (w[k:] - w[:-k]) % 29, 1)
        print(f"   k={k}: predviđeno {(h/h.sum()) @ pk[(-np.arange(29)) % 29]:.4f}, LP2 {rows[k-1][2]/rows[k-1][1]:.4f}")

# ---------------------------------------------------------------- E15
def cmd_e15(a):
    from scipy.stats import chi2_contingency, chi2
    import collections
    TOK = sorted(set(LAT + ["ING", "IO", "K", "Q", "V", "Z"]), key=len, reverse=True)
    def runify(word):
        w, out = word.upper(), 0
        while w:
            for t in TOK:
                if w.startswith(t): out += 1; w = w[len(t):]; break
            else: w = w[1:]
        return out
    def dist(L):
        c = collections.Counter(min(l, 10) for l in L); return np.array([c[k] for k in range(1, 11)]), len(L)
    LP2 = [len(w) for x in segments()[:55] for w in words(x)]
    WP = [len(w) for w in corpus_words(200000)]
    em = [runify(w) for w in re.findall(r"[A-Za-z]+", open(P("Dukotah_cicada3301", "liber-primus", "data", "keys", "self_reliance.txt"), encoding="utf-8", errors="ignore").read())]
    lp1 = [len([c for c in w if c in IDX]) for f in sorted(glob.glob(P("relikd_LiberPrayground", "pages", "solved_*.txt")))
           for w in re.split('[•⁚"\'⁘⁜\\s,.]', open(f, encoding="utf-8").read()) if any(c in IDX for c in w)]
    D = {"LP2": LP2, "War&Peace": WP, "Emerson": em, "LP1 riješeni": lp1}
    print("duljina:       " + " ".join(f"{k:>5d}" for k in range(1, 10)) + "   10+  srednja")
    for k, v in D.items():
        c, n = dist(v); print(f"{k:14s} " + " ".join(f"{100*x/n:5.1f}" for x in c) + f"   {np.mean(v):.2f} (n={n})")
    for k in list(D)[1:]: print(f"LP2 vs {k}: χ² p = {chi2_contingency([dist(LP2)[0], dist(D[k])[0]])[1]:.2e}")
    rng = np.random.default_rng(5); obs, n = dist(LP2)
    def chi(L):
        c, m = dist(L); e = c / m * n; return ((obs - e) ** 2 / e.clip(1e-9)).sum()
    def drop(L, d): return [l for l in L if not (l == 2 and rng.random() < d)]
    def merge2(L, mu):
        out, i = [], 0
        while i < len(L):
            if L[i] == 2 and i + 1 < len(L) and rng.random() < mu: out.append(L[i] + L[i+1]); i += 2
            else: out.append(L[i]); i += 1
        return out
    def mergeany(L, mu):
        out, cur = [], L[0]
        for l in L[1:]:
            if rng.random() < mu: cur += l
            else: out.append(cur); cur = l
        return out + [cur]
    for name, base in (("War&Peace", WP[:60000]), ("Emerson", em)):
        print(f"baza {name}: bez promjene χ²={chi(base):.1f}")
        for mn, fn, grid in (("DROP", drop, np.linspace(0, .6, 31)), ("MERGE2", merge2, np.linspace(0, .6, 31)), ("MERGEANY", mergeany, np.linspace(0, .2, 41))):
            b = min((np.mean([chi(fn(base, g)) for _ in range(3)]), g) for g in grid)
            print(f"   {mn:8s} param={b[1]:.3f} χ²={b[0]:6.1f} p≈{chi2.sf(b[0], 8):.3g}")

# ---------------------------------------------------------------- E17
def cmd_e17(a):
    import collections, itertools
    from scipy.stats import binomtest
    def ioc(q):
        c = np.bincount(q, minlength=29); n = c.sum(); return (c*(c-1)).sum()/(n*(n-1))
    S = segments()[:55]; C = np.array([x for s in S for x in runes(s)]); N = len(C)
    eng = np.array([x for w in corpus_words(200000) for x in w])
    print(f"(1) IoC (neovisan o redoslijedu): LP2 {ioc(C):.5f}, uniformno {1/29:.5f}, runski engleski {ioc(eng):.5f}")
    cls = collections.Counter(); dbl = collections.Counter(); prev = None; btw = set()
    for si, s in enumerate(S):
        if prev is not None: btw.add("%")
        for x in s:
            if isinstance(x, int):
                if prev is not None:
                    k = ("stranica" if "%" in btw else "redak" if "/" in btw else "rečenica" if "." in btw
                         else "riječ" if "-" in btw else "ostalo" if btw else "unutar riječi")
                    cls[k] += 1; dbl[k] += prev == x
                prev = x; btw = set()
            else: btw.add(x)
    print("(2) dvojke po vrsti prijelaza (1/29 = 0,0345):")
    for k in sorted(cls, key=lambda k: -cls[k]):
        print(f"   {k:14s} {dbl[k]:3d}/{cls[k]:5d} = {dbl[k]/cls[k]:.4f}  p(<1/29)={binomtest(dbl[k], cls[k], 1/29, alternative='less').pvalue:.1e}")
    # (3) IoC screen bez interruptera
    PL = _primes(N + 3200); rng = np.random.default_rng(3301)
    starts = np.cumsum([0] + [len(runes(s)) for s in S])[:-1]
    pp = np.concatenate([np.arange(b - aa) for aa, b in zip(starts, list(starts[1:]) + [N])])
    fam = [(f"phi_cont_o{o}", (PL[o:o+N] - 1) % 29) for o in range(3000)] + [(f"prime_cont_o{o}", PL[o:o+N] % 29) for o in range(3000)]
    fam += [(f"phi_page_o{o}", (PL[o + pp] - 1) % 29) for o in range(300)] + [(f"prime_page_o{o}", PL[o + pp] % 29) for o in range(300)]
    res = sorted(((ioc((C + sg * K) % 29), n, sg) for n, K in fam for sg in (1, -1)), reverse=True)
    fw = [max(ioc((Cp - PL[o:o+N] % 29) % 29) for o in range(3000)) for Cp in (rng.permutation(C) for _ in range(30))]
    print(f"(3) IoC screen ({len(res)} konf., bez interruptera): najbolji {res[0][0]:.5f} {res[0][1:]}; "
          f"family-wise null (prime_cont, permutirani C) {np.mean(fw):.5f}±{np.std(fw):.5f}; ispravan ključ ≈ {ioc(eng):.3f}")
    # (4) ključ s gematrijskim pokazivačem
    lim = 16_000_000; sv = np.ones(lim, bool); sv[:2] = False
    for i in range(2, int(lim**.5) + 1):
        if sv[i]: sv[i*i::i] = False
    PT = np.nonzero(sv)[0]; TAB = {"p": PT % 29, "phi": (PT - 1) % 29}; STEP = {"prime": np.array(PRIMES), "idx1": np.arange(1, 30)}
    def run(X, s0, tab, step, drv, flip, sg, enc=False):
        T = TAB[tab]; stp = STEP[step]; ptr = s0; d = 1; out = np.empty(len(X), int); prv = None
        for i, x in enumerate(X):
            if prv is not None:
                if flip and prv == 0: d = -d
                ptr = (ptr + d * stp[prv]) % len(T)
            y = (x + T[ptr]) % 29 if enc else (x + sg * T[ptr]) % 29; out[i] = y
            prv = (y if drv == "C" else x) if enc else (x if drv == "C" else y)
        return out
    pl = np.array([IDX[c] for f in sorted(glob.glob(P("relikd_LiberPrayground", "pages", "solved_*.txt"))) for c in open(f, encoding="utf-8").read() if c in IDX])
    for drv in ("C", "P"):
        cc = run(pl, 1033, "phi", "prime", drv, 1, -1, enc=True); dd = run(cc, 1033, "phi", "prime", drv, 1, -1)
        print(f"(4) kontrola drv={drv}: dvojke u ciphertextu {np.mean(cc[1:]==cc[:-1]):.4f}; dekodirano IoC {ioc(dd):.4f}, točno {np.mean(dd==pl):.3f}")
    st0 = list(range(0, 400 if a.full else 60)) + [463, 464, 1033, 3301]
    R = sorted(((ioc(run(C, s0, *cfg)), s0, *cfg) for cfg in itertools.product(TAB, STEP, ("C", "P"), (0, 1), (-1, 1)) for s0 in st0), reverse=True)
    print(f"    LP2: {len(R)} konf.; najbolji IoC {R[0][0]:.5f} {R[0][1:]}; null {np.mean([ioc((C+rng.integers(0,29,N))%29) for _ in range(200)]):.5f}±0.00002")

# ---------------------------------------------------------------- E18
def cmd_e18(a):
    import sympy
    from scipy.stats import chi2, chisquare
    S = segments()[:55]; C = np.array([x for s in S for x in runes(s)]); N = len(C)
    def ioc(q):
        c = np.bincount(q, minlength=29); n = c.sum(); return (c*(c-1)).sum()/(n*(n-1))
    # (a) fallback otisak
    D = np.zeros(29)
    for s in S:
        r = np.array(runes(s)); np.add.at(D, (r[1:] - r[:-1]) % 29, 1)
    obs = D[1:]; T = obs.sum(); R0 = 445.4 - 86
    eng = np.bincount([x for w in corpus_words(200000) for x in w], minlength=29); pe = eng / eng.sum()
    pl = np.array(list(sympy.primerange(2, 400000))); phi = (pl - 1) % 29
    def patP(f):
        q = np.zeros(29)
        for x in range(29): q[f(x) % 29] += pe[x]
        return q
    U = np.ones(29) / 28; U[0] = 0
    M = {"redraw (uniformno)": U, "Beaufort Δ=−2P": patP(lambda x: -2*x), "Atbash+ključ Δ=28−2P": patP(lambda x: 28 - 2*x),
         "P+1": patP(lambda x: x + 1), "sljedeći φ element": np.bincount((phi[1:] - phi[:-1]) % 29, minlength=29) / (len(phi) - 1),
         "dvostruki ključ Δ=k": np.bincount(phi, minlength=29) / len(phi)}
    for c_ in (1, 2, 3): M[f"konstantni pomak {c_}"] = np.eye(29)[c_]
    def chi(pat, R):
        pt = pat[1:] / pat[1:].sum(); e = (T - R) / 28 + R * pt; return ((obs - e) ** 2 / e).sum()
    print("(a) fallback otisak u Δ(1..28), R = 359 preusmjerenih:")
    for n_, pat in M.items():
        c_ = chi(pat, R0); print(f"   {n_:24s} χ²={c_:6.1f}  p={chi2.sf(c_, 27):.1e}")
    # (b) dinamički izbor operacije
    OPS = {"V": lambda c, k: (c - k) % 29, "B": lambda c, k: (k - c) % 29, "AV": lambda c, k: (28 - (c - k)) % 29}
    PV = np.array(PRIMES)
    def dec(K, ops, sel):
        m = len(ops)
        idx = (np.r_[0, np.cumsum(C[:-1] == 0)] if sel == "toggle" else
               np.r_[0, (C[:-1] if sel[0] == "idx" else PV[C[:-1]]) % sel[1]]) % m
        out = np.empty(N, int)
        for j, o in enumerate(ops): mk = idx == j; out[mk] = OPS[o](C[mk], K[mk])
        return out
    rng = np.random.default_rng(1); res = []
    for tab in ("phi", "p"):
        for o in range(1000 if a.full else 150):
            K = ((pl[o:o+N] - 1) if tab == "phi" else pl[o:o+N]) % 29
            for ops in (("V", "B"), ("V", "AV"), ("V", "B", "AV")):
                for sel in (("idx", 2), ("idx", 3), ("prime", 3), ("prime", 4), "toggle"):
                    res.append((ioc(dec(K, ops, sel)), tab, o, ops, sel))
    res.sort(key=lambda r: -r[0])
    print(f"(b) dinamički izbor operacije (C-pokretan): {len(res)} konf.; najbolji IoC {res[0][0]:.5f} {res[0][1:]}; "
          f"null {np.mean([ioc((C + rng.integers(0, 29, N)) % 29) for _ in range(200)]):.5f}±0.00002; engleski 0,061")
    # (c) robusnost: fallback mijenja ~3 % pozicija
    P0 = np.resize(np.array([IDX[c] for f in sorted(glob.glob(P("relikd_LiberPrayground", "pages", "solved_*.txt"))) for c in open(f, encoding="utf-8").read() if c in IDX]), N)
    K = (pl[:N] - 1) % 29
    for n_ in ("dvostruki ključ", "redraw", "Beaufort"):
        Cc = np.empty(N, int); fb = 0
        for i, (x, k) in enumerate(zip(P0, K)):
            c_ = (x + k) % 29
            if i and c_ == Cc[i-1]:
                fb += 1; c_ = {"dvostruki ključ": (x + 2*k) % 29, "redraw": int(rng.integers(29)), "Beaufort": (k - x) % 29}[n_]
            Cc[i] = c_
        d = (Cc - K) % 29
        print(f"(c) {n_:16s}: fallback {fb/N:.2%}, dvojke {np.mean(Cc[1:]==Cc[:-1]):.4f}; V-dekoder točno {np.mean(d==P0):.3f}, IoC {ioc(d):.4f}")
    # (d) preživjele dvojke po runi
    dd = [r[i] for s in S for r in [runes(s)] for i in range(1, len(r)) if r[i] == r[i-1]]
    cnt = np.bincount(dd, minlength=29); allc = np.bincount(C, minlength=29)
    print(f"(d) 86 dvojki po runi: χ² naspram učestalosti runa p = {chisquare(cnt, allc/allc.sum()*len(dd)).pvalue:.2f}; max {cnt.max()} (AE), bez dvojke: B")

# ---------------------------------------------------------------- E19
def cmd_e19(a):
    from scipy.stats import spearmanr, pearsonr, chisquare
    rng = np.random.default_rng(29); S = segments()[:55]; pages = [runes(x) for x in S]
    offs = np.cumsum([0] + [len(p_) for p_ in pages]); dpos, dpage, dinp = [], [], []
    for pi, p_ in enumerate(pages):
        for i in range(1, len(p_)):
            if p_[i] == p_[i-1]: dpos.append(offs[pi] + i); dpage.append(pi); dinp.append(i)
    dpos = np.array(dpos); g = np.diff(dpos)
    def m0():
        out = []
        for pi, p_ in enumerate(pages):
            x = rng.integers(0, 29, len(p_))
            for i in range(1, len(x)):
                while x[i] == x[i-1] and rng.random() < 0.813: x[i] = rng.integers(29)
            out += list(offs[pi] + np.nonzero(x[1:] == x[:-1])[0] + 1)
        return np.diff(np.array(out))
    sims = [m0() for _ in range(a.reps)]
    pr = pearsonr(g[:-1], g[1:])[0]; sr = spearmanr(g[:-1], g[1:])[0]
    gg = g.astype(float).copy(); top = np.argsort(-g)[:3]; gg[top] = np.median(g)
    print(f"(1) T7 Pearson {pr:+.3f}, Spearman {sr:+.3f}; bez 3 najveća razmaka: Pearson {pearsonr(gg[:-1], gg[1:])[0]:+.3f}, Spearman {spearmanr(gg[:-1], gg[1:])[0]:+.3f}")
    print(f"    M0: P(Pearson≥{pr:.3f})={np.mean([pearsonr(x[:-1], x[1:])[0] >= pr for x in sims]):.4f}, P(Spearman≥{sr:.3f})={np.mean([spearmanr(x[:-1], x[1:])[0] >= sr for x in sims]):.4f}")
    for j in sorted(top): print(f"    veliki razmak #{j}: {g[j]} (str. {dpage[j]}→{dpage[j+1]}), susjedi {g[j-1]} / {g[j+1]}")
    o3 = max(g[i:i+3].sum() for i in range(len(g) - 2)); v3 = np.array([max(x[i:i+3].sum() for i in range(len(x) - 2)) for x in sims])
    print(f"(2) 'pustinja' (max zbroj 3 uzastopna razmaka): {o3}, M0 {v3.mean():.0f}±{v3.std():.0f}, p={(np.sum(v3 >= o3)+1)/(len(v3)+1):.3f}")
    vv = np.array([np.sum(x <= 5) for x in sims])
    print(f"(3) razmaka ≤ 5: opaženo {np.sum(g <= 5)} (najkraći {g.min()}), M0 {vv.mean():.2f}, p(≤)={(np.sum(vv <= np.sum(g <= 5))+1)/(len(vv)+1):.3f}")
    ps = sorted((chisquare(np.bincount(pos % L, minlength=L)).pvalue, L, nm) for L in range(2, 61) for nm, pos in (("glob", dpos), ("str", np.array(dinp))))
    print(f"(4) periodičnost položaja (L=2..60, 118 testova): najmanji p {ps[0][0]:.4f} (L={ps[0][1]}, {ps[0][2]}); Bonferroni prag 0,00042")
    stream = np.array([x for p_ in pages for x in p_]); ps0 = set(offs[:-1].tolist())
    for nm, mark in (("$-sekcije", "$"), ("&-segmenti", "&$")):
        U, cur, pos = [], [], 0
        for x_ in S:
            for x in x_:
                if isinstance(x, int): cur.append(pos); pos += 1
                elif x in mark and cur: U.append(cur); cur = []
        if cur: U.append(cur)
        R = np.array([(len(t), sum(stream[i] == stream[i-1] for i in t)) for t in ([i for i in u[1:] if i not in ps0] for u in U)])
        n, m = R[:, 0], R[:, 1]; e = n * m.sum() / n.sum(); X = ((m - e) ** 2 / e).sum()
        sim = [((rng.binomial(n, m.sum()/n.sum()) - e) ** 2 / e).sum() for _ in range(5000)]
        print(f"(5) {nm}: {len(R)} jedinica, χ²={X:.1f}, MC p={(np.sum(np.array(sim) >= X)+1)/5001:.3f}; stope " + " ".join(f"{b/a:.4f}" for a, b in R[:8]))

# ---------------------------------------------------------------- E20
def cmd_e20(a):
    from scipy.stats import chi2_contingency
    rng = np.random.default_rng(1033); S = segments()[:55]; PR = [runes(x) for x in S]; WS = [words(x) for x in S]
    def stats(sel):
        sel = set(sel); A = [i for i in range(55) if i in sel]; B = [i for i in range(55) if i not in sel]
        def delta(ix):
            h = np.zeros(29)
            for i in ix: r = np.array(PR[i]); np.add.at(h, (r[1:] - r[:-1]) % 29, 1)
            return h
        uni = lambda ix: np.bincount([x for i in ix for x in PR[i]], minlength=29)
        def lagw(ix, k):
            m = n = 0
            for i in ix:
                for w in WS[i]:
                    for j in range(len(w) - k): n += 1; m += w[j] == w[j + k]
            return m / max(n, 1)
        wl = lambda ix: np.array([len(w) for i in ix for w in WS[i]])
        dbl = lambda ix: sum(np.sum(np.array(PR[i][1:]) == np.array(PR[i][:-1])) for i in ix) / sum(len(PR[i]) - 1 for i in ix)
        dots = lambda ix: sum(sum(1 for x in S[i] if x == ".") for i in ix) / sum(len(PR[i]) for i in ix) * 100
        return {"dvojke": dbl(A) - dbl(B), "Δ χ²": chi2_contingency([delta(A)[1:], delta(B)[1:]])[0],
                "unigram χ²": chi2_contingency([uni(A), uni(B)])[0], "lag-5 u riječi": lagw(A, 5) - lagw(B, 5),
                "lag-2..4 u riječi": sum(lagw(A, k) - lagw(B, k) for k in (2, 3, 4)),
                "srednja duljina riječi": wl(A).mean() - wl(B).mean(), "udio dvorunskih": np.mean(wl(A) == 2) - np.mean(wl(B) == 2),
                "točke/100 runa": dots(A) - dots(B)}
    def report(title, sel, gen):
        o = stats(sel); nl = [stats(gen()) for _ in range(min(a.reps, 1000))]; print(title)
        for k, v in o.items():
            x = np.array([n[k] for n in nl]); pv = (np.sum(np.abs(x - x.mean()) >= abs(v - x.mean())) + 1) / (len(x) + 1)
            print(f"   {k:24s} {v:+9.4f}  null {x.mean():+.4f}±{x.std():.4f}  p={pv:.3f}")
    def blocks():
        while True:
            p_ = rng.integers(0, 51); q = rng.integers(0, 48); A = set(range(p_, p_ + 5)); B = set(range(q, q + 8))
            if not A & B: return sorted(A | B)
    report("(a) pustinja seg 4–8 + 11–18 naspram ostatka (blok-permutacija):", list(range(4, 9)) + list(range(11, 19)), blocks)
    dc = [p_ if p_ <= 49 else p_ - 1 for p_ in (0, 3, 6, 7, 8, 15, 23, 27, 33, 39, 40, 53, 54)]
    report(f"(b) stranice s crvenim inicijalom (seg {dc}) naspram ostalih:", dc, lambda: sorted(rng.choice(55, len(dc), replace=False)))

# ---------------------------------------------------------------- E16
def cmd_e16(a):
    S = segments()[:55]; W = [w for x in S for w in words(x)]
    for ks in ((2,), (3,), (4,), (2, 3, 4)):
        st = [0, 0]; ns = [0, 0]
        for w in W:
            if not 5 <= len(w) <= 9: continue
            for k in ks:
                for i in range(len(w) - k):
                    g_ = 1 if (i <= 1 and i + k >= 2) else 0; ns[g_] += 1; st[g_] += w[i] == w[i + k]
        x, y = st[1] / ns[1], st[0] / ns[0]; se = np.sqrt(x*(1-x)/ns[1] + y*(1-y)/ns[0])
        print(f"lag {ks}: preko položaja 2 {x:.4f} (n={ns[1]}) | ostali {y:.4f} (n={ns[0]}) | z={(x-y)/se:+.2f}")

# ---------------------------------------------------------------- E21
def _e21_job(job):
    fam, o, sg = job; d = _E13; K = d["KEYS"][fam]; K = K[(np.arange(d["N"] + 20) + o) % len(K)]
    pl, lm = _beam_dec(d["C"], (-sg * K) % 29)          # sg=-1: P = C − K; sg=+1: P = C + K
    pv = np.array(PRIMES)[pl]
    return float(np.mean([d["PT"][int(pv[x].sum())] for x in d["SENTS"]])), lm, fam, o, sg

def cmd_e21(a):
    import sympy, collections
    from multiprocessing import Pool
    order = ["0_warning", "0_welcome", "0_wisdom", "0_koan_1", "0_loss_of_divinity", "jpg107-167", "jpg229"]
    lp1p = np.array([IDX[c] for n in order for c in open(P("relikd_LiberPrayground", "pages", f"solved_{n}.txt"), encoding="utf-8").read() if c in IDX])
    pg = lp1_pages(); lp1c = np.array([x for k in pg for x in pg[k]])
    gs = lambda w: sum(PRIMES[IDX[c]] for c in w if c in IDX)
    SQ = [["272","138","ᛋᚻᚪᛞᚩᚹᛋ","131","151"],["ᚫᚦᛖᚱᛠᛚ","ᛒᚢᚠᚠᛖᚱᛋ","ᚢᚩᛁᛞ","ᚳᚪᚱᚾᚪᛚ","18"],["226","ᚩᛒᛋᚳᚢᚱᚪ","ᚠᚩᚱᛗ","245","ᛗᚩᛒᛁᚢᛋ"],
          ["18","ᚪᚾᚪᛚᚩᚷ","ᚢᚩᛁᛞ","ᛗᚩᚢᚱᚾᚠᚢᛚ","ᚫᚦᛖᚱᛠᛚ"],["151","131","ᚳᚪᛒᚪᛚ","138","272"]]
    sq = np.array([[int(x) if x.isdigit() else gs(x) for x in r] for r in SQ])
    print(f"kvadrat SOME WISDOM (gematrija): zbrojevi redaka {sq.sum(1).tolist()}, stupaca {sq.sum(0).tolist()}")
    KEYS = {"K1_lp1plain": lp1p % 29, "K3_lp1prime": np.array(PRIMES)[lp1p] % 29, "K2_lp1cipher": lp1c % 29,
            "K4_sq_row": sq.ravel() % 29, "K4_sq_col": sq.T.ravel() % 29,
            "K5_fib_spiral": np.array([3299,3298,3296,3294,3288,3278,3258,3222,3152,3038,2838,2472,1820,708,1206,4516]) % 29,
            "K5_fib_rows": np.array([3258,3222,3152,3038,3278,3299,3298,2838,3288,3294,3296,2472,4516,1206,708,1820]) % 29,
            "K6_3301": np.array([3, 3, 0, 1]), "K6_1033": np.array([1, 0, 3, 3])}
    S = segments()[:55]; tk = [x for x_ in S for x in x_ if isinstance(x, int) or x == "."]
    _E13.update(C=np.array([x for x in tk if x != "."]), SENTS=_sentences(tk), KEYS=KEYS,
                PT=np.array([sympy.isprime(v) for v in range(40000)]))
    _E13["N"] = len(_E13["C"])
    step = 1 if a.full else 50
    J = [(f, o, sg) for f, K in KEYS.items() for o in range(0, len(K), step if len(K) > 100 else 1) for sg in (-1, 1)]
    J += [("rand", r, -1) for r in range(60)]
    _E13["KEYS"]["rand"] = None
    with Pool(2) as pool: R = pool.map(_e21_rand_or_job, J, chunksize=8)
    nl = [r for r in R if r[2] == "rand"]; mu, sd = np.mean([r[0] for r in nl]), np.std([r[0] for r in nl])
    print(f"null (60 slučajnih ključeva): prime {mu:.3f}±{sd:.3f}, LM max {max(r[1] for r in nl):.3f}; testirano {len(R)-60} konfiguracija (korak pomaka {step})")
    fam = collections.defaultdict(list)
    for r in R:
        if r[2] != "rand": fam[r[2]].append(r)
    for f, rs in fam.items():
        bp = max(rs); bl = max(rs, key=lambda r: r[1])
        print(f"   {f:14s} n={len(rs):5d} max prime {bp[0]:.3f} (z={(bp[0]-mu)/sd:+.2f}) | max LM {bl[1]:.3f}")

def _e21_rand_or_job(job):
    if job[0] == "rand":
        d = _E13; K = np.random.default_rng(job[1]).integers(0, 29, d["N"] + 20)
        pl, lm = _beam_dec(d["C"], K); pv = np.array(PRIMES)[pl]
        return float(np.mean([d["PT"][int(pv[x].sum())] for x in d["SENTS"]])), lm, "rand", job[1], -1
    return _e21_job(job)

# ---------------------------------------------------------------- E22
def _lp1_sections():
    order = ["0_warning", "0_welcome", "0_wisdom", "0_koan_1", "0_loss_of_divinity", "jpg107-167", "jpg229"]
    return [np.array([IDX[c] for c in open(P("relikd_LiberPrayground", "pages", f"solved_{n}.txt"), encoding="utf-8").read() if c in IDX]) for n in order]

def _e22_job(job):
    var, fam, o, sg, ex = job; d = _E13; C = d["C"]
    if var in ("page", "sect"):
        K0 = d["FAM"][fam]; kf = lambda u, n: K0[(np.arange(n) + o) % len(K0)]
    elif var == "align":
        secs = d["SECK"][fam][::-1] if ex == "rev" else d["SECK"][fam]
        kf = lambda u, n: secs[u % len(secs)][(np.arange(n) + o) % len(secs[u % len(secs)])]
    else:
        r = np.random.default_rng(o); kf = lambda u, n: r.integers(0, 29, n)
    units = d["UNITS"]["page" if var in ("page", "rand_page") else "sect"]
    parts = [_beam_dec(C[a:b], (-sg * kf(u, b - a + 20)) % 29)[0] for u, (a, b) in enumerate(units)]
    pl = np.concatenate(parts); pv = np.array(PRIMES)[pl]
    QL, FL = qmodel(); t = "".join(LAT[x] for x in pl[:6000])
    lm = sum(QL.get(t[i:i+4], FL) for i in range(len(t) - 3)) / (len(t) - 3)
    return float(np.mean([d["PT"][int(pv[x].sum())] for x in d["SENTS"]])), lm, var, fam, o, sg, ex

def cmd_e22(a):
    import sympy, collections
    from multiprocessing import Pool
    secs = _lp1_sections(); lp1p = np.concatenate(secs); pg = lp1_pages(); lp1c = np.array([x for k in pg for x in pg[k]])
    S = segments()[:55]; tk = [x for x_ in S for x in x_ if isinstance(x, int) or x == "."]
    C = np.array([x for x in tk if x != "."]); N = len(C)
    pst = np.cumsum([0] + [len(runes(x)) for x in S])[:-1].tolist(); sst, pos = [0], 0
    for x_ in S:
        for x in x_:
            if isinstance(x, int): pos += 1
            elif x == "$": sst.append(pos)
    sst = sorted(set(q for q in sst if q < N)); bd = lambda st: list(zip(st, st[1:] + [N]))
    _E13.update(C=C, N=N, SENTS=_sentences(tk), PT=np.array([sympy.isprime(v) for v in range(40000)]),
                UNITS={"page": bd(pst), "sect": bd(sst)},
                FAM={"plain": lp1p % 29, "prime": np.array(PRIMES)[lp1p] % 29, "cipher": lp1c % 29},
                SECK={"plain": [x % 29 for x in secs], "prime": [np.array(PRIMES)[x] % 29 for x in secs]})
    st1 = 1 if a.full else 100; st2 = 1 if a.full else 10
    J = [("rand_page", "-", r, -1, "") for r in range(100 if a.full else 30)] + [("rand_sect", "-", r, -1, "") for r in range(100 if a.full else 30)]
    for fam, K in _E13["FAM"].items():
        for o in range(0, len(K), st1):
            for sg in (-1, 1): J += [("page", fam, o, sg, ""), ("sect", fam, o, sg, "")]
    for fam in ("plain", "prime"):
        for o in range(0, 150, st2):
            for sg in (-1, 1): J += [("align", fam, o, sg, ex) for ex in ("dir", "rev")]
    with Pool(2) as pool: R = pool.map(_e22_job, J, chunksize=8)
    nl = {v: np.array([(r[0], r[1]) for r in R if r[2] == v]) for v in ("rand_page", "rand_sect")}
    for v, x in nl.items(): print(f"null {v}: prime {x[:,0].mean():.3f}±{x[:,0].std():.3f}, LM {x[:,1].mean():.3f}±{x[:,1].std():.3f} (max {x[:,1].max():.3f}); ispravan engleski LM ≈ −4,4")
    G = collections.defaultdict(list)
    for r in R:
        if not r[2].startswith("rand"): G[(r[2], r[3])].append(r)
    for (v, f), rs in sorted(G.items()):
        x = nl["rand_page" if v == "page" else "rand_sect"]; bp = max(rs); bl = max(rs, key=lambda r: r[1])
        print(f"   {v:6s} {f:6s} n={len(rs):5d}  max prime {bp[0]:.3f} (z={(bp[0]-x[:,0].mean())/x[:,0].std():+.2f})  max LM {bl[1]:.3f} (z={(bl[1]-x[:,1].mean())/x[:,1].std():+.2f})")

# ---------------------------------------------------------------- E23
def cmd_e23(a):
    import sympy
    rng = np.random.default_rng(3301)
    P0 = np.array([IDX[c] for f in sorted(glob.glob(P("relikd_LiberPrayground", "pages", "solved_*.txt"))) for c in open(f, encoding="utf-8").read() if c in IDX])
    N = 12956; PLs = np.array(list(sympy.primerange(2, 3_000_000)))
    def enc(Pt, K, sgn, q):
        out = []; j = 0
        for x in Pt:
            c = (x - sgn * K[j]) % 29
            while out and c == out[-1] and q and rng.random() < q: j += 1; c = (x - sgn * K[j]) % 29
            out.append(c); j += 1
        return np.array(out)
    def chi(Cc):
        h = np.bincount((Cc[1:] - Cc[:-1]) % 29, minlength=29)[1:]; e = h.sum() / 28; return ((h - e) ** 2 / e).sum()
    LPc = np.concatenate([runes(x) for x in segments()[:55]]); print(f"LP2: χ²(Δ=1..28) = {chi(LPc):.1f}")
    reps = 40 if a.full else 12
    for o in (0, 1000, 10_000, 100_000, 150_000):
        for q in (0, 0.8075):
            xs = [chi(enc(np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N], (PLs[o:o+3*N] - 1) % 29, rng.choice([-1, 1]), q)) for _ in range(reps)]
            print(f"   φ tok, pomak {o:6d} (p≈{PLs[o]}), q={q}: χ²(Δ) = {np.mean(xs):6.1f} ± {np.std(xs):5.1f} (min {min(xs):.1f})")
    xs = [chi(enc(np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N], rng.integers(0, 29, 3 * N), 1, 0.8075)) for _ in range(reps)]
    print(f"   kontrola: slučajni ključ + retry: χ²(Δ) = {np.mean(xs):.1f} ± {np.std(xs):.1f}")

# ---------------------------------------------------------------- E23b / E24
def _math_families(M, extra=False):
    import sympy
    PRs = np.array(list(sympy.primerange(2, 4_000_000))); nn = np.arange(1, M + 1)
    F = {"φ(n)": np.array([int(sympy.totient(i)) for i in nn]), "σ(n)": np.array([int(sympy.divisor_sigma(i)) for i in nn]),
         "d(n)": np.array([int(sympy.divisor_count(i)) for i in nn]), "n²": nn ** 2, "trokutni": nn * (nn + 1) // 2,
         "pₙ²": (PRs[:M].astype(object) ** 2 % 29).astype(int), "svaki 3. prosti": PRs[:3*M:3], "svaki 5. prosti": PRs[:5*M:5],
         "svaki 7. prosti": PRs[:7*M:7], "2ⁿ": np.array([pow(2, int(i), 29) for i in nn]),
         "znamenke π": np.array([int(c) for c in str(sympy.N(sympy.pi, M + 30)).replace(".", "")[:M]]),
         "znamenke e": np.array([int(c) for c in str(sympy.N(sympy.E, M + 30)).replace(".", "")[:M]])}
    if extra:
        a, b, fb, lu = 0, 1, [], []
        for _ in range(M): fb.append(a % 29); a, b = b, a + b
        a, b = 2, 1
        for _ in range(M): lu.append(a % 29); a, b = b, a + b
        F.update({"pₙ": PRs[:M], "pₙ − 1": PRs[:M] - 1, "pₙ od p≈10⁶": PRs[78498:78498+M], "svaki 2. prosti": PRs[:2*M:2],
                  "razmaci prostih": np.diff(PRs[:M+1]), "π(n)": np.searchsorted(PRs, nn, side="right"), "Fibonacci": np.array(fb),
                  "Lucas": np.array(lu), "n": nn, "3301ⁿ": np.array([pow(3301, int(i), 29) for i in nn])})
    return {k: np.asarray(v) % 29 for k, v in F.items()}

def cmd_e23b(a):
    N = 12956; T = 12815; eng = np.array([x for w in corpus_words(300000) for x in w])
    pdP = np.bincount((eng[1:] - eng[:-1]) % 29, minlength=29) / (len(eng) - 1)
    F = _math_families(N + 1, extra=True); F["running key: LP1 tekst"] = np.resize(np.concatenate(_lp1_sections()), N + 1)
    F["running key: engleski (W&P)"] = eng[100000:100000 + N + 1]; F["slučajni ključ (kontrola)"] = np.random.default_rng(7).integers(0, 29, N + 1)
    rows = []
    for k, K in F.items():
        dk = np.bincount((K[1:] - K[:-1]) % 29, minlength=29) / (len(K) - 1); best = 1e9
        for d_ in (dk, np.roll(dk[::-1], 1)):
            q = sum(pdP[i] * np.roll(d_, i) for i in range(29)); qq = q[1:] / q[1:].sum()
            best = min(best, 27 + T * 28 * ((qq - 1/28) ** 2).sum())
        rows.append((best, k, dk.max()))
    print("očekivani χ²(Δ) pod ključem iz obitelji (LP2 = 41,4; slučajni ≈ 27):")
    for x, k, m in sorted(rows):
        print(f"   {k:30s} {x:8.1f}  max udio Δk {m:.2f}  {'spojivo' if x < 60 else 'ODBAČENO' if x > 90 else 'granično'}")

_E24 = {}
def _e24_job(job):
    fam, o, sg = job; d = _E13; K = d["FAM"][fam][o:o + d["N"] + 10]
    pl, lm = _beam_dec(d["C"], (-sg * K) % 29); pv = np.array(PRIMES)[pl]
    return float(np.mean([d["PT"][int(pv[x].sum())] for x in d["SENTS"]])), lm, fam, o, sg

def cmd_e24(a):
    import sympy, collections
    from multiprocessing import Pool
    S = segments()[:55]; tk = [x for x_ in S for x in x_ if isinstance(x, int) or x == "."]
    C = np.array([x for x in tk if x != "."]); N = len(C)
    _E13.update(C=C, N=N, SENTS=_sentences(tk), PT=np.array([sympy.isprime(v) for v in range(40000)]), FAM=_math_families(N + 520))
    st = 1 if a.full else 25
    J = [(f, o, sg) for f in _E13["FAM"] for o in (range(28) if f == "2ⁿ" else range(0, 500, st)) for sg in (-1, 1)]
    with Pool(2) as pool: R = pool.map(_e24_job, J, chunksize=8)
    G = collections.defaultdict(list)
    for r in R: G[r[2]].append(r)
    print(f"{len(R)} konfiguracija (null iz E13c: prime 0,132 ± 0,025; LM −8,873 ± 0,027; ispravno ≈ 0,44 / −4,7)")
    for f, rs in G.items():
        bp = max(rs); bl = max(rs, key=lambda r: r[1]); print(f"   {f:16s} n={len(rs):4d} max prime {bp[0]:.3f} | max LM {bl[1]:.3f}")

# ---------------------------------------------------------------- E25
_HASH_AN_END = "36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4"
_SEEDS = ["3301", "1033", "DIVINITY", "CIRCUMFERENCE", "FIRFUMFERENFE", "INTUS", "LIBER PRIMUS", "LIBERPRIMUS", "PARABLE", "AN END",
          "INSTAR", "EMERGENCE", "KOAN", "WELCOME PILGRIM", "A WARNING", "SOME WISDOM", "THE LOSS OF DIVINITY", "AN INSTRUCTION",
          "CICADA", "CICADA3301", "PRIMES", "TOTIENT", "TRUTH", "SELF", "PILGRIM", "SHED", "MOBIUS", "DEEP WEB", "WISDOM",
          "ENLIGHTENMENT", _HASH_AN_END]
def _seed_encodings(seed):
    out = [("UP", seed.upper().encode()), ("low", seed.lower().encode())]
    if seed == _HASH_AN_END: out.append(("raw", bytes.fromhex(seed)))
    elif not seed.isdigit():
        w = seed.upper().replace("V", "U").replace("K", "C").replace("Q", "C").replace("Z", "S").replace(" ", ""); r = ""
        while w:
            for L in sorted(LAT, key=len, reverse=True):
                if w.startswith(L): r += ALPHA[LAT.index(L)]; w = w[len(L):]; break
            else: w = w[1:]
        out.append(("rune", r.encode("utf-8")))
    return out
def _hash_key(si, enc, h, mode, mp, n):
    import hashlib
    sb = dict(_seed_encodings(_SEEDS[si]))[enc]; out = b""; i = 0; cur = sb
    while len(out) < 2 * n + 400:
        if mode == "ctr": out += hashlib.new(h, sb + str(i).encode()).digest(); i += 1
        else: cur = hashlib.new(h, cur).digest(); out += cur
    raw = np.frombuffer(out, dtype=np.uint8).astype(int)
    k = raw % 29 if mp == "mod" else raw[raw < 232] % 29 if mp == "rej" else np.ravel(np.column_stack([raw >> 4, raw & 15]))
    return k[:n]
def _e25_job(job):
    d = _E13; K = _hash_key(*job[:5], d["N"] + 20); sg = job[5]
    pl, lm = _beam_dec(d["C"], (-sg * K) % 29); pv = np.array(PRIMES)[pl]
    return float(np.mean([d["PT"][int(pv[x].sum())] for x in d["SENTS"]])), lm, *job

def cmd_e25(a):
    import sympy, itertools
    from multiprocessing import Pool
    S = segments()[:55]; tk = [x for x_ in S for x in x_ if isinstance(x, int) or x == "."]
    C = np.array([x for x in tk if x != "."]); N = len(C)
    _E13.update(C=C, N=N, SENTS=_sentences(tk), PT=np.array([sympy.isprime(v) for v in range(40000)]))
    # kontrola
    secs = np.resize(np.concatenate(_lp1_sections()), N); K = _hash_key(2, "UP", "sha512", "ctr", "rej", N + 20); c, j = [], 0
    for x in secs:
        if x == 0: c.append(0)
        else: c.append((x + K[j]) % 29); j += 1
    dd, lm = _beam_dec(np.array(c), K); print(f"kontrola (DIVINITY/sha512/ctr/odbacivanje): točno {np.mean(dd == secs):.3f}, LM {lm:.3f}")
    seeds = range(len(_SEEDS)) if a.full else [0, 1, 2, 3, 9, 30]
    J = [(si, enc, h, mode, mp, sg) for si in seeds for enc, _ in _seed_encodings(_SEEDS[si])
         for h, mode, mp, sg in itertools.product(["sha512", "sha256", "sha1", "md5", "sha3_512", "blake2b"], ("ctr", "chain"), ("mod", "rej", "hex"), (-1, 1))]
    with Pool(2) as pool: R = pool.map(_e25_job, J, chunksize=8)
    pr = np.array([r[0] for r in R]); lm_ = np.array([r[1] for r in R])
    print(f"{len(R)} konfiguracija: prime {pr.mean():.3f}±{pr.std():.3f} (max {pr.max():.3f}); LM {lm_.mean():.3f}±{lm_.std():.3f} (max {lm_.max():.3f})")
    print("   null (slučajni ključ, E13c): prime 0,132 ± 0,025; LM −8,873 ± 0,027; ispravno ≈ 0,44 / −4,7")

# ---------------------------------------------------------------- retry-dekoder (ciklus 13)
def _beam_retry(C, K, sg=-1, width=8):
    """Bez F-interruptera. Collision-retry koji troši ključ: na poziciji i opcija r ∈ {0..3} ponavljanja:
    p = dec(C_i, K[j+r]) uz enc(p, K[j+t]) == C_{i-1} za sve t < r; pokazivač j += r + 1. Odluke: engleski quadgram beam."""
    QL, FL = qmodel()
    dec = (lambda c, k: (c - k) % 29) if sg == -1 else (lambda c, k: (c + k) % 29)
    enc = (lambda q, k: (q + k) % 29) if sg == -1 else (lambda q, k: (q - k) % 29)
    beams = [(0.0, 0, "", None)]; prev = None
    for x in C:
        nb = []
        for sc, j, t, node in beams:
            opts = [(int(dec(x, K[j])), j + 1)]
            if prev is not None:
                for r in range(1, 4):
                    q = int(dec(x, K[j + r]))
                    if all(enc(q, K[j + u]) == prev for u in range(r)): opts.append((q, j + r + 1))
            for q, j2 in opts:
                t2 = t + LAT[q]; s2 = sc
                for k in range(max(3, len(t)), len(t2)): s2 += QL.get(t2[k-3:k+1], FL)
                nb.append((s2, j2, t2[-3:], (node, q)))
        beams = sorted(nb, key=lambda b: b[0], reverse=True)[:width]; prev = x
    sc, _, _, node = beams[0]; out = []
    while node: node, q = node; out.append(q)
    return np.array(out[::-1]), sc / len(C)

def _encrypt_retry(Pt, K, sg=-1, q=0.8075, rng=None):
    rng = rng or np.random.default_rng(0); enc = (lambda p_, k: (p_ + k) % 29) if sg == -1 else (lambda p_, k: (p_ - k) % 29)
    out = []; j = 0
    for x in Pt:
        c = enc(x, K[j])
        while out and c == out[-1] and rng.random() < q: j += 1; c = enc(x, K[j])
        out.append(int(c)); j += 1
    return np.array(out)

def cmd_retry(a):
    Pt = np.resize(np.concatenate(_lp1_sections()), 12956); acc = []
    for seed in range(1, 4):
        rng = np.random.default_rng(seed); K = rng.integers(0, 29, 30000)
        for sg in (-1, 1):
            Cc = _encrypt_retry(Pt, K, sg, rng=rng); d, lm = _beam_retry(Cc, K, sg); d0, _ = _beam_dec(Cc, (-sg * K) % 29)
            acc.append(np.mean(d == Pt))
            print(f"   seed {seed} sg {sg:+d}: dvojke {np.mean(Cc[1:]==Cc[:-1]):.4f}; retry-dekoder točno {acc[-1]:.3f} (LM {lm:.2f}); stari dekoder {np.mean(d0==Pt):.3f}")
    print(f"min točnost retry-dekodera: {min(acc):.3f}")

def cmd_e26(a):
    from scipy.stats import binomtest, chi2
    S = segments()[:55]; C = np.concatenate([runes(x) for x in S]); n = len(C); c = np.bincount(C, minlength=29)
    pl = np.concatenate(_lp1_sections()); pF = np.mean(pl == 0); ex = pF + (1 - pF) / 29
    print(f"ᚠ u LP2: {c[0]}/{n} = {c[0]/n:.4f} (1/29 = {1/29:.4f}); F u riješenom otvorenom tekstu {pF:.4f}")
    print(f"   uz pravilo 'svaki F otvorenog teksta = nešifrirani ᚠ' (ili množenje, gdje je 0 fiksna točka) očekivano {ex:.4f} → {ex*n:.0f}; p(≤ opaženo) = {binomtest(int(c[0]), n, ex, alternative='less').pvalue:.1e}")
    for nm, pg in (("WELCOME", "0_welcome"), ("KOAN 2", "jpg107-167"), ("AN END", "p56_an_end")):
        r = [IDX[ch] for ch in open(P("relikd_LiberPrayground", "pages", f"solved_{pg}.txt"), encoding="utf-8").read() if ch in IDX]
        print(f"   riješeno {nm}: F u otvorenom tekstu {r.count(0)}")
    sec = [[]]
    for x_ in S:
        for x in x_:
            if isinstance(x, int): sec[-1].append(x)
            elif x == "$" and sec[-1]: sec.append([])
    sec = [np.array(r) for r in sec if r]; nn = np.array([len(r) for r in sec])
    def het(rn):
        g = np.array([np.sum(r == rn) for r in sec]); e = nn * g.sum() / nn.sum(); return ((g - e) ** 2 / e).sum()
    X = het(0); others = [het(rn) for rn in range(1, 29)]
    print("ᚠ po $-sekcijama: " + " ".join(f"{np.sum(r==0)/len(r):.4f}" for r in sec))
    print(f"   heterogenost ᚠ χ²={X:.1f} (df {len(sec)-1}, p={chi2.sf(X, len(sec)-1):.3f}); ostale rune medijan {np.median(others):.1f}, max {max(others):.1f}; rang ᚠ {int(np.sum(np.array(others) > X))+1}/29")

_C13 = {}
def _prng(gen, seed, M):
    import random
    if gen == "np_randint": return np.random.RandomState(seed).randint(0, 29, M)
    if gen == "np_raw32": return np.random.RandomState(seed).randint(0, 2**32, M, dtype=np.uint64).astype(np.int64) % 29
    if gen == "py_randrange": r = random.Random(seed); return np.array([r.randrange(29) for _ in range(M)])
    if gen == "py_bits32": r = random.Random(seed); return np.array([r.getrandbits(32) % 29 for _ in range(M)])
    if gen == "glibc_rand":
        rr = [0] * 34; rr[0] = seed & 0xffffffff or 1
        for i in range(1, 31): rr[i] = (16807 * (rr[i-1] if rr[i-1] < 2**31 else rr[i-1] - 2**32)) % 2147483647
        for i in range(31, 34): rr[i] = rr[i-31]
        out = []; k = 34
        while len(out) < M + 310: v = (rr[k-31] + rr[k-3]) & 0xffffffff; rr.append(v); out.append(v >> 1); k += 1
        return np.array(out[310:310+M]) % 29
    if gen == "msvc_rand":
        x = seed & 0xffffffff; out = []
        for _ in range(M): x = (x * 214013 + 2531011) & 0xffffffff; out.append((x >> 16) & 0x7fff)
        return np.array(out) % 29
    if gen == "minstd":
        x = seed % 2147483647 or 1; out = []
        for _ in range(M): x = (x * 16807) % 2147483647; out.append(x)
        return np.array(out) % 29
    if gen == "java_nextInt":
        st = (seed ^ 0x5DEECE66D) & ((1 << 48) - 1); out = []
        while len(out) < M:
            st = (st * 0x5DEECE66D + 0xB) & ((1 << 48) - 1); b = st >> 17; v = b % 29
            if b - v + 28 < (1 << 31): out.append(v)
        return np.array(out)

def _c13_key(job):
    d = _C13; M = d["N"] + 3000; kind = job[0]
    if kind == "rand": return np.random.default_rng(job[1]).integers(0, 29, M)
    if kind == "prng": return _prng(job[1], job[2], M)
    if kind == "hash":
        import hashlib, whirlpool
        si, enc, h, mode, mp = job[1:6]; sb = dict(_seed_encodings(_SEEDS[si]))[enc]
        H = (lambda b: whirlpool.new(b).digest()) if h == "whirlpool" else (lambda b: hashlib.new(h, b).digest())
        out = b""; i = 0; cur = sb
        while len(out) < 2 * M + 400:
            if mode == "ctr": out += H(sb + str(i).encode()); i += 1
            else: cur = H(cur); out += cur
        raw = np.frombuffer(out, dtype=np.uint8).astype(int)
        k = raw % 29 if mp == "mod" else raw[raw < 232] % 29 if mp == "rej" else np.ravel(np.column_stack([raw >> 4, raw & 15]))
        return k[:M]
    if kind == "hmac":
        import hmac
        kk, m, h, mp = job[1:5]; out = b""; i = 0
        while len(out) < 2 * M + 400: out += hmac.new(kk.encode(), (m + str(i)).encode(), h).digest(); i += 1
        raw = np.frombuffer(out, dtype=np.uint8).astype(int); k = raw % 29 if mp == "mod" else raw[raw < 232] % 29
        return k[:M]
    if kind == "fam": return d["FAM"][job[1]][job[2]:job[2] + M]

def _c13_job(job):
    d = _C13; K = _c13_key(job); sg = job[-1]
    pl, lm = _beam_retry(d["C"], K, sg); pv = np.array(PRIMES)[pl]
    return float(np.mean([d["PT"][int(pv[x].sum())] for x in d["SENTS"]])), lm, *job

def _c13_run(a, J, title, group):
    import sympy, collections
    from multiprocessing import Pool
    S = segments()[:55]; tk = [x for x_ in S for x in x_ if isinstance(x, int) or x == "."]
    C = np.array([x for x in tk if x != "."]); N = len(C)
    _C13.update(C=C, N=N, SENTS=_sentences(tk), PT=np.array([sympy.isprime(v) for v in range(40000)]))
    if any(j[0] == "fam" for j in J):
        pl1 = np.concatenate(_lp1_sections()); pg = lp1_pages(); lc = np.array([x for k in pg for x in pg[k]])
        F = _math_families(N + 3600); F["LP1 otvoreni"] = np.resize(pl1 % 29, len(pl1) + N + 3000); F["LP1 cipher"] = np.resize(lc % 29, len(lc) + N + 3000)
        _C13["FAM"] = F
    J = [("rand", r, sg) for r in range(min(a.reps, 300) if a.full else 40) for sg in (-1,)] + J
    with Pool(2) as pool: R = pool.map(_c13_job, J, chunksize=8)
    nl = np.array([(r[0], r[1]) for r in R if r[2] == "rand"]); R = [r for r in R if r[2] != "rand"]
    print(f"{title}: {len(R)} konf.; null prime {nl[:,0].mean():.3f}±{nl[:,0].std():.3f}, LM {nl[:,1].mean():.3f}±{nl[:,1].std():.3f}; ispravno ≈ 0,44 / −4,7")
    G = collections.defaultdict(list)
    for r in R: G[group(r)].append(r)
    for k, rs in sorted(G.items()):
        bp = max(rs); bl = max(rs, key=lambda r: r[1]); print(f"   {k:18s} n={len(rs):5d} max prime {bp[0]:.3f} | max LM {bl[1]:.3f}")

def cmd_e27(a):
    gens = ["np_randint", "np_raw32", "py_randrange", "py_bits32", "glibc_rand", "msvc_rand", "minstd", "java_nextInt"]
    han = bytes.fromhex(_HASH_AN_END)
    seeds = (list(range(300)) if a.full else list(range(10))) + [3301, 1033, 3301*1033, 13301, 33011033, 10333301, 33013301, 10331033, 809, 331, 91, 464,
             175, 761, 20120104, 20130104, 20140104, 20140105, 20140106, 20160101, 1325635200, 1357257600, 1388793600, 1388880000,
             1388966400, int.from_bytes(han[:4], "big"), int.from_bytes(han[:4], "little"), 3301**2, 1033**2, 29]
    _c13_run(a, [("prng", g, s_, sg) for g in gens for s_ in seeds for sg in (-1, 1)], "E27 PRNG", lambda r: r[3])

def cmd_e28(a):
    sd = range(len(_SEEDS)) if a.full else [0, 1, 2, 30]
    J = [("hash", si, enc, "whirlpool", mode, mp, sg) for si in sd for enc, _ in _seed_encodings(_SEEDS[si]) for mode in ("ctr", "chain") for mp in ("mod", "rej", "hex") for sg in (-1, 1)]
    hm = ["3301", "1033", "DIVINITY", "CIRCUMFERENCE", "INTUS", "LIBERPRIMUS", "PARABLE", "INSTAR", "CICADA", "PILGRIM"]
    hm = hm if a.full else hm[:4]
    J += [("hmac", k_, m, h, mp, sg) for k_ in hm for m in hm if k_ != m for h in ("sha512", "sha256") for mp in ("mod", "rej") for sg in (-1, 1)]
    _c13_run(a, J, "E28 Whirlpool/HMAC", lambda r: r[2] + ("/" + r[5] if r[2] == "hash" else ""))

def cmd_e29(a):
    import itertools
    sd = range(len(_SEEDS)) if a.full else [0, 2, 30]
    J = [("hash", si, enc, h, mode, mp, sg) for si in sd for enc, _ in _seed_encodings(_SEEDS[si])
         for h, mode, mp, sg in itertools.product(["sha512", "sha256", "sha1", "md5", "sha3_512", "blake2b"], ("ctr", "chain"), ("mod", "rej", "hex"), (-1, 1))]
    st = 2 if a.full else 50
    fams = ["φ(n)", "σ(n)", "d(n)", "n²", "trokutni", "pₙ²", "svaki 3. prosti", "svaki 5. prosti", "svaki 7. prosti", "znamenke π", "znamenke e"]
    J += [("fam", f, o, sg) for f in fams for o in range(0, 500, st) for sg in (-1, 1)] + [("fam", "2ⁿ", o, sg) for o in range(28) for sg in (-1, 1)]
    J += [("fam", f, o, sg) for f, L in (("LP1 otvoreni", 2799), ("LP1 cipher", 2614)) for o in range(0, L, st) for sg in (-1, 1)]
    _c13_run(a, J, "E29 ponovljeni screenovi (retry-dekoder)", lambda r: (r[5] if r[2] == "hash" else r[3]))

# ---------------------------------------------------------------- E30 / E31
def _beam3(C, K, sg=-1, width=16):
    """F-interrupteri (ᚠ → F, ključ stoji) + collision-retry koji troši ključ (r = 0..3)."""
    QL, FL = qmodel()
    dec = (lambda c, k: (c - k) % 29) if sg == -1 else (lambda c, k: (c + k) % 29)
    enc = (lambda q, k: (q + k) % 29) if sg == -1 else (lambda q, k: (q - k) % 29)
    beams = [(0.0, 0, "", None)]; prev = None
    for x in C:
        nb = []
        for sc, j, t, node in beams:
            opts = [(int(dec(x, K[j])), j + 1)] + ([(0, j)] if x == 0 else [])
            if prev is not None:
                for r in range(1, 4):
                    q = int(dec(x, K[j + r]))
                    if all(enc(q, K[j + u]) == prev for u in range(r)): opts.append((q, j + r + 1))
            for q, j2 in opts:
                t2 = t + LAT[q]; s2 = sc
                for k in range(max(3, len(t)), len(t2)): s2 += QL.get(t2[k-3:k+1], FL)
                nb.append((s2, j2, t2[-3:], (node, q)))
        beams = sorted(nb, key=lambda b: b[0], reverse=True)[:width]; prev = x
    sc, _, _, node = beams[0]; out = []
    while node: node, q = node; out.append(q)
    return np.array(out[::-1]), sc / len(C)

def _e30_key(job, n):
    d = _C13; kind = job[0]
    if kind == "rand": return np.random.default_rng(job[1]).integers(0, 29, n)
    if kind == "phi": return (d["PR"][job[1]:job[1] + n] - 1) % 29
    if kind == "prime": return d["PR"][job[1]:job[1] + n] % 29
    if kind == "math": return d["MF"][job[1]][job[2]:job[2] + n]
    if kind == "lp1": src = d["LP1"][job[1]]; return src[(np.arange(n) + job[2]) % len(src)]
    if kind == "word": k = np.array(word_to_key(job[1].replace("K", "C"))); return k[(np.arange(n) + job[2]) % len(k)]
    if kind == "prng": return _prng(job[1], job[2], n)
def _e30_job(job):
    d = _C13; pl, lm = _beam3(d["C0"], _e30_key(job, len(d["C0"]) + 200), job[-1])
    pv = np.array(PRIMES)[pl]; return lm, float(np.mean([d["PT"][int(pv[x].sum())] for x in d["S0"]])), *job

def cmd_e30(a):
    import sympy, collections
    from multiprocessing import Pool
    S = segments()[:3]; tk = [x for x_ in S for x in x_ if isinstance(x, int) or x == "."]
    pl1 = np.concatenate(_lp1_sections()); pg = lp1_pages(); lc = np.array([x for k in pg for x in pg[k]])
    _C13.update(C0=np.array([x for x in tk if x != "."]), S0=_sentences(tk), PT=np.array([sympy.isprime(v) for v in range(40000)]),
                PR=np.array(list(sympy.primerange(2, 400000))), MF=_math_families(2000, extra=True),
                LP1={"plain": pl1 % 29, "prime": np.array(PRIMES)[pl1] % 29, "cipher": lc % 29})
    n0 = len(_C13["C0"]); print(f"sekcija 0: {n0} runa, {len(_C13['S0'])} rečenica, ᚠ {int(np.sum(_C13['C0']==0))}")
    st = 1 if a.full else 50
    words = ["DIVINITY", "FIRFUMFERENFE", "CIRCUMFERENCE", "INTUS", "LIBERPRIMUS", "TRUTH", "INSTAR", "PILGRIM", "KOAN", "PARABLE", "WELCOME", "WISDOM"]
    J = [("rand", r, sg) for r in range(300 if a.full else 60) for sg in (-1, 1)]
    J += [(k, o, sg) for k in ("phi", "prime") for o in range(0, 3000, st) for sg in (-1, 1)]
    J += [("math", f, o, sg) for f in _C13["MF"] for o in range(0, 500, st) for sg in (-1, 1)]
    J += [("lp1", f, o, sg) for f in ("plain", "prime", "cipher") for o in range(0, len(_C13["LP1"][f]), st) for sg in (-1, 1)]
    J += [("word", w, o, sg) for w in words for o in range(len(word_to_key(w.replace("K", "C")))) for sg in (-1, 1)]
    J += [("prng", g, s_, sg) for g in ("np_randint", "py_randrange", "glibc_rand", "msvc_rand", "java_nextInt") for s_ in (list(range(300)) if a.full else [3301, 1033, 0, 1]) for sg in (-1, 1)]
    with Pool(2) as pool: R = pool.map(_e30_job, J, chunksize=16)
    nl = np.array([r[0] for r in R if r[2] == "rand"]); R = [r for r in R if r[2] != "rand"]
    print(f"{len(R)} konf.; null LM {nl.mean():.3f}±{nl.std():.3f} (max {nl.max():.3f}); ispravan engleski ≈ −4,5")
    G = collections.defaultdict(list)
    for r in R: G[r[2]].append(r)
    for k, rs in G.items():
        b = max(rs); print(f"   {k:6s} n={len(rs):5d} max LM {b[0]:.3f} (z={(b[0]-nl.mean())/nl.std():+.2f})")

def _e31_job(job):
    var, fam, o, sg = job; d = _C13
    if var == "align":
        secs = d["SECK"][fam]; kf = lambda u, n: secs[u % len(secs)][(np.arange(n) + o) % len(secs[u % len(secs)])]
    elif var.startswith("rand"):
        r = np.random.default_rng(o); kf = lambda u, n: r.integers(0, 29, n)
    else:
        K0 = d["LP1"][fam]; kf = lambda u, n: K0[(np.arange(n) + o) % len(K0)]
    units = d["UNITS"]["page" if var in ("page", "rand_page") else "sect"]
    pl = np.concatenate([_beam_retry(d["C"][aa:b], kf(u, b - aa + 500), sg)[0] for u, (aa, b) in enumerate(units)])
    QL, FL = qmodel(); t = "".join(LAT[x] for x in pl[:6000])
    return sum(QL.get(t[i:i+4], FL) for i in range(len(t) - 3)) / (len(t) - 3), *job

def cmd_e31(a):
    import collections
    from multiprocessing import Pool
    S = segments()[:55]; C = np.concatenate([runes(x) for x in S]); N = len(C)
    pst = np.cumsum([0] + [len(runes(x)) for x in S])[:-1].tolist(); sst, pos = [0], 0
    for x_ in S:
        for x in x_:
            if isinstance(x, int): pos += 1
            elif x == "$": sst.append(pos)
    sst = sorted(set(q for q in sst if q < N)); bd = lambda st: list(zip(st, st[1:] + [N]))
    secs = _lp1_sections(); pg = lp1_pages()
    _C13.update(C=C, UNITS={"page": bd(pst), "sect": bd(sst)}, SECK={"plain": [x % 29 for x in secs]},
                LP1={"plain": np.concatenate(secs) % 29, "cipher": np.array([x for k in pg for x in pg[k]]) % 29})
    st = 3 if a.full else 150
    J = [("rand_page", "-", r, -1) for r in range(100 if a.full else 20)] + [("rand_sect", "-", r, -1) for r in range(100 if a.full else 20)]
    J += [(v, f, o, sg) for f in ("plain", "cipher") for o in range(0, len(_C13["LP1"][f]), st) for v in ("page", "sect") for sg in (-1, 1)]
    J += [("align", "plain", o, sg) for o in range(0, 150, 1 if a.full else 25) for sg in (-1, 1)]
    with Pool(2) as pool: R = pool.map(_e31_job, J, chunksize=8)
    G = collections.defaultdict(list)
    for r in R: G[(r[1], r[2])].append(r[0])
    for k, v in sorted(G.items()): print(f"   {k[0]:9s} {k[1]:6s} n={len(v):5d} LM srednje {np.mean(v):.3f} max {max(v):.3f}")
    print("   ispravan engleski (ista mjera) ≈ −4,4")

# ---------------------------------------------------------------- E32
def cmd_e32(a):
    import sympy, collections
    S = segments(); U = np.concatenate([runes(x) for x in S[:55]]); G0 = U[:729].reshape(27, 27)
    D8 = [(0, 1), (1, 0), (1, 1), (1, -1), (0, -1), (-1, 0), (-1, -1), (-1, 1)]
    ph = {n: int(sympy.totient(n)) for n in range(1, 29)}; mu = {n: int(sympy.mobius(n)) for n in range(1, 29)}
    def keys(G):
        out = set()
        for r in range(27):
            for c in range(27):
                for dr, dc in D8:
                    if not (0 <= r + 2*dr < 27 and 0 <= c + 2*dc < 27): continue
                    x, y, z = G[r, c], G[r+dr, c+dc], G[r+2*dr, c+2*dc]
                    for tr in (0, 1):
                        k = [x, ph[y] if (tr and y > 0) else y, z]
                        if 0 in k: continue
                        q = sum(mu[ph[v]] for v in k) % 3; out.add(tuple(k[q:] + k[:q]))
        return sorted(out)
    def segs(G, L):
        return np.array([[G[r + i*dr, c + i*dc] for i in range(L)] for r in range(27) for c in range(27) for dr, dc in D8
                         if 0 <= r + (L-1)*dr < 27 and 0 <= c + (L-1)*dc < 27])
    cnt = collections.Counter(tuple(w) for w in corpus_words(400000)); D = collections.defaultdict(set)
    for w, _ in cnt.most_common(5000): D[len(w)].add(sum(x * 29**i for i, x in enumerate(w)))
    def hits(G, L):
        Sg = segs(G, L); code = 29 ** np.arange(L); Dl = np.array(sorted(D[L]))
        return sum(int(np.isin(((Sg - np.array([k[i % 3] for i in range(L)])) % 29) @ code, Dl).sum()) for k in keys(G))
    k = [G0[13, 3], ph[G0[13, 4]], G0[13, 5]]; q = sum(mu[ph[v]] for v in k) % 3; k = k[q:] + k[:q]
    print("provjera (red 14, čvor st. 4–6, ciphertext st. 14–18):", "".join(LAT[(c - k[i % 3]) % 29] for i, c in enumerate(G0[13, 13:18])))
    nw = 16 if a.full else 4
    for L in (4, 5, 6):
        real = hits(G0, L); win = [hits(U[o:o+729].reshape(27, 27), L) for o in range(729, 729 * (nw + 1), 729)]
        print(f"L={L}: str. 0–2 → {real} engleskih riječi; {nw} drugih isječaka LP2: {np.mean(win):.0f} ± {np.std(win):.0f} (max {max(win)})")

# ---------------------------------------------------------------- E33
def cmd_e33(a):
    rng = np.random.default_rng(29); N = 12956
    P0 = np.concatenate(_lp1_sections()); eng = np.array([x for w in corpus_words(400000) for x in w])
    def st(Cc):
        u = np.bincount(Cc, minlength=29); d1 = np.bincount((Cc[1:] - Cc[:-1]) % 29, minlength=29)[1:]; d2 = np.bincount((Cc[2:] - Cc[:-2]) % 29, minlength=29)
        f = lambda h: ((h - h.sum() / len(h)) ** 2 / (h.sum() / len(h))).sum()
        return f(u), f(d1), f(d2), np.mean(Cc[1:] == Cc[:-1]) * 100
    LP2 = np.concatenate([runes(x) for x in segments()[:55]]); ob = np.array(st(LP2))
    MF = _math_families(3 * N, extra=True)
    def kg(t):
        M = 3 * N
        return {"slučajni": lambda: rng.integers(0, 29, M), "engleski running key": lambda: eng[(o := int(rng.integers(0, len(eng) - M))):o + M],
                "LP1 running key": lambda: np.resize(np.roll(P0, -int(rng.integers(0, len(P0)))), M), "heksa 0–15": lambda: rng.integers(0, 16, M),
                "decimalne 0–9": lambda: rng.integers(0, 10, M)}.get(t, lambda: np.resize(MF[t][int(rng.integers(0, 500)):], M))()
    print(f"LP2: unigram χ² {ob[0]:.1f} | Δ₁ χ² {ob[1]:.1f} | Δ₂ χ² {ob[2]:.1f} | dvojke {ob[3]:.2f} %")
    for t in ["slučajni", "engleski running key", "LP1 running key", "heksa 0–15", "decimalne 0–9", "φ(n)", "σ(n)", "d(n)", "n²", "trokutni",
              "pₙ²", "svaki 3. prosti", "svaki 5. prosti", "svaki 7. prosti", "2ⁿ", "znamenke π", "znamenke e"]:
        X = np.array([st(_encrypt_retry(np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N], kg(t), -1, rng=rng)) for _ in range(20 if a.full else 10)])
        m, sd = X.mean(0), X.std(0) + 1e-9; z = np.abs((ob[:3] - m[:3]) / sd[:3])
        print(f"   {t:22s} unigram {m[0]:6.1f} | Δ₁ {m[1]:5.1f} | Δ₂ {m[2]:5.1f} | dvojke {m[3]:.2f} | max |z| {z.max():5.1f} → {'spojivo' if z.max() < 3 else 'granično' if z.max() < 5 else 'ODBAČENO'}")

# ---------------------------------------------------------------- E34
def cmd_e34(a):
    rng = np.random.default_rng(34); KM = 60
    pages = [np.array(runes(x)) for x in segments()[:55]]; eng = np.array([x for w in corpus_words(400000) for x in w])[:2_000_000]
    E = np.array([np.bincount((eng[k:] - eng[:-k]) % 29, minlength=29) / (len(eng) - k) if k else np.ones(29) / 29 for k in range(KM + 1)])
    def Hp(pg):
        H = np.zeros((KM + 1, 29))
        for q in pg:
            for k in range(1, min(KM, len(q) - 1) + 1): H[k] += np.bincount((q[k:] - q[:-k]) % 29, minlength=29)
        return H
    def T(H): X = (H / H.sum(1, keepdims=True).clip(1) - 1/29) * (E - 1/29); return X[:, 1:].sum(1)
    Ho = Hp(pages); d1 = Ho[1] / Ho[1].sum()
    def mk():
        out = []
        for q in pages:
            x = np.empty(len(q), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(q) - 1, p=d1))) % 29; out.append(x)
        return out
    NL = np.array([T(Hp(mk())) for _ in range(300 if a.full else 80)]); mu, sd = NL.mean(0), NL.std(0); z = (T(Ho) - mu) / sd
    print(f"LP2: max Z_shape(p) za p=2..60 = {z[2:].max():.2f} (p={int(np.argmax(z[2:]))+2}); min {z[2:].min():.2f} (p={int(np.argmin(z[2:]))+2}); null 95. perc. max-stat {np.quantile(((NL[:,2:]-mu[2:])/sd[2:]).max(1), .95):.2f}")
    P0 = np.concatenate(_lp1_sections()); lens = [len(q) for q in pages]
    for per in (8, 16, 25, 40, 60):
        K = rng.integers(0, 29, per); out = []; j = 0
        Pt = np.roll(np.resize(P0, 12956 + len(P0)), -int(rng.integers(0, len(P0))))[:12956]
        for x in Pt:
            c = (x + K[j % per]) % 29
            while out and c == out[-1] and rng.random() < 0.8075: j += 1; c = (x + K[j % per]) % 29
            out.append(int(c)); j += 1
        print(f"   kontrola: periodički ključ p={per} + retry → Z_shape = {((T(Hp(np.split(np.array(out), np.cumsum(lens)[:-1]))) - mu) / sd)[per]:.1f}")

# ---------------------------------------------------------------- E35
def cmd_e35(a):
    import hashlib, base64, math, sympy
    from multiprocessing import Pool
    B = open(P("Dukotah_cicada3301", "liber-primus", "analysis", "round18", "L5-payload", "payload_resolved.bin"), "rb").read()
    x = np.frombuffer(B, dtype=np.uint8).astype(int); print(f"payload: {len(B)} B, SHA-256 {hashlib.sha256(B).hexdigest()[:16]}…")
    rng = np.random.default_rng(1)
    def st(v):
        c = np.bincount(v, minlength=256); q = c[c > 0] / len(v); return len(np.unique(v)), -(q * np.log2(q)).sum(), np.corrcoef(v[:-1], v[1:])[0, 1]
    o = st(x); R = np.array([st(rng.integers(0, 256, 256)) for _ in range(5000)])
    for i, nm in enumerate(["različitih", "entropija", "serijska kor."]):
        print(f"   {nm:14s} {o[i]:.4f}  slučajni: {R[:,i].mean():.4f} ± {R[:,i].std():.4f}")
    xb = int.from_bytes(B, "big"); print(f"   big-endian: paran={xb % 2 == 0}, prost={sympy.isprime(xb)}")
    arm = open(P("Dukotah_cicada3301", "corpus", "A-primary-artifacts", "pgp", "keys", "cicada-3301-pubkey.keyserver.ubuntu.com.asc"), encoding="utf-8", errors="ignore").read()
    body = "".join(l for l in arm.split("BLOCK-----")[1].split("-----END")[0].strip().splitlines() if l and ":" not in l and not l.startswith("="))
    raw = base64.b64decode(body); i = 0
    while i < len(raw):
        h = raw[i]; i += 1
        if h & 0x40:
            tag = h & 0x3f; l = raw[i]; i += 1
            if 192 <= l < 224: l = ((l - 192) << 8) + raw[i] + 192; i += 1
        else:
            tag = (h >> 2) & 0xf; ln = [1, 2, 4, 0][h & 3]; l = int.from_bytes(raw[i:i+ln], "big"); i += ln
        pk = raw[i:i+l]; i += l
        if tag in (6, 14) and pk[0] == 4 and pk[5] in (1, 2, 3):
            bl = int.from_bytes(pk[6:8], "big"); n = int.from_bytes(pk[8:8+(bl+7)//8], "big"); j = 8 + (bl+7)//8
            e = int.from_bytes(pk[j+2:j+2+(int.from_bytes(pk[j:j+2], "big")+7)//8], "big")
            for nm, sv in (("BE", xb), ("LE", int.from_bytes(B, "little"))):
                mb = pow(sv, e, n).to_bytes((n.bit_length()+7)//8, "big")
                print(f"   ključ tag {tag} ({n.bit_length()} b): gcd=1? {math.gcd(sv, n) == 1}; s^e mod n ({nm}) PKCS#1 v1.5? {mb[:2] == bytes([0, 1]) and mb[2] == 0xff}")
    S = segments()[:55]; tk = [t for x_ in S for t in x_ if isinstance(t, int) or t == "."]
    _C13.update(C=np.array([t for t in tk if t != "."]), SENTS=_sentences(tk), PT=np.array([sympy.isprime(v) for v in range(40000)])); _C13["N"] = len(_C13["C"])
    maps = {"mod": x % 29, "rej": x[x < 232] % 29, "hex": np.ravel(np.column_stack([x >> 4, x & 15]))}
    maps.update({k + "_rev": v[::-1].copy() for k, v in list(maps.items())}); _C13["FAM"] = {k: np.resize(v, len(v) + 16500) for k, v in maps.items()}
    J = [("fam", k, o, sg) for k, v in maps.items() for o in range(0, len(v), 1 if a.full else 32) for sg in (-1, 1)]
    with Pool(2) as pool: Rr = pool.map(_c13_job, J, chunksize=8)
    print(f"   kao ključ (retry-dekoder): {len(Rr)} konf.; max prime {max(r[0] for r in Rr):.3f}, max LM {max(r[1] for r in Rr):.3f} (null ≈ 0,13 / −8,86; ispravno ≈ 0,44 / −4,7)")

# ---------------------------------------------------------------- E36 / E37
def cmd_e36(a):
    import sympy, collections
    def rz(w):
        w = w.upper().replace("V", "U").replace("K", "C").replace("Q", "C"); out = []
        for t in w.split():
            while t:
                for L in sorted(LAT, key=len, reverse=True):
                    if t.startswith(L): out.append(LAT.index(L)); t = t[len(L):]; break
                else: t = t[1:]
        return out
    L_ = ["A WARNING", "WELCOME", "SOME WISDOM", "A KOAN", "THE LOSS OF DIVINITY", "AN INSTRUCTION", "AN END", "PARABLE", "INTUS", "DIVINITY",
          "CIRCUMFERENCE", "FIRFUMFERENFE", "LIBER PRIMUS", "WELCOME PILGRIM", "INSTAR", "EMERGENCE", "TOTIENT", "PRIMES"]
    g = lambda r: sum(PRIMES[i] for i in r); v = [g(rz(w)) for w in L_]
    for w, x in zip(L_, v): print(f"   {w:22s} {x:4d}  mod 29 = {x % 29:2d} ({LAT[x % 29]})  {'prost' if sympy.isprime(x) else ''}")
    cw = corpus_words(200000); byL = collections.defaultdict(list)
    for w in cw: byL[len(w)].append(w)
    rng = np.random.default_rng(3); ln = [len(rz(w)) for w in L_]
    nl = np.array([sum(g(byL[l][rng.integers(len(byL[l]))]) % 29 == 28 for l in ln) for _ in range(4000)])
    print(f"broj = 28 (ᛠ): {sum(x % 29 == 28 for x in v)} od {len(v)}; null {nl.mean():.2f} ± {nl.std():.2f}; p(≥) = {(np.sum(nl >= 1)+1)/4001:.2f}")

def cmd_e37(a):
    import re as _re
    from scipy.stats import chi2
    K = np.concatenate([runes(x) for x in segments()[:55]])
    fl = sorted([f for f in glob.glob(P("relikd_LiberPrayground", "pages", "p*.txt")) if not _re.search(r"p5[67]", f)], key=lambda f: int(_re.search(r"/p(\d+)", f).group(1)))
    R = np.array([IDX[c] for f in fl for c in open(f, encoding="utf-8").read() if c in IDX])
    print(f"relikd {len(R)} runa; razlika s krisyotam: {int(np.sum(R != K)) if len(R) == len(K) else 'različite duljine'}")
    dh = lambda v: np.bincount((v[1:] - v[:-1]) % 29, minlength=29)
    h = dh(K)[1:]; e = h.sum() / 28; print(f"χ²(Δ) = {((h-e)**2/e).sum():.1f}, p = {chi2.sf(((h-e)**2/e).sum(), 27):.3f}; Δ=2: {h[1]}, Δ=9: {h[8]}, Δ=17: {h[16]} (očekivano {e:.0f})")
    sec = [[]]
    for x_ in segments()[:55]:
        for t in x_:
            if isinstance(t, int): sec[-1].append(t)
            elif t == "$" and sec[-1]: sec.append([])
    M = np.array([dh(np.array(r))[1:] for r in sec if len(r) > 1]); Ee = M.sum(1, keepdims=True) * M.sum(0, keepdims=True) / M.sum()
    X = ((M - Ee) ** 2 / Ee).sum(); df = (M.shape[0] - 1) * 27; print(f"heterogenost Δ po sekcijama: χ² = {X:.1f}, df = {df}, p = {chi2.sf(X, df):.3f}")

# ---------------------------------------------------------------- E38
def _shape_setup(KM=60):
    pages = [np.array(runes(x)) for x in segments()[:55]]; eng = np.array([x for w in corpus_words(400000) for x in w])[:2_000_000]
    E = np.array([np.bincount((eng[k:] - eng[:-k]) % 29, minlength=29) / (len(eng) - k) if k else np.ones(29) / 29 for k in range(KM + 1)])
    def Hp(pg):
        H = np.zeros((KM + 1, 29))
        for q in pg:
            for k in range(1, min(KM, len(q) - 1) + 1): H[k] += np.bincount((q[k:] - q[:-k]) % 29, minlength=29)
        return H
    def T(H): X = (H / H.sum(1, keepdims=True).clip(1) - 1/29) * (E - 1/29); return X[:, 1:].sum(1)
    return pages, E, Hp, T

def cmd_e38(a):
    rng = np.random.default_rng(38); pages, E, Hp, T = _shape_setup(8)
    def z3(pg, reps):
        H = Hp(pg); d1 = H[1] / H[1].sum(); nl = []
        for _ in range(reps):
            sim = []
            for q in pg:
                x = np.empty(len(q), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(q) - 1, p=d1))) % 29; sim.append(x)
            nl.append(T(Hp(sim)))
        nl = np.array(nl); return ((T(H) - nl.mean(0)) / nl.std(0))
    r = 300 if a.full else 120
    print(f"Z₃ cijela knjiga {z3(pages, r)[3]:+.2f}; str. 0–26 {z3(pages[:27], r)[3]:+.2f}; 27–54 {z3(pages[27:], r)[3]:+.2f}; parne {z3(pages[0::2], r)[3]:+.2f}; neparne {z3(pages[1::2], r)[3]:+.2f}")
    P0 = np.concatenate(_lp1_sections()); lens = [len(q) for q in pages]
    H = Hp(pages); d1 = H[1] / H[1].sum()
    NL = []
    for _ in range(r):
        sim = []
        for q in pages:
            x = np.empty(len(q), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(q) - 1, p=d1))) % 29; sim.append(x)
        NL.append(T(Hp(sim)))
    NL = np.array(NL); mu, sd = NL.mean(0), NL.std(0)
    for mode in ("retry", "redraw"):
        zz = []
        for _ in range(10 if a.full else 5):
            Pt = np.roll(np.resize(P0, 12956 + len(P0)), -int(rng.integers(0, len(P0))))[:12956]; K = rng.integers(0, 29, 40000); out = []; j = 0
            for x in Pt:
                c = (x + K[j]) % 29
                while out and c == out[-1] and rng.random() < 0.8075:
                    if mode == "retry": j += 1; c = (x + K[j]) % 29
                    else: c = int(rng.integers(29))
                out.append(int(c)); j += 1
            zz.append(((T(Hp(np.split(np.array(out), np.cumsum(lens)[:-1]))) - mu) / sd)[3])
        print(f"   engleski + slučajni ključ + {mode}: Z₃ = {np.mean(zz):+.2f} ± {np.std(zz):.2f}")

# ---------------------------------------------------------------- slike
def _imgdir(a): return a.img or os.path.join(EXT, "..", "ext3", "cij", "2014", "Liber Primus", "liber primus images full")
def cmd_img(a):
    import io, json, hashlib, collections
    from PIL import Image
    D = _imgdir(a)
    if not os.path.isdir(D): print("nema mape sa slikama:", D, "(vidi upute na vrhu datoteke; --img MAPA)"); return
    m = json.load(open(P("Dukotah_cicada3301", "corpus", "A-primary-artifacts", "MANIFEST.json"), encoding="utf-8")); ref = {}
    for it in m["items"]:
        mm = re.search(r"liber primus images full/(\d\d)\.jpg", json.dumps(it))
        if mm and it.get("sha256"): ref[mm.group(1)] = it["sha256"]
    rows = []; ok = 0
    std = np.array([16,11,10,16,24,40,51,61,12,12,14,19,26,58,60,55,14,13,16,24,40,57,69,56,14,17,22,29,51,87,80,62,18,22,37,56,68,109,103,77,24,35,55,64,81,104,113,92,49,64,78,87,103,121,120,101,72,92,95,98,112,100,103,99], float)
    for f in sorted(glob.glob(D + "/*.jpg")):
        b = open(f, "rb").read(); k = os.path.basename(f)[:2]; ok += hashlib.sha256(b).hexdigest() == ref.get(k)
        im = Image.open(io.BytesIO(b)); sc = np.mean(np.array(im.quantization[0], float) / std * 100); q = round(100 - sc / 2 if sc <= 100 else 5000 / sc)
        ar = np.asarray(im.convert("RGB").resize((im.width // 4, im.height // 4)), dtype=int)
        red = np.mean((ar[..., 0] > 140) & (ar[..., 0] - ar[..., 1] > 60) & (ar[..., 0] - ar[..., 2] > 60))
        rows.append((int(k), q, len(im.quantization), len(b) - b.rfind(b"\xff\xd9") - 2, red, im.size))
    print(f"slika {len(rows)}; podudara se s Dukotah manifestom: {ok}; dimenzije {collections.Counter(r[5] for r in rows)}")
    print("kvaliteta/tablice:", dict(collections.Counter((r[1], r[2]) for r in rows)))
    print("LP2 sive (1 tablica), LP2 numeracija:", [r[0] - 17 for r in rows if r[0] >= 17 and r[2] == 1])
    print("podaci nakon EOI:", [(r[0], r[3]) for r in rows if r[3] > 0], "(kombinirana numeracija)")
    print("crvena tinta > 0,1 % (LP2 numeracija):", [(r[0] - 17, round(r[4] * 100, 2)) for r in rows if r[0] >= 17 and r[4] > 0.001])

def cmd_e40(a):
    from PIL import Image
    from scipy.stats import chi2_contingency
    D = _imgdir(a)
    if not os.path.isdir(D): print("nema mape sa slikama:", D); return
    sp = [q for q in range(56) if q != 50]; gray = np.array([len(Image.open(f"{D}/{17+q:02d}.jpg").quantization) == 1 for q in sp])
    S = segments()[:55]; PR = [np.array(runes(x)) for x in S]; WS = [words(x) for x in S]; rng = np.random.default_rng(40)
    def st(sel):
        A_ = [i for i in range(55) if sel[i]]; B_ = [i for i in range(55) if not sel[i]]
        dbl = lambda ix: sum(np.sum(PR[i][1:] == PR[i][:-1]) for i in ix) / sum(len(PR[i]) - 1 for i in ix)
        fr = lambda ix: np.mean(np.concatenate([PR[i] for i in ix]) == 0)
        uni = lambda ix: np.bincount(np.concatenate([PR[i] for i in ix]), minlength=29)
        two = lambda ix: np.mean([len(w) == 2 for i in ix for w in WS[i]])
        return {"dvojke": dbl(A_) - dbl(B_), "udio ᚠ": fr(A_) - fr(B_), "dvorunske": two(A_) - two(B_), "unigram χ²": chi2_contingency([uni(A_), uni(B_)])[0]}
    for title, sel in (("sive naspram boje", gray), ("LP2 0–15 naspram 16–55", np.array([q <= 15 for q in sp]))):
        o = st(sel); nl = [st(rng.permutation(sel)) for _ in range(1000 if a.full else 300)]; print(title)
        for k, v in o.items():
            x = np.array([n[k] for n in nl]); print(f"   {k:12s} {v:+9.4f}  p = {(np.sum(np.abs(x - x.mean()) >= abs(v - x.mean())) + 1) / (len(x) + 1):.3f}")

def cmd_e41(a):
    from scipy.stats import chi2_contingency
    rng = np.random.default_rng(41); S = segments()[:55]; lens = [len(runes(x)) for x in S]; N = sum(lens); P0 = np.concatenate(_lp1_sections())
    chi = lambda st: chi2_contingency(np.array([np.bincount(q, minlength=29) for q in np.split(st, np.cumsum(lens)[:-1])]))[0]
    ob = chi(np.concatenate([runes(x) for x in S])); print(f"LP2 χ²(stranice × rune) = {ob:.1f} (df 1512)")
    for mode in ("iid", "eng_retry"):
        v = []
        for _ in range(100 if a.full else 40):
            if mode == "iid": v.append(chi(rng.integers(0, 29, N))); continue
            Pt = np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N]; v.append(chi(_encrypt_retry(Pt, rng.integers(0, 29, 3 * N), -1, rng=rng)))
        v = np.array(v); print(f"   {mode:10s} {v.mean():.1f} ± {v.std():.1f}; P(≤ opaženo) = {(np.sum(v <= ob)+1)/(len(v)+1):.3f}")

# ---------------------------------------------------------------- E42
def cmd_e42(a):
    rng = np.random.default_rng(42); pages = [np.array(runes(x)) for x in segments()[:55]]; KM = 40 if a.full else 20
    COMB = [(j, k, s1, s2) for j in range(1, KM) for k in range(j + 1, KM + 1) for s1 in (1, -1) for s2 in (1, -1)]
    def iocs(pg):
        out = np.zeros(len(COMB))
        for idx, (j, k, s1, s2) in enumerate(COMB):
            h = np.zeros(29)
            for q in pg:
                if len(q) > k: h += np.bincount((q[k:] - s1 * q[k-j:len(q)-j] - s2 * q[:len(q)-k]) % 29, minlength=29)
            out[idx] = (h * (h - 1)).sum() / (h.sum() * (h.sum() - 1))
        return out
    H1 = sum(np.bincount((q[1:] - q[:-1]) % 29, minlength=29) for q in pages); d1 = H1 / H1.sum()
    def mk():
        out = []
        for q in pages:
            x = np.empty(len(q), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(q) - 1, p=d1))) % 29; out.append(x)
        return out
    ob = iocs(pages); NL = np.array([iocs(mk()) for _ in range(300 if a.full else 40)]); mu, sd = NL.mean(0), NL.std(0)
    z = (ob - mu) / sd; fw = ((NL - mu) / sd).max(1)
    print(f"{len(COMB)} kombinacija (j<k≤{KM}); LP2 max z = {z.max():.2f} {COMB[int(np.argmax(z))]}; null max-stat {fw.mean():.2f} ± {fw.std():.2f}; family-wise p = {(np.sum(fw >= z.max())+1)/(len(fw)+1):.2f}")
    P0 = np.concatenate(_lp1_sections()); lens = [len(q) for q in pages]
    for (j, k, s1, s2) in ((1, 2, 1, 1), (3, 7, 1, -1), (5, 17, 1, 1)):
        if k > KM: continue
        K = list(rng.integers(0, 29, k))
        while len(K) < 40000: K.append((s1 * K[-j] + s2 * K[-k]) % 29)
        Pt = np.roll(np.resize(P0, 12956 + len(P0)), -int(rng.integers(0, len(P0))))[:12956]
        Cc = _encrypt_retry(Pt, np.array(K), -1, rng=rng)
        print(f"   kontrola LFG ({j},{k},{s1:+d},{s2:+d}) + retry: z = {((iocs(np.split(Cc, np.cumsum(lens)[:-1])) - mu) / sd)[COMB.index((j, k, s1, s2))]:.1f}")

# ---------------------------------------------------------------- E43–E47 (ciklus 18)
def _clean_lines(a, thr=110, red=None):
    from scipy import ndimage
    ink = a < thr if red is None else (a < thr) | red
    lab, _ = ndimage.label(ink); objs = ndimage.find_objects(lab); clean = ink.copy()
    for i, o in enumerate(objs):
        if (o[0].stop - o[0].start) > 140 or (o[1].stop - o[1].start) > 140: clean[o][lab[o] == i + 1] = False
    on = clean.sum(1) > 3; lines = []; y = 0
    while y < len(on):
        if on[y]:
            y0 = y
            while y < len(on) and on[y]: y += 1
            if y - y0 > 25: lines.append((y0, y))
        else: y += 1
    return clean, lines

def _page_glyphs(D, n):
    from PIL import Image
    from scipy import ndimage
    a = np.asarray(Image.open(f"{D}/{17+n:02d}.jpg").convert("L"), dtype=int); clean, lines = _clean_lines(a); res = []
    for y0, y1 in lines:
        band = clean[y0:y1]; lb, _ = ndimage.label(band); comps = sorted([[sl[1].start, sl[1].stop, sl[0].start, sl[0].stop] for sl in ndimage.find_objects(lb)]); mg = []
        for c in comps:
            if mg and c[0] < mg[-1][1] - 2: m = mg[-1]; m[1] = max(m[1], c[1]); m[2] = min(m[2], c[2]); m[3] = max(m[3], c[3])
            else: mg.append(list(c))
        res.append([np.asarray(Image.fromarray(band[a0:a1, x0:x1].astype(np.uint8) * 255).resize((24, 32), Image.BILINEAR), dtype=np.float32).ravel() / 255
                    for x0, x1, a0, a1 in mg if (a1 - a0) > 0.5 * (y1 - y0)])
    return res

def _tlines(n):
    L = [[]]
    for x in segments()[n if n <= 49 else n - 1]:
        if x == "/": L.append([])
        elif isinstance(x, int): L[-1].append(x)
    return [l for l in L if l]

def _e43_page(args):
    D, n = args; G = _page_glyphs(D, n); T = _tlines(n)
    if len(G) != len(T): return []
    return [(n, li, ci, lab, im) for li, (g, t) in enumerate(zip(G, T)) if len(g) == len(t) for ci, (im, lab) in enumerate(zip(g, t))]

def cmd_e43(a):
    import collections
    from multiprocessing import Pool
    D = _imgdir(a)
    if not os.path.isdir(D): print("nema mape sa slikama:", D); return
    pages = [n for n in range(56) if n != 50] if a.full else [n for n in range(0, 56, 3) if n != 50]
    with Pool(2) as pool: data = [d for r in pool.map(_e43_page, [(D, n) for n in pages]) for d in r]
    X = np.array([d[4] for d in data]); y = np.array([d[3] for d in data]); pg = np.array([d[0] for d in data]); li = np.array([d[1] for d in data]); ci = np.array([d[2] for d in data])
    pred = np.empty(len(y), int)
    for n in np.unique(pg):
        tr = pg != n; C = np.array([X[tr & (y == r)].mean(0) if np.any(tr & (y == r)) else np.full(X.shape[1], 9.) for r in range(29)])
        te = np.nonzero(pg == n)[0]; pred[te] = ((X[te, None, :] - C[None]) ** 2).sum(2).argmin(1)
    bad = pred != y; cnt = collections.Counter(zip(pg[bad], li[bad])); shift = {k for k, v in cnt.items() if v >= 3}
    ok = np.array([(p_, l_) not in shift for p_, l_ in zip(pg, li)])
    print(f"provjereno glifova {len(y)} ({len(np.unique(pg))} stranica); slaganje {np.mean(~bad):.4f}; bez redaka s pomakom segmentacije {sorted(shift)}: {np.mean(~bad[ok]):.5f} ({int((bad & ok).sum())} izoliranih neslaganja)")
    for i in np.nonzero(bad & ok)[0]: print(f"   str. {pg[i]} redak {li[i]+1} položaj {ci[i]+1}: transkripcija {LAT[y[i]]} → slika {LAT[pred[i]]}")
    pos = {(int(p_), int(l_), int(c_)): (int(t_), int(q_)) for p_, l_, c_, t_, q_ in zip(pg, li, ci, y, pred)}
    dbl = [(k, v) for k, v in pos.items() if (k[0], k[1], k[2] - 1) in pos and pos[(k[0], k[1], k[2] - 1)][0] == v[0]]
    print(f"dvojke u provjerenim retcima: {len(dbl)}; potvrđene slikom (obje rune): {sum(1 for k, v in dbl if v[1] == v[0] and pos[(k[0], k[1], k[2]-1)][1] == v[0])}")
    np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)), "e43_templates.npz"), C=np.array([X[y == r].mean(0) for r in range(29)]))

def cmd_e44(a):
    from PIL import Image
    from scipy import ndimage
    D = _imgdir(a)
    if not os.path.isdir(D): print("nema mape sa slikama:", D); return
    tp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e43_templates.npz")
    if not os.path.exists(tp): print("prvo pokreni e43 (predlošci runa)"); return
    C = np.load(tp)["C"]; heads = []
    for n in (0, 3, 6, 7, 8, 15, 23, 27, 33, 39, 40, 53, 54):
        ar = np.asarray(Image.open(f"{D}/{17+n:02d}.jpg").convert("RGB"), dtype=int)
        red = ndimage.binary_closing((ar[..., 0] > 120) & (ar[..., 0] - ar[..., 1] > 50) & (ar[..., 0] - ar[..., 2] > 50))
        lab, _ = ndimage.label(red); rows = {}
        for o in sorted([o for o in ndimage.find_objects(lab) if 40 < (o[0].stop - o[0].start) <= 180], key=lambda o: o[0].start):
            k = next((k for k in rows if abs(k - o[0].start) < 50), None); rows.setdefault(k if k is not None else o[0].start, []).append(o)
        st = runes(segments()[n if n <= 49 else n - 1])
        for k in sorted(rows):
            mg = []
            for o in sorted(rows[k], key=lambda o: o[1].start):
                if mg and o[1].start < mg[-1][3] - 2: m = mg[-1]; mg[-1] = (min(m[0], o[0].start), max(m[1], o[0].stop), m[2], max(m[3], o[1].stop))
                else: mg.append((o[0].start, o[0].stop, o[1].start, o[1].stop))
            H = max(m[1] - m[0] for m in mg)
            seq = [int(((C - np.asarray(Image.fromarray(red[y0:y1, x0:x1].astype(np.uint8) * 255).resize((24, 32), Image.BILINEAR), dtype=np.float32).ravel() / 255) ** 2).sum(1).argmin())
                   for y0, y1, x0, x1 in mg if (y1 - y0) > 0.5 * H]
            if len(seq) < 3: continue
            h, i = min((sum(u != v for u, v in zip(seq, st[j:j+len(seq)])), j) for j in range(len(st) - len(seq) + 1))
            print(f"   str. {n:2d}: {len(seq):2d} crvenih runa {'-'.join(LAT[x] for x in seq)} → transkripcija od rune {i}, razlika {h}")
            if h <= max(1, len(seq) // 6): heads.append((n, i, len(seq)))
    print(f"pouzdano locirano {len(heads)} crvenih skupina")

def cmd_e45(a):
    from PIL import Image
    from scipy import ndimage
    D = _imgdir(a)
    if not os.path.isdir(D): print("nema mape sa slikama:", D); return
    R = []
    for n in [n for n in range(56) if n != 50]:
        im = Image.open(f"{D}/{17+n:02d}.jpg"); clean, lines = _clean_lines(np.asarray(im.convert("L"), dtype=int))
        if len(lines) < 4: continue
        hs, ws = [], []
        for y0, y1 in lines:
            lb, _ = ndimage.label(clean[y0:y1])
            for sl in ndimage.find_objects(lb):
                if (sl[0].stop - sl[0].start) > 0.5 * (y1 - y0): hs.append(sl[0].stop - sl[0].start); ws.append(sl[1].stop - sl[1].start)
        R.append(dict(n=n, gray=len(im.quantization) == 1, h=np.median(hs), w=np.median(ws), pitch=np.median(np.diff([l[0] for l in lines])), rpl=np.mean([len(t) for t in _tlines(n)])))
    rng = np.random.default_rng(45)
    for title, f in (("serija 0–15 / 16–55", lambda r: r["n"] <= 15), ("sive / boje", lambda r: r["gray"])):
        print(title)
        for k in ("h", "w", "pitch", "rpl"):
            va = np.array([r[k] for r in R if f(r)]); vb = np.array([r[k] for r in R if not f(r)]); d = va.mean() - vb.mean(); al = np.concatenate([va, vb])
            nl = [(lambda q: q[:len(va)].mean() - q[len(va):].mean())(rng.permutation(al)) for _ in range(3000)]
            print(f"   {k:6s} {va.mean():7.1f} / {vb.mean():7.1f}  p = {(np.sum(np.abs(nl) >= abs(d))+1)/3001:.4f}")

def cmd_e46(a):
    rng = np.random.default_rng(46); pages, E, Hp, T = _shape_setup(8); lens = [len(q) for q in pages]; P0 = np.concatenate(_lp1_sections())
    H = Hp(pages); d1 = H[1] / H[1].sum(); NL = []
    for _ in range(150 if a.full else 60):
        sim = []
        for q in pages:
            x = np.empty(len(q), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(q) - 1, p=d1))) % 29; sim.append(x)
        NL.append(T(Hp(sim)))
    NL = np.array(NL); mu, sd = NL.mean(0), NL.std(0); print(f"LP2 Z₃ = {((T(H) - mu) / sd)[3]:+.2f}")
    for mech in ("C_i += C_{i-3}", "C_i += P_{i-3}", "C_i -= P_{i-3}", "K_i = K_{i-3}", "K_i = -K_{i-3}"):
        for eps in (0.05, 0.15):
            zz = []
            for _ in range(4 if a.full else 2):
                N = 12956; Pt = np.roll(np.resize(P0, N + len(P0)), -int(rng.integers(0, len(P0))))[:N]; K = rng.integers(0, 29, 3 * N); out = []; Ku = []; j = 0
                for i, x in enumerate(Pt):
                    k = K[j]
                    if i >= 3 and mech.startswith("K") and rng.random() < eps: k = Ku[i-3] if mech == "K_i = K_{i-3}" else (-Ku[i-3]) % 29
                    c = (x + k) % 29
                    if i >= 3 and mech.startswith("C") and rng.random() < eps: c = (c + {"C_i += C_{i-3}": out[i-3], "C_i += P_{i-3}": Pt[i-3], "C_i -= P_{i-3}": -Pt[i-3]}[mech]) % 29
                    while out and c == out[-1] and rng.random() < 0.8075: j += 1; c = (x + K[j]) % 29; k = K[j]
                    out.append(int(c)); Ku.append(int(k)); j += 1
                zz.append(((T(Hp(np.split(np.array(out), np.cumsum(lens)[:-1]))) - mu) / sd)[3])
            print(f"   {mech:16s} ε={eps:.2f}: Z₃ = {np.mean(zz):+.1f}")

def cmd_e47(a):
    rng = np.random.default_rng(47); pages = [np.array(runes(x)) for x in segments()[:55]]; KM = 100 if a.full else 30
    eng = np.array([x for w in corpus_words(120000) for x in w])[:400000]
    COMB = [(j, k, s1, s2) for k in range(2, KM + 1) for j in range(1, k) for s1 in (1, -1) for s2 in (1, -1)]
    LQ = np.array([np.log(29 * (q := np.bincount((eng[k:] - s1 * eng[k-j:len(eng)-j] - s2 * eng[:len(eng)-k]) % 29, minlength=29) + 0.5) / q.sum()) for j, k, s1, s2 in COMB])
    def llr(pg):
        out = np.zeros(len(COMB))
        for i, (j, k, s1, s2) in enumerate(COMB):
            h = np.zeros(29)
            for q in pg:
                if len(q) > k: h += np.bincount((q[k:] - s1 * q[k-j:len(q)-j] - s2 * q[:len(q)-k]) % 29, minlength=29)
            out[i] = (h * LQ[i]).sum() / h.sum()
        return out
    H1 = sum(np.bincount((q[1:] - q[:-1]) % 29, minlength=29) for q in pages); d1 = H1 / H1.sum()
    def mk():
        out = []
        for q in pages:
            x = np.empty(len(q), int); x[0] = rng.integers(29); x[1:] = (x[0] + np.cumsum(rng.choice(29, len(q) - 1, p=d1))) % 29; out.append(x)
        return out
    ob = llr(pages); NL = np.array([llr(mk()) for _ in range(200 if a.full else 40)]); mu, sd = NL.mean(0), NL.std(0)
    z = (ob - mu) / sd; fw = ((NL - mu) / sd).max(1)
    print(f"{len(COMB)} kombinacija (k ≤ {KM}); LP2 max z = {z.max():.2f} {COMB[int(np.argmax(z))]}; null max-stat {fw.mean():.2f} ± {fw.std():.2f}; family-wise p = {(np.sum(fw >= z.max())+1)/(len(fw)+1):.3f}")
    P0 = np.concatenate(_lp1_sections()); lens = [len(q) for q in pages]
    for (j, k, s1, s2) in ((3, 7, 1, -1), (5, 17, 1, 1), (13, 29, -1, 1)):
        if k > KM: continue
        K = list(rng.integers(0, 29, k))
        while len(K) < 40000: K.append((s1 * K[-j] + s2 * K[-k]) % 29)
        Cc = _encrypt_retry(np.roll(np.resize(P0, 12956 + len(P0)), -int(rng.integers(0, len(P0))))[:12956], np.array(K), -1, rng=rng)
        print(f"   kontrola LFG ({j},{k},{s1:+d},{s2:+d}) + retry: z = {((llr(np.split(Cc, np.cumsum(lens)[:-1])) - mu) / sd)[COMB.index((j, k, s1, s2))]:.1f}")

# ---------------------------------------------------------------- E48 (ciklus 19): Cicadini artefakti 2012–2017 kao izvor ključa
def _e48_streams(a):
    import glob, re, base64
    A = P("Dukotah_cicada3301", "corpus", "A-primary-artifacts"); S = {}
    b = open(os.path.join(A, "2014", "signed_interconnectedness_decoded.bin"), "rb").read(); S["MP3 Interconnectedness"] = b
    for f in sorted(glob.glob(os.path.join(A, "signed-payloads", "*.bin"))): S["payload " + os.path.basename(f)] = open(f, "rb").read()
    for f in sorted(glob.glob(os.path.join(A, "2016-2017", "*.gif")) + glob.glob(os.path.join(A, "2017-*", "*.gif"))): S["GIF " + os.path.basename(f)] = open(f, "rb").read()
    sig = b""
    for f in sorted(glob.glob(os.path.join(A, "ibotpeaches", "messages", "*", "*.asc")) + glob.glob(os.path.join(A, "ibotpeaches", "messages", "*", "*", "*.asc"))):
        for blk in re.findall(r"-----BEGIN PGP SIGNATURE-----(.*?)-----END PGP SIGNATURE-----", open(f, encoding="utf-8", errors="ignore").read(), re.S):
            body = "".join(l for l in blk.strip().splitlines() if l and ":" not in l and not l.startswith("="))
            try: raw = base64.b64decode(body)
            except Exception: continue
            sig += raw[-512:] if len(raw) > 520 else raw
    S["PGP potpisi 2012–2015"] = sig
    S["2048-bitni podaci (E35)"] = open(P("Dukotah_cicada3301", "liber-primus", "analysis", "round18", "L5-payload", "payload_resolved.bin"), "rb").read()
    for f in sorted(glob.glob(os.path.join(_imgdir(a), "*.jpg"))):
        b = open(f, "rb").read(); j = b.find(b"\xff\xda"); L = int.from_bytes(b[j+2:j+4], "big"); S["LP slika " + os.path.basename(f)] = b[j + 2 + L: b.rfind(b"\xff\xd9")]
    return S

def _e48_map(b, mp, dtype=int):
    """Bajtovi → simboli 0–28. Ciklus 24: b5 se računa u dijelovima od 5 MiB (granice na 40 bita → iste skupine) bez int64 matrica
    (prije ≈ 64 B po bajtu: 560.13 → OOM radnika); rezultat identičan, dtype po izboru (uint8 za tokove od 10⁸)."""
    x = np.frombuffer(b, dtype=np.uint8)
    if mp == "b5":  # bitovi u skupinama po 5 (0–31), odbaci ≥ 29
        out = []
        for i in range(0, len(x), 5 << 20):
            bits = np.unpackbits(x[i:i + (5 << 20)]); bits = bits[:len(bits) // 5 * 5].reshape(-1, 5); v = np.zeros(len(bits), np.uint8)
            for j in range(5): v |= bits[:, j] << np.uint8(4 - j)
            out.append(v[v < 29])
        return np.concatenate(out).astype(dtype)
    return (x % 29 if mp == "mod" else x[x < 232] % 29).astype(dtype)

def _e58_key(path, mp):
    """Ciklus 24: tok ključa velike datoteke (560.13: 10⁸ simbola) kao uint8, izračunat jednom i spremljen u podaci/ckpt/kljucevi/,
    pa učitan s mmap → radnici dijele stranice (prije svaki radnik ≈ 11 GB za b5 → OOM i zastoj Poola)."""
    d = os.path.join(EXT, "..", "ckpt", "kljucevi"); os.makedirs(d, exist_ok=True)
    fn = os.path.join(d, f"{os.path.basename(path)}_{os.path.getsize(path)}_{mp}.npy")
    if not os.path.exists(fn):
        tmp = fn + f".{os.getpid()}.tmp.npy"; np.save(tmp, _e48_map(open(path, "rb").read(), mp, np.uint8)); os.replace(tmp, fn)
    return np.load(fn, mmap_mode="r")

def _e48_scan(C, k, sg, LP, W=30, nwin=20, start=0, back=False):
    """Iscrpni sken svih pomaka: S_w(o) = Σ log p_eng(C − K[o+…]); D_w(o) = S_w(o) + max_{d=0..3} D_{w−1}(o−d) (retry pomaci)."""
    L = len(k) - W * nwin - 100; D = None
    for w in range(nwin):
        Sx = np.zeros(L)
        for i in range(W):
            c = C[start + w * W + i]; Sx += LP[(c + sg * np.arange(29)) % 29][k[w * W + i: w * W + i + L]]
        if D is not None:
            Mx = D.copy()
            for d in (1, 2, 3): Mx[d:] = np.maximum(Mx[d:], D[:-d])
            if back: Mx[:-1] = np.maximum(Mx[:-1], D[1:])   # E49: ključ smije i „stati” (d = −1)
            Sx += Mx
        D = Sx
    o = int(np.argmax(D)); return float(D[o]), o

def cmd_e48(a):
    rng = np.random.default_rng(48); S = _e48_streams(a); segs = segments()[:55]
    C = np.array([x for s in segs for x in runes(s)]); BND = np.cumsum([0] + [len(runes(s)) for s in segs]); N = len(C)
    eng = np.array([x for w in corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
    pD = np.bincount((eng[1:] - eng[:-1]) % 29, minlength=29) / (len(eng) - 1)
    conv = lambda x, y: sum(x[i] * np.roll(y, i) for i in range(29))
    def filt(k):
        q = conv(pE, np.bincount(k, minlength=29) / len(k)); xu = 28 + N * 29 * ((q - 1/29) ** 2).sum()
        qd = conv(pD, np.bincount((k[1:] - k[:-1]) % 29, minlength=29) / (len(k) - 1))[1:]; qd /= qd.sum(); return xu, 27 + (N - 141) * 28 * ((qd - 1/28) ** 2).sum()
    print("(1) analitički filtar (očekivani χ² LP2-a uz engleski + taj ključ; LP2 ima unigram 26,4, Δ 41,4; prolaz: < 45 i < 60):")
    keep = []
    for nm, b in S.items():
        for mp in ("mod", "rej", "b5"):
            xu, xd = filt(_e48_map(b, mp)); ok = xu < 45 and xd < 60
            if ok: keep.append((nm, mp))
            if not nm.startswith("LP slika"): print(f"   {nm[:44]:44s} {len(b):8d} B {mp}: unigram {xu:6.1f} Δ {xd:5.1f} {'✔' if ok else '✘'}")
    print(f"   LP slike (75 × 3 preslikavanja): prolazi {sum(1 for n, _ in keep if n.startswith('LP slika'))} / 225 (JPEG entropijski podaci nisu ravni)")
    P0 = np.concatenate(_lp1_sections()); kp = _e48_map(S["PGP potpisi 2012–2015"], "mod")
    for sg in (-1, 1):
        Cc = _encrypt_retry(P0[:700], kp[9000:], sg, rng=np.random.default_rng(5)); s1, o1 = _e48_scan(Cc, kp, sg, LP); s0, _ = _e48_scan(C, kp, sg, LP)
        print(f"(2) pozitivna kontrola (LP1 engleski šifriran PGP tokom od pomaka 9000 uz retry, predznak {sg:+d}): rezultat {s1:.1f} (kraj puta {o1}) vs pravi LP2 {s0:.1f} → margina {s1-s0:+.0f}")
    def nullmax(L, sg, start, nwin, reps=2): return max(_e48_scan(C, rng.integers(0, 29, L), sg, LP, nwin=nwin, start=start)[0] for _ in range(reps))
    G = []
    for nm, b in S.items():
        if nm.startswith("LP slika") and not a.full and not any(n == nm for n, _ in keep): continue
        for mp in ("mod", "rej", "b5"):
            k = _e48_map(b, mp)
            if len(k) < 1000: continue
            for sg in (-1, 1): s, o = _e48_scan(C, k, sg, LP); G.append((s - nullmax(len(k), sg, 0, 20), nm, mp, sg, o))
    G.sort(reverse=True)
    print(f"(3) iscrpni sken SVIH pomaka, jedan ključ preko LP2 od str. 0: {len(G)} testova; najveće margine nad nul-maksimumom (kontrola ≈ +290):")
    for g in G[:3]: print(f"   {g[0]:+6.1f}  {g[1][:40]} {g[2]} {g[3]:+d}")
    SS = []
    for p in range(55):
        im = 17 + p if p < 50 else 18 + p; nm = f"LP slika {im:02d}.jpg"; nwin = min(20, (BND[p+1] - BND[p]) // 30 - 1)
        if nm not in S: continue
        for mp in ("mod", "rej"):
            k = _e48_map(S[nm], mp)
            for sg in (-1, 1): s, o = _e48_scan(C, k, sg, LP, nwin=nwin, start=BND[p]); SS.append((s - nullmax(len(k), sg, BND[p], nwin, 1), p, nm, mp, sg))
    SS.sort(reverse=True); print(f"(4) stranica n ↔ vlastita slika (bajtovi JPEG-a kao ključ, bilo koji pomak): {len(SS)} testova; max margina {SS[0][0]:+.1f} (str. {SS[0][1]}, {SS[0][2]})")
    pay = [n for n in S if n.startswith("payload")]
    def pages(kf):
        return np.array([max(_e48_scan(C, kf(c), s, LP, nwin=min(10, (BND[p+1] - BND[p]) // 30 - 1), start=BND[p])[0] for c in (0, 1) for s in (-1, 1)) for p in range(55)])
    nr = 90 if a.full else 36; NUL = np.array([pages(lambda c: rng.integers(0, 29, 991)) for _ in range(nr)])
    A_, B_ = NUL[:nr // 2], NUL[nr // 2:]; mu = A_.mean(0); sd = (A_ - mu).std()   # kalibracija na pola, test na drugoj polovici; skupni sd
    obs = max(((pages(lambda c, n=n: _e48_map(S[n], ("mod", "rej")[c])) - mu) / sd).max() for n in pay); nz = ((B_ - mu) / sd).max(1)
    trip = [nz[i:i+3].max() for i in range(0, len(nz) - 2, 3)]
    print(f"(5) svaka stranica neovisno, 3 LP hash-block payloada (991 B): max z {obs:.2f}; null (max 3×55 str.) medijan {np.median(trip):.2f} → p ≈ {np.mean(np.array(trip) >= obs):.2f}")
    if a.full:
        import sympy
        tk = [x for x_ in segs for x in x_ if isinstance(x, int) or x == "."]; SE = _sentences(tk); PV = np.array(PRIMES)
        R = []
        for nm, mp in keep:
            k = _e48_map(S[nm], mp)
            for o in np.linspace(0, max(len(k) - N - 3000, 0), 10).astype(int):
                for sg in (-1, 1):
                    d, lm = _beam_retry(C, np.resize(np.roll(k, -o), N + 3000), sg); pv = PV[d]
                    R.append((float(np.mean([sympy.isprime(int(pv[x].sum())) for x in SE])), lm, nm, mp, int(o), sg))
        pr = np.array([r[0] for r in R]); lm = np.array([r[1] for r in R])
        print(f"(6) retry beam-dekoder, {len(R)} dekodiranja: max prosti {pr.max():.3f}, max LM {lm.max():.3f} (null ≈ 0,13±0,025 / −8,86±0,03; ispravno ≈ 0,44 / −4,7)")


# ---------------------------------------------------------------- E49 (ciklus 20): artefakti 2012–2017 (cijhho123/cicada3301) + prošireni DP
def _cijdir(a): return os.path.join(EXT, "..", "ext3", "cij")

def _e49_enc(Pt, K, sg, stall=0.0, q=0.8075, rng=None):
    """Retry šifriranje uz mogućnost da ključ „stoji” (vjerojatnost stall po runi) — model F-interruptera."""
    rng = rng or np.random.default_rng(0); out = []; j = 0
    enc = (lambda p_, k: (p_ + k) % 29) if sg == -1 else (lambda p_, k: (p_ - k) % 29)
    for x in Pt:
        c = enc(x, K[j])
        while out and c == out[-1] and rng.random() < q: j += 1; c = enc(x, K[j])
        out.append(int(c))
        if rng.random() >= stall: j += 1
    return np.array(out)

def cmd_e49(a):
    import glob
    rng = np.random.default_rng(49); segs = segments()[:55]; C = np.array([x for s in segs for x in runes(s)]); N = len(C)
    eng = np.array([x for w in corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
    pD = np.bincount((eng[1:] - eng[:-1]) % 29, minlength=29) / (len(eng) - 1); conv = lambda x, y: sum(x[i] * np.roll(y, i) for i in range(29))
    def filt(k):
        q = conv(pE, np.bincount(k, minlength=29) / len(k)); xu = 28 + N * 29 * ((q - 1/29) ** 2).sum()
        qd = conv(pD, np.bincount((k[1:] - k[:-1]) % 29, minlength=29) / (len(k) - 1))[1:]; qd /= qd.sum(); return xu, 27 + (N - 141) * 28 * ((qd - 1/28) ** 2).sum()
    P0 = np.concatenate(_lp1_sections()); kk = rng.integers(0, 29, 300000)
    print("(1) pozitivna kontrola proširenog DP-a (ključ smije stati, d = −1): LP1 engleski, slučajni tok, pomak 123456")
    for stall in (0.0, 0.03, 0.08):
        Cc = _e49_enc(P0[:700], kk[123456:], -1, stall=stall, rng=rng)
        m = [_e48_scan(Cc, kk, -1, LP, back=b)[0] - _e48_scan(C, kk, -1, LP, back=b)[0] for b in (False, True)]
        print(f"   ključ stoji na {stall*100:3.0f} % runa: margina stari DP {m[0]:+5.0f} | prošireni DP {m[1]:+5.0f}")
    root = _cijdir(a); SKIP = (".docx", ".pdf", ".md", ".srt", ".xlsx", ".py", ".txt", ".mp4"); files = []
    for d in ["2012", "2013", "2014/additional images", "2015", "2016", "2017", "EXTRA WIKI PAGES"]:
        for f in glob.glob(os.path.join(root, d, "**", "*"), recursive=True):
            if os.path.isfile(f) and not f.lower().endswith(SKIP) and "MTS" not in f and os.path.getsize(f) >= 1500: files.append(f)
    files += glob.glob(os.path.join(root, "2012", "**", "*.txt"), recursive=True) + glob.glob(os.path.join(root, "2013", "**", "*.txt"), recursive=True)
    S = {os.path.relpath(f, root): open(f, "rb").read() for f in sorted(set(files))}
    if not S: print("   nema datoteka u", root, "— vidi zapis §64 (sparse checkout)"); return
    for k_, v in _e48_streams(a).items():
        if not k_.startswith("LP slika"): S["[Dukotah] " + k_] = v
    print(f"(2) {len(S)} izvora, {sum(len(v) for v in S.values())/1e6:.1f} MB (bez re-enkodiranih mp4 videa)")
    xs, ys = [], []
    for L in (2000, 10000, 50000, 250000, 1000000, 4000000):
        for sg in (-1, 1):
            for _ in range(6 if L < 1e6 else 3): xs.append(np.log(L)); ys.append(_e48_scan(C, rng.integers(0, 29, L), sg, LP, back=True)[0])
    b_, a_ = np.polyfit(xs, ys, 1); sd = np.std(np.array(ys) - (a_ + b_ * np.array(xs)))
    print(f"   kalibracija nule: max ≈ {a_:.1f} + {b_:.2f}·ln L (sd {sd:.1f}); pozitivna kontrola daje z ≈ +35")
    Z = []; nrej = 0
    for nm, raw in S.items():
        for mp in ("mod", "rej", "b5"):
            k = _e48_map(raw, mp)
            if len(k) < 1500: continue
            xu, xd = filt(k)
            if not (xu < 45 and xd < 60): nrej += 1; continue
            for sg in (-1, 1): Z.append(((_e48_scan(C, k, sg, LP, back=True)[0] - (a_ + b_ * np.log(len(k)))) / sd, nm, mp, sg, len(k)))
    Z.sort(reverse=True); zs = np.array([z[0] for z in Z])
    print(f"(3) iscrpni sken (svi pomaci, jedan ključ od str. 0): {len(Z)} skenova, {nrej} tokova odbijeno filtrom")
    for z in Z[:4]: print(f"   z {z[0]:+5.2f}  {z[1][:58]} {z[2]} {z[3]:+d} (L={z[4]})")
    print(f"   z: sredina {zs.mean():+.2f}, sd {zs.std():.2f}, max {zs.max():.2f} (očekivani max ≈ {np.sqrt(2*np.log(len(zs))):.2f})")
    if a.full:
        OS_ = os.path.join(root, "2013", "additional files", "Cicada OS", "cicados")
        _e49_pages(a, {"761.MP3": os.path.join(OS_, "AUDIO", "761.MP3"), "_560.00": os.path.join(OS_, "DATA", "_560.00"), "560.17": os.path.join(OS_, "DATA", "560.17"),
                       "folly": os.path.join(OS_, "tmp", "folly"), "Interconnectedness MP3": P("Dukotah_cicada3301", "corpus", "A-primary-artifacts", "2014", "signed_interconnectedness_decoded.bin")}, C, segs, LP)

def _e49_pages(a, FILES, C, segs, LP, nul_L=(3000, 1000000), reps=(3, 1)):
    """--full: svaka stranica neovisno, bilo koji pomak, prošireni DP; nula po stranici linearno u ln L (≈ 45 min za 5 velikih datoteka)."""
    rng = np.random.default_rng(4949); BND = np.cumsum([0] + [len(runes(s)) for s in segs]); NW = [min(10, (BND[p+1] - BND[p]) // 30 - 1) for p in range(55)]
    pages = lambda k, sg: np.array([_e48_scan(C, k, sg, LP, nwin=NW[p], start=BND[p], back=True)[0] for p in range(55)])
    nul = [(L, pages(rng.integers(0, 29, L), sg)) for L, r in zip(nul_L, reps) for sg in (-1, 1) for _ in range(r)]
    lo = np.mean([v for L, v in nul if L == nul_L[0]], 0); hi = np.mean([v for L, v in nul if L == nul_L[1]], 0)
    slope = (hi - lo) / np.log(nul_L[1] / nul_L[0]); mu = lambda L: lo + slope * np.log(L / nul_L[0]); sd = np.std(np.concatenate([v - mu(L) for L, v in nul]))
    best = []
    for nm, f in FILES.items():
        for mp in ("mod", "rej", "b5"):
            k = _e48_map(open(f, "rb").read(), mp)
            for sg in (-1, 1): z = (pages(k, sg) - mu(len(k))) / sd; best.append((z.max(), int(z.argmax()), nm, mp, sg))
    best.sort(reverse=True)
    print(f"(4) svaka stranica neovisno (prošireni DP), {len(best) * 55} testova; nula: nagib {slope.mean():.2f}/ln L, sd {sd:.1f}")
    for b in best[:3]: print(f"   max z {b[0]:+.2f} (str. {b[1]}) {b[2]} {b[3]} {b[4]:+d}")
    print(f"   očekivani max ≈ {np.sqrt(2 * np.log(len(best) * 55)):.2f}; pozitivna kontrola (10 prozora) ≈ +145 nat ≈ z 30")

# ---------------------------------------------------------------- E50 (ciklus 21): pikseli LP slika, lokalni filtar, krivulja snage, svaka stranica neovisno
def _e50_pix(a, n):
    from PIL import Image
    f = os.path.join(_imgdir(a), f"{n:02d}.jpg"); im = np.asarray(Image.open(f).convert("RGB")); g = np.asarray(Image.open(f).convert("L")).reshape(-1); rgb = im.reshape(-1)
    b5 = lambda bits: (lambda v: v[v < 29].astype(np.int64))(bits[:len(bits) // 5 * 5].reshape(-1, 5) @ (1 << np.arange(4, -1, -1)))
    return {"RGB mod29": (rgb % 29).astype(np.int64), "RGB rej": (rgb[rgb < 232] % 29).astype(np.int64), "siva mod29": (g % 29).astype(np.int64),
            "RGB LSB b5": b5(rgb & 1), "siva LSB b5": b5(g & 1), "R LSB b5": b5(im[..., 0].reshape(-1) & 1), "RGB bit1 b5": b5((rgb >> 1) & 1)}

def _e50_tools():
    segs = segments()[:55]; C = np.array([x for s in segs for x in runes(s)]); N = len(C); BND = np.cumsum([0] + [len(runes(s)) for s in segs])
    eng = np.array([x for w in corpus_words(300000) for x in w]); pE = np.bincount(eng, minlength=29) / len(eng); LP = np.log(pE + 1e-9)
    pD = np.bincount((eng[1:] - eng[:-1]) % 29, minlength=29) / (len(eng) - 1); conv = lambda x, y: sum(x[i] * np.roll(y, i) for i in range(29))
    def chis(pk, dk):
        q = conv(pE, pk); qd = conv(pD, dk)[1:]; qd /= qd.sum()
        return 28 + N * 29 * ((q - 1/29) ** 2).sum(), 27 + (N - 141) * 28 * ((qd - 1/28) ** 2).sum()
    def glob_f(k): return chis(np.bincount(k, minlength=29) / len(k), np.bincount((k[1:] - k[:-1]) % 29, minlength=29) / (len(k) - 1))
    def local_f(k, W=13000, step=1000):
        """Najravniji prozor od 13.000 runa ključa (E48/E49 filtar gledao je samo cijeli tok)."""
        if len(k) < W: return None
        nb = len(k) // step; kb = W // step                      # brojanje po blokovima (malo memorije), prozor = kb blokova
        d = np.append((k[1:] - k[:-1]) % 29, 0)
        cu = np.bincount(np.arange(nb * step) // step * 29 + k[:nb * step], minlength=nb * 29).reshape(nb, 29)
        cd = np.bincount(np.arange(nb * step) // step * 29 + d[:nb * step], minlength=nb * 29).reshape(nb, 29)
        cu = np.vstack([np.zeros(29), np.cumsum(cu, 0)]); cd = np.vstack([np.zeros(29), np.cumsum(cd, 0)])
        return min((chis((cu[b + kb] - cu[b]) / (kb * step), (cd[b + kb] - cd[b]) / (kb * step)) + (b * step,) for b in range(0, nb - kb + 1)), key=lambda x: x[0] + x[1] / 2)
    return C, N, BND, LP, glob_f, local_f

def _e49_sources(a):
    import glob
    root = _cijdir(a); SKIP = (".docx", ".pdf", ".md", ".srt", ".xlsx", ".py", ".txt", ".mp4"); files = []
    for d in ["2012", "2013", "2014/additional images", "2015", "2016", "2017", "EXTRA WIKI PAGES"]:
        for f in glob.glob(os.path.join(root, d, "**", "*"), recursive=True):
            if os.path.isfile(f) and not f.lower().endswith(SKIP) and "MTS" not in f and os.path.getsize(f) >= 1500: files.append(f)
    files += glob.glob(os.path.join(root, "2012", "**", "*.txt"), recursive=True) + glob.glob(os.path.join(root, "2013", "**", "*.txt"), recursive=True)
    S = {os.path.relpath(f, root): open(f, "rb").read() for f in sorted(set(files))}
    for k_, v in _e48_streams(a).items():
        if not k_.startswith("LP slika"): S["[Dukotah] " + k_] = v
    return S

def _e50_pages_all(a, C, BND, LP, glob_f):
    """--full: svaka stranica neovisno (6 prozora = 180 runa), bilo koji pomak, prošireni DP, za SVE globalno ravne tokove iz E49 (≈ 2 h na 2 jezgre)."""
    from multiprocessing import Pool
    S = _e49_sources(a); NW = [min(6, (BND[p+1] - BND[p]) // 30 - 1) for p in range(55)]
    J = [(nm, mp, sg) for nm, b in S.items() for mp in ("mod", "rej", "b5") for sg in (-1, 1)]
    J = [j for j in J if len(k := _e48_map(S[j[0]], j[1])) >= 1500 and (lambda g: g[0] < 45 and g[1] < 60)(glob_f(k))]
    rng = np.random.default_rng(5000); NL = [(L, sg, int(rng.integers(1 << 30))) for L in (3000, 100000, 3000000) for sg in (-1, 1) for _ in range(3 if L < 1e6 else 1)]
    pages = lambda k, sg: np.array([_e48_scan(C, k, sg, LP, nwin=NW[p], start=BND[p], back=True)[0] for p in range(55)])
    nul = [(L, pages(np.random.default_rng(r).integers(0, 29, L), sg)) for L, sg, r in NL]
    Ls = sorted(set(L for L, _ in nul)); B = np.polyfit(np.log(Ls), np.array([np.mean([v for l, v in nul if l == L], 0) for L in Ls]), 1)
    mu = lambda L: B[0] * np.log(L) + B[1]; sd = np.std(np.concatenate([v - mu(L) for L, v in nul]))
    Z = []
    for nm, mp, sg in J:
        k = _e48_map(S[nm], mp); z = (pages(k, sg) - mu(len(k))) / sd; Z.append((z.max(), int(z.argmax()), nm, mp, sg))
    Z.sort(reverse=True); print(f"(6) --full: svaka stranica neovisno, {len(Z)} tokova × 55 = {len(Z)*55} testova; max z {Z[0][0]:.2f} (očekivani ≈ {np.sqrt(2*np.log(len(Z)*55)):.2f}; rep je teži od normalnog → provjera dekodiranjem)")
    for z, p, nm, mp, sg in Z[:3]:
        k = _e48_map(S[nm], mp); s, o = _e48_scan(C, k, sg, LP, nwin=NW[p], start=BND[p], back=True); st = max(0, o - NW[p] * 30 - 2)
        d, lm = _beam_retry(C[BND[p]:BND[p] + 30 * NW[p]], np.resize(k[st:], 600), sg)
        print(f"   z {z:+.2f} str. {p} {nm[:48]} {mp} {sg:+d}: dekodirano LM {lm:.2f} (engleski ≈ −4,7; šum ≈ −8,9) → {''.join(LAT[x] for x in d)[:60]}")

def _e50_flat(a, glob_f, local_f):
    """E50(3): tokovi s LP2-ravnim prozorom od 13.000 runa (lokalni filtar), a koje globalni filtar odbija ili ih E48 zadano nije skenirao.
    Vraća (flat: ime → opis, getk: opis → ključni tok, S: E48 tokovi)."""
    import glob
    S = _e48_streams(a); root = _cijdir(a); flat = {}
    for n in range(75):
        for nm, k in _e50_pix(a, n).items():
            r = local_f(k[:3000000] if "mod29" in nm else k)
            if r and r[0] < 45 and r[1] < 60: flat[f"slika {n:02d} {nm}"] = ("pix", n, nm)
    for nm, b in S.items():
        for mp in ("mod", "rej", "b5"):
            k = _e48_map(b, mp); r = local_f(k); gf = glob_f(k)
            if r and r[0] < 45 and r[1] < 60 and (nm.startswith("LP slika") or not (gf[0] < 45 and gf[1] < 60)): flat[f"{nm} {mp}"] = ("e48", nm, mp)
    SKIP = (".docx", ".pdf", ".md", ".srt", ".xlsx", ".py", ".mp4")
    for f in sorted(glob.glob(os.path.join(root, "20*", "**", "*"), recursive=True) + glob.glob(os.path.join(root, "EXTRA WIKI PAGES", "**", "*"), recursive=True)):
        if not os.path.isfile(f) or f.lower().endswith(SKIP) or "MTS" in f or "Liber Primus/" in f or os.path.getsize(f) < 1500: continue
        if f.endswith(".txt") and not (os.sep + "2012" + os.sep in f or os.sep + "2013" + os.sep in f): continue
        for mp in ("mod", "rej", "b5"):
            k = _e48_map(open(f, "rb").read(), mp)
            if len(k) < 13000: continue
            gf = glob_f(k); r = local_f(k)
            if r and r[0] < 45 and r[1] < 60 and not (gf[0] < 45 and gf[1] < 60): flat[f"{os.path.relpath(f, root)} {mp}"] = ("file", f, mp)
    def getk(v): return _e50_pix(a, v[1])[v[2]] if v[0] == "pix" else _e48_map(S[v[1]], v[2]) if v[0] == "e48" else _e48_map(open(v[1], "rb").read(), v[2])
    return flat, getk, S

def cmd_e50(a):
    import glob
    rng = np.random.default_rng(50); C, N, BND, LP, glob_f, local_f = _e50_tools(); P0 = np.concatenate(_lp1_sections())
    print("(1) pikseli 75 originalnih LP slika (2400×3600), 7 preslikavanja, globalni filtar (prolaz: unigram < 45 i Δ < 60):")
    G = {}
    for n in range(75):
        for nm, k in _e50_pix(a, n).items(): G.setdefault(nm, []).append(glob_f(k))
    for nm, v in G.items():
        u = np.array(v); print(f"   {nm:12s} min unigram {u[:,0].min():7.1f} (medijan {np.median(u[:,0]):7.1f}), min Δ {u[:,1].min():6.1f} → prolazi {int(np.sum((u[:,0] < 45) & (u[:,1] < 60)))}/75")
    best = int(np.argmin([x[0] for x in G["siva LSB b5"]])); kb = _e50_pix(a, best)["siva LSB b5"]
    chi = lambda Cc: ((np.bincount(Cc, minlength=29) - len(Cc) / 29) ** 2 / (len(Cc) / 29)).sum()
    X = [chi(_e49_enc(np.roll(np.resize(P0, N), -int(rng.integers(len(P0)))), kb[int(rng.integers(0, len(kb) - 20000)):], -1, rng=rng)) for _ in range(10)]
    print(f"(2) kontrola: LP1 šifriran najravnijim pikselnim tokom (slika {best:02d}) → unigram χ² {np.mean(X):.0f} ± {np.std(X):.0f} (LP2: {chi(C):.1f}); globalni filtar je ispravan za cijeli tok, ali tok nije stacionaran")
    # (3) lokalni filtar
    flat, getk, S = _e50_flat(a, glob_f, local_f)
    print(f"(3) lokalni filtar (prozori od 13.000 runa, korak 1.000): {len(flat)} tokova ima LP2-ravan prozor, a globalni filtar ih je odbio ili nisu skenirani u E48 zadano")
    xs, ys = [], []
    for L in (2000, 10000, 50000, 250000, 1000000):
        for sg in (-1, 1):
            for _ in range(4): xs.append(np.log(L)); ys.append(_e48_scan(C, rng.integers(0, 29, L), sg, LP, back=True)[0])
    b_, a_ = np.polyfit(xs, ys, 1); sd = np.std(np.array(ys) - (a_ + b_ * np.array(xs)))
    Z = []
    for key, v in flat.items():
        k = getk(v)
        for sg in (-1, 1): Z.append(((_e48_scan(C, k, sg, LP, back=True)[0] - (a_ + b_ * np.log(len(k)))) / sd, key, sg))
    Z.sort(reverse=True); zs = np.array([z[0] for z in Z])
    print(f"(4) iscrpni sken tih tokova (prošireni DP): {len(Z)} skenova; z sredina {zs.mean():+.2f}, max {zs.max():.2f} (očekivani max ≈ {np.sqrt(2*np.log(len(Z))):.2f}; ključ ≈ +35)")
    for z in Z[:3]: print(f"   z {z[0]:+5.2f} {z[1][:64]} {z[2]:+d}")
    print("(5) krivulja snage skena (engleski LP1 umetnut u stranicu 3/20/40, slučajni tok 100.000):")
    kk = rng.integers(0, 29, 100000)
    for nw in (3, 4, 6, 10, 20):
        nul = [_e48_scan(C, rng.integers(0, 29, 100000), -1, LP, nwin=nw, start=BND[p], back=True)[0] for p in (3, 20, 40) for _ in range(6)]; hits = []
        for t in range(6):
            p = (3, 20, 40)[t % 3]; Cc = C.copy(); Cc[BND[p]:BND[p] + 30 * nw + 60] = _e49_enc(np.roll(P0, -int(rng.integers(len(P0))))[:30 * nw + 60], kk[50000:], -1, rng=rng)
            hits.append(_e48_scan(Cc, kk, -1, LP, nwin=nw, start=BND[p], back=True)[0])
        print(f"   {nw:2d} prozora ({30*nw:3d} runa): kontrola z {(np.mean(hits)-np.mean(nul))/np.std(nul):5.1f} (najslabija {(min(hits)-np.mean(nul))/np.std(nul):5.1f}); nul max z {(max(nul)-np.mean(nul))/np.std(nul):.1f}")
    if a.full: _e50_pages_all(a, C, BND, LP, glob_f)

# ---------------------------------------------------------------- E51
def _e51_lm(order, nwords=572154):
    """Runski n-gram (Witten-Bell) iz relikd baseline-rune-words. Tablica (30^(order−1), 29) s log p(x | zadnjih order−1 runa);
    simbol 29 u kontekstu = nepoznato (početak stranice) → koristi se kraći poznati kontekst."""
    return _lm_from(np.array([x for w in corpus_words(nwords) for x in w], dtype=np.int64), order)

def _lm_from(eng, order):
    """Witten-Bell runski n-gram iz niza runa (isti izračun kao _e51_lm; ciklus 33: i za druge jezike)."""
    eng = np.asarray(eng, np.int64)
    p = [None, np.bincount(eng, minlength=29).astype(float) + 1]; p[1] = (p[1] / p[1].sum())[None, :]
    for m in range(2, order + 1):                                   # p[m]: kontekst duljine m−1 u bazi 29
        code = np.zeros(len(eng) - m + 1, np.int64)
        for t in range(m): code = code * 29 + eng[t:len(eng) - m + 1 + t]
        cnt = np.bincount(code, minlength=29 ** m).reshape(29 ** (m - 1), 29).astype(float)
        lower = np.tile(p[m - 1], (29, 1))                          # sufiks konteksta (odbačen najstariji simbol)
        tot = cnt.sum(1, keepdims=True); T = (cnt > 0).sum(1, keepdims=True)
        p.append(np.where(tot > 0, (cnt + T * lower) / np.maximum(tot + T, 1), lower))
    if order == 1: return np.log(p[1]).astype(np.float32)
    nc = 30 ** (order - 1); out = np.zeros((nc, 29))
    for c in range(nc):
        d = [(c // 30 ** (order - 2 - t)) % 30 for t in range(order - 1)]; j = 0
        while j < order - 1 and d[order - 2 - j] != 29: j += 1      # duljina poznatog sufiksa
        idx = 0
        for t in range(order - 1 - j, order - 1): idx = idx * 29 + d[t]
        out[c] = p[j + 1][idx]
    return np.log(out).astype(np.float32)

def _c_lib(src, name):
    """Prevede C izvor (gcc/clang/cc) u podaci/ckpt/c/ — ime sadrži sažetak izvora i procesora — i vrati ctypes biblioteku, ili None (tada numpy)."""
    import ctypes, platform, shutil, subprocess, tempfile
    if os.environ.get("BEZ_C"): return None
    try: cpu = [l for l in open("/proc/cpuinfo", encoding="utf-8") if l.startswith(("flags", "model name"))][:2]
    except OSError: cpu = [platform.processor(), platform.machine()]
    d = os.path.join(os.path.dirname(os.path.abspath(EXT)), "ckpt", "c"); os.makedirs(d, exist_ok=True)
    f = os.path.join(d, f"{name}_{hashlib.sha256((src + ''.join(cpu)).encode()).hexdigest()[:16]}" + (".dll" if os.name == "nt" else ".so"))
    if not os.path.exists(f):
        cc = next((x for x in ("gcc", "clang", "cc") if shutil.which(x)), None)
        if cc is None: return None
        with tempfile.TemporaryDirectory(dir=d) as t:
            q = os.path.join(t, name + ".c"); open(q, "w", encoding="utf-8").write(src)
            if subprocess.run([cc, "-O3", "-march=native", "-shared"] + ([] if os.name == "nt" else ["-fPIC"]) + ["-o", q + ".out", q], capture_output=True).returncode: return None
            try: os.replace(q + ".out", f)
            except OSError: pass
    try: return ctypes.CDLL(f)
    except OSError: return None

# ---- C jezgre za E51/E53/E54/E56 i E65 (ciklus 32): iste ocjene kao numpy inačice (provjera: e69), ≈ 2–7× brže
_E51_C = r'''
// E51/E53/E54/E56 (isto kao _e51_core, nc > 1) i E65 (isto kao _e65_core). Kljuc: vrijednosti 0..28.
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static inline int m29(int x){ x%=29; return x<0?x+29:x; }
int e51_core(const int32_t *Cs,int n,const uint8_t *k,int L,int sg,const float *LM,int nc,const float *lq,int fint,int dl,const float *ld,int lo,int hi,float *out){
  int base=nc/30; float *D=malloc(4L*L),*B=malloc(4L*L); int32_t *H=malloc(4L*L),*G=malloc(4L*L); uint8_t *P=malloc(L),*Po=malloc(L),*M=calloc(L+8,1); uint8_t T[29];
  int32_t *NX=malloc(4L*nc); for(int h=0;h<nc;h++) NX[h]=(h%base)*30;
  for(int x=0;x<29;x++) T[x]=m29(Cs[0]+sg*x);
  for(int s=0;s<L;s++){ int p=T[k[s]]; P[s]=p; float v=LM[(nc-1)*29+p]; if(fint&&Cs[0]==0){ float c0=LM[(nc-1)*29]; if(c0>v){ v=c0; p=0; } } D[s]=v; H[s]=NX[nc-1]+p; }
  for(int i=1;i<n;i++){
    uint8_t *t=Po; Po=P; P=t; const uint8_t *q=k+i; for(int x=0;x<29;x++) T[x]=m29(Cs[i]+sg*x);
    for(int s=0;s<L;s++) P[s]=T[q[s]];
    #pragma GCC ivdep
    for(int s=0;s<L;s++){ B[s]=D[s]+LM[H[s]*29+P[s]]; G[s]=NX[H[s]]+P[s]; }
    for(int s=0;s<L;s++) M[s]=P[s]==Po[s];
    for(int s0=0;s0<L;s0+=8){ uint64_t u; memcpy(&u,M+s0,8); if(!u) continue; for(int s=s0;s<s0+8&&s<L;s++) if(M[s]) for(int r=1;r<=3&&s>=r;r++){
        if(r>1&&P[s]!=Po[s-r+1]) break;
        float c=D[s-r]+LM[H[s-r]*29+P[s]]+lq[r]; if(c>B[s]){ B[s]=c; G[s]=NX[H[s-r]]+P[s]; } } }
    for(int d=1;d<=dl;d++){
      #pragma GCC ivdep
      for(int s=d;s<L;s++){ float c=D[s-d]+LM[H[s-d]*29+P[s]]+ld[d]; int w=c>B[s]; B[s]=w?c:B[s]; G[s]=w?NX[H[s-d]]+P[s]:G[s]; } }
    if(fint&&Cs[i]==0){
      #pragma GCC ivdep
      for(int s=0;s<L-1;s++){ float c=D[s+1]+LM[H[s+1]*29]; int w=c>B[s]; B[s]=w?c:B[s]; G[s]=w?NX[H[s+1]]:G[s]; } }
    float *f=D; D=B; B=f; int32_t *h=H; H=G; G=h; }
  int j=lo; for(int s=lo+1;s<hi;s++) if(D[s]>D[j]) j=s;
  *out=D[j]; free(D);free(B);free(H);free(G);free(P);free(Po);free(M);free(NX); return j; }
int e65_core(const int32_t *Cs,int n,const uint8_t *k,int S,int lo,int W,int sg,const float *LM,int nc,int back,int BB,double logq,double l28,const float *lq,int nk,int v0,float *out){
  int base=nc/30; float *D=calloc(S,4),*B=malloc(4L*S); int32_t *H=malloc(4L*S),*G=malloc(4L*S); uint8_t T[29],T1[29],T2[29];
  int32_t *NX=malloc(4L*nc); for(int h=0;h<nc;h++) NX[h]=(h%base)*30;
  for(int s=0;s<S;s++){ D[s]=s>=lo&&s<lo+W?0.f:-1e9f; H[s]=nc-1; }
  float fq=(float)logq;
  for(int i=0;i<n;i++){
    const uint8_t *q=k+i; for(int x=0;x<29;x++){ T[x]=m29(Cs[i]+sg*x); T1[x]=i?m29(Cs[i-1]+sg*x):0; T2[x]=i+1<n?m29(Cs[i+1]+sg*x):0; }
    #pragma GCC ivdep
    for(int s=0;s<S;s++){ int p=T[q[s]]; B[s]=D[s]+LM[H[s]*29+p]; G[s]=NX[H[s]]+p; }
    if(!back&&i>0&&i<n-1&&Cs[i]!=Cs[i-1]) for(int s=0;s<S;s++) if(s+i+1<nk&&T2[q[s+1]]==T1[q[s]]){ double c=(double)(D[s]+fq)-l28; if(c>(double)B[s]){ B[s]=(float)c; G[s]=H[s]; } }
    if(back&&i>0) for(int s=0;s<S;s++){ int p=T[q[s]];
        for(int b=1;b<=BB&&s+b<S;b++){ if(s+i+b>=nk||p!=T1[q[s+b]]) break; float c=D[s+b]+LM[H[s+b]*29+p]+lq[b]; if(c>B[s]){ B[s]=c; G[s]=NX[H[s+b]]+p; } } }
    for(int s=0;s<S;s++) if(s+i<v0||s+i>=nk) B[s]=-1e9f;              /* ciklus 35 (G5): položaji izvan stvarnog ključa */
    float *f=D; D=B; B=f; int32_t *h=H; H=G; G=h; }
  int j=0; for(int s=1;s<S;s++) if(D[s]>D[j]) j=s;
  *out=D[j]; free(D);free(B);free(H);free(G);free(NX); return j; }
'''
_E51_CS = {}
def _e51_clib():
    if "lib" not in _E51_CS: _E51_CS["lib"] = _c_lib(_E51_C, "e51")
    return _E51_CS["lib"]

def _e51_corec(Cs, k, sg, LM, logq=float(np.log(0.8075)), lo=0, hi=None, fint=False, dl=0, logd=float(np.log(0.187))):
    """C inačica _e51_core (isti potpis i rezultat); bez biblioteke ili uz unigramski LM poziva numpy inačicu."""
    import ctypes
    lib = _e51_clib(); n = len(Cs); L = len(k) - n + 1; nc = LM.shape[0]
    if lib is None or nc < 30 or L < 1: return _e51_core(Cs, k, sg, LM, logq, lo, hi, fint, dl, logd)
    pt = lambda x: x.ctypes.data_as(ctypes.c_void_p); lm = np.ascontiguousarray(LM, np.float32)
    ku = np.ascontiguousarray(k, np.uint8); Cc = np.ascontiguousarray(Cs, np.int32); o = ctypes.c_float()
    lq = np.array([r * logq for r in range(4)], np.float32); ld = np.array([d * logd for d in range(dl + 1)], np.float32)
    j = lib.e51_core(pt(Cc), n, pt(ku), L, int(sg), pt(lm), nc, pt(lq), int(fint), int(dl), pt(ld), int(lo), int(L if hi is None else hi), ctypes.byref(o))
    return float(o.value), int(j)

def _e65_corec(Cs, k, sg, LM, mode, W, B=2, logq=float(np.log(0.8075)), v0=0):
    """C inačica _e65_core (isti potpis i rezultat)."""
    import ctypes
    lib = _e51_clib(); nc = LM.shape[0]
    if lib is None or nc < 30: return _e65_core(Cs, k, sg, LM, mode, W, B, logq, v0)
    pt = lambda x: x.ctypes.data_as(ctypes.c_void_p); lm = np.ascontiguousarray(LM, np.float32); n = len(Cs); nul = mode == "null"
    S = W if nul else W + B * n; ku = np.zeros(max(S + n + B + 2, len(k)), np.uint8); ku[:len(k)] = k; Cc = np.ascontiguousarray(Cs, np.int32)
    lq = np.array([b * logq for b in range(B + 1)], np.float32); o = ctypes.c_float()
    j = lib.e65_core(pt(Cc), n, pt(ku), S, 0 if nul else B * n, W, int(sg), pt(lm), nc, int(not nul), B, ctypes.c_double(logq), ctypes.c_double(np.log(28.0)), pt(lq), int(len(k)), int(v0), ctypes.byref(o))
    return float(o.value), int(j)

def _e51_scan(Cs, k, sg, LM, logq=float(np.log(0.8075)), block=1 << 18, fint=False, dl=0, logd=float(np.log(0.187))):
    """Vidi _e51_core. Dugi ključevi obrađuju se u blokovima od `block` stanja s preklopom 3n dolje (retry: s ovisi o s−3i … s)
    i, uz fint, nF gore (F-interrupter: s ovisi o s+1; nF = broj ᚠ na stranici), pa je rezultat egzaktno isti;
    nizovi ostaju u priručnoj memoriji (≈ 2,4× brže za L = 6 M)."""
    n = len(Cs); L = len(k) - n + 1; nF = int(np.sum(np.asarray(Cs) == 0)) if fint else 0   # ciklus 23 (B1): svi pomaci, i zadnjih 9
    if LM.shape[0] >= 30 and _e51_clib() is not None: block = min(block, 1 << 15)       # C jezgra: manji blokovi (rezultat isti zbog preklopa)
    if L <= 2 * block: return _e51_corec(Cs, k, sg, LM, logq, fint=fint, dl=dl, logd=logd)
    best = (-np.inf, 0); ov = (3 + dl) * n
    for a in range(0, L, block):
        a0 = max(0, a - ov); b = min(L, a + block); v, o = _e51_corec(Cs, k[a0:b + nF + n - 1], sg, LM, logq, lo=a - a0, hi=b - a0, fint=fint, dl=dl, logd=logd)
        if v > best[0]: best = (v, a0 + o)
    return best

def _e51_core(Cs, k, sg, LM, logq=float(np.log(0.8075)), lo=0, hi=None, fint=False, dl=0, logd=float(np.log(0.187))):
    """Iscrpni sken svih početnih pomaka uz Viterbi PO RUNI (E48–E50: DP po prozorima od 30 runa + unigram).
    Stanje s = j − i (j = pokazivač ključa za runu i); P_i(s) = dec(C_i, K[s+i]). Prijelaz s−r → s (r = 1..3 retry pokušaja)
    dopušten samo uz točan uvjet collision-retry pravila enc(P_i, K[s+i−v]) = C_{i−1}, v = 1..r, tj. P_i(s) = P_{i−1}(s−v+1)
    (≈ 1/29^r položaja → obrađuje se rijetko), uz kaznu r·log q. Ocjena: runski n-gram (_e51_lm) s poviješću najboljeg puta.
    E54 (dl > 0): Dukotahova konstrukcija V-DELETE — prije rune smije biti obrisano 1..dl runa zajedno sa simbolima ključa
    (neograničen prijelaz s−d → s, kazna d·log δ); tekst obrisanih runa se ne vidi.
    E53 (fint=True): LP1 konvencija F-interruptera — na C_i = ᚠ dopušten je i prijelaz s+1 → s (ključ ne napreduje), P_i = F.
    Vraća (max_s D, argmax s) za s ∈ [lo, hi). Memorija O(len(k)), bez (n × 29) matrica."""
    n = len(Cs); nc = LM.shape[0]; L = len(k) - n + 1; base = max(nc // 30, 1)
    ku = np.asarray(k, np.uint8); LMf = LM.ravel(); Cs = [int(x) for x in Cs]
    T = [((c + sg * np.arange(29)) % 29).astype(np.uint8) for c in range(29)]
    NX = ((np.arange(nc) % base) * 30).astype(np.int32) if nc > 1 else np.zeros(1, np.int32)
    P = T[Cs[0]].take(ku[:L]); H = np.full(L, nc - 1, np.int32); D = LMf.take(H * 29 + P)
    if fint and Cs[0] == 0:                                        # interrupter na prvoj runi: P = F
        c0 = LMf[(nc - 1) * 29]; w = c0 > D; D = np.where(w, c0, D); P0w = np.where(w, 0, P).astype(np.uint8)
    else: P0w = P
    if nc > 1: H = NX.take(H) + P0w
    for i in range(1, n):
        Po = P; P = T[Cs[i]].take(ku[i:i + L])
        best = D + LMf.take(H * 29 + P if nc > 1 else P); Hn = NX.take(H) + P if nc > 1 else H
        s = np.flatnonzero(P == Po)
        for r in (1, 2, 3):
            if r > 1: s = s[P[s] == Po[s - r + 1]]
            if len(s) == 0: break
            sv = s[s >= r]
            c = D[sv - r] + LMf[H[sv - r] * 29 + P[sv]] + r * logq; w = c > best[sv]; sw = sv[w]
            best[sw] = c[w]
            if nc > 1: Hn[sw] = NX[H[sw - r]] + P[sw]
        for d in range(1, dl + 1):                                 # V-DELETE: d obrisanih runa (i njihov ključ) prije rune i
            c = D[:-d] + LMf.take(H[:-d] * 29 + P[d:] if nc > 1 else P[d:]) + d * logd; w = np.flatnonzero(c > best[d:])
            best[w + d] = c[w]
            if nc > 1: Hn[w + d] = NX.take(H[w]) + P[w + d]
        if fint and Cs[i] == 0:                                    # F-interrupter: iz stanja s+1, P = F (0)
            c = D[1:] + (LMf.take(H[1:] * 29) if nc > 1 else LMf[0]); w = np.flatnonzero(c > best[:-1])
            best[w] = c[w]
            if nc > 1: Hn[w] = NX.take(H[w + 1])
        D = best; H = Hn
    hi = len(D) if hi is None else hi
    o = lo + int(np.argmax(D[lo:hi])); return float(D[o]), o

def _e51_path(Cs, k, sg, LM, s_end, logq=float(np.log(0.8075)), fint=False, dl=0, logd=float(np.log(0.187))):
    """Najbolji put za zadani krajnji pomak s_end: isti Viterbi na isječku ključa uz pamćenje odluka (r = retry, −1 = F-interrupter, 10+d = d brisanja).
    Vraća (početni pomak ključa, otvoreni tekst kao indeksi runa, broj retry koraka, broj F-interruptera)."""
    n = len(Cs); Cs = [int(x) for x in Cs]; nF = sum(x == 0 for x in Cs) if fint else 0
    lo = max(0, s_end - (3 + dl) * n); ks = np.asarray(k[lo:s_end + nF + n + 8], np.int32); L = len(ks) - n + 1
    LMf = LM.ravel(); nc = LM.shape[0]; base = max(nc // 30, 1); dec = lambda c, x: (c + sg * x) % 29
    P0 = dec(Cs[0], ks[:L]); D = LMf[(nc - 1) * 29 + P0].astype(float); F0 = np.zeros(L, bool)
    if fint and Cs[0] == 0: F0 = LMf[(nc - 1) * 29] > D; D = np.where(F0, LMf[(nc - 1) * 29], D); P0 = np.where(F0, 0, P0)
    H = (nc - 1) % base * 30 + P0 if nc > 1 else np.zeros(L, int)
    R = np.zeros((n, L), np.int8)
    for i in range(1, n):
        Pi = dec(Cs[i], ks[i:i + L]); Po = dec(Cs[i - 1], ks[i - 1:i - 1 + L]); Pn = Pi.copy()
        best = D + LMf[(H if nc > 1 else 0) * 29 + Pi]; src = np.arange(L)
        for s in range(L):
            for r in (1, 2, 3):
                if s < r or any(Pi[s] != Po[s - v + 1] for v in range(1, r + 1)): continue
                c = D[s - r] + LMf[(H[s - r] if nc > 1 else 0) * 29 + Pi[s]] + r * logq
                if c > best[s]: best[s] = c; src[s] = s - r; R[i, s] = r
            for d_ in range(1, dl + 1):
                if s < d_: continue
                c = D[s - d_] + LMf[(H[s - d_] if nc > 1 else 0) * 29 + Pi[s]] + d_ * logd
                if c > best[s]: best[s] = c; src[s] = s - d_; R[i, s] = 10 + d_
            if fint and Cs[i] == 0 and s + 1 < L:
                c = D[s + 1] + LMf[(H[s + 1] if nc > 1 else 0) * 29]
                if c > best[s]: best[s] = c; src[s] = s + 1; R[i, s] = -1; Pn[s] = 0
        H = (H[src] % base) * 30 + Pn if nc > 1 else H; D = best
    s = s_end - lo; out = []; nr = ni = 0
    for i in range(n - 1, 0, -1):
        r = int(R[i, s])
        if r == -1: out.append(0); ni += 1; s += 1
        elif r >= 10: out.append(int(dec(Cs[i], ks[s + i]))); s -= r - 10
        else: out.append(int(dec(Cs[i], ks[s + i]))); nr += r; s -= r
    out.append(0 if F0[s] else int(dec(Cs[0], ks[s]))); return lo + s, np.array(out[::-1]), int(nr), int(ni)

_E51 = {}
def _e51_lmx():
    """LM za skenove E51-obitelji: engleski kvadrigram (_e51_lm) ili, uz E51_LM=multi, višejezični iz svih jezika UDHR u latinici (ciklus 35, §118)."""
    if os.environ.get("E51_LM") == "multi": return _lm_from(np.concatenate([_e68_runes(t) for t in _udhr_texts().values()]), 4)
    return _e51_lm(4)

def _e51_init(ext, img):
    """Inicijalizacija radnika (radi i uz spawn na Windowsu): EXT, LP2, kvadrigramski LM, izvori ključa (lijeno)."""
    global EXT; EXT = ext; segs = segments()[:55]
    _E51.update(C=np.array([x for s in segs for x in runes(s)]), BND=np.cumsum([0] + [len(runes(s)) for s in segs]), LM=_e51_lmx(), img=img)

def _e51_sources():
    if "S" not in _E51:
        import argparse as _ap
        ns = _ap.Namespace(img=_E51["img"]); S = _e49_sources(ns)
        S.update({k_: v for k_, v in _e48_streams(ns).items() if k_.startswith(("LP slika", "payload"))}); _E51["S"] = S
    return _E51["S"]

def _e51_job(job):
    """('nul', L, sjemenka, predznak, stranice[, fint]) ili ('key', izvor, preslikavanje, predznak, stranice[, fint]) ili
    ('flat', ime, None, predznak, stranice[, fint]) (E52: lokalno ravni tokovi iz E50(3)) → max D po stranicama."""
    kind, x, y, sg, pages = job[:5]; fint = len(job) > 5 and job[5]; dl = job[6] if len(job) > 6 else 0; tr = job[7] if len(job) > 7 else None
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]
    k = np.random.default_rng(y).integers(0, 29, x) if kind == "nul" else _e52_key(x) if kind == "flat" else _e48_map(_e51_sources()[x], y)
    if tr and tr[2] and kind != "nul": k = np.ascontiguousarray(k[::-1])
    seg = lambda p: (C[BND[p[0]]:BND[p[1]]][:p[2]] if len(p) > 2 else C[BND[p[0]]:BND[p[1]]]) if isinstance(p, tuple) else C[BND[p]:BND[p + 1]]   # (a, b) = stranice a..b−1 kao jedan tok (E58); (a, b, n) = prvih n runa (E59)
    return job, np.array([_e51_scan(_e57_tc(seg(p), tr), k, sg, LM, fint=fint, dl=dl)[0] for p in pages])

def _e57_tc(Cs, tr):
    """E57: šifrat preoblikovan u C′ = (ε·C + c) mod 29 (tr = (ε, c, obrnuti ključ)); None = bez promjene. Bijekcija → retry pravilo ostaje točno."""
    return Cs if not tr else ((tr[0] * Cs.astype(np.int64) + tr[1]) % 29).astype(Cs.dtype)

def _ck_imap(pool, jobs, name, chunksize=1, fn=None):
    """imap_unordered s kontrolnim točkama (ciklus 23, česti restarti kontejnera): svaki rezultat se dopisuje u podaci/ckpt/<name>.jsonl;
    pri ponovnom pokretanju gotovi poslovi se čitaju iz datoteke i ne računaju ponovno. Ključ posla = repr(job). fn = funkcija radnika (zadano _e51_job)."""
    import json
    work = fn or _e51_job
    name = name and name + os.environ.get("CK_SUFIKS", "")     # ciklus 32: odvojene kontrolne točke za ponovne izvode (npr. CK_SUFIKS=_v2)
    if not name:
        yield from pool.imap_unordered(work, jobs, chunksize=chunksize); return
    d = os.path.join(EXT, "..", "ckpt"); os.makedirs(d, exist_ok=True); fn = os.path.join(d, name + ".jsonl"); done = {}
    if os.path.exists(fn):
        for line in open(fn, encoding="utf-8"):
            try: k_, v_ = json.loads(line); done[k_] = np.array(v_)
            except Exception: pass
    for j in jobs:
        if repr(j) in done: yield j, done[repr(j)]
    todo = [j for j in jobs if repr(j) not in done]
    if os.environ.get("CK_OBRNUTO"): todo = todo[::-1]   # ciklus 25: dva računala na istom izvodu (jedno od kraja), kontrolne točke se spajaju
    with open(fn, "a", encoding="utf-8") as out:
        for j, v in pool.imap_unordered(work, todo, chunksize=chunksize):
            out.write(json.dumps([repr(j), np.asarray(v).tolist()]) + "\n"); out.flush(); yield j, v

def _e51_pool(img=None):
    from multiprocessing import Pool
    return Pool(int(os.environ.get("JEZGRE", 0)) or max(2, os.cpu_count() or 2), initializer=_e51_init, initargs=(EXT, img))   # JEZGRE = broj radnika (npr. na laptopu)

def _e51_gumbel(nul, obs):
    from scipy.stats import gumbel_r
    loc, sc = gumbel_r.fit(nul); return float(gumbel_r.sf(obs, loc, sc))

def _e51_check(pool, C, BND, LM, S, cands, ntest, nnul=200, tag="", fint=False, getk=None, dl=0, trs=None):
    """Kandidati (z, stranica, izvor, preslikavanje, predznak): ≥ 200 nula iste duljine i istog modela, Gumbelov rep, Bonferroni, dekodiranje.
    getk: za E52 (ime → tok); fint: E53 model s F-interrupterima (i u nuli)."""
    for ci, (z, p, nm, mp, sg) in enumerate(cands):
        tr = trs[ci] if trs else None
        k = getk(nm) if getk else _e48_map(S[nm], mp); Cs = _e57_tc(C[BND[p]:BND[p + 1]], tr)
        if tr and tr[2]: k = np.ascontiguousarray(k[::-1])
        obs, se = _e51_scan(Cs, k, sg, LM, fint=fint, dl=dl)
        nul = np.array([r[0] for _, r in pool.imap(_e51_job, [("nul", len(k), 900000 + i, sg, [p], fint, dl) + ((tr,) if tr else ()) for i in range(nnul)], chunksize=4)])
        pg = _e51_gumbel(nul, obs); st, d, nr, ni = _e51_path(Cs, k, sg, LM, se, fint=fint, dl=dl); _, lm = _beam_retry(Cs, np.resize(k[st:], 3 * len(Cs) + 10), sg)
        txt = "".join(LAT[x] for x in d)
        print(f"   {tag}z {z:+5.2f} str. {p:2d} {nm[:40]:40s} {str(mp):3s} {sg:+d}: opaženo {obs:8.1f}, nula ({nnul}, L = {len(k)}) {nul.mean():8.1f} ± {nul.std():4.1f}, max {nul.max():8.1f}"
              f" | Gumbel p = {pg:.2g} → × {ntest} = {min(1, pg * ntest):.2g} | beam LM {lm:.2f} (engl. ≈ −4,7; šum ≈ −8,9), put: quadgram {score(txt):.2f}, {ni} F-int.: {txt[:44]}")

def cmd_e51(a):
    rng = np.random.default_rng(51); C, N, BND, LP, glob_f, local_f = _e50_tools(); P0 = np.concatenate(_lp1_sections())
    LMs = {m: _e51_lm(m) for m in (1, 2, 3, 4)}
    print("(0) runski n-gram (Witten-Bell, relikd baseline-rune-words); log p po runi na riješenom LP1 (nije u korpusu), uniformno = −3,367:")
    for m, LM in LMs.items():
        nc = LM.shape[0]; base = max(nc // 30, 1); H = nc - 1; s = 0.0
        for x in P0:
            s += LM[H if nc > 1 else 0, x]
            if nc > 1: H = (H % base) * 30 + int(x)
        print(f"   red {m}: {s / len(P0):+.3f} nat/runa (dobitak {s / len(P0) + np.log(29):.3f} nat/runa naspram šuma)")
    # (1) krivulja snage
    SC = [("E50: prozori 30 + unigram", None), ("E51 Viterbi/runa, unigram", 1), ("E51 Viterbi/runa, bigram", 2), ("E51 Viterbi/runa, kvadrigram", 4)]
    NS, PG, NH, NN, LK = (30, 60, 90, 120, 180, 270), (3, 20, 40), 4, 12, 100000
    print(f"(1) krivulja snage: LP1 engleski šifriran slučajnim tokom ({LK}) uz retry (q = 0,8075), umetnut na početak str. 3/20/40;"
          f" {NH * 3} kontrola i {NN * 3} nula po duljini; z = (kontrola − sredina nula) / sd nula")
    print(f"   {'runa':>5s} | " + " | ".join(f"{nm:>29s}" for nm, _ in SC)); print(f"   {'':>5s} | " + " | ".join(f"{'z sred. / najslabiji / nul max':>29s}" for _ in SC))
    POW = {}
    for n in NS:
        nul_k = [(p, np.random.default_rng(10000 * n + 100 * p + t).integers(0, 29, LK)) for p in PG for t in range(NN)]; hits = []
        for p in PG:
            for t in range(NH):
                kk = np.random.default_rng(20000 * n + 100 * p + t).integers(0, 29, LK); Cc = C.copy()
                Cc[BND[p]:BND[p] + n] = _e49_enc(np.roll(P0, -int(rng.integers(len(P0))))[:n], kk[50000:], -1, rng=rng); hits.append((p, kk, Cc))
        row = []
        for nm, m in SC:
            f = (lambda Cx, k, p: _e48_scan(Cx, k, -1, LP, nwin=n // 30, start=BND[p], back=True)[0]) if m is None else (lambda Cx, k, p, m=m: _e51_scan(Cx[BND[p]:BND[p] + n], k, -1, LMs[m])[0])
            nv = np.array([f(C, k, p) for p, k in nul_k]); hv = np.array([f(Cc, kk, p) for p, kk, Cc in hits]); mu, sd = nv.mean(), nv.std()
            z = (hv - mu) / sd; POW[(n, m)] = z; row.append(f"{np.mean(z):7.1f} / {z.min():7.1f} / {(nv.max() - mu) / sd:5.1f}")
        print(f"   {n:5d} | " + " | ".join(f"{r:>29s}" for r in row), flush=True)
    # (2) robusnost kvadrigramskog skena
    print("(2) robusnost (kvadrigram, 180 runa, str. 20): z kontrole (6 kontrola, 12 nula)")
    nv = np.array([_e51_scan(C[BND[20]:BND[20] + 180], np.random.default_rng(777 + t).integers(0, 29, LK), -1, LMs[4])[0] for t in range(12)])
    for lab, stall, sg in (("predznak +1 (P = C + K)", 0.0, 1), ("ključ stoji 1 % (F-interrupter)", 0.01, -1), ("ključ stoji 3 %", 0.03, -1)):
        nvs = nv if sg == -1 else np.array([_e51_scan(C[BND[20]:BND[20] + 180], np.random.default_rng(777 + t).integers(0, 29, LK), 1, LMs[4])[0] for t in range(12)])
        z = []
        for t in range(6):
            kk = np.random.default_rng(555 + t).integers(0, 29, LK)
            Cs = _e49_enc(np.roll(P0, -int(rng.integers(len(P0))))[:180], kk[50000:], sg, stall=stall, rng=rng); z.append((_e51_scan(Cs, kk, sg, LMs[4])[0] - nvs.mean()) / nvs.std())
        print(f"   {lab:32s}: z sred. {np.mean(z):6.1f}, najslabiji {np.min(z):6.1f}")
    z4 = POW[(180, 4)]; ok = z4.min() >= 5 and np.median(z4) >= 10
    print(f"(3) kriterij za fazu 2 (unaprijed: na 180 runa najslabija kontrola z ≥ 5 i medijan ≥ 10): kvadrigram {z4.min():.1f} / {np.median(z4):.1f} → {'PROLAZI' if ok else 'NE PROLAZI'}"
          f" (E50 sken: {POW[(180, None)].min():.1f} / {np.median(POW[(180, None)]):.1f})")
    import time; kb = np.random.default_rng(0).integers(0, 29, 1000000); t0 = time.time(); _e51_scan(C[BND[5]:BND[5] + 240], kb, -1, LMs[4]); t1 = time.time()
    _e48_scan(C, kb, -1, LP, nwin=8, start=BND[5], back=True); t2 = time.time()
    print(f"   brzina: 1.000.000 pomaka × 240 runa = {t1 - t0:.1f} s po jezgri (E50 sken na istom ulazu {t2 - t1:.2f} s → E51 je {(t1 - t0) / (t2 - t1):.1f}× sporiji)")
    # (4) stvarni test pune snage: 3 LP hash-block payloada, svaka stranica neovisno
    LM = LMs[4]; S = {k_: v for k_, v in _e48_streams(a).items() if k_.startswith("payload")}
    T = [(nm, mp, sg) for nm in S for mp in ("mod", "rej", "b5") for sg in (-1, 1)]; ntest = len(T) * 55
    with _e51_pool(a.img) as pool:
        obs = {t: np.array([_e51_scan(C[BND[p]:BND[p + 1]], _e48_map(S[t[0]], t[1]), t[2], LM)[0] for p in range(55)]) for t in T}
        Ls = sorted(set(len(_e48_map(S[nm], mp)) for nm, mp, _ in T)); NR = 200
        J = [("nul", L, 3000000 + 1000 * i + r, -1, list(range(55))) for i, L in enumerate(Ls) for r in range(NR)]
        NUL = {}
        for j, r in pool.imap_unordered(_e51_job, J, chunksize=4): NUL.setdefault(j[1], []).append(r)
        NUL = {L: np.array(v) for L, v in NUL.items()}
        R = []
        for (nm, mp, sg), v in obs.items():
            nl = NUL[len(_e48_map(S[nm], mp))]; z = (v - nl.mean(0)) / nl.std(0)
            for p in range(55): R.append((z[p], p, nm, mp, sg))
        R.sort(reverse=True); allz = np.array([r[0] for r in R])
        print(f"(4) svaka stranica neovisno, 3 payloada (991 B) × 3 preslikavanja × ±: {ntest} testova, kvadrigramski Viterbi na CIJELOJ stranici;"
              f" nula: {NR} slučajnih ključeva iste duljine po stranici i duljini. z: sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}")
        _e51_check(pool, C, BND, LM, S, R[:3], ntest)
    if a.full: _e51_full(a, C, BND, LM, glob_f)

def _e51_grid(pool, t0, pages=None, fint=False, dl=0, ck=None, tr=None):
    """Nula za sken po stranicama: mreža duljina ključa, sredina po stranici, sd po duljini (skupni, ddof), log-linearna interpolacija.
    Vraća zf(v, L, idx) = z vrijednosti za opažene maksimume v (idx indeksira popis `pages`, zadano svih 55) uz ključ duljine L."""
    import time
    grid = [(2000, 40), (20000, 24), (200000, 16), (2000000, 8)]; lg = np.log([L for L, _ in grid]); NUL = {}
    pages = list(range(55)) if pages is None else list(pages)
    for j, r in _ck_imap(pool, [("nul", L, 4000000 + 1000 * i + t, -1, pages, fint, dl) + ((tr,) if tr else ()) for i, (L, nr) in enumerate(grid) for t in range(nr)], ck and ck + "_nula"): NUL.setdefault(j[1], []).append(r)
    MU = np.array([np.mean(NUL[L], 0) for L, _ in grid])
    SDP = np.array([np.std(np.array(NUL[L]) - MU[i], axis=0) * np.sqrt(nr / (nr - 1)) for i, (L, nr) in enumerate(grid)])   # (duljine × stranice), ddof
    SDL = np.sqrt((SDP ** 2).mean(1)); FP = np.sqrt(((SDP / SDL[:, None]) ** 2).mean(0))                             # ciklus 23 (B2): faktor stranice iz svih ponavljanja
    SD = SDL[:, None] * FP[None, :]
    def ext(x, ys):                                                # log-linearno, s linearnim produljenjem izvan mreže
        x = np.log(x); i = int(np.clip(np.searchsorted(lg, x) - 1, 0, len(lg) - 2)); w = (x - lg[i]) / (lg[i + 1] - lg[i]); return ys[i] + w * (ys[i + 1] - ys[i])
    print(f"   nula po duljini ključa (L: skupni sd) " + ", ".join(f"{L}: {s_:.1f}" for (L, _), s_ in zip(grid, SDL)) + f"; faktor sd po stranici {FP.min():.2f}–{FP.max():.2f} [{time.time() - t0:.0f} s]", flush=True)
    return lambda v, L, idx: (np.asarray(v) - ext(L, MU)[idx]) / ext(L, SD)[idx]

def _e51_own(pool, C, BND, LM, S, zf, t0):
    """(7) stranica n ↔ bajtovi vlastite slike (JPEG entropijski dio, kao E48(4)), 3 preslikavanja × ±, bilo koji pomak."""
    import time
    R7 = [("key", f"LP slika {17 + p if p < 50 else 18 + p:02d}.jpg", mp, sg, [p]) for p in range(55) for mp in ("mod", "rej", "b5") for sg in (-1, 1)]; Z7 = []
    for j, v in pool.imap_unordered(_e51_job, R7):
        p = j[4][0]; Z7.append((float(zf(v, len(_e48_map(S[j[1]], j[2])), [p])[0]), p, j[1], j[2], j[3]))
    Z7.sort(reverse=True); z7 = np.array([z[0] for z in Z7])
    print(f"(7) stranica n ↔ bajtovi vlastite slike (JPEG entropijski dio), bilo koji pomak: {len(Z7)} testova; z sredina {z7.mean():+.2f}, sd {z7.std():.2f}, max {z7.max():.2f} [{time.time() - t0:.0f} s]", flush=True)
    for r in Z7[:5]: print(f"   z {r[0]:+5.2f} str. {r[1]:2d} {r[2]} {r[3]} {r[4]:+d}")
    _e51_check(pool, C, BND, LM, S, Z7[:3], len(Z7))

def _e51_full(a, C, BND, LM, glob_f):
    """--full: (6) svaka stranica neovisno za SVE globalno ravne tokove iz E49/E50(6) (478 × 55), kvadrigramski Viterbi na cijeloj stranici;
    (7) stranica n ↔ bajtovi vlastite slike (E48(4))."""
    import time
    _E51.update(img=a.img); S = _e51_sources()
    J = [(nm, mp, sg) for nm in S if not nm.startswith(("LP slika", "payload")) for mp in ("mod", "rej", "b5") for sg in (-1, 1)]
    J = [j for j in J if len(k := _e48_map(S[j[0]], j[1])) >= 1500 and (lambda g: g[0] < 45 and g[1] < 60)(glob_f(k))]
    J.sort(key=lambda j: -len(_e48_map(S[j[0]], j[1]))); ntest = len(J) * 55; t0 = time.time()
    with _e51_pool(a.img) as pool:
        print("(6) --full: svaka stranica neovisno, svi globalno ravni tokovi iz E49", flush=True); zf = _e51_grid(pool, t0)
        R = []; done = 0
        for j, v in pool.imap_unordered(_e51_job, [("key", nm, mp, sg, list(range(55))) for nm, mp, sg in J]):
            z = zf(v, len(_e48_map(S[j[1]], j[2])), slice(None)); R += [(z[p], p, j[1], j[2], j[3]) for p in range(55)]; done += 1
            if done % 50 == 0: print(f"   … {done}/{len(J)} tokova [{time.time() - t0:.0f} s]", flush=True)
        R.sort(reverse=True); allz = np.array([r[0] for r in R])
        print(f"   {len(J)} tokova × 55 = {ntest} testova; z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; udio z > 4: {np.mean(allz > 4):.4%}"
              f" (Gumbelov rep standardiziranog maksimuma: ≈ 0,33 %; normalno 0,003 %); max {ntest} Gumbelovih testova: mod ≈ {(np.log(ntest) - 0.5772) / 1.2825:.2f}, očekivanje ≈ {np.log(ntest) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:8]: print(f"   z {r[0]:+5.2f} str. {r[1]:2d} {r[2][:56]} {r[3]} {r[4]:+d}")
        _e51_check(pool, C, BND, LM, S, R[:3], ntest)
        _e51_own(pool, C, BND, LM, S, zf, t0)

# ---------------------------------------------------------------- E52 (ciklus 23): lokalno ravni tokovi iz E50(3) u skenu po stranicama
def _e52_key(v):
    """Ključni tok iz opisa E50(3) (radnik ga gradi sam, bez ponovnog filtriranja): ('pix', slika, preslikavanje) | ('e48', ime, mp) | ('file', putanja, mp)."""
    import argparse as _ap
    ns = _ap.Namespace(img=_E51.get("img"))
    if v[0] == "pix": return _e50_pix(ns, v[1])[v[2]]
    if v[0] == "e48":
        if "S48" not in _E51: _E51["S48"] = _e48_streams(ns)
        return _e48_map(_E51["S48"][v[1]], v[2])
    if os.path.getsize(v[1]) > (32 << 20): return _e58_key(v[1], v[2])   # ciklus 24: velike datoteke (560.13) kao dijeljeni uint8 mmap
    return _e48_map(open(v[1], "rb").read(), v[2])

def cmd_e52(a):
    """(a) iz §74/4: E51 sken po stranicama za 328 tokova s LP2-ravnim prozorom (E50(3)), koji su dosad testirani samo kao jedan ključ kroz LP2.
    Zadano: pikselni tokovi (+ kontrola na stvarnom nestacionarnom toku); --full: svih 328."""
    import time
    rng = np.random.default_rng(52); C, N, BND, LP, glob_f, local_f = _e50_tools(); P0 = np.concatenate(_lp1_sections()); LM = _e51_lm(4)
    _E51.update(img=a.img); t0 = time.time(); flat, getk, S = _e50_flat(a, glob_f, local_f)
    kinds = {}
    for nm, v in flat.items(): kinds.setdefault(v[0], []).append(nm)
    Ls = {nm: len(_e52_key(v)) for nm, v in flat.items()}
    print(f"(1) E50(3) lokalni filtar: {len(flat)} tokova (" + ", ".join(f"{k_}: {len(v)} / {sum(Ls[n] for n in v) / 1e6:.1f} M" for k_, v in kinds.items()) + f") [{time.time() - t0:.0f} s]", flush=True)
    # (2) pozitivna kontrola na stvarnom nestacionarnom toku: ključ iz najravnijeg prozora toka, LP1 tekst duljine stranice 20
    nm0 = max(kinds.get("pix", list(flat)), key=lambda n: Ls[n]); k0 = _e52_key(flat[nm0]); u, d_, off = local_f(k0)
    o = off + int(rng.integers(0, 12000 - 300)); n20 = BND[21] - BND[20]
    Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n20]; Cs = _e49_enc(Pt, k0[o:], -1, rng=rng); v, se = _e51_scan(Cs, k0, -1, LM)
    nul = [_e51_scan(C[BND[20]:BND[21]], np.random.default_rng(5200 + t).integers(0, 29, len(k0)), -1, LM)[0] for t in range(20)]
    st, dd, nr, _ = _e51_path(Cs, k0, -1, LM, se)
    print(f"(2) kontrola: LP1 tekst ({n20} runa) šifriran tokom „{nm0}” od pomaka {o} (lokalno ravni prozor od {off}) → sken: {v:.1f}, početak puta {st}"
          f" ({'TOČNO' if st == o else 'pogrešno'}), točnih runa {np.mean(dd == Pt):.1%}; nula 20 slučajnih tokova iste duljine {np.mean(nul):.1f} ± {np.std(nul):.1f} → z {(v - np.mean(nul)) / np.std(nul):.1f}", flush=True)
    names = sorted(kinds.get("pix", []) if not a.full else list(flat), key=lambda n: -Ls[n]); J = [(n, sg) for n in names for sg in (-1, 1)]
    with _e51_pool(a.img) as pool:
        ck = "e52_full" if a.full else "e52"; zf = _e51_grid(pool, t0, ck=ck); R = []; done = 0
        for j, vv in _ck_imap(pool, [("flat", flat[n], None, sg, list(range(55))) for n, sg in J], ck):
            n = next(k_ for k_, w in flat.items() if w == j[1]); z = zf(vv, Ls[n], slice(None)); R += [(z[p], p, n, None, j[3]) for p in range(55)]; done += 1
            if done % 50 == 0: print(f"   … {done}/{len(J)} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R]); ntest = len(R)
        print(f"(3) sken po stranicama (E51, kvadrigram, cijela stranica): {'svih ' + str(len(names)) if a.full else str(len(names)) + ' pikselnih'} tokova × ± × 55 = {ntest} testova;"
              f" z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; z > 4: {np.mean(allz > 4):.3%}; Gumbelov mod maksimuma šuma ≈ {(np.log(ntest) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:5]: print(f"   z {r[0]:+5.2f} str. {r[1]:2d} {r[2][:60]} {r[4]:+d}")
        _e51_check(pool, C, BND, LM, S, R[:3], ntest, getk=lambda n: _e52_key(flat[n]))

# ---------------------------------------------------------------- E53 (ciklus 23): LP1 konvencija F-interruptera u Viterbiju (sekcija 0 i sve stranice)
def _e53_enc(Pt, K, sg, q=0.8075, rng=None):
    """LP1 konvencija: F otvorenog teksta → nešifrirani ᚠ, ključ ne napreduje; ostalo aditivno uz collision-retry."""
    rng = rng or np.random.default_rng(0); out = []; j = 0
    for x in Pt:
        if x == 0: out.append(0); continue
        c = (x - sg * K[j]) % 29
        while out and c == out[-1] and rng.random() < q: j += 1; c = (x - sg * K[j]) % 29
        out.append(int(c)); j += 1
    return np.array(out)

def _e5x_run(a, fint, dl, tag, seed):
    """Zajednički tijek E53/E56: (1) krivulja snage (kontrole KEYSKIP, KEYSKIP + F-interrupteri, V-DELETE; E51 naspram ovog modela),
    (2) payloadi × 55 stranica (200 nula po stranici i duljini), (3) sekcija 0 (str. 0–2) × svi globalno ravni tokovi iz E49;
    --full: (4) isti tokovi × svih 55 stranica. Kandidati: ≥ 200 nula istog modela, Gumbel, Bonferroni, dekodiranje."""
    import time
    rng = np.random.default_rng(seed); C, N, BND, LP, glob_f, local_f = _e50_tools(); P0 = np.concatenate(_lp1_sections()); LM = _e51_lmx(); t0 = time.time()
    kw = dict(fint=fint, dl=dl)
    print(f"(0) model {tag}: fint={fint}, dl={dl}; ᚠ u sekciji 0 (str. 0–2): {int(np.sum(C[BND[0]:BND[3]] == 0))}/{BND[3]} runa; F u riješenom LP1 tekstu: {np.mean(P0 == 0):.2%}")
    NS, PG, NH, NN, LK = (66, 120, 180, 262), (0, 1, 2), 3, 8, 100000
    print(f"(1) krivulja snage (LP1 tekst, umetnut na početak str. 0/1/2; {NH * 3} kontrola po vrsti, {NN * 3} nula po duljini i modelu; z sred. / najslabiji):")
    for n in NS:
        nul_k = [(p, np.random.default_rng(seed * 1000 + 100 * n + 10 * p + t).integers(0, 29, LK)) for p in PG for t in range(NN)]; hits = []
        for p in PG:
            for t in range(NH):
                kk = np.random.default_rng(seed * 1000 + 50000 + 100 * n + 10 * p + t).integers(0, 29, LK); Pt = np.roll(P0, -int(rng.integers(len(P0))))[:int(n / 0.813) + 5]
                hits.append((kk, {"KEYSKIP": _e49_enc(Pt[:n], kk[50000:], -1, rng=rng), "KEYSKIP+F-int": _e53_enc(Pt[:n], kk[50000:], -1, rng=rng),
                                  "V-DELETE": _e54_delete(Pt, kk[50000:], -1, rng=rng)[0][:n]}))
        row = []
        for lab, mk in (("E51", {}), (tag, kw)):
            nv = np.array([_e51_scan(C[BND[p]:BND[p] + n], k, -1, LM, **mk)[0] for p, k in nul_k])
            for ct in ("KEYSKIP", "KEYSKIP+F-int", "V-DELETE"):
                z = (np.array([_e51_scan(h[1][ct], h[0], -1, LM, **mk)[0] for h in hits]) - nv.mean()) / nv.std(); row.append(f"{lab}/{ct}: {z.mean():5.1f} / {z.min():5.1f}")
        print(f"   {n:3d} runa | " + " | ".join(row), flush=True)
    S = {k_: v for k_, v in _e48_streams(a).items() if k_.startswith("payload")}; T = [(nm, mp, sg) for nm in S for mp in ("mod", "rej", "b5") for sg in (-1, 1)]
    with _e51_pool(a.img) as pool:
        obs = {}
        for j, r in pool.imap_unordered(_e51_job, [("key", nm, mp, sg, list(range(55)), fint, dl) for nm, mp, sg in T]): obs[j[1:4]] = r
        Ls = sorted(set(len(_e48_map(S[nm], mp)) for nm, mp, _ in T)); NUL = {}
        for j, r in pool.imap_unordered(_e51_job, [("nul", L, seed * 100000 + 1000 * i + r_, -1, list(range(55)), fint, dl) for i, L in enumerate(Ls) for r_ in range(200)], chunksize=4): NUL.setdefault(j[1], []).append(r)
        NUL = {L: np.array(v) for L, v in NUL.items()}; R = []
        for (nm, mp, sg), v in obs.items():
            nl = NUL[len(_e48_map(S[nm], mp))]; z = (v - nl.mean(0)) / nl.std(0); R += [(z[p], p, nm, mp, sg) for p in range(55)]
        R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R])
        print(f"(2) 3 payloada × 3 preslikavanja × ± × 55 str. = {len(R)} testova ({tag}, 200 nula po stranici i duljini): z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f} [{time.time() - t0:.0f} s]", flush=True)
        _e51_check(pool, C, BND, LM, S, R[:2], len(R), **kw)
        _E51.update(img=a.img); SS = _e51_sources()
        J = [(nm, mp, sg) for nm in SS if not nm.startswith(("LP slika", "payload")) for mp in ("mod", "rej", "b5") for sg in (-1, 1)]
        J = [j for j in J if len(k := _e48_map(SS[j[0]], j[1])) >= 1500 and (lambda g: g[0] < 45 and g[1] < 60)(glob_f(k))]
        J.sort(key=lambda j: -len(_e48_map(SS[j[0]], j[1]))); pages = list(range(55)) if a.full else [0, 1, 2]
        ck = f"e5x_f{int(fint)}_d{dl}_p{len(pages)}"; zf = _e51_grid(pool, t0, pages=pages, ck=ck, **kw); R = []; done = 0
        for j, v in _ck_imap(pool, [("key", nm, mp, sg, pages, fint, dl) for nm, mp, sg in J], ck):
            z = zf(v, len(_e48_map(SS[j[1]], j[2])), slice(None)); R += [(z[i], p, j[1], j[2], j[3]) for i, p in enumerate(pages)]; done += 1
            if done % 50 == 0: print(f"   … {done}/{len(J)} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R]); ntest = len(R)
        print(f"({'4' if a.full else '3'}) {tag} za {len(J)} globalno ravnih tokova × {'55 stranica' if a.full else 'sekcija 0 (str. 0–2)'} = {ntest} testova:"
              f" z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; Gumbelov mod maksimuma šuma ≈ {(np.log(ntest) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:5]: print(f"   z {r[0]:+5.2f} str. {r[1]:2d} {r[2][:56]} {r[3]} {r[4]:+d}")
        _e51_check(pool, C, BND, LM, SS, R[:3], ntest, **kw)

def cmd_e53(a):
    """(b) iz §74/4: Viterbi s prijelazom za LP1 F-interrupter (fint): krivulja snage, payloadi × 55 str., sekcija 0 (jedina s viškom ᚠ, §32) ×
    478 ravnih tokova; --full: 478 tokova × 55 stranica."""
    _e5x_run(a, True, 0, "E53 (F-int.)", 53)

def cmd_e56(a):
    """Kombinirani model (ciklus 23): collision-retry + F-interrupteri + V-DELETE brisanje (dl = 2) — pokriva KEYSKIP, LP1 F-konvenciju i
    Dukotahovu V-DELETE konstrukciju odjednom; isti tijek kao E53; --full: 478 ravnih tokova × 55 stranica (≈ 4–5 h na 4 jezgre)."""
    _e5x_run(a, True, 2, "E56 (F-int. + brisanje)", 56)

# ---------------------------------------------------------------- E54 (ciklus 23): snaga skena pod alternativnim konstrukcijama (Dukotah C11)
def _e54_delete(Pt, K, sg, delta=0.187, rng=None):
    """V-DELETE (Dukotah C11, reimplementirano prema opisu): strogi filtar (dvojka uvijek preskače simbol ključa), zatim se svaka
    šifrirana runa briše s vjerojatnošću δ zajedno sa svojim otvorenim tekstom i simbolom ključa. Vraća (C, vidljivi otvoreni tekst)."""
    rng = rng or np.random.default_rng(0); A = []; j = 0
    for x in Pt:
        c = (x - sg * K[j]) % 29
        while A and c == A[-1]: j += 1; c = (x - sg * K[j]) % 29
        A.append(int(c)); j += 1
    keep = rng.random(len(A)) >= delta
    return np.array(A)[keep], np.asarray(Pt)[keep]

def cmd_e54(a):
    """Granica iz pregleda javnog stanja (Dukotah C11): naši negativi E48–E53 vrijede za KEYSKIP (collision-retry). Koliku snagu
    E51 sken ima ako je LP2 šifriran konstrukcijom V-DELETE (iste statistike dvojki), i vraća li je prijelaz „brisanje” (dl)?"""
    rng = np.random.default_rng(54); C, N, BND, LP, glob_f, local_f = _e50_tools(); P0 = np.concatenate(_lp1_sections()); LM = _e51_lm(4)
    NS, PG, NH, NN, LK = (120, 180, 262), (3, 20, 40), 4, 12, 100000
    print("(1) LP1 tekst šifriran V-DELETE (strogi filtar + brisanje 18,7 %) i, za usporedbu, KEYSKIP; umetnut na str. 3/20/40;"
          f" {NH * 3} kontrola, {NN * 3} nula po duljini; z sred. / najslabiji")
    for n in NS:
        nul_k = [(p, np.random.default_rng(54000 + 100 * n + 10 * p + t).integers(0, 29, LK)) for p in PG for t in range(NN)]; hits = []
        for p in PG:
            for t in range(NH):
                kk = np.random.default_rng(55000 + 100 * n + 10 * p + t).integers(0, 29, LK); Pt = np.roll(P0, -int(rng.integers(len(P0))))[:int(n / 0.813) + 5]
                cd, _ = _e54_delete(Pt, kk[50000:], -1, rng=rng); hits.append((kk, cd[:n], _e49_enc(Pt[:n], kk[50000:], -1, rng=rng)))
        row = []
        for lab, dl, wh in (("E51 na V-DELETE", 0, 1), ("dl=1 na V-DELETE", 1, 1), ("dl=2 na V-DELETE", 2, 1), ("dl=2 na KEYSKIP", 2, 2)):
            nv = np.array([_e51_scan(C[BND[p]:BND[p] + n], k, -1, LM, dl=dl)[0] for p, k in nul_k]); hv = np.array([_e51_scan(h[wh], h[0], -1, LM, dl=dl)[0] for h in hits])
            z = (hv - nv.mean()) / nv.std(); row.append(f"{lab}: {z.mean():5.1f} / {z.min():5.1f}")
        print(f"   {n:3d} runa | " + " | ".join(row), flush=True)
    print("   V-SILENT (mod 36, 7 nijemih simbola) i V-TWOLAYER (drugi, skriveni pomak) nisu aditivne šifre mod 29 nad istim tokom → sken ih ne pokriva (NIJE TESTIRANO).")

# ---------------------------------------------------------------- E55 (ciklus 23): afina pravila unutar riječi, preregistrirani sken (trag iz javnog pregleda)
def _e55_pairs(lens, lags, cut):
    """Indeksi parova (i, i+k) unutar iste riječi u spljoštenom toku, za cijeli tekst i polovice (i < cut / i ≥ cut)."""
    wid = np.repeat(np.arange(len(lens)), lens); out = {}
    for k in lags:
        i = np.flatnonzero(wid[:-k] == wid[k:]); out[k] = (i, i[i < cut], i[i >= cut])
    return out

def _e55_stat(c, PR, part=0):
    """Za svaki lag: max preko 812 afinih pravila c[i+k] ≡ a·c[i] + b (a = 1..28) broja parova unutar riječi, kao binomni z, i najbolje pravilo."""
    x = np.arange(29); IDXr = (np.arange(1, 29)[:, None, None] * x[None, None, :] + np.arange(29)[None, :, None]) % 29; out = {}
    for k, ix in PR.items():
        i = ix[part]; M = np.bincount(c[i] * 29 + c[i + k], minlength=841).reshape(29, 29); n = len(i)
        R = M[x[None, None, :], IDXr].sum(-1); e = n / 29; a_, b_ = np.unravel_index(R.argmax(), R.shape)
        out[k] = ((R.max() - e) / np.sqrt(e * 28 / 29), (int(a_) + 1, int(b_)), int(R.max()), n)
    return out

def cmd_e55(a):
    """Preregistrirano (definirano prije pokretanja na LP2): lagovi 1–12, sva 812 afina pravila, parovi unutar riječi; nula = uniformne rune
    s istim pravilom protiv dvojki (q = 0,8075) i istim duljinama riječi; family-wise max preko lagova i pravila; replikacija u polovicama
    (str. 0–27 / 28–54); pozitivna kontrola = pravilo 27x+24 na lagu 6 umetnuto u 3 % parova; usporedba: parovi preko granica riječi."""
    rng = np.random.default_rng(55); segs = segments()[:55]; W = [w for sg_ in segs for w in words(sg_)]; lens = [len(w) for w in W]
    c0 = np.array([x for w in W for x in w]); Nn = len(c0); cut = sum(len(w) for sg_ in segs[:28] for w in words(sg_)); LAGS = range(1, 13)
    PR = _e55_pairs(lens, LAGS, cut); reps = a.reps
    def nul():
        v = rng.integers(0, 29, 3 * Nn); u = rng.random(3 * Nn); c = np.empty(Nn, np.int64); c[0] = v[0]; t = 1
        for i in range(1, Nn):
            while v[t] == c[i - 1] and u[t] < 0.8075: t += 1
            c[i] = v[t]; t += 1
        return c
    def summ(c):
        st, sa, sb = (_e55_stat(c, PR, p) for p in (0, 1, 2))
        return max(v[0] for v in st.values()), {k: st[k][0] for k in LAGS}, any(sa[k][1] == sb[k][1] for k in LAGS), st, sa, sb
    zmax, zl, rep_, st, sa, sb = summ(c0)
    print(f"(1) LP2: {Nn} runa u {len(W)} riječi; parovi unutar riječi, max preko 812 pravila po lagu (z, pravilo a·x + b, broj/parova; polovice A | B):")
    for k in LAGS: print(f"   lag {k:2d}: z {st[k][0]:5.2f}  {st[k][1][0]:2d}x+{st[k][1][1]:2d}  {st[k][2]:4d}/{st[k][3]:5d} | A {sa[k][1][0]:2d}x+{sa[k][1][1]:2d} ({sa[k][0]:.2f}) | B {sb[k][1][0]:2d}x+{sb[k][1][1]:2d} ({sb[k][0]:.2f})")
    wid = np.repeat(np.arange(len(lens)), lens); ix6 = np.flatnonzero(wid[:-6] != wid[6:]); hit = np.sum(c0[ix6 + 6] == (24 - 2 * c0[ix6]) % 29)
    print(f"   usporedba: 27x+24 na lagu 6 PREKO granica riječi: {hit}/{len(ix6)} (očekivano {len(ix6) / 29:.1f})")
    NZ, NL, NR = [], {k: [] for k in LAGS}, 0
    for r in range(reps):
        zm, zlx, rx, *_ = summ(nul()); NZ.append(zm); NR += rx
        for k in LAGS: NL[k].append(zlx[k])
    NZ = np.array(NZ); pg = _e51_gumbel(NZ, zmax)
    print(f"(2) nula ({reps} replika): family-wise max z {NZ.mean():.2f} ± {NZ.std():.2f} (max {NZ.max():.2f}); LP2 {zmax:.2f} → empirijski p {np.mean(NZ >= zmax):.4f}, Gumbel p {pg:.3g}")
    print("   lokalni p po lagu (iz nule istog laga): " + ", ".join(f"{k}: {np.mean(np.array(NL[k]) >= zl[k]):.3f}" for k in LAGS))
    # naknadno (post hoc, nakon prvog izvoda): max z je dominiran lagovima s malo parova (lag 12: 10 parova) → statistika min lokalnog p preko lagova
    NLa = {k: np.sort(np.array(NL[k])) for k in LAGS}; lp = lambda k, z: (1 + reps - np.searchsorted(NLa[k], z, side="left")) / (reps + 1)
    gl = {k: _e51_gumbel(NLa[k], zl[k]) for k in LAGS}; mpL = min(lp(k, zl[k]) for k in LAGS)
    lpo = lambda k, z: (reps - np.searchsorted(NLa[k], z, side="left")) / reps       # leave-one-out: nulta replika ne broji samu sebe
    mpN = np.array([min(lpo(k, NL[k][r]) for k in LAGS) for r in range(reps)])
    print(f"   (post hoc) min lokalnog p preko 12 lagova: LP2 {mpL:.4f} (lag {min(LAGS, key=lambda k: lp(k, zl[k]))}) → family-wise p (ista nula) {np.mean(mpN <= mpL):.4f};"
          f" Gumbel lokalni p za lag 6: {gl[6]:.2g} → × 12 = {min(1, 12 * gl[6]):.2g}")
    print(f"(3) replikacija (isto najbolje pravilo u obje polovice na nekom od 12 lagova): LP2 {'DA' if rep_ else 'ne'}; u nuli {NR / reps:.3f}")
    det = det2 = 0; i6 = PR[6][0]
    for r in range(50):
        cn = nul(); sel = rng.choice(i6, int(0.03 * len(i6)), replace=False); cn[sel + 6] = (24 - 2 * cn[sel]) % 29
        sm = summ(cn); det += sm[0] > np.quantile(NZ, 0.95); det2 += np.mean(mpN <= min(lp(k, sm[1][k]) for k in LAGS)) < 0.05
    print(f"(4) pozitivna kontrola (27x+24 na lagu 6 umetnuto u 3 % parova unutar riječi): otkriveno family-wise (α = 0,05): max z {det}/50, min p {det2}/50")

# ---------------------------------------------------------------- E57 (ciklus 24): kompozicije šifre — Atbash, Beaufort, Atbash+3, NOT bajtova, ključ unatrag (§83 K2/K3)
_E57_TR = [("Atbash", (-1, 28, 0)), ("Beaufort", (-1, 0, 0)), ("Atbash+3", (-1, 2, 0)), ("ključ unatrag", (1, 0, 1))]

def _e57_variants(mp, sg):
    """Varijante modela za tok (preslikavanje mp, predznak sg) kao (oznaka, tr), tr = (ε, c, obrnuti ključ), P = (ε·C + c) + sg·K:
    Atbash P = 28 − (C ∓ K); Beaufort P = ±K − C; Atbash+3 (LP1 06–09.jpg) P = 2 − (C ∓ K); ključ čitan unatrag; NOT bajtova samo za 'mod'
    ((255 − b) mod 29 = 23 − K): P = C ∓ (23 − K) → C′ = C + 6 uz sg = +1, C′ = C + 23 uz sg = −1. Svaka je bijekcija šifrata → retry pravilo točno."""
    return list(_E57_TR) + ([("NOT", (1, 6 if sg == 1 else 23, 0))] if mp == "mod" else [])

def cmd_e57(a):
    """(1) kontrola: LP1 tekst šifriran KEYSKIP-om pa preoblikovan svakom kompozicijom — nalazi ga samo sken s pravom transformacijom;
    (2) payloadi × 55 stranica × sve kompozicije (200 nula po duljini i transformaciji); --full: (3) 478 globalno ravnih tokova × 55 stranica ×
    sve kompozicije (nula po transformaciji, kontrolne točke). Kandidati: ≥ 200 nula istog modela, Gumbel, Bonferroni, dekodiranje."""
    import time
    rng = np.random.default_rng(57); C, N, BND, LP, glob_f, local_f = _e50_tools(); P0 = np.concatenate(_lp1_sections()); LM = _e51_lm(4); t0 = time.time()
    n, PG, NH, NN, LK = 120, (0, 1, 2), 3, 8, 100000
    print(f"(1) kontrola ({n} runa, LP1 tekst, KEYSKIP s ključem od pomaka 50.000, pa kompozicija; {NH * 3} kontrola i {NN * 3} nula po transformaciji; z sred. / najslabiji):")
    for lab, tr in _E57_TR + [("NOT", (1, 6, 0))]:
        sg = 1 if lab == "NOT" else -1; zr = {}
        nvp = np.array([_e51_scan(C[BND[p]:BND[p] + n], np.random.default_rng(57000 + 10 * p + t).integers(0, 29, LK), sg, LM)[0] for p in PG for t in range(NN)])
        nvt = np.array([_e51_scan(_e57_tc(C[BND[p]:BND[p] + n], tr), np.random.default_rng(58000 + 10 * p + t).integers(0, 29, LK), sg, LM)[0] for p in PG for t in range(NN)])
        for p in PG:
            for t in range(NH):
                kk = np.random.default_rng(59000 + 10 * p + t).integers(0, 29, LK); ke = np.ascontiguousarray(kk[::-1]) if tr[2] else kk
                Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n]; C0 = np.asarray(_e49_enc(Pt, ke[50000:], sg, rng=rng))
                Cobs = (tr[0] * (C0.astype(np.int64) - tr[1])) % 29                   # opaženi šifrat: C′ = ε·C + c ⇒ C = ε·(C′ − c)
                zr.setdefault("E51", []).append((_e51_scan(Cobs, kk, sg, LM)[0] - nvp.mean()) / nvp.std())
                v, se = _e51_scan(_e57_tc(Cobs, tr), ke, sg, LM); zr.setdefault("E57", []).append((v - nvt.mean()) / nvt.std())
                st, d, _, _ = _e51_path(_e57_tc(Cobs, tr), ke, sg, LM, se); zr.setdefault("ok", []).append((st == 50000) * np.mean(np.array(d[:n]) == Pt[:len(d[:n])]))
        print(f"   {lab:14s} | E51 bez transformacije: {np.mean(zr['E51']):5.1f} / {np.min(zr['E51']):5.1f} | E57: {np.mean(zr['E57']):5.1f} / {np.min(zr['E57']):5.1f}"
              f" | početak točan i udio točnih runa: {np.mean(zr['ok']):.1%}", flush=True)
    S = {k_: v for k_, v in _e48_streams(a).items() if k_.startswith("payload")}; P55 = list(range(55))
    T = [(lab, tr, nm, mp, sg) for nm in S for mp in ("mod", "rej", "b5") for sg in (-1, 1) for lab, tr in _e57_variants(mp, sg)]
    with _e51_pool(a.img) as pool:
        obs = {}
        for j, r in pool.imap_unordered(_e51_job, [("key", nm, mp, sg, P55, False, 0, tr) for _, tr, nm, mp, sg in T]): obs[(j[1], j[2], j[3], j[7])] = r
        LT = sorted(set((len(_e48_map(S[nm], mp)), tr) for _, tr, nm, mp, _ in T)); NUL = {}
        for j, r in pool.imap_unordered(_e51_job, [("nul", L, 5700000 + 1000 * i + r_, -1, P55, False, 0, tr) for i, (L, tr) in enumerate(LT) for r_ in range(200)], chunksize=4):
            NUL.setdefault((j[1], j[7]), []).append(r)
        R = []
        for lab, tr, nm, mp, sg in T:
            nl = np.array(NUL[(len(_e48_map(S[nm], mp)), tr)]); z = (obs[(nm, mp, sg, tr)] - nl.mean(0)) / nl.std(0); R += [(z[p], p, nm, mp, sg, lab, tr) for p in P55]
        R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R])
        print(f"(2) payloadi × 3 preslikavanja × ± × kompozicije × 55 str. = {len(R)} testova (200 nula po duljini i transformaciji): z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; "
              + ", ".join(f"{lab} max {max(r[0] for r in R if r[5] == lab):.2f}" for lab in dict.fromkeys(r[5] for r in R)) + f" [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:2]: _e51_check(pool, C, BND, LM, S, [r[:5]], len(R), tag=f"[{r[5]}] ", trs=[r[6]])
        if not a.full: return
        _E51.update(img=a.img); SS = _e51_sources()
        J = [(nm, mp, sg) for nm in SS if not nm.startswith(("LP slika", "payload")) for mp in ("mod", "rej", "b5") for sg in (-1, 1)]
        J = [j for j in J if len(k := _e48_map(SS[j[0]], j[1])) >= 1500 and (lambda g: g[0] < 45 and g[1] < 60)(glob_f(k))]
        J.sort(key=lambda j: -len(_e48_map(SS[j[0]], j[1]))); V = [(lab, tr, nm, mp, sg) for nm, mp, sg in J for lab, tr in _e57_variants(mp, sg)]
        print(f"(3) --full: {len(J)} globalno ravnih tokova (s predznakom) × kompozicije = {len(V)} skenova × 55 stranica", flush=True); R = []
        for tr in dict.fromkeys(v[1] for v in V):
            ck = f"e57_t{tr[0]}_{tr[1]}_{tr[2]}"; zf = _e51_grid(pool, t0, ck=ck, tr=tr); VV = [v for v in V if v[1] == tr]; lab = VV[0][0]; done = 0
            for j, v in _ck_imap(pool, [("key", nm, mp, sg, P55, False, 0, tr) for _, _, nm, mp, sg in VV], ck):
                z = zf(v, len(_e48_map(SS[j[1]], j[2])), slice(None)); R += [(z[p], p, j[1], j[2], j[3], lab, tr) for p in P55]; done += 1
                if done % 100 == 0: print(f"   {lab} {tr}: … {done}/{len(VV)} [{time.time() - t0:.0f} s]", flush=True)
            zz = np.array([r[0] for r in R if r[6] == tr]); print(f"   {lab} {tr}: {len(zz)} testova, z sredina {zz.mean():+.2f}, sd {zz.std():.2f}, max {zz.max():.2f} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R]); ntest = len(R)
        print(f"(3) ukupno {ntest} testova: z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; z > 4: {np.mean(allz > 4):.3%}; "
              f"Gumbelov mod maksimuma šuma ≈ {(np.log(ntest) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:5]: print(f"   z {r[0]:+5.2f} [{r[5]}] str. {r[1]:2d} {r[2][:56]} {r[3]} {r[4]:+d}")
        for r in R[:3]: _e51_check(pool, C, BND, LM, SS, [r[:5]], ntest, tag=f"[{r[5]}] ", trs=[r[6]])


# ---------------------------------------------------------------- E58 (ciklus 24): Cicada OS DATA/560.13 (118,8 MB) — jedini Cicadin pad s eksplicitnim pomakom (§83 K1)
_E58_SHA = "db79072ce580efa54acf5f31f3ef0eb00aef867871a051d04e27ee5e7fbc112f"

def _e58_path():
    """Datoteka preuzeta s archive.org (3301.iso/DATA/560.13) u podaci/dl560/ (izvan gita); sha256 = LFS pokazivač u cijhho123/cicada3301."""
    import hashlib
    fn = os.path.join(EXT, "..", "dl560", "560.13").replace(os.sep, "/")  # isti ključ kontrolnih točaka na Windowsu i Linuxu
    if not os.path.exists(fn): raise SystemExit(f"nema {fn}: preuzmi archive.org/download/3301.iso/3301.iso/DATA%2F560.13 (sha256 {_E58_SHA[:16]}…)")
    h = hashlib.sha256(open(fn, "rb").read()).hexdigest()
    if h != _E58_SHA: raise SystemExit(f"{fn}: sha256 {h} ≠ {_E58_SHA}")
    return fn

def _e58_gumbel_null(pool, segs, L0, R, seed, ck=None):
    """Nula maksimuma za ključ duljine L0 (R ponavljanja) po segmentu → Gumbel (loc, β) po segmentu (scipy gumbel_r.fit)."""
    from scipy.stats import gumbel_r
    V = np.array([r for _, r in _ck_imap(pool, [("nul", L0, seed + t, -1, segs) for t in range(R)], ck)])
    return V, np.array([gumbel_r.fit(V[:, i]) for i in range(V.shape[1])])

def _e58_p(obs, L, L0, fit):
    """Max-stabilnost: maksimum preko L ≈ (L/L0) neovisnih blokova duljine L0 ima Gumbel(loc + β·ln(L/L0), β) → (p, z)."""
    from scipy.stats import gumbel_r
    loc = fit[:, 0] + fit[:, 1] * np.log(L / L0); b = fit[:, 1]
    return gumbel_r.sf(obs, loc, b), (obs - (loc + 0.5772 * b)) / (np.pi * b / np.sqrt(6))

def _e58_split_ck(name, grp):
    """Kontrolna točka poslova po skupini stranica (…, g) → dopiše ekvivalentne zapise po jednoj stranici (…, [p]) (isti rezultat: max po stranici)."""
    import json
    fn = os.path.join(EXT, "..", "ckpt", name + ".jsonl")
    if not os.path.exists(fn): return
    rows = [json.loads(l) for l in open(fn, encoding="utf-8") if l.strip()]; have = {k for k, _ in rows}; add = []
    for k, v in rows:
        j = eval(k)
        if len(j[4]) > 1:
            for p, x in zip(j[4], v):
                kk = repr(j[:4] + ([p],) + j[5:])
                if kk not in have: add.append([kk, [x]]); have.add(kk)
    with open(fn, "a", encoding="utf-8") as f:
        for r in add: f.write(json.dumps(r) + "\n")

def cmd_e58(a):
    """DATA/560.13 iz Cicada OS-a (2013.: Cicada ga je dala kao XOR-pad s „Offset:12821”) kao izvor ključa: bajtovi → mod/rej/b5, ±, bilo koji pomak.
    (0) sha256 i analitički filtar; (1) kontrola: LP1 tekst šifriran tim tokom od pomaka 12821 i od slučajnog pomaka; (2) provjera max-stabilnosti
    nule (2·10⁵ → 2·10⁶); (3) model G: str. 0–2 kao jedan tok (prvih 729 runa), E51 kvadrigram, nula max-stabilnošću iz 2·10⁶;
    --full: (4) svaka stranica neovisno (55 str. × 3 × ±), ista nula (48 ponavljanja po stranici). Kandidati: Bonferroni, dekodiranje."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); fn = _e58_path(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); P0 = np.concatenate(_lp1_sections()); rng = np.random.default_rng(58)
    raw = open(fn, "rb").read(); K = {mp: _e58_key(fn, mp) for mp in ("mod", "rej", "b5")}   # uint8 mmap (ciklus 24, OOM)
    print(f"(0) {fn}: {len(raw)} B, sha256 {_E58_SHA[:16]}… ✔; bajtovi: sredina {np.frombuffer(raw, np.uint8).mean():.2f} (uniformno 127,5), "
          f"χ² bajtova {((np.bincount(np.frombuffer(raw, np.uint8), minlength=256) - len(raw) / 256) ** 2 / (len(raw) / 256)).sum():.0f} (df 255)")
    for mp, k in K.items():
        g = glob_f(np.asarray(k, np.int16)); print(f"    {mp}: {len(k)} simbola, filtar unigram {g[0]:.1f} Δ {g[1]:.1f} ({'prolazi' if g[0] < 45 and g[1] < 60 else 'NE prolazi'}: LP2 < 45 / < 60)", flush=True)
    S0 = (0, 3); L0 = 2000000
    with _e51_pool(a.img) as pool:
        # (1) kontrola: tekst od 263 runa (≈ jedna stranica), ključ mod od pomaka 12821 i od slučajnog pomaka; nula: 24 slučajna toka 2·10⁶ + max-stabilnost
        print("(1) kontrola (LP1 tekst, 263 runa, KEYSKIP s ključem 560.13 mod; nula: 24 slučajna toka od 2·10⁶ + max-stabilnost do 118,8 M):", flush=True)
        import json; fk = os.path.join(EXT, "..", "ckpt", "e58_kontrola.json")   # ciklus 24: kontrole se ne ponavljaju nakon restarta kontejnera
        if os.path.exists(fk):
            for line in json.load(open(fk, encoding="utf-8")): print(line + " (iz kontrolne točke)", flush=True)
        kl = [] if not os.path.exists(fk) else None
        for off in ((12821, int(rng.integers(10 ** 6, len(K["mod"]) - 10 ** 6))) if kl is not None else ()):
            Pt = np.roll(P0, -int(rng.integers(len(P0))))[:263]; Cc = np.asarray(_e49_enc(Pt, np.asarray(K["mod"][off:off + 4000], int), -1, rng=rng))
            v, se = _e51_scan(Cc, K["mod"], -1, LM); st, d, nr, _ = _e51_path(Cc, K["mod"], -1, LM, se)
            nv = np.array([_e51_scan(Cc, np.random.default_rng(580000 + t).integers(0, 29, L0), -1, LM)[0] for t in range(24)]); f = np.array([gumbel_r.fit(nv)])
            pp, zz = _e58_p(np.array([v]), len(K["mod"]), L0, f)
            kl.append(f"    pomak {off}: sken {v:.1f}, početak puta {st} ({'TOČNO' if st == off else 'krivo'}), točnih runa {np.mean(np.array(d) == Pt[:len(d)]):.1%}; "
                      f"nula za 118,8 M: loc {f[0, 0] + f[0, 1] * np.log(len(K['mod']) / L0):.1f}, β {f[0, 1]:.1f} → z {zz[0]:.1f}, p {pp[0]:.2g} [{time.time() - t0:.0f} s]"); print(kl[-1], flush=True)
        if kl: json.dump(kl, open(fk, "w", encoding="utf-8"), ensure_ascii=False)
        # (2) provjera max-stabilnosti na str. 0–2 kao jednom toku i na 5 stranica: Gumbel iz 2·10⁵ predviđa raspodjelu za 2·10⁶
        SV = [S0, 5, 20, 33, 49]
        V5, F5 = _e58_gumbel_null(pool, SV, 200000, 48, 5810000, "e58_val5"); V6, F6 = _e58_gumbel_null(pool, SV, L0, 48, 5820000, "e58_val6")
        loc6 = F5[:, 0] + F5[:, 1] * np.log(10); pv = gumbel_r.sf(V6, loc6[None, :], F5[None, :, 1])
        print(f"(2) max-stabilnost (5 segmenata, 48 + 48 nula): predviđeni loc za 2·10⁶ iz 2·10⁵ − izmjereni: " + ", ".join(f"{x:+.1f}" for x in loc6 - F6[:, 0])
              + f" (β {F6[:, 1].min():.1f}–{F6[:, 1].max():.1f}); p nule pod predviđanjem: sredina {pv.mean():.2f} (0,5), < 0,05: {np.mean(pv < 0.05):.3f}, < 0,01: {np.mean(pv < 0.01):.3f} [{time.time() - t0:.0f} s]", flush=True)
        # (3) model G: str. 0–2 kao jedan tok
        RG = list(_ck_imap(pool, [("flat", ("file", fn, mp), None, sg, [S0]) for mp in K for sg in (-1, 1)], "e58_G"))
        fG = F6[:1]; out = []
        for j, r in RG:
            pp, zz = _e58_p(r, len(K[j[1][2]]), L0, fG); out.append((pp[0], zz[0], j[1][2], j[3]))
        out.sort(); print(f"(3) model G (str. 0–2 = 729 runa kao jedan tok, nula iz 48 × 2·10⁶ + max-stabilnost): " + "; ".join(f"{m} {s_:+d}: z {z_:.2f}, p {p_:.3g}" for p_, z_, m, s_ in out)
                          + f" → najmanji p × 6 = {min(1, out[0][0] * 6):.3g} [{time.time() - t0:.0f} s]", flush=True)
        if not a.full: return
        # (4) svaka stranica: poslovi po (preslikavanje, predznak, skupina stranica) radi paralelnosti
        grp = [list(range(i, 55, 4)) for i in range(4)]; P55 = list(range(55))
        _, F = _e58_gumbel_null(pool, P55, L0, 48, 5830000, "e58_nula")
        print(f"(4) nula po stranici (48 × 2·10⁶): β {F[:, 1].min():.1f}–{F[:, 1].max():.1f} [{time.time() - t0:.0f} s]", flush=True); R = []
        _e58_split_ck("e58_str", grp)   # ciklus 24: posao = jedna stranica (≈ 4 min), jer se kontejner gasi dok sesija miruje
        for j, r in _ck_imap(pool, [("flat", ("file", fn, mp), None, sg, [p]) for mp in K for sg in (-1, 1) for p in range(55)], "e58_str"):
            pp, zz = _e58_p(r, len(K[j[1][2]]), L0, F[j[4]]); R += [(pp[i], zz[i], p, j[1][2], j[3]) for i, p in enumerate(j[4])]
            if len(R) % 11 == 0: print(f"   … {len(R)}/{55 * 6} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(); zs = np.array([r[1] for r in R]); ps = np.array([r[0] for r in R]); nt = len(R)
        print(f"(4) {nt} testova: z sredina {zs.mean():+.2f}, sd {zs.std():.2f}, max {zs.max():.2f}; p < 0,05: {np.mean(ps < 0.05):.3f}, p < 0,01: {np.mean(ps < 0.01):.3f}; "
              f"najmanji p {ps.min():.3g} × {nt} = {min(1, ps.min() * nt):.3g} [{time.time() - t0:.0f} s]", flush=True)
        for p_, z_, pg, mp, sg in R[:5]:
            Cs = C[BND[pg]:BND[pg + 1]]; k = K[mp]; v, se = _e51_scan(Cs, k, sg, LM); st, d, nr, _ = _e51_path(Cs, k, sg, LM, se)
            _, lm = _beam_retry(Cs, np.resize(np.asarray(k[st:st + 3 * len(Cs) + 10], int), 3 * len(Cs) + 10), sg)
            print(f"   str. {pg:2d} {mp} {sg:+d}: z {z_:+.2f}, p {p_:.3g} × {nt} = {min(1, p_ * nt):.3g}; početak {st}, beam LM {lm:.2f} (nula najboljeg puta ≈ −7,4 do −8,2, §84): "
                  + "".join(LAT[x] for x in d)[:60], flush=True)


E59_N = 64   # prefiks stranice (najkraća stranica LP2 ima 66 runa); kontrola: z ≈ 30 na 64 rune (Atbash, pomak 12821)

def _e59_ctl(arg):
    """Kontrola E59 u radniku: LP1 tekst (E59_N runa) šifriran KEYSKIP-om s 560.13 mod od pomaka 12821 (za „ključ unatrag” od pomaka u obrnutom toku),
    pa preoblikovan kompozicijom; sken s pravom kompozicijom i bez nje; nula 16 × 2·10⁶ (s kompozicijom i bez) + max-stabilnost."""
    from scipy.stats import gumbel_r
    lab, tr, sg, seed = arg; LM = _E51["LM"]; rng = np.random.default_rng(seed); K = _e58_key(_e58_path(), "mod")
    ke = np.ascontiguousarray(K[::-1]) if tr[2] else K; P0 = np.concatenate(_lp1_sections()); n = E59_N
    Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n]; C0 = np.asarray(_e49_enc(Pt, np.asarray(ke[12821:12821 + 4000], int), sg, rng=rng))
    Cobs = (tr[0] * (C0.astype(np.int64) - tr[1])) % 29                                # opaženi šifrat: C′ = ε·C + c ⇒ C = ε·(C′ − c)
    v, se = _e51_scan(_e57_tc(Cobs, tr), ke, sg, LM); v0 = _e51_scan(Cobs, K, sg, LM)[0]; st, d, _, _ = _e51_path(_e57_tc(Cobs, tr), ke, sg, LM, se)
    nt = np.array([_e51_scan(_e57_tc(Cobs, tr), np.random.default_rng(seed * 100 + t).integers(0, 29, 2000000), sg, LM)[0] for t in range(16)])
    n0 = np.array([_e51_scan(Cobs, np.random.default_rng(seed * 100 + 50 + t).integers(0, 29, 2000000), sg, LM)[0] for t in range(16)])
    p1, z1 = _e58_p(np.array([v]), len(K), 2000000, np.array([gumbel_r.fit(nt)])); p0, z0 = _e58_p(np.array([v0]), len(K), 2000000, np.array([gumbel_r.fit(n0)]))
    return lab, z1[0], p1[0], z0[0], st == 12821, float(np.mean(np.array(d[:n]) == Pt[:len(d[:n])]))

def _e59_bnul(arg):
    """Nula beam LM-a istog postupka (pravilo 10, ciklus 25): slučajan ključ duljine L, isti prefiks i kompozicija → sken, najbolji put, beam LM."""
    pg, L, sg, tr, seed = arg; C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]; n = E59_N
    Cs = _e57_tc(C[BND[pg]:BND[pg] + n], tr); k = np.random.default_rng(seed).integers(0, 29, L, dtype=np.uint8)
    v, se = _e51_scan(Cs, k, sg, LM); st, d, _, _ = _e51_path(Cs, k, sg, LM, se)
    return float(_beam_retry(Cs, np.resize(np.asarray(k[st:st + 3 * n + 10], int), 3 * n + 10), sg)[1])

def cmd_e59(a):
    """E57 × 560.13 (§89/1): kompozicije P = (ε·C + c) ∓ K s ključem iz DATA/560.13 (mod/rej/b5, ±, bilo koji pomak), model S (ključ ispočetka na svakoj
    stranici) na prvih E59_N = 64 rune svake stranice (puna stranica: ≈ 40 h; prefiks: ≈ 10 h, snaga kontrole z ≈ 30).
    (0) kontrole (5 kompozicija, pomak 12821); (1) max-stabilnost na prefiksima (Atbash, 2·10⁵ → 2·10⁶, 48 + 48 nula);
    --full: (2) nula po kompoziciji 48 × 2·10⁶ po prefiksu; (3) 26 kombinacija × 55 prefiksa = 1430 testova; (4) tri najbolja: 200 nula iste kompozicije, Bonferroni, dekodiranje."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); fn = _e58_path(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); n = E59_N; L0 = 2000000
    K = {mp: _e58_key(fn, mp) for mp in ("mod", "rej", "b5")}; SG = [(p, p + 1, n) for p in range(55)]
    VAR = _E57_TR + [("NOT", (1, 6, 0)), ("NOT", (1, 23, 0))]; ntk = lambda tr: (tr[0], tr[1], 0)   # nula: obrtanje slučajnog ključa ne mijenja ništa
    with _e51_pool(a.img) as pool:
        print(f"(0) kontrole ({n} runa LP1, KEYSKIP s 560.13 mod od pomaka 12821, pa kompozicija; nula 16 × 2·10⁶ + max-stabilnost do 118,8 M):", flush=True)
        for lab, z1, p1, z0, ok, fr in pool.imap(_e59_ctl, [(lab, tr, 1 if lab == "NOT" else -1, 5900 + i) for i, (lab, tr) in enumerate(VAR[:5])]):
            print(f"   {lab:14s} | E58 bez kompozicije: z {z0:6.1f} | E59: z {z1:6.1f}, p {p1:.2g} | početak {'TOČAN' if ok else 'kriv'}, točnih runa {fr:.0%} [{time.time() - t0:.0f} s]", flush=True)
        tA = (-1, 28, 0)
        V5 = np.array([r for _, r in _ck_imap(pool, [("nul", 200000, 5910000 + t, -1, SG, False, 0, tA) for t in range(48)], "e59_val5")])
        V6 = np.array([r for _, r in _ck_imap(pool, [("nul", L0, 5920000 + t, -1, SG, False, 0, tA) for t in range(48)], "e59_nula_-1_28")])
        F5 = np.array([gumbel_r.fit(V5[:, i]) for i in range(55)]); F6 = np.array([gumbel_r.fit(V6[:, i]) for i in range(55)])
        loc6 = F5[:, 0] + F5[:, 1] * np.log(10); pv = gumbel_r.sf(V6, loc6[None, :], F5[None, :, 1]); dl_ = (loc6 - F6[:, 0]) / F6[:, 1]
        print(f"(1) max-stabilnost na prefiksima ({n} runa, Atbash, 55 prefiksa, 48 + 48 nula): (predviđeni − izmjereni loc)/β sredina {dl_.mean():+.2f}, sd {dl_.std():.2f}; "
              f"β {F6[:, 1].min():.1f}–{F6[:, 1].max():.1f}; p nule pod predviđanjem: sredina {pv.mean():.2f}, < 0,05: {np.mean(pv < 0.05):.3f}, < 0,01: {np.mean(pv < 0.01):.3f} [{time.time() - t0:.0f} s]", flush=True)
        if not a.full: return
        F = {ntk(tA): F6}
        for i, tr in enumerate(dict.fromkeys(ntk(tr) for _, tr in VAR)):
            if tr in F: continue
            V = np.array([r for _, r in _ck_imap(pool, [("nul", L0, 5930000 + 1000 * i + t, -1, SG, False, 0, tr) for t in range(48)], f"e59_nula_{tr[0]}_{tr[1]}")])
            F[tr] = np.array([gumbel_r.fit(V[:, j]) for j in range(55)])
        print(f"(2) nula po kompoziciji (48 × 2·10⁶ po prefiksu): " + "; ".join(f"{k_[:2]}: β {f[:, 1].min():.1f}–{f[:, 1].max():.1f}" for k_, f in F.items()) + f" [{time.time() - t0:.0f} s]", flush=True)
        T = [(lab, tr, mp, sg) for mp in K for sg in (-1, 1) for lab, tr in _e57_variants(mp, sg)]; R = []
        for j, r in _ck_imap(pool, [("flat", ("file", fn, mp), None, sg, [SG[p]], False, 0, tr) for _, tr, mp, sg in T for p in range(55)], "e59_str"):
            tr = j[7]; p = j[4][0][0]; pp, zz = _e58_p(r, len(K[j[1][2]]), L0, F[ntk(tr)][p:p + 1]); lab = next(l for l, t_, m_, s_ in T if t_ == tr and m_ == j[1][2] and s_ == j[3])
            R.append((pp[0], zz[0], p, j[1][2], j[3], lab, tr))
            if len(R) % 55 == 0: print(f"   … {len(R)}/{55 * len(T)} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(key=lambda r: r[0]); zs = np.array([r[1] for r in R]); ps = np.array([r[0] for r in R]); nt = len(R)
        print(f"(3) {nt} testova ({len(T)} kombinacija × 55 prefiksa): z sredina {zs.mean():+.2f}, sd {zs.std():.2f}, max {zs.max():.2f}; p < 0,05: {np.mean(ps < 0.05):.3f}, p < 0,01: {np.mean(ps < 0.01):.3f}; "
              f"najmanji p {ps.min():.3g} × {nt} = {min(1, ps.min() * nt):.3g}; po kompoziciji max z: "
              + ", ".join(f"{l} {max(r[1] for r in R if r[5] == l):.2f}" for l in dict.fromkeys(r[5] for r in R)) + f" [{time.time() - t0:.0f} s]", flush=True)
        for p_, z_, pg, mp, sg, lab, tr in R[:3]:
            k = K[mp]; k = np.ascontiguousarray(k[::-1]) if tr[2] else k; Cs = _e57_tc(C[BND[pg]:BND[pg] + n], tr); v, se = _e51_scan(Cs, k, sg, LM)
            nl = np.array([r[0] for _, r in pool.imap(_e51_job, [("nul", L0, 5990000 + 1000 * pg + t, -1, [SG[pg]], False, 0, ntk(tr)) for t in range(200)], chunksize=4)])
            pd, zd = _e58_p(np.array([v]), len(k), L0, np.array([gumbel_r.fit(nl)])); st, d, _, _ = _e51_path(Cs, k, sg, LM, se)
            _, lm = _beam_retry(Cs, np.resize(np.asarray(k[st:st + 3 * n + 10], int), 3 * n + 10), sg)
            bn = np.array(pool.map(_e59_bnul, [(pg, len(k), sg, tr, 5995000 + 1000 * pg + t) for t in range(8)]))
            print(f"   [{lab}] str. {pg:2d} {mp} {sg:+d}: z {z_:+.2f}, p {p_:.3g}; 200 nula iste kompozicije: z {zd[0]:+.2f}, p {pd[0]:.3g} × {nt} = {min(1, pd[0] * nt):.3g}; "
                  f"početak {st}, beam LM {lm:.2f} (nula istog postupka, 8 slučajnih ključeva duljine {len(k)}: sredina {bn.mean():.2f}, raspon {bn.min():.2f} … {bn.max():.2f}): " + "".join(LAT[x] for x in d)[:60], flush=True)


# ---------------------------------------------------------------- E60 (ciklus 26): kovarijacija lag-3/5/6 (§91/1)
def _e60_setup():
    """LP2 kao niz riječi: c (rune), wid (riječ), pid (stranica), indeksi parova unutar riječi za lagove 3, 5, 6 i engleski težinski profil razlika na lagu 3."""
    segs = segments()[:55]; W = [(p, w) for p, sg_ in enumerate(segs) for w in words(sg_)]; lens = np.array([len(w) for _, w in W])
    c = np.array([x for _, w in W for x in w]); wid = np.repeat(np.arange(len(W)), lens); pid = np.repeat(np.array([p for p, _ in W]), lens)
    PR = {k: np.flatnonzero(wid[:-k] == wid[k:]) for k in (3, 5, 6)}
    eng = np.array([x for w in corpus_words(400000) for x in w])[:2_000_000]; w3 = np.bincount((eng[3:] - eng[:-3]) % 29, minlength=29) / (len(eng) - 3) - 1 / 29
    return c, wid, pid, lens, PR, w3

def _e60_signals(c, wid, PR, w3, nW):
    """Po riječi: a5 = #(c[i+5] = c[i]), a6 = #(c[i+6] ≡ 24 − 2·c[i]) (§82), a3 = Σ w3(c[i+3] − c[i]) (engleski profil razlika na lagu 3; LP2 ima manjak, §50)."""
    i5, i6, i3 = PR[5], PR[6], PR[3]
    a5 = np.bincount(wid[i5], (c[i5 + 5] == c[i5]).astype(float), nW); a6 = np.bincount(wid[i6], (c[i6 + 6] == (24 - 2 * c[i6]) % 29).astype(float), nW)
    a3 = np.bincount(wid[i3], w3[(c[i3 + 3] - c[i3]) % 29], nW); return a5, a6, a3

def _e60_stats(a5, a6, a3, lens, wp, n5, n6, n3, w3v):
    """Preregistrirano: (P) stranice — Pearson r standardiziranih viškova (a − n·p)/√(n·var) preko 55 str.; (W) riječi duljine ≥ 7 — r unutar
    slojeva iste duljine (centrirano po duljini). Statistika zajedničkog mehanizma S = r56 − r53 − r63 (očekivani predznaci: lag-5 i lag-6 višak
    zajedno, lag-3 manjak uz njih)."""
    def zp(a, n, var, mu): s = np.bincount(wp, a, 55); return np.where(n > 0, (s - n * mu) / np.sqrt(np.maximum(n, 1) * var), 0.0)
    P = np.array([zp(a5, n5, (1 / 29) * (28 / 29), 1 / 29), zp(a6, n6, (1 / 29) * (28 / 29), 1 / 29), zp(a3, n3, w3v, 0.0)])
    rp = np.corrcoef(P); m = lens >= 7; X = np.array([a5[m], a6[m], a3[m]]); L = lens[m]
    for Lv in np.unique(L): X[:, L == Lv] -= X[:, L == Lv].mean(1, keepdims=True)
    cv = X @ X.T; rw = cv / np.sqrt(np.outer(np.diag(cv), np.diag(cv)))
    S = lambda r: r[0, 1] - r[0, 2] - r[1, 2]
    return S(rp), S(rw), rp, rw, P, X

def _e60_null_text(rng, N):
    """Uniformne rune s pravilom protiv dvojki (q = 0,8075) — kao nula E55."""
    v = rng.integers(0, 29, 3 * N); u = rng.random(3 * N); c = np.empty(N, np.int64); c[0] = v[0]; t = 1
    for i in range(1, N):
        while v[t] == c[i - 1] and u[t] < 0.8075: t += 1
        c[i] = v[t]; t += 1
    return c

def cmd_e60(a):
    """E60 (§92): imaju li tri slaba signala unutar riječi — lag-5 ponavljanje (§9), lag-6 pravilo 27x+24 (§82), lag-3 manjak engleskih razlika (§50) —
    zajednički izvor? Test (P) po stranicama i (W) po riječima iste duljine; nula N1 = slučajni tekst (uniformno + pravilo protiv dvojki, ista struktura
    riječi), N2 = neovisna permutacija signala (stranice / unutar sloja duljine); kontrole: zajednički mehanizam (stranice / riječi) i neovisni mehanizmi."""
    import time
    rng = np.random.default_rng(60); t0 = time.time(); c0, wid, pid, lens, PR, w3 = _e60_setup(); N = len(c0); nW = len(lens)
    wp = pid[np.cumsum(lens) - 1]; w3v = float(np.mean(w3 ** 2))
    n5, n6, n3 = (np.bincount(wp, np.bincount(wid[PR[k]], minlength=nW), 55) for k in (5, 6, 3))
    st = lambda c: _e60_stats(*_e60_signals(c, wid, PR, w3, nW), lens, wp, n5, n6, n3, w3v)
    R = 5000 if a.full else 1000; RC = 200 if a.full else 100
    Sp, Sw, rp, rw, P0, X0 = st(c0); a5, a6, a3 = _e60_signals(c0, wid, PR, w3, nW)
    print(f"(0) LP2: {N} runa, {nW} riječi ({int(np.sum(lens >= 7))} duljine ≥ 7); parovi unutar riječi lag 3/5/6: {len(PR[3])}/{len(PR[5])}/{len(PR[6])}")
    print(f"    lag-5 ponavljanja {int(a5.sum())} (očekivano {len(PR[5]) / 29:.1f}), lag-6 27x+24 {int(a6.sum())} (očekivano {len(PR[6]) / 29:.1f}), lag-3 Σw3 {a3.sum():+.4f}")
    nm = ("5", "6", "3")
    print(f"(1) LP2 korelacije — stranice (55): r56 {rp[0,1]:+.3f}, r53 {rp[0,2]:+.3f}, r63 {rp[1,2]:+.3f} → S_P {Sp:+.3f}; riječi (sloj duljine): r56 {rw[0,1]:+.3f}, r53 {rw[0,2]:+.3f}, r63 {rw[1,2]:+.3f} → S_W {Sw:+.3f}")
    NA = [st(_e60_null_text(rng, N)) for _ in range(R)]; NS = np.array([r[:2] for r in NA]); pr = lambda v, x: (1 + np.sum(v >= x)) / (len(v) + 1)
    IJ = ((0, 1), (0, 2), (1, 2)); NRp = np.array([[r[2][i, j] for i, j in IJ] + [r[3][i, j] for i, j in IJ] for r in NA])
    obs = np.array([rp[i, j] for i, j in IJ] + [rw[i, j] for i, j in IJ]); p2 = [(1 + np.sum(np.abs(NRp[:, t]) >= abs(obs[t]))) / (R + 1) for t in range(6)]
    print("    (eksplorativno) pojedinačne korelacije, dvostrani p iz N1 (× 6 parova): " + ", ".join(f"{lv} r{nm[i]}{nm[j]} {obs[t]:+.3f} p {p2[t]:.3f}"
          for t, (lv, (i, j)) in enumerate([("str.", ij) for ij in IJ] + [("rij.", ij) for ij in IJ])) + f" → najmanji p × 6 = {min(1, 6 * min(p2)):.3f}")
    NR = 10000; m = lens >= 7; L = lens[m]; PP = []; PW = []
    S = lambda r: r[0, 1] - r[0, 2] - r[1, 2]
    for _ in range(NR):
        Q = P0.copy(); Q[1] = rng.permutation(Q[1]); Q[2] = rng.permutation(Q[2]); PP.append(S(np.corrcoef(Q)))
        Y = X0.copy()
        for Lv in np.unique(L):
            ix = np.flatnonzero(L == Lv); Y[1, ix] = Y[1, rng.permutation(ix)]; Y[2, ix] = Y[2, rng.permutation(ix)]
        cv = Y @ Y.T; PW.append(S(cv / np.sqrt(np.outer(np.diag(cv), np.diag(cv)))))
    PP, PW = np.array(PP), np.array(PW)
    pP = max(pr(NS[:, 0], Sp), pr(PP, Sp)); pW = max(pr(NS[:, 1], Sw), pr(PW, Sw))
    print(f"(2) nula N1 (slučajni tekst, {R}): S_P {NS[:,0].mean():+.3f} ± {NS[:,0].std():.3f}, S_W {NS[:,1].mean():+.3f} ± {NS[:,1].std():.3f}; "
          f"N2 (permutacija, {NR}): S_P {PP.mean():+.3f} ± {PP.std():.3f}, S_W {PW.mean():+.3f} ± {PW.std():.3f}")
    print(f"    jednostrani p (veći od N1/N2): S_P {pr(NS[:,0], Sp):.4f} / {pr(PP, Sp):.4f} → {pP:.4f} × 2 = {min(1, 2 * pP):.4f}; "
          f"S_W {pr(NS[:,1], Sw):.4f} / {pr(PW, Sw):.4f} → {pW:.4f} × 2 = {min(1, 2 * pW):.4f}  [{time.time() - t0:.0f} s]")
    q5, q6 = PR[5], PR[6]; wq5, wq6 = wid[q5], wid[q6]; pq5, pq6 = pid[q5], pid[q6]
    def plant(c, sel5, sel6):
        c = c.copy(); c[sel5 + 5] = c[sel5]; c[sel6 + 6] = (24 - 2 * c[sel6]) % 29; return c
    def ctl(kind):
        c = _e60_null_text(rng, N)
        if kind == "zajednički (stranice)":
            pg = rng.choice(55, 16, replace=False); s5 = rng.choice(q5[np.isin(pq5, pg)], 30, replace=False); s6 = rng.choice(q6[np.isin(pq6, pg)], 33, replace=False)
        elif kind == "zajednički (riječi)":
            ws = rng.choice(np.flatnonzero(lens >= 7), 30, replace=False); s5 = np.array([rng.choice(q5[wq5 == w]) for w in ws]); s6 = np.array([rng.choice(q6[wq6 == w]) for w in ws])
        else:
            pa, pb = rng.choice(55, 16, replace=False), rng.choice(55, 16, replace=False)
            s5 = rng.choice(q5[np.isin(pq5, pa)], 30, replace=False); s6 = rng.choice(q6[np.isin(pq6, pb)], 33, replace=False)
        return st(plant(c, s5, s6))
    tP, tW = np.quantile(NS[:, 0], 0.975), np.quantile(NS[:, 1], 0.975)
    print(f"(3) kontrole ({RC} replika; umetnuto 30 lag-5 ponavljanja i 33 lag-6 pogotka ≈ višak LP2, §9/§82; lag-3 nije umetnut; prag = 97,5. percentil N1, tj. α 0,05 / 2):")
    for kind in ("zajednički (stranice)", "zajednički (riječi)", "neovisni (stranice)"):
        RS = np.array([ctl(kind)[:2] for _ in range(RC)]); RR = np.array([[r[0][0, 1], r[1][0, 1]] for r in [ctl(kind)[2:4] for _ in range(20)]])
        print(f"   {kind:22s}: S_P {RS[:,0].mean():+.3f}, otkriveno {np.mean(RS[:,0] > tP):.2f}; S_W {RS[:,1].mean():+.3f}, otkriveno {np.mean(RS[:,1] > tW):.2f}; r56 stranice/riječi {RR[:,0].mean():+.3f} / {RR[:,1].mean():+.3f}")
    print(f"   [{time.time() - t0:.0f} s]")

# ---------------------------------------------------------------- E61 (ciklus 27): kompozicije × 328 lokalno ravnih tokova (§93/1)
def _e61_variants(v, sg):
    """Kompozicije E57 za lokalni tok v = ('pix', slika, ime) | ('e48', ime, mp) | ('file', putanja, mp); NOT samo za bajtno 'mod' preslikavanje."""
    mod = (v[0] != "pix" and v[2] == "mod") or (v[0] == "pix" and "mod29" in v[2])
    return list(_E57_TR) + ([("NOT", (1, 6 if sg == 1 else 23, 0))] if mod else [])

def cmd_e61(a):
    """E61 (§94): E57 kompozicije (Atbash, Beaufort, Atbash+3, ključ unatrag, NOT) za 328 lokalno ravnih tokova iz E50(3) (u E52 testirani samo bez kompozicije).
    (1) kontrole na stvarnom nestacionarnom toku (najveći pikselni tok, lokalno ravni prozor) za svaku kompoziciju; (2) sken po stranicama
    (cijela stranica, E51 kvadrigram, retry); nula po kompoziciji = mreža E57 (kontrolne točke e57_t*_nula se ponovno koriste).
    Zadano: 21 pikselni tok LP slika; --full: svih 328 (kontrolne točke)."""
    import time
    rng = np.random.default_rng(61); C, N, BND, LP, glob_f, local_f = _e50_tools(); P0 = np.concatenate(_lp1_sections()); LM = _e51_lm(4)
    _E51.update(img=a.img); t0 = time.time(); flat, getk, S = _e50_flat(a, glob_f, local_f)
    kinds = {}
    for nm, v in flat.items(): kinds.setdefault(v[0], []).append(nm)
    Ls = {nm: len(_e52_key(v)) for nm, v in flat.items()}
    print(f"(0) E50(3) lokalni filtar: {len(flat)} tokova (" + ", ".join(f"{k_}: {len(v)} / {sum(Ls[n] for n in v) / 1e6:.1f} M" for k_, v in kinds.items()) + f") [{time.time() - t0:.0f} s]", flush=True)
    nm0 = max(kinds.get("pix", list(flat)), key=lambda n: Ls[n]); k0 = _e52_key(flat[nm0]); n20 = BND[21] - BND[20]
    print(f"(1) kontrole: LP1 tekst ({n20} runa) šifriran KEYSKIP-om tokom „{nm0}” (L = {len(k0)}) iz lokalno ravnog prozora, pa kompozicija; 6 nula sa slučajnim ključem iste duljine:", flush=True)
    for lab, tr in _E57_TR + [("NOT", (1, 6, 0))]:
        sg = 1 if lab == "NOT" else -1; ke = np.ascontiguousarray(k0[::-1]) if tr[2] else k0; u, d_, off = local_f(ke); o = off + int(rng.integers(0, 12000 - 300))
        Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n20]; C0 = np.asarray(_e49_enc(Pt, ke[o:], sg, rng=rng)); Cobs = (tr[0] * (C0.astype(np.int64) - tr[1])) % 29
        v, se = _e51_scan(_e57_tc(Cobs, tr), ke, sg, LM); v0 = _e51_scan(Cobs, k0, sg, LM)[0]; st, dd, _, _ = _e51_path(_e57_tc(Cobs, tr), ke, sg, LM, se)
        nl = np.array([_e51_scan(_e57_tc(Cobs, tr), np.random.default_rng(6100 + t).integers(0, 29, len(k0)), sg, LM)[0] for t in range(6)])
        n0 = np.array([_e51_scan(Cobs, np.random.default_rng(6150 + t).integers(0, 29, len(k0)), sg, LM)[0] for t in range(6)])
        print(f"   {lab:14s} | bez kompozicije (E52): z {(v0 - n0.mean()) / n0.std():6.1f} | E61: z {(v - nl.mean()) / nl.std():6.1f} | početak {'TOČAN' if st == o else 'pogrešan'}, točnih runa {np.mean(dd[:n20] == Pt[:len(dd[:n20])]):.0%} [{time.time() - t0:.0f} s]", flush=True)
    names = sorted(kinds.get("pix", []) if not a.full else list(flat), key=lambda n: -Ls[n]); P55 = list(range(55))
    V = [(lab, tr, n, sg) for n in names for sg in (-1, 1) for lab, tr in _e61_variants(flat[n], sg)]
    print(f"(2) {'svih ' + str(len(names)) if a.full else str(len(names)) + ' pikselnih'} tokova × ± × kompozicije = {len(V)} skenova × 55 stranica", flush=True); R = []
    with _e51_pool(a.img) as pool:
        for tr in dict.fromkeys(v[1] for v in V):
            tg = f"{tr[0]}_{tr[1]}_{tr[2]}"; zf = _e51_grid(pool, t0, ck=f"e57_t{tg}", tr=tr); VV = [v for v in V if v[1] == tr]; lab = VV[0][0]; done = 0
            for j, vv in _ck_imap(pool, [("flat", flat[n], None, sg, P55, False, 0, tr) for _, _, n, sg in VV], f"e61{'_full' if a.full else ''}_t{tg}"):
                n = next(k_ for k_, w in flat.items() if w == j[1]); z = zf(vv, Ls[n], slice(None)); R += [(z[p], p, n, None, j[3], lab, tr) for p in P55]; done += 1
                if done % 50 == 0: print(f"   {lab} {tr}: … {done}/{len(VV)} [{time.time() - t0:.0f} s]", flush=True)
            zz = np.array([r[0] for r in R if r[6] == tr]); print(f"   {lab} {tr}: {len(zz)} testova, z sredina {zz.mean():+.2f}, sd {zz.std():.2f}, max {zz.max():.2f} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R]); ntest = len(R)
        print(f"(3) ukupno {ntest} testova: z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; z > 4: {np.mean(allz > 4):.3%}; "
              f"Gumbelov mod maksimuma šuma ≈ {(np.log(ntest) - 0.5772) / 1.2825:.2f}; po kompoziciji max z: "
              + ", ".join(f"{l} {max(r[0] for r in R if r[5] == l):.2f}" for l in dict.fromkeys(r[5] for r in R)) + f" [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:5]: print(f"   z {r[0]:+5.2f} [{r[5]}] str. {r[1]:2d} {r[2][:60]} {r[4]:+d}")
        for r in R[:3]: _e51_check(pool, C, BND, LM, S, [r[:5]], ntest, tag=f"[{r[5]}] ", trs=[r[6]], getk=lambda n: _e52_key(flat[n]))

# ---------------------------------------------------------------- E62 (ciklus 28): V-SILENT instrument (Dukotah C11: ključ mod 36, 7 tihih simbola, razmak je simbol otvorenog teksta)
def _e62_lm(order=4, nwords=572154):
    """Kvadrigram nad 30 simbola (29 runa + razmak = 29), kontekst u bazi 31 (30 = nepoznato). Tablica (31^(order−1), 30) log p."""
    seq = []
    for w in corpus_words(nwords): seq += w + [29]
    return _lm62_from(seq, order)

def _lm62_from(seq, order=4):
    """Isti izračun kao _e62_lm (30 simbola, razmak = 29, kontekst u bazi 31), iz proizvoljnog niza (ciklus 35: višejezični LM)."""
    eng = np.array(seq, dtype=np.int64); A = 30
    p = [None, np.bincount(eng, minlength=A).astype(float) + 1]; p[1] = (p[1] / p[1].sum())[None, :]
    for m in range(2, order + 1):
        code = np.zeros(len(eng) - m + 1, np.int64)
        for t in range(m): code = code * A + eng[t:len(eng) - m + 1 + t]
        cnt = np.bincount(code, minlength=A ** m).reshape(A ** (m - 1), A).astype(float)
        lower = np.tile(p[m - 1], (A, 1)); tot = cnt.sum(1, keepdims=True); T = (cnt > 0).sum(1, keepdims=True)
        p.append(np.where(tot > 0, (cnt + T * lower) / np.maximum(tot + T, 1), lower))
    nc = 31 ** (order - 1); out = np.zeros((nc, A))
    for c in range(nc):
        d = [(c // 31 ** (order - 2 - t)) % 31 for t in range(order - 1)]; j = 0
        while j < order - 1 and d[order - 2 - j] != 30: j += 1
        idx = 0
        for t in range(order - 1 - j, order - 1): idx = idx * A + d[t]
        out[c] = p[j + 1][idx]
    return np.log(out).astype(np.float32)

def _e62_enc(P30, K36):
    """V-SILENT točno po Dukotahu (c11 enc_silent): strict filter mod 36 (dok (p + K[j]) mod 36 = prethodni → j += 1), ispisuje se samo c < 29.
    Vraća (ispisane rune, indeksi otvorenog teksta koji su ispisani)."""
    out, idx, jj, j, cp = [], [], [], 0, None
    for i, p in enumerate(P30):
        while (p + K36[j]) % 36 == cp: j += 1
        cp = (p + K36[j]) % 36
        if cp < 29: out.append(cp); idx.append(i); jj.append(j)
        j += 1
    return np.array(out, np.int64), np.array(idx), np.array(jj)

def _e62_text(rng, n):
    """Kontrolni otvoreni tekst: riješeni LP1 s granicama riječi (29), slučajan početak, ≈ n simbola."""
    seq = []
    for nm in ["0_warning", "0_welcome", "0_wisdom", "0_koan_1", "0_loss_of_divinity", "jpg107-167", "jpg229"]:
        for ch in open(P("relikd_LiberPrayground", "pages", f"solved_{nm}.txt"), encoding="utf-8").read():
            if ch in IDX: seq.append(IDX[ch])
            elif ch not in "\n/" and seq and seq[-1] != 29: seq.append(29)
    seq = np.array(seq); o = int(rng.integers(0, len(seq) - n - 1)); return seq[o:o + n]

# ---- C jezgra za E62 (ciklus 32): iste ocjene kao _e62_core2 (provjera: e69), ≈ 19× brže; bez prevoditelja ili uz BEZ_C=1 koristi se numpy
_E62_C = r'''
// V-SILENT Viterbi (isto kao _e62_core2). TB/TH: za kontekst H i vrijednost ključa k (36 = izvan ključa) najbolji tihi simbol: ocjena i sljedeći kontekst.
#include <stdint.h>
#include <stdlib.h>
#define NEG (-1e9f)
void e62_tab(const float *LM, int nc, float *TB, int32_t *TH){
  for(int h=0;h<nc;h++){ int b=(h%961)*31;
    for(int k=0;k<37;k++){ float v=NEG; int c0=k==36?29:(29-k+36)%36; if(c0>29)c0=29; int bc=c0;   // argmax prvi maksimum
      if(k<36) for(int q=29;q<36;q++){ int c=(q-k+36)%36; if(c<=29 && LM[h*30+c]>v){ v=LM[h*30+c]; bc=c; } }
      TB[h*37+k]=v; TH[h*37+k]=b+bc; } } }
int e62_core(const int32_t *Cs,int n,const uint8_t *kk,int S,int W,int G,const float *LM,int nc,const float *TB,const int32_t *TH,float *out){
  // kk: S+n+1 vrijednosti, 36 = izvan ključa
  float *buf=malloc(sizeof(float)*S*4); int32_t *hb=malloc(sizeof(int32_t)*S*4);
  float *D=buf,*A=buf+S,*B=buf+2*S,*X=buf+3*S; int32_t *H=hb,*HA=hb+S,*HB=hb+2*S,*HX=hb+3*S;
  for(int s=0;s<S;s++){ D[s]=s<W?0.f:NEG; H[s]=nc-1; }
  int32_t pt[37]; int32_t okt[37];
  for(int i=0;i<n;i++){
    for(int k=0;k<37;k++){ int p=((Cs[i]-(k==36?0:k))%36+36)%36; okt[k]=(k<36&&p<=29); pt[k]=p>29?29:p; }
    const uint8_t *q=kk+i;
    #pragma GCC ivdep
    for(int s=0;s<S;s++){ int p=pt[q[s]]; float v=D[s]+LM[H[s]*30+p]; B[s]=okt[q[s]]?v:NEG; HB[s]=(H[s]%961)*31+p; }
    float *Dg=D; int32_t *Hg=H; float *Y=A; int32_t *HY=HA; float *Y2=X; int32_t *HY2=HX;
    for(int g=1;g<=G;g++){
      Y[0]=NEG; HY[0]=nc-1;
      #pragma GCC ivdep
      for(int s=1;s<S;s++){ int x=Hg[s-1]*37+q[s-1]; Y[s]=Dg[s-1]+TB[x]; HY[s]=TH[x]; }
      #pragma GCC ivdep
      for(int s=0;s<S;s++){ int p=pt[q[s]]; float v=okt[q[s]]?Y[s]+LM[HY[s]*30+p]:NEG; int w=v>B[s]; B[s]=w?v:B[s]; HB[s]=w?(HY[s]%961)*31+p:HB[s]; }
      if(g==1){ Dg=A;Hg=HA;Y=X;HY=HX; } else { float*t=Dg;int32_t*th=Hg; Dg=Y;Hg=HY;Y=t;HY=th; }
    }
    float*t=D;int32_t*th=H; D=B;H=HB; B=t;HB=th;
  }
  int j=0; for(int s=1;s<S;s++) if(D[s]>D[j]) j=s;
  *out=D[j]; free(buf); free(hb); return j; }
'''

_E62_CS = {}
def _e62_corec(Cs, k, LM, G, W):
    """C inačica _e62_core2 (isti potpis i rezultat); ako nema biblioteke, poziva numpy inačicu."""
    import ctypes
    if "lib" not in _E62_CS: _E62_CS["lib"] = _c_lib(_E62_C, "e62")
    lib = _E62_CS["lib"]
    if lib is None: return _e62_core2(Cs, k, LM, G, W)
    pt = lambda x: x.ctypes.data_as(ctypes.c_void_p); nc = LM.shape[0]
    if _E62_CS.get("LM") is not LM:
        lm = np.ascontiguousarray(LM, np.float32); TB = np.empty((nc, 37), np.float32); TH = np.empty((nc, 37), np.int32)
        lib.e62_tab(pt(lm), nc, pt(TB), pt(TH)); _E62_CS.update(LM=LM, lm=lm, TB=TB, TH=TH)
    n = len(Cs); S = W + G * n; Lk = S + n + 1; kk = np.full(Lk, 36, np.uint8); m = min(len(k), Lk); kk[:m] = k[:m]
    Cc = np.ascontiguousarray(Cs, np.int32); o = ctypes.c_float()
    j = lib.e62_core(pt(Cc), n, pt(kk), S, W, G, pt(_E62_CS["lm"]), nc, pt(_E62_CS["TB"]), pt(_E62_CS["TH"]), ctypes.byref(o)); return float(o.value), int(j)

def _e62_scan(Cs, k36, LM, G=3, block=1 << 17, path=False, core=None):
    """Viterbi V-SILENT po svim početnim pomacima ključa (k36 ∈ 0..35): stanje s = j − i (j = pokazivač ključa nakon ispisane rune i).
    Prije ispisane rune smije biti g = 0..G tihih simbola (svaki troši ključ; njegov otvoreni simbol bira se najbolji od ≤ 7 mogućih uz LM),
    ispisana runa: p = (c − K) mod 36 mora biti ≤ 29. Strict-preskoci (≈ 1/36) nisu posebno modelirani — apsorbiraju se kao tihi simbol.
    Vraća (max ocjena, argmax početni pomak)."""
    n = len(Cs); L = max(len(k36) - n + 1, 1); best = (-np.inf, 0)   # ciklus 32 (G1): svi valjani pomaci; položaji izvan ključa označeni su nevaljanima u jezgri
    for a in range(0, L, block):
        b = min(L, a + block); v, o = (core or _e62_corec)(Cs, k36[a:b + n * (G + 1) + 2], LM, G, b - a)
        if v > best[0]: best = (v, a + o)
    return best

def _e62_core(Cs, k, LM, G, W):
    """Jezgra za W početnih pomaka; drift do G·n pokriven proširenim nizom stanja (W + G·n)."""
    n = len(Cs); nc = LM.shape[0]; LMf = LM.ravel(); S = W + G * n; k = np.asarray(k, np.int64)
    NEG = np.float32(-1e9); D = np.full(S, NEG, np.float32); D[:W] = 0; H = np.full(S, nc - 1, np.int64)
    SIL = np.arange(29, 36)
    def step_lm(H, p): return LMf[H * 30 + p]
    def nxt(H, p): return (H % (31 ** 2)) * 31 + p
    for i in range(n):
        c = int(Cs[i]); base = np.arange(S) + i            # ključni položaj za ispis bez tihih simbola: j = s + i (s = pomak + drift)
        best = np.full(S, NEG, np.float32); Hb = H.copy()
        # g tihih simbola: iz stanja s−g, tihi simboli na ključnim položajima (s−g)+i … (s−1)+i, ispis na s+i
        Dg, Hg = D.copy(), H.copy()
        for g in range(0, G + 1):
            if g > 0:                                       # dodaj jedan tihi simbol: iz stanja s−1 (pomakni nizove za 1)
                Dn = np.full(S, NEG, np.float32); Hn = np.full(S, nc - 1, np.int64)
                kk = k[np.arange(S - 1) + i]                # ključ tihog simbola za prijelaz s−1 → s
                cand = (SIL[:, None] - kk[None, :]) % 36    # mogući otvoreni simboli
                sc = np.where(cand <= 29, LMf[Hg[:-1][None, :] * 30 + np.minimum(cand, 29)], NEG)
                bi = np.argmax(sc, 0); bs = sc[bi, np.arange(S - 1)]
                Dn[1:] = Dg[:-1] + bs; Hn[1:] = nxt(Hg[:-1], cand[bi, np.arange(S - 1)])
                Dg, Hg = Dn, Hn
            idx = np.minimum(base + g * 0, len(k) - 1); p = (c - k[np.minimum(np.arange(S) + i + 0, len(k) - 1)]) % 36
            ok = p <= 29; v = np.where(ok, Dg + LMf[Hg * 30 + np.minimum(p, 29)], NEG)
            w = v > best; best = np.where(w, v, best); Hb = np.where(w, nxt(Hg, np.minimum(p, 29)), Hb)
        D, H = best.astype(np.float32), Hb
        # pomak na sljedeću runu: ispis troši ključ (j += 1) — stanje s ostaje s (j − i konstantan)
    j = int(np.argmax(D)); return float(D[j]), j

def _e62_core2(Cs, k, LM, G, W):
    """Brža jezgra (ista logika kao _e62_core): kandidati tihih simbola i ispisani simboli unaprijed po ključnom položaju, int32/float32,
    ispisana runa ocjenjuje se jednom po razini g na zajedničkom nizu ključnih položaja."""
    n = len(Cs); nc = LM.shape[0]; LMf = LM.ravel().astype(np.float32); S = W + G * n; k = np.asarray(k, np.int32)
    NEG = np.float32(-1e9); Lk = S + n + 1; kk = k[:Lk] if len(k) >= Lk else np.concatenate([k, np.zeros(Lk - len(k), np.int32)])
    CAND = ((np.arange(29, 36, dtype=np.int32)[:, None] - kk[None, :]) % 36).astype(np.int32)        # 7 × Lk
    CV = CAND <= 29; CANDc = np.minimum(CAND, 29)
    VAL = np.arange(len(kk)) < min(len(k), len(kk)); CV &= VAL[None, :]   # položaji izvan stvarnog ključa su nevaljani
    D = np.full(S, NEG, np.float32); D[:W] = 0; H = np.full(S, nc - 1, np.int32); M31 = np.int32(31 * 31)
    for i in range(n):
        pr = (np.int32(Cs[i]) - kk[i:i + S]) % 36; okp = (pr <= 29) & VAL[i:i + S]; prc = np.minimum(pr, 29)
        best = np.where(okp, D + LMf[H * 30 + prc], NEG); Hb = (H % M31) * 31 + prc
        Dg, Hg = D, H
        for g in range(1, G + 1):
            cs = CANDc[:, i:i + S - 1]; sc = LMf[Hg[:-1][None, :] * 30 + cs]; sc = np.where(CV[:, i:i + S - 1], sc, NEG)
            bi = sc.argmax(0); ar = np.arange(S - 1); bs = sc[bi, ar]
            Dn = np.full(S, NEG, np.float32); Dn[1:] = Dg[:-1] + bs; Hn = np.full(S, nc - 1, np.int32); Hn[1:] = (Hg[:-1] % M31) * 31 + cs[bi, ar]
            Dg, Hg = Dn, Hn
            v = np.where(okp, Dg + LMf[Hg * 30 + prc], NEG); w = v > best
            best = np.where(w, v, best); Hb = np.where(w, (Hg % M31) * 31 + prc, Hb)
        D, H = best, Hb
    j = int(np.argmax(D)); return float(D[j]), j

E62_N, E62_G = int(os.environ.get("E62_N", 64)), 3           # ciklus 35: E62_N=120 za višejezični ponovni sken (§116)

def _e62_lmx():
    """LM za V-SILENT skenove: engleski (_e62_lm) ili, uz E62_LM=multi, višejezični kvadrigram s razmakom iz svih jezika UDHR u latinici (§116)."""
    if "LM62" not in _E51:
        _E51["LM62"] = _lm62_from(np.concatenate([_e68_runes(t, space=True) for t in _udhr_texts().values()]), 4) if os.environ.get("E62_LM") == "multi" else _e62_lm(4)
    return _E51["LM62"]

def _e62_core_bp(Cs, k, LM, G, W):
    """Kao _e62_core2, ali s povratnim pokazivačima (za mali prozor oko poznatog kraja): vraća (D, BPg, HID)."""
    n = len(Cs); nc = LM.shape[0]; LMf = LM.ravel().astype(np.float32); S = W + G * n; k = np.asarray(k, np.int32)
    NEG = np.float32(-1e9); Lk = S + n + 1; kk = k[:Lk] if len(k) >= Lk else np.concatenate([k, np.zeros(Lk - len(k), np.int32)])
    CAND = ((np.arange(29, 36, dtype=np.int32)[:, None] - kk[None, :]) % 36).astype(np.int32); CV = CAND <= 29; CANDc = np.minimum(CAND, 29)
    VAL = np.arange(len(kk)) < min(len(k), len(kk)); CV &= VAL[None, :]
    D = np.full(S, NEG, np.float32); D[:W] = 0; H = np.full(S, nc - 1, np.int32); M31 = np.int32(31 * 31)
    BPg = np.zeros((n, S), np.int8); HID = np.full((n, G + 1, S), -1, np.int16)
    for i in range(n):
        pr = (np.int32(Cs[i]) - kk[i:i + S]) % 36; okp = (pr <= 29) & VAL[i:i + S]; prc = np.minimum(pr, 29)
        best = np.where(okp, D + LMf[H * 30 + prc], NEG); Hb = (H % M31) * 31 + prc; Dg, Hg = D, H
        for g in range(1, G + 1):
            cs = CANDc[:, i:i + S - 1]; sc = np.where(CV[:, i:i + S - 1], LMf[Hg[:-1][None, :] * 30 + cs], NEG)
            bi = sc.argmax(0); ar = np.arange(S - 1); Dn = np.full(S, NEG, np.float32); Dn[1:] = Dg[:-1] + sc[bi, ar]
            Hn = np.full(S, nc - 1, np.int32); Hn[1:] = (Hg[:-1] % M31) * 31 + cs[bi, ar]; HID[i, g, 1:] = cs[bi, ar]; Dg, Hg = Dn, Hn
            v = np.where(okp, Dg + LMf[Hg * 30 + prc], NEG); w = v > best
            best = np.where(w, v, best); Hb = np.where(w, (Hg % M31) * 31 + prc, Hb); BPg[i] = np.where(w, g, BPg[i])
        D, H = best, Hb
    return D, BPg, HID

def _e62_path(Cs, k, LM, s_end, G=E62_G):
    """Otvoreni tekst najboljeg puta koji završava u stanju s_end (s = j − i): prozor početaka [s_end − G·n, s_end], povratni pokazivači.
    Vraća (početak u ključu, simboli 0..29 uključujući tihe, prosječni log p po simbolu)."""
    n = len(Cs); a0 = max(0, s_end - G * n - 1); W = s_end - a0 + 1
    D, BPg, HID = _e62_core_bp(Cs, np.asarray(k)[a0:a0 + W + G * n + n + 2], LM, G, W)
    s = s_end - a0; out = []; pr = []; kk = np.asarray(k)[a0:]
    for i in range(n - 1, -1, -1):
        g = int(BPg[i, s]); p = (int(Cs[i]) - int(kk[s + i])) % 36; seq = [p]; pr.insert(0, p)
        for t in range(g, 0, -1): seq.append(int(HID[i, t, s - (g - t)]))
        out = seq[::-1] + out; s -= g
    _e62_path.printed = pr
    return a0 + s, out, float(D[s_end - a0]) / max(len(out), 1)

def _e62_key(b, mp, sg):
    """Bajtovi → ključ 0..35: 'm36' = b mod 36, 'r36' = odbaci b ≥ 252, pa mod 36; sg = −1 → c = p − K (ključ negiran)."""
    a = np.frombuffer(bytes(b), np.uint8).astype(np.int64); k = a % 36 if mp == "m36" else a[a < 252] % 36
    return (-k) % 36 if sg < 0 else k

def _e62_pix(nm, mp, sg):
    """Pikselni tok iz E50(3) → ključ 0..35 iz izvornih piksela, uz uniformnost (ključ LP2 mora biti gotovo uniforman, §42/§103):
    bajtni tokovi (mod29/rej): 'p36' = b mod 36 (IoC 1,002), 'pr36' = odbaci b ≥ 252, pa mod 36 (točno uniformno);
    bitni tokovi (… b5): bitovi u skupinama po 6 (0..63), odbaci ≥ 36 — 'p36' od bita 0, 'pr36' od bita 3 (druga faza)."""
    from PIL import Image
    import argparse as _ap
    n_ = int(nm.split()[1]); st = nm.split(None, 2)[2]
    f = os.path.join(_imgdir(_ap.Namespace(img=_E51.get("img"))), f"{n_:02d}.jpg")
    im = np.asarray(Image.open(f).convert("RGB")); g = np.asarray(Image.open(f).convert("L")).reshape(-1); rgb = im.reshape(-1)
    if st.endswith("b5"):
        bits = {"RGB LSB b5": rgb & 1, "siva LSB b5": g & 1, "R LSB b5": im[..., 0].reshape(-1) & 1, "RGB bit1 b5": (rgb >> 1) & 1}[st]
        b = bits[0 if mp == "p36" else 3:]; v = b[:len(b) // 6 * 6].reshape(-1, 6).astype(np.int64) @ (1 << np.arange(5, -1, -1))
        k = v[v < 36]
    else:
        b = {"RGB mod29": rgb, "RGB rej": rgb, "siva mod29": g}[st].astype(np.int64)
        k = b % 36 if mp == "p36" else b[b < 252] % 36
    return ((-k) % 36 if sg < 0 else k).astype(np.int64)

def _e62_job(job):
    """('nul', L, sjemenka, stranice) | ('src', izvor, preslikavanje, predznak, stranice) → max ocjena V-SILENT po stranici (prvih E62_N runa).
    Izvor koji počinje sa „slika ” je pikselni tok (E50(3)), preslikavanja p36/pr36."""
    C, BND = _E51["C"], _E51["BND"]
    LM = _e62_lmx()
    if job[0] == "nul": k = np.random.default_rng(job[2]).integers(0, 36, job[1]); pages = job[3]
    elif job[1].startswith("slika "): k = _e62_pix(job[1], job[2], job[3]); pages = job[4]
    else: k = _e62_key(_e51_sources()[job[1]], job[2], job[3]); pages = job[4]
    return job, np.array([_e62_scan(C[BND[p]:BND[p] + E62_N], k, LM, G=E62_G)[0] for p in pages])

def _e62_grid(pool, t0, levels, ck):
    """Nula po stranici i duljini ključa (V-SILENT, 64 rune): sredina po stranici, sd po duljini × faktor stranice, log-linearna interpolacija."""
    import time
    P55 = list(range(55)); NUL = {}
    for j, r in _ck_imap(pool, [("nul", L, 6200000 + 1000 * i + t, P55) for i, (L, nr) in enumerate(levels) for t in range(nr)], ck, fn=_e62_job): NUL.setdefault(j[1], []).append(r)
    lg = np.log([L for L, _ in levels]); MU = np.array([np.mean(NUL[L], 0) for L, _ in levels])
    SDP = np.array([np.std(np.array(NUL[L]) - MU[i], axis=0) * np.sqrt(nr / (nr - 1)) for i, (L, nr) in enumerate(levels)])
    SDL = np.sqrt((SDP ** 2).mean(1)); FP = np.sqrt(((SDP / SDL[:, None]) ** 2).mean(0)); SD = SDL[:, None] * FP[None, :]
    def ext(x, ys):
        x = np.log(x); i = int(np.clip(np.searchsorted(lg, x) - 1, 0, len(lg) - 2)); w = (x - lg[i]) / (lg[i + 1] - lg[i]); return ys[i] + w * (ys[i + 1] - ys[i])
    print(f"   nula V-SILENT po duljini ključa (L: skupni sd) " + ", ".join(f"{L}: {s_:.1f}" for (L, _), s_ in zip(levels, SDL)) + f"; faktor stranice {FP.min():.2f}–{FP.max():.2f} [{time.time() - t0:.0f} s]", flush=True)
    return lambda v, L: (np.asarray(v) - ext(L, MU)) / ext(L, SD)

def cmd_e62(a):
    """E62 (§96): V-SILENT (Dukotah C11: ključ mod 36, 7 tihih simbola, razmak = simbol otvorenog teksta) × naši izvori, model S (ključ ispočetka na
    svakoj stranici, bilo koji pomak), prvih 64 rune stranice. (1) kontrole na stvarnom toku; (2) provjera max-stabilnosti (2·10⁴ → 2·10⁵);
    (3) nula po stranici i duljini; (4) payloadi; --full: (5) 87 globalno ravnih izvora; (6) tri najbolja: 200 nula (max-stabilnost), dekodiranje."""
    import time
    from scipy.stats import gumbel_r
    rng = np.random.default_rng(62); t0 = time.time(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e62_lmx(); n = E62_N
    _E51.update(img=a.img); SS = _e51_sources(); MAPS = ("m36", "r36")
    J = [(nm, mp) for nm in SS if not nm.startswith(("LP slika", "payload")) for mp in ("mod", "rej", "b5")]
    J = [j for j in J if len(k := _e48_map(SS[j[0]], j[1])) >= 1500 and (lambda g: g[0] < 45 and g[1] < 60)(glob_f(k))]
    SRC = sorted(set(nm for nm, _ in J), key=lambda x: -len(SS[x])); PAY = [nm for nm in SS if nm.startswith("payload")]
    LPS = getattr(a, "e62_lp", False)                                   # ciklus 30 (E64): izvori = bajtovi svih 75 LP slika umjesto globalno ravnih
    if LPS: SRC = sorted([nm for nm in SS if nm.startswith("LP slika")], key=lambda x: -len(SS[x])); PAY = []
    PIX = getattr(a, "e62_pix", None)                                   # ciklus 31 (E67): 21 pikselni tok iz E50(3) (lokalni filtar)
    if PIX: SRC, PAY, MAPS = PIX, [], ("p36", "pr36")
    print(f"(0) izvori: {len(SRC)} {'pikselnih tokova' if PIX else 'LP slika' if LPS else 'globalno ravnih'} ({sum(len(SS[x]) for x in SRC) / 1e6 if not PIX else sum(len(_e62_pix(x, 'p36', 1)) for x in SRC) / 1e6:.1f} M), {len(PAY)} payloada; preslikavanja {MAPS} × ±; G = {E62_G}, {n} runa po stranici [{time.time() - t0:.0f} s]", flush=True)
    # (1) kontrole: LP1 s razmacima, V-SILENT (strict mod 36), ključ = stvarni tok izvora srednje duljine, umetnut na slučajan pomak
    src0 = min(SRC, key=lambda x: abs((len(_e62_pix(x, "p36", 1)) if PIX else len(SS[x])) - 300000)); print(f"(1) kontrole (izvor „{src0}”, {len(_e62_pix(src0, 'p36', 1)) if PIX else len(SS[src0])} {'simb.' if PIX else 'B'}; 8 nula sa slučajnim ključem iste duljine):", flush=True)
    for mp in MAPS:
        for sg in (1, -1):
            k = _e62_pix(src0, mp, sg) if PIX else _e62_key(SS[src0], mp, sg); o = int(rng.integers(1000, len(k) - 3000)); P30 = _e62_text(rng, int(n / 0.7) + 40)
            Cc, idx, jj = _e62_enc(P30, k[o:]); Cc = Cc[:n]; s_true = jj[n - 1] + o - (n - 1); v, se = _e62_scan(Cc, k, LM)
            nl = np.array([_e62_scan(Cc, np.random.default_rng(6290 + t).integers(0, 36, len(k)), LM)[0] for t in range(8)])
            st, txt, lmps = _e62_path(Cc, k, LM, se); ok = np.mean(np.array(_e62_path.printed) == P30[idx[:n]])
            print(f"   {mp} {sg:+d}: z {(v - nl.mean()) / nl.std():6.1f} | kraj {'TOČAN' if se == s_true else 'pogrešan'}, početak {'TOČAN' if st == o else 'pogrešan'}, "
                  f"točnih ispisanih runa {ok:.0%}, log p po simbolu {lmps:.2f} [{time.time() - t0:.0f} s]", flush=True)
    with _e51_pool(a.img) as pool:
        # (2) max-stabilnost: Gumbel na 2·10⁴ → predviđanje za 2·10⁵, str. 0–9, 48 + 48 nula
        PG = list(range(10)); A = {}
        for j, r in _ck_imap(pool, [("nul", L, 6280000 + (L // 1000) * 100 + t, PG) for L in (20000, 200000) for t in range(48)], "e62_ms", fn=_e62_job): A.setdefault(j[1], []).append(r)
        a2, a3 = np.array(A[20000]), np.array(A[200000]); f2 = np.array([gumbel_r.fit(a2[:, i]) for i in range(10)]); f3 = np.array([gumbel_r.fit(a3[:, i]) for i in range(10)])
        dl = (f2[:, 0] + f2[:, 1] * np.log(10) - f3[:, 0]) / f3[:, 1]; pp = np.array([_e58_p(a3[:, i], 200000, 20000, f2[i:i + 1])[0] for i in range(10)])
        print(f"(2) max-stabilnost (V-SILENT, 2·10⁴ → 2·10⁵, str. 0–9): (predviđeni − izmjereni loc)/β sredina {dl.mean():+.2f}, sd {dl.std():.2f}; β {f3[:, 1].min():.1f}–{f3[:, 1].max():.1f}; "
              f"p nule pod predviđanjem: sredina {pp.mean():.2f}, < 0,05: {np.mean(pp < 0.05):.3f} [{time.time() - t0:.0f} s]", flush=True)
        levels = [(2000, 40), (20000, 24), (200000, 16)] + ([(2000000, 8)] if a.full else [])
        zf = _e62_grid(pool, t0, levels, "e62_nula")
        P55 = list(range(55)); R = []
        jobs = [("src", nm, mp, sg, P55) for nm in PAY for mp in MAPS for sg in (1, -1)]
        if a.full: jobs += [("src", nm, mp, sg, P55) for nm in SRC for mp in MAPS for sg in (1, -1)]
        done = 0
        for j, v in _ck_imap(pool, jobs, "e67" if PIX else "e64" if LPS else ("e62_full" if a.full else "e62"), fn=_e62_job):
            L = len(_e62_pix(j[1], j[2], j[3]) if PIX else _e62_key(SS[j[1]], j[2], j[3])); z = zf(v, max(L, 2000)); R += [(z[p], p, j[1], j[2], j[3], L) for p in P55]; done += 1
            if done % 20 == 0: print(f"   … {done}/{len(jobs)} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R]); nt = len(R)
        print(f"(4{'–5' if a.full else ''}) {nt} testova ({(str(len(SRC)) + ' pikselnih tokova') if PIX else (str(len(SRC)) + ' LP slika') if LPS else ('payloadi + ' + str(len(SRC)) + ' izvora' if a.full else 'payloadi')} × {len(MAPS)} preslikavanja × ± × 55 str.): z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; "
              f"z > 4: {np.mean(allz > 4):.3%}; Gumbelov mod maksimuma šuma ≈ {(np.log(nt) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:5]: print(f"   z {r[0]:+5.2f} str. {r[1]:2d} {r[2][:56]} {r[3]} {r[4]:+d} (L = {r[5]})")
        # (6) tri najbolja: 200 nula na L0 = min(L, 2·10⁵), max-stabilnost do L, Bonferroni; dekodiranje
        #     + (ciklus 28, poboljšanje 1) nula teksta s efektom izbora: 30 slučajnih ključeva duljine min(L, 2·10⁶), regresija log p puta ~ ocjena skena
        #     + (poboljšanje 2) potvrda na cijeloj stranici: isti ključ, sken cijele stranice, 40 nula (L0) + max-stabilnost, isti početak?
        for z_, pg, nm, mp, sg, L in R[:3]:
            L0 = min(L, 200000); k = _e62_pix(nm, mp, sg) if PIX else _e62_key(SS[nm], mp, sg); Cs = C[BND[pg]:BND[pg] + n]; v, se = _e62_scan(Cs, k, LM)
            nl = np.array([r[0] for _, r in pool.imap(_e62_job, [("nul", L0, 6300000 + 1000 * pg + t, [pg]) for t in range(200)], chunksize=4)])
            pd, zd = _e58_p(np.array([v]), L, L0, np.array([gumbel_r.fit(nl)])); st, txt, lmps = _e62_path(Cs, k, LM, se)
            tx = "".join(LAT[x] if x < 29 else "·" for x in txt)
            print(f"   str. {pg:2d} {nm[:48]} {mp} {sg:+d} (L = {L}): z {z_:+.2f}; 200 nula (L0 = {L0}) → max-stabilnost: p {pd[0]:.3g} × {nt} = {min(1, pd[0] * nt):.3g}; "
                  f"log p po simbolu {lmps:.2f}: {tx[:70]}", flush=True)
            L1 = min(L, 2000000); B = np.array(pool.map(_e62_bnul, [(pg, n, L1, 6400000 + 1000 * pg + t) for t in range(30)]))
            A_ = np.vstack([B[:, 0], np.ones(len(B))]).T; cf = np.linalg.lstsq(A_, B[:, 1], rcond=None)[0]; res = B[:, 1] - A_ @ cf; sdr = res.std(ddof=2)
            v1 = v - gumbel_r.fit(nl)[1] * np.log(L / L1) if L > L1 else v; pred = cf[0] * v1 + cf[1]   # ocjena svedena na duljinu nule (max-stabilnost)
            print(f"      tekst: nula istog postupka (30 ključeva L = {L1}): log p {B[:, 1].mean():.2f} ± {B[:, 1].std():.2f}, max {B[:, 1].max():.2f}; regresija na ocjenu skena "
                  f"(r = {np.corrcoef(B[:, 0], B[:, 1])[0, 1]:.2f}) predviđa {pred:.2f} ± {sdr:.2f} → rezidual z {(lmps - pred) / sdr:+.2f}", flush=True)
            nF = BND[pg + 1] - BND[pg]; CF = C[BND[pg]:BND[pg + 1]]; vF, seF = _e62_scan(CF, k, LM)
            nF0 = np.array(pool.map(_e62_bnul, [(pg, nF, L0, 6500000 + 1000 * pg + t, False) for t in range(40)]))[:, 0]
            pF, zF = _e58_p(np.array([vF]), L, L0, np.array([gumbel_r.fit(nF0)])); stF, txF, lmF = _e62_path(CF, k, LM, seF)
            print(f"      cijela stranica ({nF} runa): max-stabilnost p {pF[0]:.3g} (z {zF[0]:+.2f}); početak puta {stF} naspram {st} na 64 rune ({'ISTI' if abs(stF - st) <= 3 else 'različit'}); "
                  f"log p {lmF:.2f}: {''.join(LAT[x] if x < 29 else '·' for x in txF)[:70]}", flush=True)

def _e62_bnul(arg):
    """Radnik: (stranica, broj runa, L, sjemenka[, s putem]) → (max ocjena skena, log p po simbolu najboljeg puta) za slučajan ključ duljine L."""
    pg, nr, L, seed = arg[:4]; path = arg[4] if len(arg) > 4 else True
    C, BND = _E51["C"], _E51["BND"]
    LM = _e62_lmx(); Cs = C[BND[pg]:BND[pg] + nr]; k = np.random.default_rng(seed).integers(0, 36, L); v, se = _e62_scan(Cs, k, LM, G=E62_G)
    return (v, _e62_path(Cs, k, LM, se)[2] if path else 0.0)

# ---------------------------------------------------------------- E63 (ciklus 29): V-SILENT × 560.13 i stranica ↔ vlastita LP slika (§97/1–2)
def _e63_key(mp, sg):
    """Ključ V-SILENT iz 560.13 (m36/r36, ±) kao uint8, izračunat jednom u podaci/ckpt/kljucevi/ i učitan s mmap (dijeljeno među radnicima)."""
    path = _e58_path(); d = os.path.join(EXT, "..", "ckpt", "kljucevi"); os.makedirs(d, exist_ok=True)
    fn = os.path.join(d, f"560.13_{os.path.getsize(path)}_{mp}{'p' if sg > 0 else 'n'}.npy")
    if not os.path.exists(fn):
        tmp = fn + f".{os.getpid()}.tmp.npy"; np.save(tmp, _e62_key(open(path, "rb").read(), mp, sg).astype(np.uint8)); os.replace(tmp, fn)
    return np.load(fn, mmap_mode="r")

def _e63_job(job):
    """('big', mp, sg, stranice) → max ocjena V-SILENT na prvih E62_N runa za ključ iz 560.13; ostalo kao _e62_job."""
    if job[0] != "big": return _e62_job(job)
    C, BND = _E51["C"], _E51["BND"]
    k = _e63_key(job[1], job[2]); return job, np.array([_e62_scan(C[BND[p]:BND[p] + E62_N], k, _e62_lmx(), G=E62_G)[0] for p in job[3]])

def _e63_ctl(arg):
    """Kontrola u radniku: LP1 s razmacima šifriran V-SILENT-om ključem 560.13 (mp, sg) od pomaka o; sken cijelog ključa → (oznaka, ocjena, kraj, točan kraj, točnih runa)."""
    mp, sg, o, seed = arg
    LM = _e62_lmx(); rng = np.random.default_rng(seed); k = _e63_key(mp, sg); n = E62_N
    P30 = _e62_text(rng, int(n / 0.7) + 40); Cc, idx, jj = _e62_enc(P30, np.asarray(k[o:o + 3000], np.int64)); Cc = Cc[:n]; s_true = int(jj[n - 1]) + o - (n - 1)
    v, se = _e62_scan(Cc, k, LM); st, txt, lm = _e62_path(Cc, k, LM, se); ok = float(np.mean(np.array(_e62_path.printed) == P30[idx[:n]]))
    nl = [_e62_scan(Cc, np.random.default_rng(seed * 100 + t).integers(0, 36, 200000), LM)[0] for t in range(24)]
    return arg, np.array([v, se, float(se == s_true), ok, lm] + nl)          # numerički vektor → kontrolna točka (ciklus 29: restart ne ponavlja kontrole)

def cmd_e63(a):
    """E63 (§98): V-SILENT (E62) × (A) stranica ↔ bajtovi vlastite LP slike i (B, --full) 560.13 (118,8 MB, m36/r36 ±, bilo koji pomak, prvih 64 rune
    svake stranice). Nula: (A) mreža E62; (B) 48 nula po stranici na 2·10⁵ + max-stabilnost do L (validirano §96 (2)); kontrole na 560.13 od pomaka 12821."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e62_lmx(); n = E62_N; _E51.update(img=a.img); SS = _e51_sources()
    with _e51_pool(a.img) as pool:
        zf = _e62_grid(pool, t0, [(2000, 40), (20000, 24), (200000, 16), (2000000, 8)], "e62_nula")
        # (A) stranica n ↔ bajtovi vlastite LP slike (kao E51 (7)), V-SILENT, m36/r36 ±
        R = []; jobs = [("src", f"LP slika {17 + p if p < 50 else 18 + p:02d}.jpg", mp, sg, [p]) for p in range(55) for mp in ("m36", "r36") for sg in (1, -1)]
        for j, v in _ck_imap(pool, jobs, "e63_own", fn=_e63_job):
            L = len(_e62_key(SS[j[1]], j[2], j[3])); R.append((float(zf(v, L)[j[4][0]]), j[4][0], j[1], j[2], j[3], L))
        R.sort(key=lambda r: -r[0]); z7 = np.array([r[0] for r in R])
        print(f"(A) stranica ↔ vlastita LP slika (V-SILENT, {len(R)} testova): z sredina {z7.mean():+.2f}, sd {z7.std():.2f}, max {z7.max():.2f}; Gumbelov mod šuma ≈ {(np.log(len(R)) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:3]: print(f"   z {r[0]:+5.2f} str. {r[1]:2d} {r[2]} {r[3]} {r[4]:+d} (L = {r[5]})")
        for z_, pg, nm, mp, sg, L in ([] if os.environ.get("E63_SAMO_STRANICA") else R[:1]):
            k = _e62_key(SS[nm], mp, sg); Cs = C[BND[pg]:BND[pg] + n]; v, se = _e62_scan(Cs, k, LM)
            nl = np.array([r[0] for _, r in pool.imap(_e62_job, [("nul", L, 6600000 + 1000 * pg + t, [pg]) for t in range(200)], chunksize=4)])
            st, txt, lm = _e62_path(Cs, k, LM, se)
            print(f"   najbolji: 200 nula iste duljine → Gumbel p {_e51_gumbel(nl, v):.3g} × {len(R)}; log p po simbolu {lm:.2f}: " + "".join(LAT[x] if x < 29 else "·" for x in txt)[:70], flush=True)
        if not a.full: return
        # (B) 560.13: ključevi, kontrole od pomaka 12821, nula 48 × 2·10⁵ po stranici, 2 × 2 × 55 skenova
        for mp in ("m36", "r36"):
            for sg in (1, -1): _e63_key(mp, sg)
        L = len(_e63_key("m36", 1)); Lr = len(_e63_key("r36", 1)); print(f"(B) 560.13: ključ m36 L = {L}, r36 L = {Lr} [{time.time() - t0:.0f} s]", flush=True)
        for arg, r in _ck_imap(pool, [("m36", 1, 12821, 631), ("r36", -1, 12821, 632)], "e63_ctl", fn=_e63_ctl):
            lab = f"{arg[0]} {arg[1]:+d}"; v, se, ok_end, ok, lm, nl = r[0], int(r[1]), bool(r[2]), r[3], r[4], r[5:]
            Lk = L if lab.startswith("m36") else Lr; p_, z_ = _e58_p(np.array([v]), Lk, 200000, np.array([gumbel_r.fit(nl)]))
            print(f"   kontrola {lab} (pomak 12821): p {p_[0]:.2g} (z {z_[0]:.1f}), kraj {'TOČAN' if ok_end else 'pogrešan'}, točnih runa {ok:.0%}, log p {lm:.2f} [{time.time() - t0:.0f} s]", flush=True)
        F = {}
        for j, r in _ck_imap(pool, [("nul", 200000, 6700000 + 1000 * p + t, [p]) for p in range(55) for t in range(48)], "e63_nula", fn=_e63_job): F.setdefault(j[3][0], []).append(r[0])
        FIT = np.array([gumbel_r.fit(F[p]) for p in range(55)]); print(f"   nula 48 × 2·10⁵ po stranici: β {FIT[:, 1].min():.1f}–{FIT[:, 1].max():.1f} [{time.time() - t0:.0f} s]", flush=True)
        RB = []; done = 0; JB = [("big", mp, sg, [p]) for mp in ("m36", "r36") for sg in (1, -1) for p in range(55)]
        for j, r in _ck_imap(pool, JB, "e63_str", fn=_e63_job):
            p = j[3][0]; Lk = L if j[1] == "m36" else Lr; pp, zz = _e58_p(r, Lk, 200000, FIT[p:p + 1]); RB.append((pp[0], zz[0], p, j[1], j[2], Lk)); done += 1
            if done % 22 == 0: print(f"   … {done}/{len(JB)} [{time.time() - t0:.0f} s]", flush=True)
        RB.sort(key=lambda r: r[0]); ps = np.array([r[0] for r in RB]); zs = np.array([r[1] for r in RB]); nt = len(RB)
        print(f"(B) 560.13 × V-SILENT: {nt} testova; z sredina {zs.mean():+.2f}, sd {zs.std():.2f}, max {zs.max():.2f}; p < 0,05: {np.mean(ps < 0.05):.3f}; najmanji p {ps.min():.3g} × {nt} = {min(1, ps.min() * nt):.3g} [{time.time() - t0:.0f} s]", flush=True)
        for ci, (pp, zz, p, mp, sg, Lk) in enumerate(RB[:1] if os.environ.get("E63_SAMO_STRANICA") else RB[:3]):
            k = _e63_key(mp, sg); Cs = C[BND[p]:BND[p] + n]
            if os.environ.get("E63_SAMO_STRANICA"):    # ciklus 29: samo potvrda na cijeloj stranici (početak na 64 rune iz prethodnog izvoda, env E63_START)
                st = int(os.environ.get("E63_START", "-1")); v = None
            else:
                v, se = _e62_scan(Cs, k, LM); st, txt, lm = _e62_path(Cs, k, LM, se)
            B = None if v is None else np.array(pool.map(_e62_bnul, [(p, n, 2000000, 6800000 + 1000 * p + t) for t in range(30)]))
            if v is not None:
                v1 = v - FIT[p, 1] * np.log(Lk / 2000000); cf = np.polyfit(B[:, 0], B[:, 1], 1); sdr = (B[:, 1] - np.polyval(cf, B[:, 0])).std(ddof=2); pred = np.polyval(cf, v1)
                print(f"   str. {p:2d} {mp} {sg:+d}: p {pp:.3g} × {nt} = {min(1, pp * nt):.3g} (z {zz:+.2f}); početak {st}; log p {lm:.2f} (nula teksta predviđa {pred:.2f} ± {sdr:.2f} → rezidual z {(lm - pred) / sdr:+.2f}): "
                      + "".join(LAT[x] if x < 29 else "·" for x in txt)[:70], flush=True)
            if ci == 0:   # ciklus 29: potvrda na cijeloj stranici za najboljeg (sken ključa u 4 dijela paralelno; 40 nula cijele stranice na 2·10⁵ + max-stabilnost)
                nF = BND[p + 1] - BND[p]; CF = C[BND[p]:BND[p + 1]]; q = (Lk + 3) // 4
                parts = list(_ck_imap(pool, [("bigF", mp, sg, p, i * q, min(Lk, (i + 1) * q)) for i in range(4)], "e63_stranica", fn=_e63_fjob))
                vF, seF = max((float(r[0]), int(r[1])) for _, r in parts)
                n0 = np.array(pool.map(_e62_bnul, [(p, nF, 200000, 6900000 + 1000 * p + t, False) for t in range(40)]))[:, 0]
                fF = gumbel_r.fit(n0); pF, zF = _e58_p(np.array([vF]), Lk, 200000, np.array([fF])); stF, txF, lmF = _e62_path(CF, k, LM, seF)
                print(f"      cijela stranica ({nF} runa): max-stabilnost p {pF[0]:.3g} (z {zF[0]:+.2f}); početak puta {stF} naspram {st} na 64 rune ({'ISTI' if abs(stF - st) <= 3 else 'različit'}); "
                      f"log p {lmF:.2f}: " + "".join(LAT[x] if x < 29 else "·" for x in txF)[:70], flush=True)

def _e63_fjob(job):
    """('bigF', mp, sg, stranica, a, b): V-SILENT sken cijele stranice za početke ključa 560.13 u [a, b) → (max ocjena, kraj s u cijelom ključu)."""
    _, mp, sg, p, a, b = job; C, BND = _E51["C"], _E51["BND"]
    k = _e63_key(mp, sg); CF = C[BND[p]:BND[p + 1]]; nF = len(CF); seg = k[a:min(len(k), b + nF * (E62_G + 1) + 2)]
    v, se = _e62_scan(CF, seg, _e62_lmx(), G=E62_G); return job, np.array([v, a + se])

# ---------------------------------------------------------------- E64 (ciklus 30): V-SILENT × bajtovi svih 75 LP slika (§99/1)
def cmd_e64(a):
    """E64 (§100): V-SILENT (E62) × bajtovi svih 75 LP slika (JPEG datoteke, m36/r36 ±) × 55 stranica, prvih 64 rune, ključ ispočetka na svakoj
    stranici od bilo kojeg pomaka; nula = mreža E62 (kontrolne točke), kontrole i kandidati kao E62 (6). Zadano = isto (nema kraće varijante smisla:
    sve slike su ≈ 0,5–1 MB); trajanje ≈ 20 h na 4 jezgre, kontrolne točke e64."""
    a.full = True; a.e62_lp = True; cmd_e62(a)

# ---------------------------------------------------------------- E65 (ciklus 31): V-NULL i V-BACK (Dukotah C9: c9_rejection_loops.py), §101/1
def _e65_enc(P, K, sg, mode, q=0.8075, rng=None):
    """Šifriranje po Dukotahovim definicijama (mod 29, P = C + sg·K ⇔ C = P − sg·K):
    'null': na koliziju (c = prethodni ispisani) s vjerojatnošću q ispiše se nula-runa (uniformna ≠ prethodnoj, bez ključa), ključ napreduje, ponovni pokušaj;
    'back': na koliziju s vjerojatnošću q pokazivač ključa ide natrag (j −= 1) i pokuša se ponovno. Vraća ispisane rune."""
    rng = rng or np.random.default_rng(0); out = []; j = 1 if mode == "back" else 0
    for p in P:
        while True:
            c = (int(p) - sg * int(K[j])) % 29
            if out and c == out[-1] and rng.random() < q:
                if mode == "null":
                    z = int(rng.integers(28)); z = z + 1 if z >= out[-1] else z; out.append(z); j += 1; continue
                if j > 0: j -= 1; continue
            break
        out.append(c); j += 1
    return np.array(out, np.int64)

def _e65_core(Cs, k, sg, LM, mode, W, B=2, logq=float(np.log(0.8075)), v0=0):
    """Viterbi po svim početnim pomacima (W) za V-NULL / V-BACK, P_i = C_i + sg·K, runski kvadrigram (_e51_lm, kontekst baza 30).
    null: stanje s = j − i ne mijenja se (nula troši ispisanu runu i ključ); ispisana runa i je nula ako je C_{i+1} + sg·K[s+i+1] ≡ C_{i−1} + sg·K[s+i]
          i C_i ≠ C_{i−1} (otvoreni tekst ne napreduje, kazna log q).
    back: stanje x (indeks u ključu = x + i, ključ pomaknut za B·n); prijelaz x+b → x (b = 1..B koraka natrag) dopušten ako je P_i(x) ≡ C_{i−1} + sg·K[x+i+v]
          za v = 1..b (svaki odbijeni pokušaj bio je kolizija), kazna b·log q. Vraća (max ocjena, kraj stanja)."""
    n = len(Cs); nc = LM.shape[0]; base = max(nc // 30, 1); LMf = LM.ravel().astype(np.float32); NEG = np.float32(-1e9)
    k = np.asarray(k, np.int32); Cs = [int(x) for x in Cs]
    S = W if mode == "null" else W + B * n; need = S + n + B + 2; nk = len(k)
    if len(k) < need: k = np.concatenate([k, np.zeros(need - len(k), np.int32)])
    VAL = (np.arange(len(k)) >= v0) & (np.arange(len(k)) < nk)          # ciklus 35 (G5): položaji izvan stvarnog ključa su nevaljani
    dec = lambda c, a, b: ((c + sg * k[a:b]) % 29).astype(np.int32)
    D = np.full(S, NEG, np.float32); lo = 0 if mode == "null" else B * n; D[lo:lo + W] = 0; H = np.full(S, nc - 1, np.int32)
    for i in range(n):
        P = dec(Cs[i], i, i + S); best = D + LMf[H * 29 + P]; Hn = (H % base) * 30 + P
        if mode == "null" and 0 < i < n - 1 and Cs[i] != Cs[i - 1]:
            m = (dec(Cs[i + 1], i + 1, i + 1 + S) == dec(Cs[i - 1], i, i + S)) & VAL[i + 1:i + 1 + S]
            c = D + logq - np.log(28.0); w = m & (c > best); best = np.where(w, c, best); Hn = np.where(w, H, Hn)   # ciklus 32: emisija nula-rune
        if mode == "back" and i > 0:
            ok = np.ones(S, bool)
            for b in range(1, B + 1):
                ok &= (P == dec(Cs[i - 1], i + b, i + b + S)) & VAL[i + b:i + b + S]   # odbijeni pokušaj na ključu x+i+b bio je kolizija s C_{i−1}
                src = np.minimum(np.arange(S) + b, S - 1); c = D[src] + LMf[H[src] * 29 + P] + b * logq
                w = ok & (np.arange(S) + b < S) & (c > best); best = np.where(w, c, best); Hn = np.where(w, (H[src] % base) * 30 + P, Hn)
        best = np.where(VAL[i:i + S], best, NEG)
        D, H = best.astype(np.float32), Hn
    j = int(np.argmax(D)); return float(D[j]), j

def _e65_path(Cs, k, sg, LM, s_end, B=2, logq=float(np.log(0.8075))):
    """Put V-BACK (G4, ciklus 35): Viterbi s povratnim pokazivačima u uskom prozoru oko poznatog kraja s_end (iz _e65_scan; ključ zadnje rune = s_end + n − 1).
    Isti model i ocjena kao _e65_core (mode='back'). Vraća (početni pomak, otvoreni tekst, broj koraka natrag, ocjena puta)."""
    n = len(Cs); nc = LM.shape[0]; base = max(nc // 30, 1); LMf = LM.ravel().astype(np.float32); NEG = np.float32(-1e9); Cs = [int(x) for x in Cs]
    a0 = max(0, s_end - 2); S = (s_end - a0) + B * n + 2; kk = np.asarray(k[a0:a0 + S + n + B + 2], np.int64); nk = len(kk)
    if nk < S + n + B + 2: kk = np.concatenate([kk, np.zeros(S + n + B + 2 - nk, np.int64)])
    VAL = np.arange(len(kk)) < nk; dec = lambda c, a, b: ((c + sg * kk[a:b]) % 29).astype(np.int32)
    D = np.zeros(S, np.float32); H = np.full(S, nc - 1, np.int32); BP = np.zeros((n, S), np.int8); PP = np.zeros((n, S), np.int8)
    for i in range(n):
        P = dec(Cs[i], i, i + S); best = D + LMf[H * 29 + P]; Hn = (H % base) * 30 + P; bp = np.zeros(S, np.int8)
        if i > 0:
            ok = np.ones(S, bool)
            for b in range(1, B + 1):
                ok &= (P == dec(Cs[i - 1], i + b, i + b + S)) & VAL[i + b:i + b + S]
                src = np.minimum(np.arange(S) + b, S - 1); c = D[src] + LMf[H[src] * 29 + P] + b * logq
                w = ok & (np.arange(S) + b < S) & (c > best); best = np.where(w, c, best); Hn = np.where(w, (H[src] % base) * 30 + P, Hn); bp = np.where(w, b, bp)
        best = np.where(VAL[i:i + S], best, NEG); D, H = best.astype(np.float32), Hn; BP[i] = bp; PP[i] = P
    x = s_end - a0; score = float(D[x]); txt = []; nb = 0
    for i in range(n - 1, -1, -1):
        txt.append(int(PP[i, x])); b = int(BP[i, x]); nb += b; x += b
    return a0 + x, txt[::-1], nb, score

def _e65_scan(Cs, k, sg, LM, mode, block=1 << 18, B=2):
    """Blokovi početnih pomaka; vraća (max ocjena, početni pomak približno = kraj stanja − lo)."""
    n = len(Cs); L = max(len(k) - n + 1, 1) if mode == "null" else len(k); best = (-np.inf, 0)   # ciklus 35 (G5): svi pomaci (V-BACK troši < n ključa)
    for a in range(0, L, block):
        b = min(L, a + block); W = b - a
        if mode == "null": v, j = _e65_corec(Cs, k[a:b + n + 4], sg, LM, mode, W, B); st = a + j
        else:
            a0 = max(0, a - B * n); pad = B * n - (a - a0)
            seg = k[a0:b + n + B + 4]; seg = np.concatenate([np.zeros(pad, np.int64), np.asarray(seg, np.int64)]) if pad else seg
            v, j = _e65_corec(Cs, seg, sg, LM, mode, W, B, v0=pad); st = a + j - B * n
        if v > best[0]: best = (v, st)
    return best

def _e65_job(job):
    """('nul', L, sjemenka, stranice, mode) | ('key', izvor, preslikavanje, sg, stranice, mode) → max ocjena po stranici (cijela stranica)."""
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]
    if job[0] == "nul": k = np.random.default_rng(job[2]).integers(0, 29, job[1]); sg = -1; pages, mode = job[3], job[4]
    else: k = _e48_map(_e51_sources()[job[1]], job[2]); sg = job[3]; pages, mode = job[4], job[5]
    return job, np.array([_e65_scan(C[BND[p]:BND[p + 1]], k, sg, LM, mode)[0] for p in pages])

def _e65_ctl(arg):
    """Kontrola: LP1 tekst (n runa) šifriran modom na slučajnom ključu (L = 10⁵) od pomaka 50.000; sken E65 i E51 (KEYSKIP) + po 8 nula → (z E65, z E51, točan početak)."""
    mode, n, seed = arg; LM = _E51["LM"]; rng = np.random.default_rng(seed); P0 = np.concatenate(_lp1_sections()); K = rng.integers(0, 29, 100000)
    Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n + 40]; Cc = _e65_enc(Pt, K[50000:], -1, mode, rng=rng)[:n]
    v, st = _e65_scan(Cc, K, -1, LM, mode); v51 = _e51_scan(Cc, K, -1, LM)[0]
    nl = [_e65_scan(Cc, np.random.default_rng(seed * 100 + t).integers(0, 29, 100000), -1, LM, mode)[0] for t in range(8)]
    n5 = [_e51_scan(Cc, np.random.default_rng(seed * 100 + 50 + t).integers(0, 29, 100000), -1, LM)[0] for t in range(8)]
    return mode, n, (v - np.mean(nl)) / np.std(nl), (v51 - np.mean(n5)) / np.std(n5), (abs(st - 50000) <= 3) if mode == "null" else -1   # back: _e65_scan vraća kraj, ne početak

def _e65_grid(pool, t0, mode, levels, ck):
    """Nula po stranici i duljini ključa za V-NULL/V-BACK (cijela stranica), kao _e62_grid."""
    import time
    P55 = list(range(55)); NUL = {}
    for j, r in _ck_imap(pool, [("nul", L, 6500000 + 1000 * i + t, P55, mode) for i, (L, nr) in enumerate(levels) for t in range(nr)], ck, fn=_e65_job): NUL.setdefault(j[1], []).append(r)
    lg = np.log([L for L, _ in levels]); MU = np.array([np.mean(NUL[L], 0) for L, _ in levels])
    SDP = np.array([np.std(np.array(NUL[L]) - MU[i], axis=0) * np.sqrt(nr / (nr - 1)) for i, (L, nr) in enumerate(levels)])
    SDL = np.sqrt((SDP ** 2).mean(1)); FP = np.sqrt(((SDP / SDL[:, None]) ** 2).mean(0)); SD = SDL[:, None] * FP[None, :]
    def ext(x, ys):
        x = np.log(x); i = int(np.clip(np.searchsorted(lg, x) - 1, 0, len(lg) - 2)); w = (x - lg[i]) / (lg[i + 1] - lg[i]); return ys[i] + w * (ys[i + 1] - ys[i])
    print(f"   nula {mode} (L: skupni sd) " + ", ".join(f"{L}: {s_:.1f}" for (L, _), s_ in zip(levels, SDL)) + f"; faktor stranice {FP.min():.2f}–{FP.max():.2f} [{time.time() - t0:.0f} s]", flush=True)
    return lambda v, L: (np.asarray(v) - ext(L, MU)) / ext(L, SD)

def cmd_e65(a):
    """E65 (§102): V-NULL i V-BACK (Dukotah C9) — vlastiti Viterbi (_e65_core). (1) krivulja snage E65 naspram E51 (KEYSKIP) na 66–262 runa;
    (2) nula po stranici i duljini; (3) payloadi × 3 preslikavanja × ± × 55 str.; --full: (4) 478 globalno ravnih tokova; (5) tri najbolja po modu:
    200 nula iste duljine, Gumbel, Bonferroni, tekst (_e51_path, približno: nule se čitaju kao pojedinačne rune)."""
    import time
    t0 = time.time(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); _E51.update(img=a.img); SS = _e51_sources(); P55 = list(range(55))
    with _e51_pool(a.img) as pool:
        print("(1) krivulja snage (LP1 tekst šifriran modom na slučajnom ključu 10⁵ od pomaka 50.000; 3 kontrole po točki, 8 nula; z E65 / z E51 / točan početak):", flush=True)
        R1 = {}
        for mode, n, z65, z51, ok in pool.imap(_e65_ctl, [(m, n, 6510 + 10 * n + t) for m in ("null", "back") for n in (66, 120, 180, 262) for t in range(3)]):
            R1.setdefault((mode, n), []).append((z65, z51, ok))
        for (mode, n), v in R1.items():
            v = np.array(v, float); ok = f"početak točan {int(v[:, 2].sum())}/3" if mode == "null" else "početak: n/a (sken vraća kraj puta)"
            print(f"   {mode:4s} n = {n:3d}: E65 z {v[:, 0].mean():6.1f} (min {v[:, 0].min():5.1f}) | E51 z {v[:, 1].mean():6.1f} (min {v[:, 1].min():5.1f}) | {ok}", flush=True)
        J = [(nm, mp) for nm in SS if not nm.startswith(("LP slika", "payload")) for mp in ("mod", "rej", "b5")]
        J = [j for j in J if len(k := _e48_map(SS[j[0]], j[1])) >= 1500 and (lambda g: g[0] < 45 and g[1] < 60)(glob_f(k))]
        PAY = [(nm, mp) for nm in SS if nm.startswith("payload") for mp in ("mod", "rej", "b5")]
        levels = [(2000, 40), (20000, 24), (200000, 16)] + ([(2000000, 8)] if a.full else [])
        for mode in ("null", "back"):
            zf = _e65_grid(pool, t0, mode, levels, f"e65_nula_{mode}"); R = []; done = 0
            # ciklus 31: V-NULL za 478 tokova nije potreban — krivulja snage (1) pokazuje da E51 (KEYSKIP) ima punu snagu za V-NULL (min z 20,5 na 66 runa),
            # pa negativi E51 (§70–§74) već pokrivaju V-NULL; --full skenira tokove samo pod V-BACK
            jobs = [("key", nm, mp, sg, P55, mode) for nm, mp in (PAY + (J if a.full and mode == "back" else [])) for sg in (-1, 1)]
            for j, v in _ck_imap(pool, jobs, f"e65{'_full' if a.full else ''}_{mode}", fn=_e65_job):
                L = len(_e48_map(SS[j[1]], j[2])); z = zf(v, max(L, 2000)); R += [(z[p], p, j[1], j[2], j[3]) for p in P55]; done += 1
                if done % 100 == 0: print(f"   {mode}: … {done}/{len(jobs)} [{time.time() - t0:.0f} s]", flush=True)
            R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R]); nt = len(R)
            print(f"({'4' if a.full else '3'}) {mode}: {nt} testova ({'payloadi + ' + str(len(J)) + ' tokova' if a.full and mode == 'back' else 'payloadi'} × ± × 55 str.): z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; "
                  f"z > 4: {np.mean(allz > 4):.3%}; Gumbelov mod šuma ≈ {(np.log(nt) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
            for z_, pg, nm, mp, sg in R[:3]:
                k = _e48_map(SS[nm], mp); Cs = C[BND[pg]:BND[pg + 1]]; v, st = _e65_scan(Cs, k, sg, LM, mode)
                nl = np.array([r[0] for _, r in pool.imap(_e65_job, [("nul", len(k), 6600000 + 1000 * pg + t, [pg], mode) for t in range(200)], chunksize=4)])
                pg_ = _e51_gumbel(nl, v)
                if mode == "back": _, d, nb, _ = _e65_path(Cs, k, sg, LM, st); tl = f"tekst (V-BACK put, {nb} koraka natrag)"   # ciklus 35: G4
                else: s51 = _e51_scan(Cs, k, sg, LM)[1]; _, d, _, _ = _e51_path(Cs, k, sg, LM, s51); tl = "tekst (E51 put)"
                print(f"   z {z_:+5.2f} str. {pg:2d} {nm[:48]} {mp} {sg:+d}: 200 nula (L = {len(k)}) → Gumbel p {pg_:.3g} × {nt} = {min(1, pg_ * nt):.3g}; {tl}: "
                      + "".join(LAT[x] for x in d)[:60], flush=True)

# ---------------------------------------------------------------- E66 (ciklus 31): tekući ključ pod KEYSKIP — granica neovisna o dekoderu (§101/2, Dukotah R49-C23)
def cmd_e66(a):
    """E66 (§103): (1) simulacija kao E33 (§42): engleski otvoreni tekst + tekući ključ (engleski tekst / LP1) uz KEYSKIP (q = 0,8075), 12.956 runa → χ² učestalosti runa;
    (2) analitička granica: šifrat C = P − K ima raspodjelu = ciklička konvolucija P i K; za ključ = mješavina (1 − a)·uniformno + a·(raspodjela slova)
    najveći a za koji je očekivani χ² ≤ 45 (prag E33) i pripadni IoC ključa → svaki tekst kao ključ s većim IoC isključen je samom učestalošću runa."""
    rng = np.random.default_rng(66); C, N, BND, LP, glob_f, local_f = _e50_tools(); n = 12956
    eng = np.array([x for w in corpus_words(400000) for x in w]); P0 = np.concatenate(_lp1_sections())
    chi = lambda Cc: float(((np.bincount(Cc, minlength=29) - len(Cc) / 29) ** 2 / (len(Cc) / 29)).sum())
    print(f"(0) LP2: χ² učestalosti runa {chi(C):.1f} (df 28; prag E33 45)")
    for lab, src in (("engleski tekst (relikd korpus)", eng), ("LP1 tekst", P0)):
        X = []
        for t in range(10):
            o = int(rng.integers(0, len(eng) - 2 * n)); Pt = eng[o:o + n]; ok = int(rng.integers(0, max(1, len(src) - 2 * n))) if len(src) > 2 * n else 0
            K = np.resize(np.roll(src, -ok), 3 * n); X.append(chi(_e49_enc(Pt, K, -1, rng=rng)))
        print(f"(1) KEYSKIP, ključ = {lab}: χ² {np.mean(X):.0f} ± {np.std(X):.0f} (min {np.min(X):.0f}) → z prema LP2 ≈ {(np.min(X) - chi(C)) / np.sqrt(2 * 28):.1f}")
    pe = np.bincount(eng, minlength=29) / len(eng); u = np.ones(29) / 29
    conv = lambda pk: np.array([sum(pe[(c + j) % 29] * pk[j] for j in range(29)) for c in range(29)])   # C = P − K ⇔ P = C + K
    Ech = lambda pk: 28 + n * 29 * float(((conv(pk) - 1 / 29) ** 2).sum())
    print(f"(2) analitički (očekivani χ² za n = {n}): ključ = slova engleskog teksta: {Ech(pe):.0f}; uniformni ključ: {Ech(u):.0f}; IoC engleskih runa {29 * (pe ** 2).sum():.2f}")
    lo, hi = 0.0, 1.0
    for _ in range(50):
        m = (lo + hi) / 2; (lo, hi) = (m, hi) if Ech((1 - m) * u + m * pe) <= 45 else (lo, m)
    kb = (1 - lo) * u + lo * pe
    print(f"   najveći udio „teksta” u ključu uz χ² ≤ 45: a = {lo:.3f} → IoC ključa ≤ {29 * (kb ** 2).sum():.4f} (uniformno 1,0000; engleski {29 * (pe ** 2).sum():.3f}); "
          f"KEYSKIP to ne mijenja bitno (simulacija (1) uz retry)")

# ---------------------------------------------------------------- E67 (ciklus 31): V-SILENT × 21 pikselni tok LP slika (§101/2)
def cmd_e67(a):
    """E67 (§104): V-SILENT (E62) × pikselni tokovi iz E50(3) (lokalni filtar, 21 tok LP slika), preslikavanja p36/pr36 × ± × 55 str.,
    prvih 64 rune, ključ ispočetka na svakoj stranici. Nula, kontrole i provjera kandidata kao E62; kontrolne točke e67."""
    C, N, BND, LP, glob_f, local_f = _e50_tools(); _E51.update(img=a.img)
    flat, getk, S = _e50_flat(a, glob_f, local_f)
    a.full = True; a.e62_pix = sorted([nm for nm, v in flat.items() if v[0] == "pix"]); cmd_e62(a)

# ---------------------------------------------------------------- E68 (ciklus 32): tekući ključ na drugim jezicima (UDHR, latinica)
def _e68_runes(t, digr=True, space=False):
    """Tekst u latinici → indeksi runa (Runeglish: K/Q→C, V→U, Z→S; digrafi TH, EO, NG/ING, OE, AE, IA/IO, EA ako digr)."""
    import unicodedata
    ix = {x: i for i, x in enumerate(LAT)}; t = t.upper()
    for a_, b_ in (("Æ", "AE"), ("Œ", "OE"), ("Ø", "OE"), ("Þ", "TH"), ("Ð", "D"), ("Đ", "D"), ("Ł", "L"), ("ẞ", "SS"), ("ß", "SS")): t = t.replace(a_, b_)
    t = "".join(ch for ch in unicodedata.normalize("NFKD", t) if not unicodedata.combining(ch))
    one = {"K": "C", "Q": "C", "V": "U", "Z": "S"}; dg = {"TH": "TH", "EO": "EO", "NG": "NG", "OE": "OE", "AE": "AE", "IA": "IA", "IO": "IA", "EA": "EA"}
    out = []
    for w in re.findall("[A-Z]+", t):
        i = 0
        while i < len(w):
            if digr and w[i:i + 3] == "ING": out.append(ix["NG"]); i += 3; continue
            if digr and w[i:i + 2] in dg: out.append(ix[dg[w[i:i + 2]]]); i += 2; continue
            out.append(ix[one.get(w[i], w[i])]); i += 1
        if space: out.append(29)                                       # ciklus 34: granica riječi (V-SILENT)
    return np.array(out)

def _udhr_texts():
    """Opća deklaracija (NLTK udhr2, podaci/udhr/udhr2.zip): svi tekstovi u latinici s ≥ 3000 slova → {kod jezika: tekst}."""
    import zipfile, unicodedata
    Z = zipfile.ZipFile(os.path.join(os.path.dirname(os.path.abspath(EXT)), "udhr", "udhr2.zip")); T = {}
    for nm in sorted(Z.namelist()):
        if not nm.endswith(".txt"): continue
        t = Z.read(nm).decode("utf-8", "ignore"); let = [ch for ch in t if ch.isalpha()]
        if len(let) >= 3000 and np.mean([("LATIN" in unicodedata.name(ch, "")) for ch in let]) > 0.98: T[os.path.basename(nm)[:-4]] = t
    return T

def cmd_e68(a):
    """E68 (§106): očekivani χ² učestalosti runa LP2 ako je ključ tekst na drugom jeziku, slovo po slovo (Opća deklaracija o ljudskim pravima, NLTK udhr2,
    podaci/udhr/udhr2.zip; svi jezici u latinici s ≥ 3000 slova). (1) provjera transliteracije na engleskom; (2) engleski otvoreni tekst × ključ na jeziku X;
    (3) svi parovi jezika (otvoreni tekst × ključ) × oba predznaka; (4) simulacija s KEYSKIP-om za najslabije parove."""
    from scipy.stats import ncx2
    n = 12956; C, N, BND, LP, glob_f, local_f = _e50_tools(); chi = lambda x: float(((np.bincount(x, minlength=29) - len(x) / 29) ** 2 / (len(x) / 29)).sum())
    eng = np.array([x for w in corpus_words(400000) for x in w]); pe = np.bincount(eng, minlength=29) / len(eng); c0 = chi(C)
    T = _udhr_texts()
    F = lambda p_: np.fft.fft(p_)[1:]                                 # χ² − 28 = n·Σ_{m≠0} |P(m)|²·|K(m)|² (isto za C = P ± K)
    for digr in (True, False):
        R = {k: _e68_runes(t, digr) for k, t in T.items()}; Q = {k: np.bincount(r, minlength=29) / len(r) for k, r in R.items()}; L = list(Q)
        W = np.array([np.abs(F(Q[k])) ** 2 for k in L]); we = np.abs(F(pe)) ** 2; io = np.array([29 * (Q[k] ** 2).sum() for k in L])
        print(f"— transliteracija {'s digrafima' if digr else 'bez digrafa'}: {len(L)} jezika/inačica u latinici, IoC ključa {io.min():.2f}–{io.max():.2f}; engleski UDHR naspram korpusa: Σ|razlika|/2 = {np.abs(Q['eng'] - pe).sum() / 2:.3f}")
        X = 28 + n * W @ we; o = np.argsort(X)
        print(f"(2) engleski otvoreni tekst × ključ na jeziku X: očekivani χ² min {X.min():.0f}, medijan {np.median(X):.0f}; LP2 {c0:.1f}, prag 45; ≤ 45: {(X <= 45).sum()}; P(χ² ≤ LP2) za najslabiji {ncx2.cdf(c0, 28, X.min() - 28):.1e}")
        print("    najslabiji: " + ", ".join(f"{L[i]} {X[i]:.0f}" for i in o[:6]) + " | " + ", ".join(f"{k} {X[L.index(k)]:.0f}" for k in ("eng", "lat", "deu_1996", "fra", "spa", "ita", "isl", "cym", "hrv") if k in L))
        M = 28 + n * W @ W.T; i, j = np.unravel_index(np.argmin(M), M.shape)
        print(f"(3) svi parovi (tekst × ključ, {M.size}): min {M.min():.0f} ({L[i]} × {L[j]}), medijan {np.median(M):.0f}; ≤ 45: {(M <= 45).sum()}; ≤ 100: {(M <= 100).sum()}")
        rng = np.random.default_rng(68); jobs = [("eng", L[o[0]]), ("eng", "lat"), (L[i], L[j])]
        for pt, kl in jobs:
            Y = []
            for t in range(10):
                src = eng[int(rng.integers(0, len(eng) - n)):][:n] if pt == "eng" else np.resize(np.roll(R[pt], -int(rng.integers(len(R[pt])))), n)
                Y.append(chi(_e49_enc(src, np.resize(np.roll(R[kl], -int(rng.integers(len(R[kl])))), 3 * n), -1, rng=rng)))
            print(f"(4) KEYSKIP simulacija {pt} × ključ {kl}: χ² {np.mean(Y):.0f} ± {np.std(Y):.0f} (min {np.min(Y):.0f})")

# ---------------------------------------------------------------- E69 (ciklus 32): provjera C jezgri naspram numpy inačica
def cmd_e69(a):
    """E69: C jezgra E62 mora dati ISTU ocjenu i ISTI položaj kao numpy inačica: 400 slučajnih ulaza (uklj. kraj ključa) + 3 stvarne stranice; mjeri ubrzanje."""
    import time
    LM = _e62_lm(4); rng = np.random.default_rng(1); segs = segments()[:55]; bad = 0
    _e62_corec(np.zeros(5, int), np.zeros(50, int), LM, 3, 5)
    if _E62_CS["lib"] is None: print("C biblioteka nije dostupna (nema prevoditelja ili BEZ_C) → koristi se numpy inačica"); return
    for t in range(400):
        n, G, W = int(rng.integers(5, 100)), int(rng.integers(1, 5)), int(rng.integers(1, 3000)); L = int(rng.integers(max(2, W // 2), W + G * n + n + 50))
        Cs = rng.integers(0, 29, n); k = rng.integers(0, 36, L); x = _e62_core2(Cs, k, LM, G, W); y = _e62_corec(Cs, k, LM, G, W)
        bad += x != y and not (x[0] < -1e8 and y[0] < -1e8)
    print(f"(1) slučajni ulazi: 400, različitih: {bad}"); k = rng.integers(0, 36, 150000)
    for p in (0, 7, 30):
        Cs = np.array(runes(segs[p]))[:64]; t0 = time.thread_time(); x = _e62_scan(Cs, k, LM, core=_e62_core2); t1 = time.thread_time(); y = _e62_scan(Cs, k, LM); t2 = time.thread_time()
        print(f"(2) str. {p}: numpy {x[0]:.4f} @ {x[1]} ({t1 - t0:.2f} s) | C {y[0]:.4f} @ {y[1]} ({t2 - t1:.3f} s) | {'JEDNAKO' if x == y else 'RAZLIČITO'} | ubrzanje {(t1 - t0) / (t2 - t1):.1f}×")
    L4 = _e51_lm(4); bad = dict.fromkeys(("E51", "E53–E56", "V-NULL", "V-BACK"), 0); cnt = dict(bad)
    for t in range(400):
        n, L = int(rng.integers(5, 120)), int(rng.integers(10, 3000)); Cs = rng.integers(0, 29, n); k = rng.integers(0, 29, L + n - 1); sg = int(rng.choice([-1, 1]))
        if t % 3 == 0: k = np.repeat(k, 3)[:len(k)]                    # česta ponavljanja → grane retry pravila
        f, dl = bool(t % 2), int(rng.integers(0, 3)); lo = int(rng.integers(0, L)); hi = int(rng.integers(lo + 1, L + 1)); kw = dict(lo=lo, hi=hi, fint=f, dl=dl)
        q = "E53–E56" if f or dl else "E51"; cnt[q] += 1; bad[q] += _e51_core(Cs, k, sg, L4, **kw) != _e51_corec(Cs, k, sg, L4, **kw)
        for m, q in (("null", "V-NULL"), ("back", "V-BACK")):
            kk = k[:max(2, len(k) - int(rng.integers(0, n)))]; cnt[q] += 1; bad[q] += _e65_core(Cs, kk, sg, L4, m, L) != _e65_corec(Cs, kk, sg, L4, m, L)
    print("(3) različitih / ukupno: " + ", ".join(f"{q} {bad[q]}/{cnt[q]}" for q in bad)); Cs = np.array(runes(segs[0]))[:200]; k = rng.integers(0, 29, 300000)
    for q, f0, f1 in (("E51", lambda: _e51_core(Cs, k, 1, L4), lambda: _e51_scan(Cs, k, 1, L4)),
                      ("E56", lambda: _e51_core(Cs, k, 1, L4, fint=True, dl=2), lambda: _e51_scan(Cs, k, 1, L4, fint=True, dl=2)),
                      ("V-NULL", lambda: _e65_core(Cs, k, 1, L4, "null", 1 << 18), lambda: _e65_corec(Cs, k, 1, L4, "null", 1 << 18)),
                      ("V-BACK", lambda: _e65_core(Cs, k, 1, L4, "back", 1 << 18), lambda: _e65_corec(Cs, k, 1, L4, "back", 1 << 18))):
        t0 = time.thread_time(); x = f0(); t1 = time.thread_time(); y = f1(); t2 = time.thread_time()
        print(f"(4) {q}: numpy {t1 - t0:.2f} s | C {t2 - t1:.3f} s | {'JEDNAKO' if x == y else 'RAZLIČITO'} | ubrzanje {(t1 - t0) / (t2 - t1):.1f}×")

# ---------------------------------------------------------------- E70 (ciklus 33): snaga E51 za otvoreni tekst na drugim jezicima (§109)
E70_JEZICI = ("eng lat deu fra spa ita por_PT ron nld swe isl fin est hun tur pol ces hrv lit cym gle epo eus swh ind tgl vie yor mlt").split()

def _e70_enc(P, K, sg, rng, q=0.8075):
    """KEYSKIP kao _e49_enc (stall = 0), uz broj potrošenih simbola ključa."""
    out = []; j = 0
    for x in P:
        c = (x - sg * K[j]) % 29
        while out and c == out[-1] and rng.random() < q: j += 1; c = (x - sg * K[j]) % 29
        out.append(int(c)); j += 1
    return np.array(out), j

def _e70_job(job):
    """(jezik, ext, sjemenka) → za n ∈ (66, 120, 262) i 3 kontrole (2 u sredini ključa, 1 na kraju): z engleskog LM-a (E51) i višejezičnog LM-a bez tog jezika."""
    global EXT
    lang, EXT, seed = job; rng = np.random.default_rng(seed); T = _udhr_texts(); fam = lambda x: x.split("_")[0]
    R = {k: _e68_runes(t) for k, t in T.items()}
    if "E" not in _E51: _E51["E"] = _e51_lm(4)
    LMs = {"E51 (engleski)": _E51["E"], "višejezični (bez jezika)": _lm_from(np.concatenate([r for k, r in R.items() if fam(k) != fam(lang)]), 4)}
    P0 = R[lang]; L = 100000; sg = -1; out = []
    for n in (66, 120, 262):
        for c in range(3):
            K = rng.integers(0, 29, L); o0 = int(rng.integers(0, len(P0) - 2 * n)); Pt = P0[o0:o0 + n]
            Kp = rng.integers(0, 29, 3 * n); C, used = _e70_enc(Pt, Kp, sg, np.random.default_rng(seed + 7 * n + c))   # šifriraj komadom ključa,
            o = int(rng.integers(1000, L - 3000)) if c < 2 else L - used - 1; K[o:o + used] = Kp[:used]           # pa ga ugradi (c = 2: na sam kraj)
            for nm, LM in LMs.items():
                v, st = _e51_scan(C, K, sg, LM); nl = np.array([_e51_scan(C, np.random.default_rng(seed + 1000 * t + n).integers(0, 29, L), sg, LM)[0] for t in range(8)])
                out.append((lang, n, c, nm, float((v - nl.mean()) / nl.std()), st == o + used - n))   # E51 vraća završno stanje s = j − i
    return out

def cmd_e70(a):
    """E70 (§109–§110): snaga skena po stranicama kad otvoreni tekst nije engleski. Kontrole: Opća deklaracija na 29 jezika (latinica, pretvorba E68),
    KEYSKIP (q = 0,8075), ključ 10⁵, posađen 2× u sredini i 1× na kraju; n = 66/120/262; z iz 8 nula (isti šifrat, slučajni ključ).
    LM: engleski kvadrigram (E51) i višejezični kvadrigram naučen na svim jezicima UDHR osim testiranog (leave-one-out). Kriterij §109: na 120 runa min z ≥ 8, sredina ≥ 12."""
    import multiprocessing as mp, time
    t0 = time.time(); jobs = [(l, EXT, 7000 + 97 * i) for i, l in enumerate(E70_JEZICI)]; R = []
    with mp.Pool(max(1, min(4, os.cpu_count() or 1))) as pool:
        for r in pool.imap_unordered(_e70_job, jobs): R += r
    print(f"(1) {len(E70_JEZICI)} jezika × 3 duljine × 3 kontrole × 2 LM-a (z iz 8 nula) [{time.time() - t0:.0f} s]")
    for nm in ("E51 (engleski)", "višejezični (bez jezika)"):
        print(f"\n— {nm}: najslabija / srednja z po duljini; završno stanje ključa točno; pokriven (120 runa: min ≥ 8, sredina ≥ 12)")
        ok = []
        for lang in E70_JEZICI:
            row = []
            for n in (66, 120, 262):
                z = [r[4] for r in R if r[0] == lang and r[1] == n and r[3] == nm]; st = sum(r[5] for r in R if r[0] == lang and r[1] == n and r[3] == nm)
                row.append(f"{min(z):6.1f} / {np.mean(z):5.1f} ({st}/3)")
                if n == 120: ok.append((lang, min(z) >= 8 and np.mean(z) >= 12))
            print(f"   {lang:7s} " + " | ".join(row) + ("   POKRIVEN" if ok[-1][1] else "   —"))
        print(f"   pokriveno: {sum(o for _, o in ok)}/{len(ok)}; nepokriveni: {', '.join(l for l, o in ok if not o) or 'nijedan'}")

# ---------------------------------------------------------------- E71 (ciklus 34): snaga E56 / E65 V-BACK / E62 V-SILENT za druge jezike (§112)
def _e71_delete(Pt, K, sg, delta=0.187, rng=None):
    """Kao _e54_delete (isti tok slučajnih brojeva), uz broj potrošenih simbola ključa."""
    rng = rng or np.random.default_rng(0); A = []; j = 0
    for x in Pt:
        c = (x - sg * K[j]) % 29
        while A and c == A[-1]: j += 1; c = (x - sg * K[j]) % 29
        A.append(int(c)); j += 1
    keep = rng.random(len(A)) >= delta
    return np.array(A)[keep], j

def _e71_back(P, K, sg, q=0.8075, rng=None):
    """Kao _e65_enc(..., 'back') (isti tok slučajnih brojeva), uz najveći korišteni indeks ključa + 1."""
    rng = rng or np.random.default_rng(0); out = []; j = 1; mx = 0
    for p in P:
        while True:
            c = (int(p) - sg * int(K[j])) % 29; mx = max(mx, j)
            if out and c == out[-1] and rng.random() < q:
                if j > 0: j -= 1; continue
            break
        out.append(c); j += 1
    return np.array(out, np.int64), mx + 1

def _e71_job(job):
    """(instrument, jezik, ext, sjemenka) → [(instrument, jezik, n, kontrola, z, —)] za 3 duljine × 3 kontrole (2 u sredini ključa, 1 na kraju), 8 nula."""
    global EXT
    ins, lang, EXT, seed = job[:4]; multi = len(job) > 4 and job[4] == "multi"; rng = np.random.default_rng(seed); T = _udhr_texts(); L = 100000; sg = -1; out = []
    fam = lambda x: x.split("_")[0]; rest = [k for k in T if fam(k) != fam(lang)]                 # višejezični LM: svi jezici osim testiranog (leave-one-out)
    if ins == "E62 V-SILENT":
        if multi: LM = _lm62_from(np.concatenate([_e68_runes(T[k], space=True) for k in rest]), 4)
        else:
            if "LM62" not in _E51: _E51["LM62"] = _e62_lm(4)
            LM = _E51["LM62"]
        P0 = _e68_runes(T[lang], space=True); NS = (64, 120, 262); A = 36
    else:
        if multi: LM = _lm_from(np.concatenate([_e68_runes(T[k]) for k in rest]), 4)
        else:
            if "E" not in _E51: _E51["E"] = _e51_lm(4)
            LM = _E51["E"]
        P0 = _e68_runes(T[lang]); NS = (66, 120, 262); A = 29
    for n in NS:
        for c in range(3):
            K = rng.integers(0, A, L); o0 = int(rng.integers(0, len(P0) - 3 * n)); r2 = np.random.default_rng(seed + 7 * n + c)
            if ins == "E56 V-DELETE":
                Kp = rng.integers(0, 29, 3 * n); Cc, used = _e71_delete(P0[o0:o0 + int(n / 0.8) + 8], Kp, sg, rng=r2); Cc = Cc[:n]
            elif ins == "E65 V-BACK":
                Kp = rng.integers(0, 29, 3 * n); Cc, used = _e71_back(P0[o0:o0 + n], Kp, sg, rng=r2)
            else:
                Kp = rng.integers(0, 36, 3 * n); Cc, idx, jj = _e62_enc(P0[o0:o0 + 2 * n], Kp); Cc = Cc[:n]; used = int(jj[n - 1]) + 1
            gap = 40 if ins == "E65 V-BACK" else 1                    # V-BACK: sken ne vidi zadnjih ≈ (koraka natrag + 4) pomaka, ≈ 15 na 262 rune (nalaz G5, §113)
            o = int(rng.integers(1000, L - 3000)) if c < 2 else L - used - gap; K[o:o + used] = Kp[:used]
            sc = {"E56 V-DELETE": lambda k: _e51_scan(Cc, k, sg, LM, fint=True, dl=2)[0], "E65 V-BACK": lambda k: _e65_scan(Cc, k, sg, LM, "back")[0],
                  "E62 V-SILENT": lambda k: _e62_scan(Cc, k, LM, G=E62_G)[0]}[ins]
            v = sc(K); nl = np.array([sc(np.random.default_rng(seed + 1000 * t + n).integers(0, A, L)) for t in range(8)])
            out.append((ins, lang, n, c, float((v - nl.mean()) / nl.std()), None))
    return out

def cmd_e71(a):
    """E71 (§112–§113): kao E70 za instrumente ostalih konstrukcija: E56 na V-DELETE, E65 na V-BACK, E62 na V-SILENT (razmak = simbol 29);
    29 jezika (UDHR), 3 kontrole (2 u sredini ključa, 1 na kraju), z iz 8 nula. Kriterij §112: E56/E65 na 120 runa, E62 na 64 rune: min z ≥ 8, sredina ≥ 12."""
    import multiprocessing as mp, time
    INS = tuple(x for x in ("E56 V-DELETE", "E65 V-BACK", "E62 V-SILENT") if not os.environ.get("E71_SAMO") or os.environ["E71_SAMO"] in x); t0 = time.time()
    jobs = [(ins, l, EXT, 7100 + 97 * i + 10000 * k) for k, ins in enumerate(INS) for i, l in enumerate(E70_JEZICI)]; R = []
    with mp.Pool(max(1, min(4, os.cpu_count() or 1))) as pool:
        for r in pool.imap_unordered(_e71_job, jobs): R += r
    print(f"(1) {len(E70_JEZICI)} jezika × 3 instrumenta × 3 duljine × 3 kontrole (z iz 8 nula) [{time.time() - t0:.0f} s]")
    for ins in INS:
        NS = (64, 120, 262) if "V-SILENT" in ins else (66, 120, 262); nk = NS[0] if "V-SILENT" in ins else 120
        print(f"\n— {ins}: najslabija / srednja z po duljini {NS}; pokriven ({nk} runa: min ≥ 8, sredina ≥ 12)"); ok = {}
        for lang in E70_JEZICI:
            row = []
            for n in NS:
                z = [r[4] for r in R if r[0] == ins and r[1] == lang and r[2] == n]; row.append(f"{min(z):6.1f} / {np.mean(z):5.1f}")
                ok.setdefault(n, []).append((lang, min(z) >= 8 and np.mean(z) >= 12))
            print(f"   {lang:7s} " + " | ".join(row) + ("   POKRIVEN" if ok[nk][-1][1] else "   —"))
        for n in NS: print(f"   n = {n}: pokriveno {sum(o for _, o in ok[n])}/{len(ok[n])}; nepokriveni: {', '.join(l for l, o in ok[n] if not o) or 'nijedan'}")

# ---------------------------------------------------------------- E72 (ciklus 35): višejezični LM za E56 i E62 (§115/2)
def cmd_e72(a):
    """E72 (§115–§116): kao E71 za E56 (V-DELETE) i E62 (V-SILENT), ali s višejezičnim kvadrigramom naučenim na svim jezicima UDHR osim testiranog
    (leave-one-out; za E62 s razmakom). Iste sjemenke kao E71 → iste kontrole i nule. Kriterij §115: ≥ 90 % jezika pokriveno (E56 na 120, E62 na 64 rune)
    i na engleskom ≥ 50 % sredine z engleskog LM-a (engleski LM se ovdje ponovno računa za engleski, iste sjemenke)."""
    import multiprocessing as mp, time
    INS = ("E56 V-DELETE", "E62 V-SILENT"); t0 = time.time(); kk = {"E56 V-DELETE": 0, "E62 V-SILENT": 2}
    jobs = [(ins, l, EXT, 7100 + 97 * i + 10000 * kk[ins], "multi") for ins in INS for i, l in enumerate(E70_JEZICI)]
    jobs += [(ins, "eng", EXT, 7100 + 10000 * kk[ins]) for ins in INS]; R = []
    with mp.Pool(max(1, min(4, os.cpu_count() or 1))) as pool:
        for job, r in zip(jobs, pool.imap(_e71_job, jobs)): R += [x + (len(job) > 4,) for x in r]
    print(f"(1) {len(E70_JEZICI)} jezika × 2 instrumenta × 3 duljine × 3 kontrole, višejezični LM bez testiranog jezika (z iz 8 nula) [{time.time() - t0:.0f} s]")
    for ins in INS:
        NS = (64, 120, 262) if "V-SILENT" in ins else (66, 120, 262); nk = NS[0] if "V-SILENT" in ins else 120; ok = {}
        print(f"\n— {ins}, višejezični LM: najslabija / srednja z po duljini {NS}; pokriven ({nk} runa: min ≥ 8, sredina ≥ 12)")
        for lang in E70_JEZICI:
            row = []
            for n in NS:
                z = [r[4] for r in R if r[0] == ins and r[1] == lang and r[2] == n and r[6]]; row.append(f"{min(z):6.1f} / {np.mean(z):5.1f}")
                ok.setdefault(n, []).append((lang, min(z) >= 8 and np.mean(z) >= 12))
            print(f"   {lang:7s} " + " | ".join(row) + ("   POKRIVEN" if ok[nk][-1][1] else "   —"))
        for n in NS: print(f"   n = {n}: pokriveno {sum(o for _, o in ok[n])}/{len(ok[n])}; nepokriveni: {', '.join(l for l, o in ok[n] if not o) or 'nijedan'}")
        ze = [r[4] for r in R if r[0] == ins and r[1] == "eng" and r[2] == nk and not r[6]]; zm = [r[4] for r in R if r[0] == ins and r[1] == "eng" and r[2] == nk and r[6]]
        f = sum(o for _, o in ok[nk]) / len(ok[nk]); q = np.mean(zm) / np.mean(ze)
        print(f"   engleski na {nk} runa: engleski LM sredina z {np.mean(ze):.1f}, višejezični {np.mean(zm):.1f} ({100 * q:.0f} %) → kriterij §115: "
              f"{'PROLAZI' if f >= 0.9 and q >= 0.5 else 'NE PROLAZI'} (pokriveno {100 * f:.0f} %)")

# ---------------------------------------------------------------- E73 (ciklus 35): kalibrirana nula za V-SILENT kandidata s neravnomjernim ključem
def _e73_rand_c(rng, n, q=0.8075):
    """Slučajni šifrat od n runa s pravilom protiv dvojki kao LP2 (dvojka se odbaci s vjerojatnošću q)."""
    out = [int(rng.integers(29))]
    while len(out) < n:
        x = int(rng.integers(29))
        if x == out[-1] and rng.random() < q: continue
        out.append(x)
    return np.array(out)

def cmd_e73(a):
    """E73 (§117): za V-SILENT kandidata čiji ključ nije ravnomjeran (pikselni tok) nula se računa s ISTIM ključem: sken preko 200 slučajnih šifrata
    iste duljine (pravilo protiv dvojki) + isti ključ na ostalim stranicama LP2; prvih E62_N runa i cijela stranica. Kandidati u E73="ime|mp|sg|str;…"
    (zadano: dva najbolja iz e67 s E62_LM=multi, E62_N=120). LM i duljina kao u skenu (E62_LM, E62_N)."""
    import time
    from scipy.stats import gumbel_r
    C, N, BND, LP, glob_f, local_f = _e50_tools(); _E51.update(img=a.img); LM = _e62_lmx(); t0 = time.time()
    cand = os.environ.get("E73", "slika 14 siva LSB b5|p36|1|2;slika 07 R LSB b5|p36|-1|6")
    print(f"(0) LM: {'višejezični' if os.environ.get('E62_LM') == 'multi' else 'engleski'}, prvih {E62_N} runa; 200 slučajnih šifrata po odsječku")
    for c in cand.split(";"):
        nm, mp, sg, pg = c.split("|"); sg, pg = int(sg), int(pg); k = _e62_pix(nm, mp, sg) if nm.startswith("slika ") else _e62_key(_e51_sources()[nm], mp, sg)
        for n in (E62_N, BND[pg + 1] - BND[pg]):
            Cs = C[BND[pg]:BND[pg] + n]; v = _e62_scan(Cs, k, LM)[0]; rng = np.random.default_rng(7300 + 100 * pg + n)
            nl = np.array([_e62_scan(_e73_rand_c(rng, n), k, LM)[0] for _ in range(200)])
            oth = np.array([_e62_scan(C[BND[q]:BND[q] + n], k, LM)[0] for q in range(55) if q != pg and BND[q + 1] - BND[q] >= n])
            loc, b = gumbel_r.fit(nl)
            print(f"   {nm} {mp} {sg:+d}, str. {pg}, {n} runa: opaženo {v:.1f}; nula istog ključa {nl.mean():.1f} ± {nl.std():.1f} (max {nl.max():.1f}) → z {(v - nl.mean()) / nl.std():+.2f},"
                  f" Gumbel p {gumbel_r.sf(v, loc, b):.2e}; isti ključ na {len(oth)} drugih stranica: max {oth.max():.1f}, rang opaženog {int((oth >= v).sum()) + 1}/{len(oth) + 1} [{time.time() - t0:.0f} s]", flush=True)

# ---------------------------------------------------------------- E74 (ciklus 35): V-BACK × 560.13 (§118)
def _e74_job(job):
    """('nul', L, sjemenka, stranice) → max V-BACK ocjena po stranici za slučajni ključ; ('k560', mp, sg, stranice) → isto za ključ iz 560.13 (cijele stranice)."""
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]
    if job[0] == "nul": k = np.random.default_rng(job[2]).integers(0, 29, job[1], dtype=np.uint8); sg = -1
    else: k = _e58_key(_e58_path(), job[1]); sg = job[2]
    return job, np.array([_e65_scan(C[BND[p]:BND[p + 1]], k, sg, LM, "back")[0] for p in job[3]])

def _e74_ctl(arg):
    """Kontrola: LP1 tekst (263 rune) šifriran V-BACK-om ključem 560.13 mod od zadanog pomaka (−1 = tako da završi na samom kraju ključa);
    sken cijelog ključa + 24 nule od 2·10⁶ (max-stabilnost do 118,8 M) → (oznaka, pomak, z, p)."""
    from scipy.stats import gumbel_r
    lab, off, seed = arg; LM = _E51["LM"]; rng = np.random.default_rng(seed); K = _e58_key(_e58_path(), "mod"); P0 = np.concatenate(_lp1_sections()); n = 263
    Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n]
    if off < 0:                                                    # najveći pomak za koji tekst još stane u ključ (kontrola na samom kraju)
        for o in range(len(K) - 2, len(K) - 3 * n, -1):
            try: _e71_back(Pt, np.asarray(K[o:], int), -1, rng=np.random.default_rng(seed)); off = o; break
            except IndexError: continue
    Cc, used = _e71_back(Pt, np.asarray(K[off:off + 3 * n], int), -1, rng=np.random.default_rng(seed)); assert off + used <= len(K)
    v = _e65_scan(Cc, K, -1, LM, "back")[0]
    nv = np.array([_e65_scan(Cc, np.random.default_rng(seed * 100 + t).integers(0, 29, 2000000, dtype=np.uint8), -1, LM, "back")[0] for t in range(24)])
    pp, zz = _e58_p(np.array([v]), len(K), 2000000, np.array([gumbel_r.fit(nv)])); return lab, off, float(zz[0]), float(pp[0])

def cmd_e74(a):
    """E74 (§118): V-BACK (E65, B = 2) × DATA/560.13 (mod/rej/b5, ±, bilo koji pomak, ključ ispočetka na svakoj stranici, cijele stranice).
    (1) kontrole: LP1 tekst šifriran V-BACK-om ključem 560.13 od pomaka 12821, od slučajnog pomaka i na samom kraju ključa; (2) provjera max-stabilnosti
    za V-BACK (5 segmenata, 48 nula na 2·10⁵ i 48 na 2·10⁶); --full: (3) nula po stranici 48 × 2·10⁶ + max-stabilnost do L; (4) 330 testova;
    tri najbolja: p × 330 i (približni) E51 put. Kontrolne točke e74_*."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); fn = _e58_path(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lmx(); K = {mp: _e58_key(fn, mp) for mp in ("mod", "rej", "b5")}
    print(f"(0) {fn}: ključevi " + ", ".join(f"{m} L = {len(k)}" for m, k in K.items()) + " (V-BACK, B = 2, cijele stranice)", flush=True)
    with _e51_pool(a.img) as pool:
        for lab, off, z, p in pool.imap(_e74_ctl, [("pomak 12821", 12821, 741), ("slučajni pomak", int(np.random.default_rng(74).integers(10 ** 6, 10 ** 8)), 742), ("kraj ključa", -1, 743)]):
            print(f"(1) kontrola {lab} ({off}): z {z:.1f}, p {p:.2g} [{time.time() - t0:.0f} s]", flush=True)
        SV = [5, 20, 33, 49, 52]
        V5 = np.array([r for _, r in _ck_imap(pool, [("nul", 200000, 7410000 + t, SV) for t in range(48)], "e74_val5", fn=_e74_job)])
        V6 = np.array([r for _, r in _ck_imap(pool, [("nul", 2000000, 7420000 + t, SV) for t in range(48)], "e74_val6", fn=_e74_job)])
        F5 = np.array([gumbel_r.fit(V5[:, i]) for i in range(len(SV))]); F6 = np.array([gumbel_r.fit(V6[:, i]) for i in range(len(SV))])
        loc6 = F5[:, 0] + F5[:, 1] * np.log(10); pv = gumbel_r.sf(V6, loc6[None, :], F5[None, :, 1])
        print(f"(2) max-stabilnost V-BACK (2·10⁵ → 2·10⁶, str. {SV}): predviđeni − izmjereni loc " + ", ".join(f"{x:+.1f}" for x in loc6 - F6[:, 0])
              + f" (β {F6[:, 1].min():.1f}–{F6[:, 1].max():.1f}); p nule pod predviđanjem: sredina {pv.mean():.2f}, < 0,05: {np.mean(pv < 0.05):.3f} [{time.time() - t0:.0f} s]", flush=True)
        if not a.full: return
        P55 = list(range(55)); VN = np.array([r for _, r in _ck_imap(pool, [("nul", 2000000, 7430000 + t, P55) for t in range(48)], "e74_nula", fn=_e74_job)])
        F = np.array([gumbel_r.fit(VN[:, i]) for i in range(55)]); print(f"(3) nula po stranici (48 × 2·10⁶): β {F[:, 1].min():.1f}–{F[:, 1].max():.1f} [{time.time() - t0:.0f} s]", flush=True); R = []
        for j, r in _ck_imap(pool, [("k560", mp, sg, [p]) for mp in K for sg in (-1, 1) for p in P55], "e74_str", fn=_e74_job):
            pp, zz = _e58_p(r, len(K[j[1]]), 2000000, F[j[3]]); R.append((pp[0], zz[0], j[3][0], j[1], j[2]))
            if len(R) % 22 == 0: print(f"   … {len(R)}/330 [{time.time() - t0:.0f} s]", flush=True)
        R.sort(); zs = np.array([r[1] for r in R]); ps = np.array([r[0] for r in R]); nt = len(R)
        print(f"(4) {nt} testova: z sredina {zs.mean():+.2f}, sd {zs.std():.2f}, max {zs.max():.2f}; najmanji p {ps.min():.3g} × {nt} = {min(1, ps.min() * nt):.3g} [{time.time() - t0:.0f} s]", flush=True)
        for p_, z_, pg, mp, sg in R[:3]:
            Cs = C[BND[pg]:BND[pg + 1]]; v, se = _e65_scan(Cs, K[mp], sg, LM, "back"); st, d, nb, _ = _e65_path(Cs, K[mp], sg, LM, se)   # ciklus 35: G4
            print(f"   str. {pg:2d} {mp} {sg:+d}: z {z_:+.2f}, p {p_:.3g} × {nt} = {min(1, p_ * nt):.3g}; početak {st}, {nb} koraka natrag; tekst (V-BACK put): " + "".join(LAT[x] for x in d)[:60], flush=True)

# ---------------------------------------------------------------- E75 (ciklus 36): V-DELETE × 560.13 (§122)
def _e75_job(job):
    """('nul', L, sjemenka, stranice) → max E56 ocjena (fint, dl = 2) po stranici za slučajni ključ; ('k560', mp, sg, stranice) → isto za ključ iz 560.13."""
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]
    if job[0] == "nul": k = np.random.default_rng(job[2]).integers(0, 29, job[1], dtype=np.uint8); sg = -1
    else: k = _e58_key(_e58_path(), job[1]); sg = job[2]
    return job, np.array([_e51_scan(C[BND[p]:BND[p + 1]], k, sg, LM, fint=True, dl=2)[0] for p in job[3]])

def _e75_ctl(arg):
    """Kontrola: LP1 tekst šifriran V-DELETE-om (_e71_delete) ključem 560.13 mod od zadanog pomaka (−1 = najveći pomak koji stane, tj. na samom kraju);
    vidljivi šifrat skraćen na 263 rune; sken cijelog ključa (E56) + 24 nule od 2·10⁶ (max-stabilnost do 118,8 M) → (oznaka, pomak, z, p, razmak do kraja)."""
    from scipy.stats import gumbel_r
    lab, off, seed = arg; LM = _E51["LM"]; rng = np.random.default_rng(seed); K = _e58_key(_e58_path(), "mod"); P0 = np.concatenate(_lp1_sections()); n = 263
    Pt = np.roll(P0, -int(rng.integers(len(P0))))[:int(n / 0.8) + 12]
    if off < 0:
        for o in range(len(K) - n, len(K) - 4 * n, -1):
            try:
                c_, u_ = _e71_delete(Pt, np.asarray(K[o:], int), -1, rng=np.random.default_rng(seed))
                if len(c_) >= n: off = o; break
            except IndexError: continue
    Cc, used = _e71_delete(Pt, np.asarray(K[off:off + 4 * n], int), -1, rng=np.random.default_rng(seed)); Cc = Cc[:n]; assert off + used <= len(K)
    v = _e51_scan(Cc, K, -1, LM, fint=True, dl=2)[0]
    nv = np.array([_e51_scan(Cc, np.random.default_rng(seed * 100 + t).integers(0, 29, 2000000, dtype=np.uint8), -1, LM, fint=True, dl=2)[0] for t in range(24)])
    pp, zz = _e58_p(np.array([v]), len(K), 2000000, np.array([gumbel_r.fit(nv)])); return lab, off, float(zz[0]), float(pp[0]), int(len(K) - off - used)

def cmd_e75(a):
    """E75 (§122): V-DELETE (+ LP1 F-interrupteri; E56: fint, dl = 2) × DATA/560.13 (mod/rej/b5, ±, bilo koji pomak, ključ ispočetka na svakoj stranici, cijele stranice).
    (1) kontrole (pomak 12821, slučajni, kraj ključa); (2) max-stabilnost za E56 (5 stranica, 48 nula na 2·10⁵ i 48 na 2·10⁶); --full: (3) nula po stranici 48 × 2·10⁶;
    (4) 330 testova; tri najbolja: p × 330 i tekst E56 putom. Kontrolne točke e75_*."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); fn = _e58_path(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lmx(); K = {mp: _e58_key(fn, mp) for mp in ("mod", "rej", "b5")}
    print(f"(0) {fn}: ključevi " + ", ".join(f"{m} L = {len(k)}" for m, k in K.items()) + " (E56: F-int. + brisanje dl = 2, cijele stranice)", flush=True)
    with _e51_pool(a.img) as pool:
        for lab, off, z, p, gap in pool.imap(_e75_ctl, [("pomak 12821", 12821, 751), ("slučajni pomak", int(np.random.default_rng(75).integers(10 ** 6, 10 ** 8)), 752), ("kraj ključa", -1, 753)]):
            print(f"(1) kontrola {lab} ({off}; razmak do kraja ključa {gap}): z {z:.1f}, p {p:.2g} [{time.time() - t0:.0f} s]", flush=True)
        SV = [5, 20, 33, 49, 52]
        V5 = np.array([r for _, r in _ck_imap(pool, [("nul", 200000, 7510000 + t, SV) for t in range(48)], "e75_val5", fn=_e75_job)])
        V6 = np.array([r for _, r in _ck_imap(pool, [("nul", 2000000, 7520000 + t, SV) for t in range(48)], "e75_val6", fn=_e75_job)])
        F5 = np.array([gumbel_r.fit(V5[:, i]) for i in range(len(SV))]); F6 = np.array([gumbel_r.fit(V6[:, i]) for i in range(len(SV))])
        loc6 = F5[:, 0] + F5[:, 1] * np.log(10); pv = gumbel_r.sf(V6, loc6[None, :], F5[None, :, 1])
        print(f"(2) max-stabilnost E56 (2·10⁵ → 2·10⁶, str. {SV}): predviđeni − izmjereni loc " + ", ".join(f"{x:+.1f}" for x in loc6 - F6[:, 0])
              + f" (β {F6[:, 1].min():.1f}–{F6[:, 1].max():.1f}); p nule pod predviđanjem: sredina {pv.mean():.2f}, < 0,05: {np.mean(pv < 0.05):.3f} [{time.time() - t0:.0f} s]", flush=True)
        if not a.full: return
        P55 = list(range(55)); VN = np.array([r for _, r in _ck_imap(pool, [("nul", 2000000, 7530000 + t, P55) for t in range(48)], "e75_nula", fn=_e75_job)])
        F = np.array([gumbel_r.fit(VN[:, i]) for i in range(55)]); print(f"(3) nula po stranici (48 × 2·10⁶): β {F[:, 1].min():.1f}–{F[:, 1].max():.1f} [{time.time() - t0:.0f} s]", flush=True); R = []
        for j, r in _ck_imap(pool, [("k560", mp, sg, [p]) for mp in K for sg in (-1, 1) for p in P55], "e75_str", fn=_e75_job):
            pp, zz = _e58_p(r, len(K[j[1]]), 2000000, F[j[3]]); R.append((pp[0], zz[0], j[3][0], j[1], j[2]))
            if len(R) % 22 == 0: print(f"   … {len(R)}/330 [{time.time() - t0:.0f} s]", flush=True)
        R.sort(); zs = np.array([r[1] for r in R]); ps = np.array([r[0] for r in R]); nt = len(R)
        print(f"(4) {nt} testova: z sredina {zs.mean():+.2f}, sd {zs.std():.2f}, max {zs.max():.2f}; najmanji p {ps.min():.3g} × {nt} = {min(1, ps.min() * nt):.3g} [{time.time() - t0:.0f} s]", flush=True)
        for p_, z_, pg, mp, sg in R[:3]:
            Cs = C[BND[pg]:BND[pg + 1]]; v, se = _e51_scan(Cs, K[mp], sg, LM, fint=True, dl=2); st, d, nr, _ = _e51_path(Cs, K[mp], sg, LM, se, fint=True, dl=2)
            print(f"   str. {pg:2d} {mp} {sg:+d}: z {z_:+.2f}, p {p_:.3g} × {nt} = {min(1, p_ * nt):.3g}; početak {st}; tekst (E56 put): " + "".join(LAT[x] for x in d)[:60], flush=True)

# ---------------------------------------------------------------- E76 (ciklus 36): V-BACK × 328 lokalno ravnih tokova (§123/1)
def _e76_job(job):
    """('loc', opis E50(3), sg, stranice) → max V-BACK ocjena po stranici (cijela stranica) za lokalno ravni tok."""
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]; k = _e52_key(job[1])
    return job, np.array([_e65_scan(C[BND[p]:BND[p + 1]], k, job[2], LM, "back")[0] for p in job[3]])

def _e76_fit(enc, Pt, k, lo):
    """Najveći pomak ≥ lo za koji tekst stane u ključ do kraja (kontrola na samom kraju toka)."""
    for o in range(len(k) - 2, lo, -1):
        try: enc(Pt, np.asarray(k[o:], int)); return o
        except IndexError: continue

def cmd_e76(a):
    """E76 (§123/1): V-BACK (E65) × 328 lokalno ravnih tokova E50(3), ± , ključ ispočetka na svakoj stranici, bilo koji pomak, cijele stranice.
    (1) kontrole na stvarnom nestacionarnom toku (u lokalno ravnom prozoru i na samom kraju toka); --full: (2) nula = mreža E65 V-BACK (e65_nula_back,
    s CK_SUFIKS=_g5 iz §116); (3) sken; tri najbolja: 200 nula iste duljine, Gumbel, p × N, tekst V-BACK putom."""
    import time
    t0 = time.time(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); _E51.update(img=a.img); P0 = np.concatenate(_lp1_sections()); P55 = list(range(55))
    flat, getk, S = _e50_flat(a, glob_f, local_f); inv = {v: nm for nm, v in flat.items()}; Ls = {nm: len(_e52_key(v)) for nm, v in flat.items()}
    print(f"(0) {len(flat)} lokalno ravnih tokova, {sum(Ls.values()) / 1e6:.1f} M simbola [{time.time() - t0:.0f} s]", flush=True)
    rng = np.random.default_rng(76); nm0 = max((n for n, v in flat.items() if v[0] == "pix"), key=lambda n: Ls[n]); k0 = np.asarray(_e52_key(flat[nm0])); u, d_, off = local_f(k0); n = 263
    Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n]
    for lab, o in (("lokalno ravni prozor", off + int(rng.integers(0, 12000 - 400))), ("kraj toka", _e76_fit(lambda P_, K_: _e71_back(P_, K_, -1, rng=np.random.default_rng(7)), Pt, k0, len(k0) - 4 * n))):
        Cc, used = _e71_back(Pt, k0[o:o + 3 * n], -1, rng=np.random.default_rng(7)); v = _e65_scan(Cc, k0, -1, LM, "back")[0]
        nl = np.array([_e65_scan(Cc, np.random.default_rng(7600 + t).integers(0, 29, len(k0)), -1, LM, "back")[0] for t in range(12)])
        print(f"(1) kontrola na toku „{nm0}” ({len(k0)} simb.), {lab} (pomak {o}, razmak do kraja {len(k0) - o - used}): z {(v - nl.mean()) / nl.std():.1f} [{time.time() - t0:.0f} s]", flush=True)
    if not a.full: return
    names = sorted(flat, key=lambda x: -Ls[x]); jobs = [("loc", flat[x], sg, P55) for x in names for sg in (-1, 1)]
    with _e51_pool(a.img) as pool:
        zf = _e65_grid(pool, t0, "back", [(2000, 40), (20000, 24), (200000, 16), (2000000, 8)], "e65_nula_back"); R = []; done = 0
        for j, v in _ck_imap(pool, jobs, "e76", fn=_e76_job):
            nm = inv[j[1]]; z = zf(v, max(Ls[nm], 2000)); R += [(z[p_], p_, nm, j[2]) for p_ in P55]; done += 1
            if done % 50 == 0: print(f"   … {done}/{len(jobs)} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R]); nt = len(R)
        print(f"(3) V-BACK × {len(names)} lokalnih tokova × ± × 55 str. = {nt} testova: z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; z > 4: {np.mean(allz > 4):.3%}; "
              f"Gumbelov mod šuma ≈ {(np.log(nt) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:5]: print(f"   z {r[0]:+5.2f} str. {r[1]:2d} {r[2][:60]} {r[3]:+d}", flush=True)
        for z_, pg, nm, sg in R[:3]:
            k = _e52_key(flat[nm]); Cs = C[BND[pg]:BND[pg + 1]]; v, st = _e65_scan(Cs, k, sg, LM, "back")
            nl = np.array([r[0] for _, r in pool.imap(_e65_job, [("nul", len(k), 7660000 + 1000 * pg + t, [pg], "back") for t in range(200)], chunksize=4)])
            pg_ = _e51_gumbel(nl, v); s0, d, nb, _ = _e65_path(Cs, k, sg, LM, st)
            print(f"   z {z_:+5.2f} str. {pg:2d} {nm[:50]} {sg:+d}: 200 nula (L = {len(k)}) → Gumbel p {pg_:.3g} × {nt} = {min(1, pg_ * nt):.3g}; početak {s0}, {nb} koraka natrag; tekst: "
                  + "".join(LAT[x] for x in d)[:60], flush=True)

# ---------------------------------------------------------------- E77 (ciklus 36): V-SILENT × lokalno ravni tokovi (bajtovi), višejezični LM (§123/2)
def _e77_bytes(v):
    """Izvorni bajtovi za opis E50(3) ('e48', ime, mp) | ('file', putanja, mp)."""
    import argparse as _ap
    if v[0] == "e48":
        if "S48" not in _E51: _E51["S48"] = _e48_streams(_ap.Namespace(img=_E51.get("img")))
        return _E51["S48"][v[1]]
    return open(v[1], "rb").read()

def _e77_job(job):
    """('lsrc', opis izvora, mp, sg, stranice) → max V-SILENT ocjena (prvih E62_N runa) po stranici za ključ iz izvornih bajtova lokalnog toka."""
    C, BND = _E51["C"], _E51["BND"]; LM = _e62_lmx(); k = _e62_key(_e77_bytes(job[1]), job[2], job[3])
    return job, np.array([_e62_scan(C[BND[p]:BND[p] + E62_N], k, LM, G=E62_G)[0] for p in job[4]])

def cmd_e77(a):
    """E77 (§123/2): V-SILENT (E62) × izvorni bajtovi lokalno ravnih tokova E50(3) (E48 tokovi i datoteke; pikseli i bajtovi LP slika su u §117; datoteke > 32 MB izostavljene —
    `560.13` je u §117), m36/r36 × ±, prvih E62_N runa (za §123: E62_LM=multi, E62_N=120, CK_SUFIKS=_m120 → nula iz §117). (1) kontrole na stvarnom toku
    (sredina i kraj); --full: (2) sken; tri najbolja: nula istog ključa (E73: 200 slučajnih šifrata + ostale stranice) na E62_N runa i na cijeloj stranici, tekst."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); C, N, BND, LP, glob_f, local_f = _e50_tools(); _E51.update(img=a.img); LM = _e62_lmx(); P55 = list(range(55))
    flat, getk, S = _e50_flat(a, glob_f, local_f); src = {}
    for nm, v in flat.items():
        if v[0] in ("e48", "file") and not (v[0] == "file" and os.path.getsize(v[1]) > (32 << 20)) and not (v[0] == "e48" and v[1].startswith("LP slika")):   # LP slike: §117
            src.setdefault((v[0], v[1]), (v[0], v[1], None))
    B = {sv: len(_e77_bytes(sv)) for sv in src.values()}
    print(f"(0) {len(src)} izvora (iz {len(flat)} lokalnih tokova), {sum(B.values()) / 1e6:.1f} MB; LM {'višejezični' if os.environ.get('E62_LM') == 'multi' else 'engleski'}, prvih {E62_N} runa [{time.time() - t0:.0f} s]", flush=True)
    rng = np.random.default_rng(77); sv0 = max(src.values(), key=lambda x: B[x]); k0 = _e62_key(_e77_bytes(sv0), "m36", 1); n = E62_N
    P = _e62_text(rng, 3 * n)
    def enc_fit(P_, K_):
        c_, i_, j_ = _e62_enc(P_, K_)
        if len(c_) < n: raise IndexError
    for lab, o in (("sredina toka", int(rng.integers(1000, len(k0) - 5000))), ("kraj toka", _e76_fit(enc_fit, P, k0, len(k0) - 6 * n))):
        Cc, idx, jj = _e62_enc(P, k0[o:o + 6 * n]); Cc = Cc[:n]; v, se = _e62_scan(Cc, k0, LM); st, txt, lm = _e62_path(Cc, k0, LM, se)
        nl = np.array([_e62_scan(Cc, np.random.default_rng(7700 + t).integers(0, 36, len(k0)), LM)[0] for t in range(8)])
        print(f"(1) kontrola na „{str(sv0[1])[-50:]}” ({len(k0)} simb.), {lab} (pomak {o}): z {(v - nl.mean()) / nl.std():.1f}, početak {'TOČAN' if st == o else st - o}, "
              f"točnih runa {np.mean(np.array(_e62_path.printed) == P[idx[:n]]):.0%} [{time.time() - t0:.0f} s]", flush=True)
    if not a.full: return
    names = sorted(src.values(), key=lambda x: -B[x]); jobs = [("lsrc", sv, mp, sg, P55) for sv in names for mp in ("m36", "r36") for sg in (-1, 1)]
    with _e51_pool(a.img) as pool:
        zf = _e62_grid(pool, t0, [(2000, 40), (20000, 24), (200000, 16), (2000000, 8)], "e62_nula"); R = []; done = 0
        for j, v in _ck_imap(pool, jobs, "e77", fn=_e77_job):
            L = len(_e62_key(_e77_bytes(j[1]), j[2], j[3])); z = zf(v, max(L, 2000)); R += [(z[p_], p_, j[1], j[2], j[3]) for p_ in P55]; done += 1
            if done % 40 == 0: print(f"   … {done}/{len(jobs)} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(key=lambda r: -r[0]); allz = np.array([r[0] for r in R]); nt = len(R)
        print(f"(2) V-SILENT × {len(names)} izvora × 2 × ± × 55 str. = {nt} testova: z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; z > 4: {np.mean(allz > 4):.3%}; "
              f"Gumbelov mod šuma ≈ {(np.log(nt) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for r in R[:5]: print(f"   z {r[0]:+5.2f} str. {r[1]:2d} {str(r[2][1])[-50:]} {r[3]} {r[4]:+d}", flush=True)
        for z_, pg, sv, mp, sg in R[:3]:
            k = _e62_key(_e77_bytes(sv), mp, sg)
            for nn in (n, BND[pg + 1] - BND[pg]):
                Cs = C[BND[pg]:BND[pg] + nn]; v, se = _e62_scan(Cs, k, LM); r2 = np.random.default_rng(7700 + 100 * pg + nn)
                nl = np.array([_e62_scan(_e73_rand_c(r2, nn), k, LM)[0] for _ in range(200)])
                oth = np.array([_e62_scan(C[BND[q]:BND[q] + nn], k, LM)[0] for q in P55 if q != pg and BND[q + 1] - BND[q] >= nn]); loc, b = gumbel_r.fit(nl)
                st, txt, lm = _e62_path(Cs, k, LM, se)
                print(f"   str. {pg:2d} {str(sv[1])[-40:]} {mp} {sg:+d}, {nn} runa: nula istog ključa → z {(v - nl.mean()) / nl.std():+.2f}, Gumbel p {gumbel_r.sf(v, loc, b):.2e} (× {nt} = {min(1, gumbel_r.sf(v, loc, b) * nt):.3g}); "
                      f"rang na stranicama {int((oth >= v).sum()) + 1}/{len(oth) + 1}; tekst: " + "".join(("·" if x == 29 else LAT[x]) for x in txt)[:60], flush=True)

# ---------------------------------------------------------------- E78 (ciklus 36): V-TWOLAYER — test snage (§123/3)
def _e78_enc(P, K, rng, pj=0.186):
    """V-TWOLAYER (Dukotah C11): A = strict(P, K, 29) (c = p + K[j]; dok c = prethodni A → j += 1), zatim pomak s (početno uniforman) koji s vjerojatnošću pj
    po runi skoči na novu uniformnu vrijednost; C = A + s. Vraća (C, broj potrošenih simbola ključa)."""
    A = []; j = 0
    for p in P:
        c = (int(p) + int(K[j])) % 29
        while A and c == A[-1]: j += 1; c = (int(p) + int(K[j])) % 29
        A.append(c); j += 1
    s = int(rng.integers(29)); out = []
    for c in A:
        if rng.random() < pj: s = int(rng.integers(29))
        out.append((c + s) % 29)
    return np.array(out), j

def _e78_scan(Cs, k, LM, pj=0.186):
    """Viterbi V-TWOLAYER po svim pomacima: stanje (pomak s ∈ 0..28, poravnanje t = j − i); P_i = C_i − s − K[t+i]; prijelaz pomaka s → s (log(1 − pj + pj/29))
    ili bilo koji → s (log(pj/29)); strogi preskok ključa (r = 1..3) uz uvjet K[t+i−v] − K[t+i] ≡ C_{i−1} − C_i (ne ovisi o pomaku; aproksimacija: preskok uz isti pomak).
    Položaji izvan ključa nevaljani. Vraća max ocjenu."""
    n = len(Cs); nc = LM.shape[0]; base = nc // 30; LMf = LM.ravel().astype(np.float32); NEG = np.float32(-1e9)
    k = np.asarray(k, np.int64); W = max(len(k) - n + 1, 1); Lk = W + n + 4; kk = np.zeros(Lk, np.int64); kk[:min(len(k), Lk)] = k[:Lk]; VAL = np.arange(Lk) < len(k)
    ls, lj = np.float32(np.log(1 - pj + pj / 29)), np.float32(np.log(pj / 29)); sh = np.arange(29)[:, None]
    D = np.zeros((29, W), np.float32); H = np.full((29, W), nc - 1, np.int32)
    for i in range(n):
        if i:
            m = D.max(0); am = D.argmax(0); stay = D + ls; jump = m[None, :] + lj; w = jump > stay
            D = np.where(w, jump, stay); H = np.where(w, H[am, np.arange(W)][None, :], H)
        Kc = kk[i:i + W]; P = ((int(Cs[i]) - sh - Kc[None, :]) % 29).astype(np.int32)
        best = D + LMf[H * 29 + P]; Hn = (H % base) * 30 + P
        if i:
            dc = (int(Cs[i - 1]) - int(Cs[i])) % 29; ok = np.ones(W, bool)
            for r in (1, 2, 3):
                pos = np.arange(W) + i - r; ok &= (pos >= 0) & (((kk[np.maximum(pos, 0)] - Kc) % 29) == dc)
                if not ok.any(): break
                src = np.flatnonzero(ok & (np.arange(W) >= r)); c = D[:, src - r] + LMf[H[:, src - r] * 29 + P[:, src]]; w = c > best[:, src]   # iz stanja t − r u koraku i − 1
                best[:, src] = np.where(w, c, best[:, src]); Hn[:, src] = np.where(w, (H[:, src - r] % base) * 30 + P[:, src], Hn[:, src])
        best = np.where(VAL[i:i + W][None, :], best, NEG); D, H = best.astype(np.float32), Hn
    return float(D.max())

# ---- C jezgra za V-TWOLAYER (ciklus 36, §126/2): ista logika i redoslijed operacija kao _e78_scan (float32); provjera: e80
_E78_C = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static inline int m29(int x){ x%=29; return x<0?x+29:x; }
/* raspored po pomaku ključa: indeks t*29 + s (29 pomaka jedne pozicije zajedno) */
float e78_core(const int32_t *Cs,int n,const uint8_t *kk,int W,int nk,const float *LM,int nc,float ls,float lj){
  int base=nc/30; long S=29L*W; float *D=malloc(4*S),*B=malloc(4*S); int32_t *H=malloc(4*S),*G=malloc(4*S); uint8_t *ok=malloc(W+1);
  for(long x=0;x<S;x++){ D[x]=0.f; H[x]=nc-1; }
  for(int i=0;i<n;i++){
    const uint8_t *q=kk+i;
    if(i){ for(int t=0;t<W;t++){ float *d=D+29L*t; int32_t *h=H+29L*t; int am=0; float m=d[0];
             for(int s=1;s<29;s++) if(d[s]>m){ m=d[s]; am=s; }
             int32_t ha=h[am]; float jp=m+lj;
             for(int s=0;s<29;s++){ float st=d[s]+ls; if(jp>st){ d[s]=jp; h[s]=ha; } else d[s]=st; } } }
    for(int t=0;t<W;t++){ float *d=D+29L*t,*b=B+29L*t; int32_t *h=H+29L*t,*g=G+29L*t; int P=m29(Cs[i]-q[t]);
      for(int s=0;s<29;s++){ b[s]=d[s]+LM[h[s]*29+P]; g[s]=(h[s]%base)*30+P; P=P?P-1:28; } }
    if(i){ int dc=m29(Cs[i-1]-Cs[i]); memset(ok,1,W);
      for(int r=1;r<=3;r++){ int any=0;
        for(int t=0;t<W;t++){ int pos=t+i-r; ok[t]=ok[t]&&(pos>=0)&&(m29((int)kk[pos<0?0:pos]-(int)q[t])==dc); any|=ok[t]; }
        if(!any) break;
        for(int t=r;t<W;t++) if(ok[t]){ float *d=D+29L*(t-r),*b=B+29L*t; int32_t *h=H+29L*(t-r),*g=G+29L*t; int P=m29(Cs[i]-q[t]);
          for(int s=0;s<29;s++){ float c=d[s]+LM[h[s]*29+P]; if(c>b[s]){ b[s]=c; g[s]=(h[s]%base)*30+P; } P=P?P-1:28; } } } }
    for(int t=0;t<W;t++) if(i+t>=nk) for(int s=0;s<29;s++) B[29L*t+s]=-1e9f;
    float *f=D; D=B; B=f; int32_t *hh=H; H=G; G=hh; }
  float mx=D[0]; for(long x=1;x<S;x++) if(D[x]>mx) mx=D[x];
  free(D);free(B);free(H);free(G);free(ok); return mx; }
"""
_E78_CS = {}
def _e78_scanc(Cs, k, LM, pj=0.186, block=1 << 16):
    """C inačica _e78_scan (isti rezultat), u blokovima pomaka (preklop n + 4) radi memorije; bez biblioteke poziva numpy."""
    import ctypes
    if "lib" not in _E78_CS:
        _E78_CS["lib"] = lib = _c_lib(_E78_C, "e78")
        if lib is not None: lib.e78_core.restype = ctypes.c_float
    lib = _E78_CS["lib"]
    if lib is None: return _e78_scan(Cs, k, LM, pj)
    pt = lambda x: x.ctypes.data_as(ctypes.c_void_p); lm = np.ascontiguousarray(LM, np.float32); nc = LM.shape[0]; n = len(Cs); k = np.asarray(k)
    Cc = np.ascontiguousarray(Cs, np.int32); W = max(len(k) - n + 1, 1); best = -np.inf
    ls, lj = np.float32(np.log(1 - pj + pj / 29)), np.float32(np.log(pj / 29))
    for a in range(0, W, block):
        w = min(block, W - a); seg = np.zeros(w + n + 4, np.uint8); m = min(len(k) - a, w + n + 4); seg[:m] = k[a:a + m]
        best = max(best, float(lib.e78_core(pt(Cc), n, pt(seg), w, m, pt(lm), nc, ctypes.c_float(ls), ctypes.c_float(lj))))
    return best

def cmd_e80(a):
    """E80: C jezgra V-TWOLAYER (_e78_scanc) mora dati istu ocjenu kao numpy (_e78_scan) — 120 slučajnih ulaza (uklj. kraj ključa, blokovi) i mjerenje brzine."""
    import time
    LM = _e51_lm(4); rng = np.random.default_rng(80); bad = 0; mx = 0.0
    for t in range(120):
        n = int(rng.integers(5, 140)); L = int(rng.integers(n + 2, 3000)); Cs = rng.integers(0, 29, n); k = rng.integers(0, 29, L)
        x = _e78_scan(Cs, k, LM); y = _e78_scanc(Cs, k, LM, block=int(rng.integers(50, 4000))); bad += x != y; mx = max(mx, abs(x - y))
    print(f"(1) slučajni ulazi: 120, različitih: {bad} (najveća razlika {mx:.3g})")
    Cs = rng.integers(0, 29, 262); k = rng.integers(0, 29, 30000)
    t0 = time.thread_time(); x = _e78_scan(Cs, k, LM); t1 = time.thread_time(); y = _e78_scanc(Cs, k, LM); t2 = time.thread_time()
    print(f"(2) 262 rune × 3·10⁴ pomaka: numpy {t1 - t0:.1f} s, C {t2 - t1:.2f} s ({'JEDNAKO' if x == y else 'RAZLIČITO'}), ubrzanje {(t1 - t0) / (t2 - t1):.1f}×; "
          f"C po pomaku i stranici ≈ {(t2 - t1) / 30000 * 1e6:.1f} µs")

def _e78_ctl(arg):
    """(n, L, mjesto, sjemenka) → (n, L, mjesto, z iz 8 nula)."""
    n, L, where, seed = arg; LM = _E51["LM"]; rng = np.random.default_rng(seed); P0 = np.concatenate(_lp1_sections()); K = rng.integers(0, 29, L)
    Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n]; Kp = rng.integers(0, 29, 3 * n); Cc, used = _e78_enc(Pt, Kp, np.random.default_rng(seed + 1))
    o = int(rng.integers(100, L - 4 * n)) if where == "sredina" else L - used - 1; K[o:o + used] = Kp[:used]
    v = _e78_scan(Cc, K, LM); nl = np.array([_e78_scan(Cc, np.random.default_rng(seed * 10 + t).integers(0, 29, L), LM) for t in range(8)])
    vt = _e78_scan(Cc, K[o:o + used + 2], LM)
    return n, L, where, float((v - nl.mean()) / nl.std()), float((vt - nl.mean()) / nl.std())

def cmd_e78(a):
    """E78 (§123/3): test snage za V-TWOLAYER prije skena. LP1 tekst, ključ 10⁴ i 10⁵, posađen 2× u sredini i 1× na kraju, n = 120 / 262; z iz 8 nula
    (isti šifrat, slučajni ključ iste duljine). Kriterij §123: na 262 rune uz ključ 10⁵ najslabija od 3 kontrole z ≥ 8 i sredina ≥ 12."""
    import multiprocessing as mp, time
    t0 = time.time(); jobs = [(n, L, w, 7800 + 100 * i + 10 * j + t) for i, n in enumerate((120, 262)) for j, L in enumerate((10000, 100000)) for t, w in enumerate(("sredina", "sredina", "kraj"))]
    R = []
    with _e51_pool(a.img) as pool:
        for r in pool.imap_unordered(_e78_ctl, jobs): R.append(r); print(f"   n = {r[0]}, ključ {r[1]}, {r[2]}: z {r[3]:.1f} (ključ samo oko pravog mjesta: z {r[4]:.1f}) [{time.time() - t0:.0f} s]", flush=True)
    for n in (120, 262):
        for L in (10000, 100000):
            z = [r[3] for r in R if r[0] == n and r[1] == L]; print(f"(1) n = {n}, ključ {L}: najslabija {min(z):.1f}, sredina {np.mean(z):.1f}")
    z = [r[3] for r in R if r[0] == 262 and r[1] == 100000]
    print(f"(2) kriterij §123 (262 rune, ključ 10⁵: najslabija ≥ 8 i sredina ≥ 12): {'PROLAZI' if min(z) >= 8 and np.mean(z) >= 12 else 'NE PROLAZI'}")

# ---------------------------------------------------------------- E79 (ciklus 36): V-TWOLAYER × payloadi (§126/1)
def _e79_job(job):
    """('nul', L, sjemenka, stranice) | ('pay', ime, mp, sg, stranice) → max V-TWOLAYER ocjena po cijeloj stranici. sg = +1: P = C − s − K; sg = −1: ključ negiran."""
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]
    if job[0] == "nul": k = np.random.default_rng(job[2]).integers(0, 29, job[1]); pages = job[3]
    else: k = np.asarray(_e48_map(_e51_sources()[job[1]], job[2]), np.int64); k = k if job[3] > 0 else (-k) % 29; pages = job[4]
    return job, np.array([_e78_scan(C[BND[p]:BND[p + 1]], k, LM) for p in pages])

def cmd_e79(a):
    """E79 (§126/1): V-TWOLAYER (E78 dekoder) × 3 payloada × mod/rej/b5 × ± × 55 cijelih stranica = 990 testova. Nula: 40 slučajnih ključeva duljine 1.100 po stranici;
    tri najbolja: 200 nula točne duljine na toj stranici, Gumbel, p × 990. Kontrola: LP1 tekst (262 rune) na samom kraju slučajnog ključa duljine 1.100."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); _E51.update(img=a.img); SS = _e51_sources(); P55 = list(range(55)); P0 = np.concatenate(_lp1_sections())
    PAY = [(nm, mp) for nm in SS if nm.startswith("payload") for mp in ("mod", "rej", "b5")]
    rng = np.random.default_rng(79); n = 262; K = rng.integers(0, 29, 1100); Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n]; Kp = rng.integers(0, 29, 3 * n)
    Cc, used = _e78_enc(Pt, Kp, np.random.default_rng(791)); o = len(K) - used - 1; K[o:o + used] = Kp[:used]
    v = _e78_scan(Cc, K, LM); nl = np.array([_e78_scan(Cc, np.random.default_rng(7900 + t).integers(0, 29, 1100), LM) for t in range(20)])
    print(f"(1) kontrola: LP1 tekst {n} runa na samom kraju ključa od 1.100 (pomak {o}): z {(v - nl.mean()) / nl.std():.1f} (20 nula) [{time.time() - t0:.0f} s]", flush=True)
    with _e51_pool(a.img) as pool:
        NV = np.array([r for _, r in _ck_imap(pool, [("nul", 1100, 7910000 + t, P55) for t in range(40)], "e79_nula", fn=_e79_job)])
        MU, SD = NV.mean(0), NV.std(0) * np.sqrt(40 / 39); print(f"(2) nula 40 × L = 1.100 po stranici: sd {SD.min():.1f}–{SD.max():.1f} [{time.time() - t0:.0f} s]", flush=True); R = []
        for j, r in _ck_imap(pool, [("pay", nm, mp, sg, P55) for nm, mp in PAY for sg in (-1, 1)], "e79", fn=_e79_job):
            z = (r - MU) / SD; R += [(z[p_], p_, j[1], j[2], j[3]) for p_ in P55]
        R.sort(key=lambda x: -x[0]); allz = np.array([x[0] for x in R]); nt = len(R)
        print(f"(3) V-TWOLAYER × payloadi: {nt} testova; z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; z > 4: {np.mean(allz > 4):.3%}; "
              f"Gumbelov mod šuma ≈ {(np.log(nt) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for z_, pg, nm, mp, sg in R[:3]:
            k = np.asarray(_e48_map(SS[nm], mp), np.int64); v = _e78_scan(C[BND[pg]:BND[pg + 1]], k if sg > 0 else (-k) % 29, LM)
            nl = np.array([r[0] for _, r in pool.imap(_e79_job, [("nul", len(k), 7920000 + 1000 * pg + t, [pg]) for t in range(200)], chunksize=4)])
            loc, b = gumbel_r.fit(nl); pv = gumbel_r.sf(v, loc, b)
            print(f"   z {z_:+5.2f} str. {pg:2d} {nm[:48]} {mp} {sg:+d}: 200 nula (L = {len(k)}) → Gumbel p {pv:.3g} × {nt} = {min(1, pv * nt):.3g} [{time.time() - t0:.0f} s]", flush=True)

# ---------------------------------------------------------------- E81 (ciklus 36): V-TWOLAYER × vlastite LP slike i 21 pikselni tok (§127)
def _e81_key(spec):
    """('own', ime LP slike, mp) → mod-29 tok bajtova; ('pix', opis E50(3)) → pikselni tok."""
    if spec[0] == "own": return np.asarray(_e48_map(_e51_sources()[spec[1]], spec[2]), np.int64)
    return np.asarray(_e52_key(spec[1]), np.int64)

def _e81_job(job):
    """('nul', L, sjemenka, stranice) | ('key', spec, sg, stranice) → max V-TWOLAYER ocjena po cijeloj stranici (C jezgra)."""
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]
    if job[0] == "nul": k = np.random.default_rng(job[2]).integers(0, 29, job[1]); pages = job[3]
    else: k = _e81_key(job[1]); k = k if job[2] > 0 else (-k) % 29; pages = job[3]
    return job, np.array([_e78_scanc(C[BND[p]:BND[p + 1]], k, LM) for p in pages])

def cmd_e81(a):
    """E81 (§127): V-TWOLAYER (C jezgra) × (a) stranica ↔ bajtovi vlastite LP slike (330) i (b) 21 pikselni tok × ± × 55 str. (2.310); cijele stranice.
    Nula: mreža po stranici i duljini (2·10³ … 2·10⁶). Kontrola: LP1 tekst na samom kraju stvarnog pikselnog toka. Tri najbolja: (a) 200 nula točne duljine,
    (b) nula istog ključa (200 slučajnih šifrata + ostale stranice)."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); _E51.update(img=a.img); SS = _e51_sources(); P55 = list(range(55)); P0 = np.concatenate(_lp1_sections())
    flat, getk, S = _e50_flat(a, glob_f, local_f); PIX = sorted(nm for nm, v in flat.items() if v[0] == "pix")
    k0 = np.asarray(_e52_key(flat[max(PIX, key=lambda x: len(_e52_key(flat[x])))]), np.int64); n = 262; rng = np.random.default_rng(81); Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n]
    o = _e76_fit(lambda P_, K_: _e78_enc(P_, K_, np.random.default_rng(811)), Pt, k0, len(k0) - 4 * n); Cc, used = _e78_enc(Pt, k0[o:o + 3 * n], np.random.default_rng(811))
    v = _e78_scanc(Cc, k0, LM); nl = np.array([_e78_scanc(Cc, np.random.default_rng(8100 + t).integers(0, 29, len(k0)), LM) for t in range(10)])
    print(f"(1) kontrola: LP1 tekst {n} runa na samom kraju pikselnog toka ({len(k0)} simb.; pomak {o}, razmak {len(k0) - o - used}): z {(v - nl.mean()) / nl.std():.1f} [{time.time() - t0:.0f} s]", flush=True)
    if not a.full: return
    own = [(("own", f"LP slika {17 + p if p < 50 else 18 + p:02d}.jpg", mp), sg, p) for p in P55 for mp in ("mod", "rej", "b5") for sg in (-1, 1)]
    pix = [(("pix", flat[nm]), sg, None) for nm in PIX for sg in (-1, 1)]
    with _e51_pool(a.img) as pool:
        levels = [(2000, 40), (20000, 24), (200000, 16), (2000000, 8)]; NUL = {}
        for j, r in _ck_imap(pool, [("nul", L, 8110000 + 1000 * i + t, P55) for i, (L, nr) in enumerate(levels) for t in range(nr)], "e81_nula", fn=_e81_job): NUL.setdefault(j[1], []).append(r)
        lg = np.log([L for L, _ in levels]); MU = np.array([np.mean(NUL[L], 0) for L, _ in levels]); SD = np.array([np.std(NUL[L], 0) * np.sqrt(nr / (nr - 1)) for L, nr in levels])
        def zf(v, L, p):
            x = np.log(max(L, 2000)); i = int(np.clip(np.searchsorted(lg, x) - 1, 0, len(lg) - 2)); w = (x - lg[i]) / (lg[i + 1] - lg[i])
            return (v - (MU[i, p] + w * (MU[i + 1, p] - MU[i, p]))) / (SD[i, p] + w * (SD[i + 1, p] - SD[i, p]))
        print(f"(2) nula V-TWOLAYER (L: sd sredina po stranicama) " + ", ".join(f"{L}: {SD[i].mean():.1f}" for i, (L, _) in enumerate(levels)) + f" [{time.time() - t0:.0f} s]", flush=True)
        for lab, J in (("(a) stranica ↔ vlastita LP slika", own), ("(b) 21 pikselni tok", pix)):
            jobs = [("key", spec, sg, [p] if p is not None else P55) for spec, sg, p in J]; R = []
            for j, r in _ck_imap(pool, jobs, "e81_" + lab[1], fn=_e81_job):
                L = len(_e81_key(j[1])); R += [(zf(r[ii], L, pg), pg, j[1], j[2], L) for ii, pg in enumerate(j[3])]
            R.sort(key=lambda x: -x[0]); allz = np.array([x[0] for x in R]); nt = len(R)
            print(f"{lab}: {nt} testova; z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; z > 4: {np.mean(allz > 4):.3%}; "
                  f"Gumbelov mod šuma ≈ {(np.log(nt) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
            for z_, pg, spec, sg, L in R[:3]:
                k = _e81_key(spec); k = k if sg > 0 else (-k) % 29; Cs = C[BND[pg]:BND[pg + 1]]; v = _e78_scanc(Cs, k, LM); nm = spec[1] if spec[0] == "own" else str(spec[1][1:])
                if spec[0] == "own":
                    nl = np.array([r[0] for _, r in pool.imap(_e81_job, [("nul", L, 8120000 + 1000 * pg + t, [pg]) for t in range(200)], chunksize=4)]); extra = ""
                else:
                    r2 = np.random.default_rng(8130000 + pg); cs = [_e73_rand_c(r2, len(Cs)) for _ in range(200)]
                    nl = np.array(pool.starmap(_e78_scanc, [(c_, k, LM) for c_ in cs], chunksize=4))
                    oth = np.array(pool.starmap(_e78_scanc, [(C[BND[q]:BND[q + 1]], k, LM) for q in P55 if q != pg], chunksize=2)); extra = f"; isti ključ na ostalim stranicama: rang {int((oth >= v).sum()) + 1}/{len(oth) + 1}"
                loc, b = gumbel_r.fit(nl); pv = gumbel_r.sf(v, loc, b)
                print(f"   z {z_:+5.2f} str. {pg:2d} {nm[:50]} {sg:+d} (L = {L}): 200 nula → Gumbel p {pv:.3g} × {nt} = {min(1, pv * nt):.3g}{extra} [{time.time() - t0:.0f} s]", flush=True)

# ---------------------------------------------------------------- E82 (ciklus 36): veliki V-TWOLAYER skenovi (§128)
def _e82_key(spec):
    """('ss', ime, mp) → mod-29 tok iz _e51_sources (spremljen po procesu); ('560', mp) → 560.13 (uint8 mmap)."""
    if spec[0] == "560": return _e58_key(_e58_path(), spec[1])
    ck = _E51.setdefault("K82", {})
    if spec not in ck: ck.clear(); ck[spec] = np.asarray(_e48_map(_e51_sources()[spec[1]], spec[2]), np.uint8)
    return ck[spec]

def _e82_job(job):
    """('nul', L, sjemenka, stranice) | ('k', spec, sg, stranice) → max V-TWOLAYER ocjena po cijeloj stranici (C jezgra)."""
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]
    if job[0] == "nul": k = np.random.default_rng(job[2]).integers(0, 29, job[1]).astype(np.uint8); sg = 1; pages = job[3]
    else: k = _e82_key(job[1]); sg = job[2]; pages = job[3]
    kk = k if sg > 0 else ((29 - np.asarray(k, np.int64)) % 29).astype(np.uint8)
    return job, np.array([_e78_scanc(C[BND[p]:BND[p + 1]], kk, LM) for p in pages])

def cmd_e82(a):
    """E82 (§128): V-TWOLAYER (C jezgra), cijele stranice, ± , ključ ispočetka na svakoj stranici, bilo koji pomak. E82_SET = src (87 globalno ravnih izvora,
    mod/rej) | lp (75 LP slika, mod/rej) | 560 (560.13, mod/rej). Nula: src/lp mreža e81_nula (2·10³ … 2·10⁶); 560: 24 nule na 2·10⁶ po stranici +
    max-stabilnost (prije toga provjera 2·10⁵ → 2·10⁶). Kandidati: 48 nula na min(L, 2·10⁵) na toj stranici + max-stabilnost do L. Kontrole: LP1 tekst
    na samom kraju najvećeg ključa skupa (560: i od pomaka 12821)."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); SET = os.environ.get("E82_SET", "src"); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); _E51.update(img=a.img); P55 = list(range(55))
    P0 = np.concatenate(_lp1_sections()); n = 262; rng = np.random.default_rng(82)
    MP = tuple(os.environ.get("E82_MP", "mod,rej").split(",")); CKN = f"e82_{SET}" + ("" if MP == ("mod", "rej") else "_" + "_".join(MP))   # §134/3: E82_MP=b5 → e82_560_b5
    if SET == "560": specs = [("560", mp) for mp in MP]
    else:
        SS = _e51_sources()
        if SET == "lp": specs = [("ss", nm, mp) for nm in sorted(SS) if nm.startswith("LP slika") for mp in MP]
        else:
            specs = [("ss", nm, mp) for nm in sorted(SS) if not nm.startswith(("LP slika", "payload")) for mp in MP]
            specs = [sp for sp in specs if len(k := _e48_map(SS[sp[1]], sp[2])) >= 1500 and (lambda g: g[0] < 45 and g[1] < 60)(glob_f(k))]
    Ls = {sp: len(_e82_key(sp)) for sp in specs}
    print(f"(0) skup {SET}: {len(specs)} ključeva, {sum(Ls.values()) / 1e6:.1f} M simbola; × ± × 55 str. = {len(specs) * 110} testova [{time.time() - t0:.0f} s]", flush=True)
    with _e51_pool(a.img) as pool:
        sp0 = max(specs, key=lambda x: Ls[x]); k0 = np.asarray(_e82_key(sp0), np.int64); Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n]
        ctl = [("kraj ključa", _e76_fit(lambda P_, K_: _e78_enc(P_, K_, np.random.default_rng(821)), Pt, k0, len(k0) - 4 * n))] + ([("pomak 12821", 12821)] if SET == "560" else [])
        Lc = min(len(k0), 2000000)
        for lab, o in ctl:
            Cc, used = _e78_enc(Pt, k0[o:o + 3 * n], np.random.default_rng(821)); v = _e78_scanc(Cc, k0, LM)
            nl = np.array(pool.starmap(_e78_scanc, [(Cc, np.random.default_rng(8200 + t).integers(0, 29, Lc), LM) for t in range(12)]))
            pp, zz = _e58_p(np.array([v]), len(k0), Lc, np.array([gumbel_r.fit(nl)]))
            print(f"(1) kontrola {lab} (ključ {sp0[1:]}, L = {len(k0)}, pomak {o}): z {zz[0]:.1f}, p {pp[0]:.2g} [{time.time() - t0:.0f} s]", flush=True)
        if not a.full: return
        if SET == "560":
            SV = [5, 20, 33, 49, 52]
            V5 = np.array([r for _, r in _ck_imap(pool, [("nul", 200000, 8250000 + t, SV) for t in range(24)], "e82_val5", fn=_e82_job)])
            V6 = np.array([r for _, r in _ck_imap(pool, [("nul", 2000000, 8260000 + t, SV) for t in range(24)], "e82_val6", fn=_e82_job)])
            F5 = np.array([gumbel_r.fit(V5[:, i]) for i in range(5)]); F6 = np.array([gumbel_r.fit(V6[:, i]) for i in range(5)])
            pv = gumbel_r.sf(V6, (F5[:, 0] + F5[:, 1] * np.log(10))[None, :], F5[None, :, 1])
            print(f"(2) max-stabilnost V-TWOLAYER (2·10⁵ → 2·10⁶): predviđeni − izmjereni loc " + ", ".join(f"{x:+.1f}" for x in F5[:, 0] + F5[:, 1] * np.log(10) - F6[:, 0])
                  + f"; p nule pod predviđanjem sredina {pv.mean():.2f}, < 0,05: {np.mean(pv < 0.05):.3f} [{time.time() - t0:.0f} s]", flush=True)
            VN = np.array([r for _, r in _ck_imap(pool, [("nul", 2000000, 8270000 + t, P55) for t in range(24)], "e82_nula560", fn=_e82_job)])
            F = np.array([gumbel_r.fit(VN[:, i]) for i in range(55)]); zf = lambda v, L, p: _e58_p(np.array([v]), L, 2000000, F[p:p + 1])[1][0]
            jobs = [("k", sp, sg, [p]) for sp in specs for sg in (-1, 1) for p in P55]
        else:
            levels = [(2000, 40), (20000, 24), (200000, 16), (2000000, 8)]; NUL = {}
            for j, r in _ck_imap(pool, [("nul", L, 8110000 + 1000 * i + t, P55) for i, (L, nr) in enumerate(levels) for t in range(nr)], "e81_nula", fn=_e81_job): NUL.setdefault(j[1], []).append(r)
            lg = np.log([L for L, _ in levels]); MU = np.array([np.mean(NUL[L], 0) for L, _ in levels]); SD = np.array([np.std(NUL[L], 0) * np.sqrt(nr / (nr - 1)) for L, nr in levels])
            def zf(v, L, p):
                x = np.log(max(L, 2000)); i = int(np.clip(np.searchsorted(lg, x) - 1, 0, len(lg) - 2)); w = (x - lg[i]) / (lg[i + 1] - lg[i])
                return (v - (MU[i, p] + w * (MU[i + 1, p] - MU[i, p]))) / (SD[i, p] + w * (SD[i + 1, p] - SD[i, p]))
            grp = [P55[i:i + 5] for i in range(0, 55, 5)]; jobs = [("k", sp, sg, g) for sp in sorted(specs, key=lambda x: -Ls[x]) for sg in (-1, 1) for g in grp]
        R = []; done = 0
        for j, r in _ck_imap(pool, jobs, CKN, fn=_e82_job):
            R += [(zf(r[ii], Ls[j[1]], pg), pg, j[1], j[2]) for ii, pg in enumerate(j[3])]; done += 1
            if done % max(1, len(jobs) // 20) == 0: print(f"   … {done}/{len(jobs)} [{time.time() - t0:.0f} s]", flush=True)
        R.sort(key=lambda x: -x[0]); allz = np.array([x[0] for x in R]); nt = len(R)
        print(f"(3) V-TWOLAYER × {SET}: {nt} testova; z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; z > 4: {np.mean(allz > 4):.3%}; "
              f"Gumbelov mod šuma ≈ {(np.log(nt) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for z_, pg, sp, sg in R[:3]:
            L = Ls[sp]; L0 = min(L, 200000); v = pool.apply(_e82_job, (("k", sp, sg, [pg]),))[1][0]   # u radniku (glavni proces nema _E51["C"])
            nl = np.array([r[0] for _, r in pool.imap(_e82_job, [("nul", L0, 8280000 + 1000 * pg + t, [pg]) for t in range(48)], chunksize=2)])
            pp, zz = _e58_p(np.array([v]), L, L0, np.array([gumbel_r.fit(nl)]))
            print(f"   z {z_:+5.2f} str. {pg:2d} {str(sp[1:])[:60]} {sg:+d} (L = {L}): 48 nula na {L0} + max-stabilnost → p {pp[0]:.3g} × {nt} = {min(1, pp[0] * nt):.3g} [{time.time() - t0:.0f} s]", flush=True)

# ---------------------------------------------------------------- E83 (ciklus 36): dodatna provjera najboljeg kandidata E82 (§132)
def _e83_nul(args):
    """(sjemenka, n, spec, sg, stranica) → V-TWOLAYER ocjena istog ključa na slučajnom šifratu duljine n s pravilom protiv dvojki (nula istog ključa, E73)."""
    sd, n, sp, sg, pg = args; LM = _E51["LM"]; k = _e82_key(sp); kk = k if sg > 0 else ((29 - np.asarray(k, np.int64)) % 29).astype(np.uint8)
    return _e78_scanc(_e73_rand_c(np.random.default_rng(sd), n), kk, LM)

def cmd_e83(a):
    """E83 (§132): najbolji kandidat skena E82 (E82_SET, zadano lp): A z na njegovoj stranici za sve ključeve skupa; B isti ključ na ostalim stranicama;
    C nula istog ključa (200 slučajnih šifrata duljine stranice s pravilom protiv dvojki) → Gumbelov p × N. Skenovi iz kontrolne točke e82_<SET>; C samo uz --full."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); SET = os.environ.get("E82_SET", "lp"); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); _E51.update(img=a.img); P55 = list(range(55)); SS = _e51_sources()
    if SET == "lp": specs = [("ss", nm, mp) for nm in sorted(SS) if nm.startswith("LP slika") for mp in ("mod", "rej")]
    else:
        specs = [("ss", nm, mp) for nm in sorted(SS) if not nm.startswith(("LP slika", "payload")) for mp in ("mod", "rej")]
        specs = [sp for sp in specs if len(k := _e48_map(SS[sp[1]], sp[2])) >= 1500 and (lambda g: g[0] < 45 and g[1] < 60)(glob_f(k))]
    Ls = {sp: len(_e82_key(sp)) for sp in specs}
    with _e51_pool(a.img) as pool:
        levels = [(2000, 40), (20000, 24), (200000, 16), (2000000, 8)]; NUL = {}
        for j, r in _ck_imap(pool, [("nul", L, 8110000 + 1000 * i + t, P55) for i, (L, nr) in enumerate(levels) for t in range(nr)], "e81_nula", fn=_e81_job): NUL.setdefault(j[1], []).append(r)
        lg = np.log([L for L, _ in levels]); MU = np.array([np.mean(NUL[L], 0) for L, _ in levels]); SD = np.array([np.std(NUL[L], 0) * np.sqrt(nr / (nr - 1)) for L, nr in levels])
        def zf(v, L, p):
            x = np.log(max(L, 2000)); i = int(np.clip(np.searchsorted(lg, x) - 1, 0, len(lg) - 2)); w = (x - lg[i]) / (lg[i + 1] - lg[i])
            return (v - (MU[i, p] + w * (MU[i + 1, p] - MU[i, p]))) / (SD[i, p] + w * (SD[i + 1, p] - SD[i, p]))
        grp = [P55[i:i + 5] for i in range(0, 55, 5)]; jobs = [("k", sp, sg, g) for sp in sorted(specs, key=lambda x: -Ls[x]) for sg in (-1, 1) for g in grp]
        Z = {}; V = {}
        for j, r in _ck_imap(pool, jobs, f"e82_{SET}", fn=_e82_job):
            for ii, pg in enumerate(j[3]): Z[(j[1], j[2], pg)] = zf(r[ii], Ls[j[1]], pg); V[(j[1], j[2], pg)] = r[ii]
        nt = len(Z); (sp, sg, pg), z0 = max(Z.items(), key=lambda x: x[1])
        print(f"(0) {SET}: {nt} testova iz kontrolne točke; najbolji z {z0:.2f}: str. {pg}, {sp[1:]} {sg:+d} (L = {Ls[sp]}) [{time.time() - t0:.0f} s]", flush=True)
        zp = np.array([z for (s_, g_, p_), z in Z.items() if p_ == pg]); zo = np.array([z for (s_, g_, p_), z in Z.items() if p_ != pg])
        print(f"(A) str. {pg}, svih {len(zp)} ključeva: z sredina {zp.mean():+.2f}, sd {zp.std():.2f} (ostale stranice: {zo.mean():+.2f}, {zo.std():.2f}); "
              f"z > 4: {np.mean(zp > 4):.1%} (ostale {np.mean(zo > 4):.2%}); kandidat rang {int((zp >= z0).sum())}/{len(zp)}; drugi najbolji na str. {pg}: {np.sort(zp)[-2]:.2f}", flush=True)
        zk = np.array([Z[(sp, sg, q)] for q in P55])
        print(f"(B) isti ključ na svih 55 str.: z sredina {zk.mean():+.2f}, sd {zk.std():.2f}; str. {pg} rang {int((zk >= z0).sum())}/55; "
              f"najboljih 5: " + ", ".join(f"str. {q} {zk[q]:.2f}" for q in np.argsort(-zk)[:5]) + f" [{time.time() - t0:.0f} s]", flush=True)
        if not a.full: return
        n = int(BND[pg + 1] - BND[pg]); v = V[(sp, sg, pg)]
        nl = np.array(list(pool.imap(_e83_nul, [(8300000 + t, n, sp, sg, pg) for t in range(200)], chunksize=2)))
        loc, b = gumbel_r.fit(nl); pv = gumbel_r.sf(v, loc, b)
        print(f"(C) nula istog ključa (200 šifrata od {n} runa s pravilom protiv dvojki): sredina {nl.mean():.1f}, sd {nl.std():.1f}, max {nl.max():.1f}; kandidat {v:.1f} "
              f"(z {(v - nl.mean()) / nl.std():.2f}); Gumbel p {pv:.3g} × {nt} = {min(1, pv * nt):.3g}; empirijski {int((nl >= v).sum())}/200 [{time.time() - t0:.0f} s]", flush=True)

# ---------------------------------------------------------------- E84 (ciklus 37): snaga V-TWOLAYER (E78) za druge jezike (§133)
def _e84_job(job):
    """(jezik, ext, sjemenka) → [(jezik, n, kontrola, LM, z)] za n = 120 / 262 × 3 kontrole (2 u sredini ključa od 10⁵, 1 na kraju); z iz 8 nula (isti šifrat,
    slučajni ključ iste duljine); LM: engleski (kao skenovi E79–E82) i višejezični bez testiranog jezika (leave-one-out, kao E71); C jezgra."""
    global EXT
    lang, EXT, seed = job; rng = np.random.default_rng(seed); T = _udhr_texts(); L = 100000; out = []
    if "E" not in _E51: _E51["E"] = _e51_lm(4)
    fam = lambda x: x.split("_")[0]; LMS = {"engleski": _E51["E"], "višejezični": _lm_from(np.concatenate([_e68_runes(T[k]) for k in T if fam(k) != fam(lang)]), 4)}
    P0 = _e68_runes(T[lang])
    for n in (120, 262):
        for c in range(3):
            K = rng.integers(0, 29, L); o0 = int(rng.integers(0, len(P0) - 2 * n)); Kp = rng.integers(0, 29, 3 * n)
            Cc, used = _e78_enc(P0[o0:o0 + n], Kp, np.random.default_rng(seed + 7 * n + c))
            o = int(rng.integers(1000, L - 3000)) if c < 2 else L - used - 1; K[o:o + used] = Kp[:used]
            NK = [np.random.default_rng(seed + 1000 * t + n + c).integers(0, 29, L) for t in range(8)]
            for nm, LM in LMS.items():
                v = _e78_scanc(Cc, K, LM); nl = np.array([_e78_scanc(Cc, k_, LM) for k_ in NK]); out.append((lang, n, c, nm, float((v - nl.mean()) / nl.std())))
    return out

def cmd_e84(a):
    """E84 (§134/1): kao E70/E71 za V-TWOLAYER — Opća deklaracija na 29 jezika (latinica), V-TWOLAYER (strogo pravilo + pomak koji skače s p 0,186), ključ 10⁵,
    3 kontrole (2 u sredini, 1 na kraju), n = 120 / 262, z iz 8 nula; LM engleski (kao skenovi) i višejezični (leave-one-out).
    Kriterij §134: na 262 rune min z ≥ 8 i sredina ≥ 12 (kao §123)."""
    import multiprocessing as mp, time
    t0 = time.time(); jobs = [(l, EXT, 8400 + 97 * i) for i, l in enumerate(E70_JEZICI)]; R = []
    with mp.Pool(int(os.environ.get("JEZGRE", 0)) or max(1, min(4, os.cpu_count() or 1))) as pool:
        for r in pool.imap_unordered(_e84_job, jobs): R += r; print(f"   {r[0][0]}: " + ", ".join(f"{x[1]}/{x[2]}/{x[3][:3]} {x[4]:.1f}" for x in r) + f" [{time.time() - t0:.0f} s]", flush=True)
    print(f"(1) {len(E70_JEZICI)} jezika × 2 duljine × 3 kontrole × 2 LM-a (z iz 8 nula) [{time.time() - t0:.0f} s]")
    for nm in ("engleski", "višejezični"):
        print(f"\n— LM {nm}: najslabija / srednja z (120 | 262 rune); pokriven (262 rune: min ≥ 8, sredina ≥ 12)"); ok = {120: [], 262: []}
        for lang in E70_JEZICI:
            row = []
            for n in (120, 262):
                z = [r[4] for r in R if r[0] == lang and r[1] == n and r[3] == nm]; row.append(f"{min(z):6.1f} / {np.mean(z):5.1f}"); ok[n].append((lang, min(z) >= 8 and np.mean(z) >= 12))
            print(f"   {lang:7s} " + " | ".join(row) + ("   POKRIVEN" if ok[262][-1][1] else "   —"))
        for n in (120, 262): print(f"   n = {n}: pokriveno {sum(o for _, o in ok[n])}/{len(ok[n])}; nepokriveni: {', '.join(l for l, o in ok[n] if not o) or 'nijedan'}")

# ---------------------------------------------------------------- E85 (ciklus 37): V-TWOLAYER × lokalno ravni tokovi E50(3) (§134/2)
def _e85_key(v):
    """Opis E50(3) → uint8 mod-29 tok (spremljen po procesu, jedan ključ)."""
    ck = _E51.setdefault("K85", {})
    if v not in ck: ck.clear(); ck[v] = np.asarray(_e52_key(v), np.uint8)
    return ck[v]

def _e85_job(job):
    """('loc', opis, sg, stranice) → max V-TWOLAYER ocjena po cijeloj stranici | ('nuk', opis, sg, stranica, n, sjemenka) → ocjena istog ključa na slučajnom šifratu (E73)."""
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]; k = _e85_key(job[1]); kk = k if job[2] > 0 else ((29 - np.asarray(k, np.int64)) % 29).astype(np.uint8)
    if job[0] == "nuk": return job, _e78_scanc(_e73_rand_c(np.random.default_rng(job[5]), job[4]), kk, LM)
    return job, np.array([_e78_scanc(C[BND[p]:BND[p + 1]], kk, LM) for p in job[3]])

def cmd_e85(a):
    """E85 (§134/2): V-TWOLAYER (C jezgra) × lokalno ravni tokovi E50(3) bez bajtova LP slika mod/rej (već u E82 lp, §132), ± , cijele stranice, ključ ispočetka na
    svakoj stranici, bilo koji pomak. (1) kontrole na stvarnom nestacionarnom toku (lokalno ravni prozor i kraj toka); --full: (2) sken (z iz mreže e81_nula);
    pet najboljih: nula istog ključa (E73: slučajni šifrati duljine stranice s pravilom protiv dvojki; 200 za L ≤ 2·10⁶, inače 48) → Gumbelov p × N, rang ključa na stranicama."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); _E51.update(img=a.img); P0 = np.concatenate(_lp1_sections()); P55 = list(range(55))
    flat, getk, S = _e50_flat(a, glob_f, local_f)
    flat = {nm: v for nm, v in flat.items() if not (v[0] == "e48" and v[1].startswith("LP slika") and v[2] in ("mod", "rej"))}
    Ls = {nm: len(_e52_key(v)) for nm, v in flat.items()}
    print(f"(0) {len(flat)} lokalno ravnih tokova (bez LP slika mod/rej), {sum(Ls.values()) / 1e6:.1f} M simbola; × ± × 55 str. = {len(flat) * 110} testova [{time.time() - t0:.0f} s]", flush=True)
    rng = np.random.default_rng(85); nm0 = max((x for x, v in flat.items() if v[0] == "pix"), key=lambda x: Ls[x]); k0 = np.asarray(_e52_key(flat[nm0]), np.int64); u, d_, off = local_f(k0); n = 262
    Pt = np.roll(P0, -int(rng.integers(len(P0))))[:n]
    with _e51_pool(a.img) as pool:
        for lab, o in (("lokalno ravni prozor", off + int(rng.integers(0, 12000 - 400))), ("kraj toka", _e76_fit(lambda P_, K_: _e78_enc(P_, K_, np.random.default_rng(851)), Pt, k0, len(k0) - 4 * n))):
            Cc, used = _e78_enc(Pt, k0[o:o + 3 * n], np.random.default_rng(851)); v = _e78_scanc(Cc, k0, LM)
            nl = np.array(pool.starmap(_e78_scanc, [(Cc, np.random.default_rng(8500 + t).integers(0, 29, len(k0)), LM) for t in range(12)]))
            print(f"(1) kontrola na toku „{nm0}” ({len(k0)} simb.), {lab} (pomak {o}, razmak do kraja {len(k0) - o - used}): z {(v - nl.mean()) / nl.std():.1f} [{time.time() - t0:.0f} s]", flush=True)
        if not a.full: return
        levels = [(2000, 40), (20000, 24), (200000, 16), (2000000, 8)]; NUL = {}
        for j, r in _ck_imap(pool, [("nul", L, 8110000 + 1000 * i + t, P55) for i, (L, nr) in enumerate(levels) for t in range(nr)], "e81_nula", fn=_e81_job): NUL.setdefault(j[1], []).append(r)
        lg = np.log([L for L, _ in levels]); MU = np.array([np.mean(NUL[L], 0) for L, _ in levels]); SD = np.array([np.std(NUL[L], 0) * np.sqrt(nr / (nr - 1)) for L, nr in levels])
        def zf(v, L, p):
            x = np.log(max(L, 2000)); i = int(np.clip(np.searchsorted(lg, x) - 1, 0, len(lg) - 2)); w = (x - lg[i]) / (lg[i + 1] - lg[i])
            return (v - (MU[i, p] + w * (MU[i + 1, p] - MU[i, p]))) / (SD[i, p] + w * (SD[i + 1, p] - SD[i, p]))
        grp = [P55[i:i + 5] for i in range(0, 55, 5)]; names = sorted(flat, key=lambda x: -Ls[x]); inv = {v: x for x, v in flat.items()}
        jobs = [("loc", flat[x], sg, g) for x in names for sg in (-1, 1) for g in grp]; Z = {}; V = {}; done = 0
        for j, r in _ck_imap(pool, jobs, "e85", fn=_e85_job):
            nm = inv[j[1]]
            for ii, pg in enumerate(j[3]): Z[(nm, j[2], pg)] = zf(r[ii], Ls[nm], pg); V[(nm, j[2], pg)] = r[ii]
            done += 1
            if done % max(1, len(jobs) // 40) == 0: print(f"   … {done}/{len(jobs)} [{time.time() - t0:.0f} s]", flush=True)
        R = sorted(Z.items(), key=lambda x: -x[1]); allz = np.array([z for _, z in R]); nt = len(R)
        print(f"(2) V-TWOLAYER × {len(names)} lokalnih tokova × ± × 55 str. = {nt} testova: z sredina {allz.mean():+.2f}, sd {allz.std():.2f}, max {allz.max():.2f}; z > 4: {np.mean(allz > 4):.3%}; "
              f"Gumbelov mod šuma ≈ {(np.log(nt) - 0.5772) / 1.2825:.2f} [{time.time() - t0:.0f} s]", flush=True)
        for (nm, sg, pg), z_ in R[:5]: print(f"   z {z_:+5.2f} str. {pg:2d} {nm[:60]} {sg:+d} (L = {Ls[nm]})", flush=True)
        for (nm, sg, pg), z_ in R[:5]:
            v = V[(nm, sg, pg)]; nn = int(BND[pg + 1] - BND[pg]); nr = 200 if Ls[nm] <= 2000000 else 48
            nl = np.array([r for _, r in pool.imap(_e85_job, [("nuk", flat[nm], sg, pg, nn, 8500000 + 1000 * pg + t) for t in range(nr)], chunksize=1)])
            loc, b = gumbel_r.fit(nl); pv = gumbel_r.sf(v, loc, b); zk = np.array([Z[(nm, sg, q)] for q in P55])
            print(f"   str. {pg:2d} {nm[:50]} {sg:+d}: nula istog ključa ({nr} šifrata od {nn} runa) z {(v - nl.mean()) / nl.std():+.2f}, empirijski {int((nl >= v).sum())}/{nr}, "
                  f"Gumbel p {pv:.3g} × {nt} = {min(1, pv * nt):.3g}; isti ključ na 55 str.: z sredina {zk.mean():+.2f}, sd {zk.std():.2f}, rang {int((zk >= z_).sum())}/55 [{time.time() - t0:.0f} s]", flush=True)

# ---------------------------------------------------------------- E86 (ciklus 36): dodatna provjera kandidata E82 560 (§133, plan D1–D3)
def _e78_path(Cs, k, LM, pj=0.186):
    """Put V-TWOLAYER (§133/D3): Viterbi s povratnim pokazivačima, isti model i redoslijed operacija kao _e78_scan (float32), na kratkom ključu k.
    Vraća (ocjena, početni stupac, završni stupac, pomaci s po runi, otvoreni tekst P, broj preskoka)."""
    n = len(Cs); nc = LM.shape[0]; base = nc // 30; LMf = LM.ravel().astype(np.float32); NEG = np.float32(-1e9)
    k = np.asarray(k, np.int64); W = max(len(k) - n + 1, 1); Lk = W + n + 4; kk = np.zeros(Lk, np.int64); kk[:min(len(k), Lk)] = k[:Lk]; VAL = np.arange(Lk) < len(k)
    ls, lj = np.float32(np.log(1 - pj + pj / 29)), np.float32(np.log(pj / 29)); sh = np.arange(29)[:, None]; cols = np.arange(W)
    D = np.zeros((29, W), np.float32); H = np.full((29, W), nc - 1, np.int32); TJ = np.zeros((n, 29, W), np.int8); RR = np.zeros((n, 29, W), np.int8)
    for i in range(n):
        if i:
            m = D.max(0); am = D.argmax(0); stay = D + ls; jump = m[None, :] + lj; w = jump > stay
            D = np.where(w, jump, stay); H = np.where(w, H[am, cols][None, :], H); TJ[i] = np.where(w, am[None, :], sh)
        Kc = kk[i:i + W]; P = ((int(Cs[i]) - sh - Kc[None, :]) % 29).astype(np.int32)
        best = D + LMf[H * 29 + P]; Hn = (H % base) * 30 + P
        if i:
            dc = (int(Cs[i - 1]) - int(Cs[i])) % 29; ok = np.ones(W, bool)
            for r in (1, 2, 3):
                pos = cols + i - r; ok &= (pos >= 0) & (((kk[np.maximum(pos, 0)] - Kc) % 29) == dc)
                if not ok.any(): break
                src = np.flatnonzero(ok & (cols >= r)); c = D[:, src - r] + LMf[H[:, src - r] * 29 + P[:, src]]; w = c > best[:, src]
                best[:, src] = np.where(w, c, best[:, src]); Hn[:, src] = np.where(w, (H[:, src - r] % base) * 30 + P[:, src], Hn[:, src])
                RR[i][:, src] = np.where(w, r, RR[i][:, src])
        best = np.where(VAL[i:i + W][None, :], best, NEG); D, H = best.astype(np.float32), Hn
    s, t = np.unravel_index(int(D.argmax()), D.shape); v = float(D[s, t]); te = int(t); S = []; Pt = []; nsk = 0
    for i in range(n - 1, -1, -1):
        S.append(int(s)); Pt.append(int((int(Cs[i]) - s - kk[t + i]) % 29))
        if i: r = int(RR[i][s, t]); nsk += r > 0; t -= r; s = int(TJ[i][s, t])
    return v, int(t), te, S[::-1], np.array(Pt[::-1]), nsk

def _e86_blk(job):
    """('blk', a, w, sg) → maksimumi C jezgre po blokovima od 2^16 pomaka u [a, a + w) ključa 560 rej (str. 44); ('sub', a, w, b, sg) → po blokovima od b."""
    C, BND, LM = _E51["C"], _E51["BND"], _E51["LM"]; Cs = C[BND[44]:BND[45]]; k = _e82_key(("560", "rej")); n = len(Cs)
    sg = job[-1]; a, w = job[1], job[2]; b = job[3] if job[0] == "sub" else 1 << 16; out = []
    for x in range(a, min(a + w, len(k) - n + 1), b):
        seg = np.asarray(k[x:x + b + n + 4], np.int64); seg = seg if sg > 0 else (29 - seg) % 29
        out.append((x, _e78_scanc(Cs, seg.astype(np.uint8), LM, block=1 << 20)))
    return job, out

def cmd_e86(a):
    """E86 (§133): dodatna provjera kandidata E82 560 (str. 44, rej, −1): D1 200 nula na 2·10⁶, D2 24 nule na 2·10⁷ (max-stabilnost do L, p × 220),
    D3 položaj maksimuma i put V-TWOLAYER (_e78_path; validacija na prozoru i kontroli LP1 od pomaka 12821). Zadano: samo validacija _e78_path; --full: sve."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); C, N, BND, LP, glob_f, local_f = _e50_tools(); LM = _e51_lm(4); _E51.update(img=a.img); pg = 44; Cs = C[BND[pg]:BND[pg + 1]]; n = len(Cs)
    # (0) validacija puta: slučajni kratki ulazi (ocjena = _e78_scan) i kontrola LP1 od pomaka 12821 ključa mod (kao §133)
    rng = np.random.default_rng(86); bad = 0
    for t in range(12):
        nn = int(rng.integers(5, 60)); Cr = rng.integers(0, 29, nn); kr = rng.integers(0, 29, int(rng.integers(nn + 2, 600)))
        bad += abs(_e78_path(Cr, kr, LM)[0] - _e78_scan(Cr, kr, LM)) > 1e-3
    P0 = np.concatenate(_lp1_sections()); Pt = np.roll(P0, -int(np.random.default_rng(82).integers(len(P0))))[:262]
    k0 = np.asarray(_e82_key(("560", "mod")), np.int64); o = 12821; Cc, used = _e78_enc(Pt, k0[o:o + 3 * 262], np.random.default_rng(821))
    win = k0[o - 300:o + 300 + 2 * 262]; v, ts, te, S, Pd, nsk = _e78_path(Cc, win, LM)
    print(f"(0) _e78_path: 12 slučajnih ulaza, različitih od _e78_scan: {bad}; kontrola LP1 (262 rune, pomak {o}): ocjena puta {v:.1f} = sken prozora {_e78_scanc(Cc, win.astype(np.uint8), LM):.1f}, "
          f"početak {o - 300 + ts} (stvarni {o}), ispravnih runa {np.mean(Pd == Pt):.1%}; " + "".join(LAT[x] for x in Pd)[:60] + f" [{time.time() - t0:.0f} s]", flush=True)
    if not a.full: return
    L = 107677654
    with _e51_pool(a.img) as pool:
        # D1, D2: nule na str. 44
        N1 = np.array([r[0] for _, r in _ck_imap(pool, [("nul", 2000000, 8330000 + t, [pg]) for t in range(200)], "e86_d1", fn=_e82_job)])
        F1 = gumbel_r.fit(N1)
        print(f"(D1) 200 nula na 2·10⁶ (str. {pg}): loc {F1[0]:.2f}, β {F1[1]:.3f} [{time.time() - t0:.0f} s]", flush=True)
        N2 = np.array([r[0] for _, r in _ck_imap(pool, [("nul", 20000000, 8340000 + t, [pg]) for t in range(24)], "e86_d2", fn=_e82_job)])
        F2 = gumbel_r.fit(N2)
        # ocjena kandidata: iz kontrolne točke skena (isti ključ, isti dekoder)
        import json
        v = [json.loads(l)[1][0] for l in open(os.path.join(EXT, "..", "ckpt", "e82_560.jsonl"), encoding="utf-8") if l.strip() and json.loads(l)[0] == repr(("k", ("560", "rej"), -1, [pg]))][0]
        p1, z1 = _e58_p(np.array([v]), L, 2e6, np.array([F1])); p2, z2 = _e58_p(np.array([v]), L, 2e7, np.array([F2]))
        print(f"(D2) 24 nule na 2·10⁷: loc {F2[0]:.2f}, β {F2[1]:.3f}; predviđeni iz D1 − izmjereni loc {F1[0] + F1[1] * np.log(10) - F2[0]:+.2f}; "
              f"p nula D2 pod predviđanjem D1 sredina {gumbel_r.sf(N2, F1[0] + F1[1] * np.log(10), F1[1]).mean():.2f} [{time.time() - t0:.0f} s]", flush=True)
        print(f"(D1/D2) kandidat ocjena {v:.2f}: D1 z {z1[0]:.2f}, p {p1[0]:.3g} × 220 = {min(1, p1[0] * 220):.3g}; D2 z {z2[0]:.2f}, p {p2[0]:.3g} × 220 = {min(1, p2[0] * 220):.3g}; "
              f"empirijski D1 nula ≥ kandidata: {int(np.sum(N1 >= v))}/200 (na 2·10⁶, bez ekstrapolacije)", flush=True)
        # D3: položaj — blokovi od 2^16 (isti raspored kao sken), pa podblokovi od 1024 u najboljem bloku, pa put na prozoru
        kL = len(_e82_key(("560", "rej"))); ch = 1 << 22
        B = [x for _, r in _ck_imap(pool, [("blk", s0, ch, -1) for s0 in range(0, kL, ch)], "e86_blk", fn=_e86_blk) for x in r]; xb, vb = max(B, key=lambda x: x[1])
        print(f"(D3) najbolji blok od {xb} (2^16 pomaka): ocjena {vb:.2f} (sken {v:.2f}) [{time.time() - t0:.0f} s]", flush=True)
        _, Sb = pool.apply(_e86_blk, (("sub", xb, 1 << 16, 1024, -1),)); xs, vs = max(Sb, key=lambda x: x[1])
        kw = np.asarray(_e82_key(("560", "rej"))[max(0, xs - 64):xs + 1024 + 64 + n + 4], np.int64); kw = (29 - kw) % 29
        vp, ts, te, S, Pd, nsk = _e78_path(Cs, kw, LM); st = max(0, xs - 64) + ts
        print(f"(D3) podblok od {xs}: ocjena {vs:.2f}; put na prozoru: ocjena {vp:.2f}, početak u ključu {st}, kraj {max(0, xs - 64) + te + n - 1}, preskoka {nsk}, "
              f"skokova pomaka {int(np.sum(np.diff(S) != 0))}, LM/runa {vp / n:.2f} (n = {n}) [{time.time() - t0:.0f} s]", flush=True)
        txt = "".join(LAT[x] for x in Pd); print("    otvoreni tekst: " + txt, flush=True)

# ---------------------------------------------------------------- E87 (ciklus 37): kontrole na 29 jezika u punom 560.13 (§136; Dukotahov prijedlog, issue #62)
E87_NS = tuple(int(x) for x in os.environ.get("E87_NS", "120,160,200,262").split(","))

def _e87_job(job):
    """(instrument, jezik, n, c, sjemenka) → [v, 24 nule]: UDHR tekst šifriran ključem 560.13 (c = 0 slučajni pomak, c = 1 kraj ključa), sken prozora ±3000 oko
    posađenog mjesta (≤ max cijelog ključa → konzervativno), 24 nule na istom šifratu (slučajni ključ L0: 2·10⁶ KEYSKIP/V-BACK, 2·10⁵ V-SILENT, kao u skenovima)."""
    ins, lang, n, c, seed = job; rng = np.random.default_rng(seed); T = _udhr_texts(); sg = -1; W = 3000
    fam = lambda x: x.split("_")[0]
    def kp(o, m):                                             # komad ključa od o; iza kraja ključa slučajna dopuna (troši se samo nakon zadnje ispisane rune → provjera o + used ≤ L)
        x = np.asarray(K[o:o + m], np.int64); return np.concatenate([x, np.random.default_rng(seed + 2).integers(0, A, m - len(x))]) if len(x) < m else x
    if ins == "V-SILENT":
        key = ("LM62o", fam(lang))
        if key not in _E51: _E51[key] = _lm62_from(np.concatenate([_e68_runes(T[k], space=True) for k in T if fam(k) != fam(lang)]), 4)   # leave-one-out (E72)
        LM = _E51[key]; K = _e63_key("m36", 1); P0 = _e68_runes(T[lang], space=True); A = 36; L0 = 200000
        def enc(o):
            Pt = P0[o0:o0 + 2 * n]; Cc, idx, jj = _e62_enc(Pt, kp(o, 6 * n)); assert len(Cc) >= n; return Cc[:n], int(jj[n - 1]) + 1
        sc = lambda Cc, k: _e62_scan(Cc, k, LM, G=E62_G)[0]
    else:
        if "E" not in _E51: _E51["E"] = _e51_lm(4)
        LM = _E51["E"]; K = _e58_key(_e58_path(), "mod"); P0 = _e68_runes(T[lang]); A = 29; L0 = 2000000
        if ins == "KEYSKIP":
            enc = lambda o: _e70_enc(P0[o0:o0 + n], kp(o, 3 * n), sg, np.random.default_rng(seed + 1))
            sc = lambda Cc, k: _e51_scan(Cc, k, sg, LM)[0]
        else:
            enc = lambda o: _e71_back(P0[o0:o0 + n], kp(o, 3 * n), sg, rng=np.random.default_rng(seed + 1))
            sc = lambda Cc, k: _e65_scan(Cc, k, sg, LM, "back")[0]
    o0 = int(rng.integers(0, len(P0) - 3 * n)); L = len(K)
    if c == 0:
        o = int(rng.integers(10 ** 6, L - 10 ** 6)); Cc, used = enc(o)
    else:                                                     # kontrola na samom kraju ključa: najveći pomak za koji tekst stane u ključ
        o = L - 6 * n
        while o + 1 + enc(o + 1)[1] <= L: o += 1
        Cc, used = enc(o)
    assert o + used <= L; a0 = max(0, o - W); v = sc(Cc, np.asarray(K[a0:min(L, o + used + W)], np.uint8))
    nl = [sc(Cc, np.random.default_rng(seed * 100 + t).integers(0, A, L0, dtype=np.uint8)) for t in range(24)]
    return job, np.array([v, o, L - o - used] + nl, float)

def cmd_e87(a):
    """E87 (§136): pokrivenost jezika u stvarnoj skali skena 560.13 (Dukotahov prijedlog, issue #62). UDHR tekst na 29 jezika (n = 120/160/200/262 runa) šifriran
    ključem 560.13 (mod; V-SILENT m36) pod KEYSKIP (E51, engleski LM), V-BACK (E65, engleski LM) i V-SILENT (E62, višejezični LM bez tog jezika, n = 120);
    2 kontrole po ćeliji (slučajni pomak, kraj ključa); p maksimuma šuma preko L × N (N = 330 / 330 / 220 testova skena) iz 24 nule + max-stabilnost.
    Pokriven: obje kontrole p × N < 0,05. --full: svi jezici; zadano: 3 jezika (eng, lat, deu) na 120 i 262 runa."""
    import time
    from scipy.stats import gumbel_r
    t0 = time.time(); _e58_path(); Lk = len(_e58_key(_e58_path(), "mod")); Ls = len(_e63_key("m36", 1))
    langs = E70_JEZICI if a.full else ("eng", "lat", "deu"); NS = E87_NS if a.full else (120, 262)
    INS = [x for x in ("KEYSKIP", "V-BACK", "V-SILENT") if not os.environ.get("E87_SAMO") or x in os.environ["E87_SAMO"].split(",")]
    NT = {"KEYSKIP": 330, "V-BACK": 330, "V-SILENT": 220}
    jobs = [(ins, l, n, c, 8700000 + 100000 * k + 1000 * i + 10 * n + c) for k, ins in enumerate(INS) for i, l in enumerate(langs)
            for n in ((120,) if ins == "V-SILENT" else NS) for c in (0, 1)]
    print(f"(0) 560.13: mod L = {Lk}, m36 L = {Ls}; {len(INS)} instrumenta × {len(langs)} jezika; {len(jobs)} kontrola × 24 nule", flush=True)
    R = {}
    with _e51_pool(a.img) as pool:
        for j, r in _ck_imap(pool, jobs, "e87" if a.full else "e87_mali", fn=_e87_job):
            ins = j[0]; L = (Ls if ins == "V-SILENT" else Lk) * NT[ins]; L0 = 200000 if ins == "V-SILENT" else 2000000
            pp, zz = _e58_p(np.array([r[0]]), L, L0, np.array([gumbel_r.fit(r[3:])])); R[j[:4]] = (float(pp[0]), float(zz[0]), int(r[1]), int(r[2]))
            if len(R) % 40 == 0: print(f"   … {len(R)}/{len(jobs)} [{time.time() - t0:.0f} s]", flush=True)
    print(f"(1) {len(R)} kontrola [{time.time() - t0:.0f} s]; z = (v − sredina Gumbela za L × N) / sd; pokriven = obje kontrole p × N < 0,05", flush=True)
    for ins in INS:
        ns = (120,) if ins == "V-SILENT" else NS; ok = {n: [] for n in ns}
        print(f"\n— {ins} (N = {NT[ins]}): po duljini n: min z (slučajni pomak / kraj ključa), najveći p × N")
        for l in langs:
            row = []
            for n in ns:
                x = [R[(ins, l, n, c)] for c in (0, 1)]; good = all(p < 0.05 for p, _, _, _ in x); ok[n].append((l, good))
                row.append(f"{x[0][1]:5.1f}/{x[1][1]:5.1f} {max(p for p, _, _, _ in x):7.1g}{'' if good else ' —'}")
            print(f"   {l:7s} " + " | ".join(row))
        for n in ns: print(f"   n = {n}: pokriveno {sum(g for _, g in ok[n])}/{len(ok[n])}; nepokriveni: {', '.join(l for l, g in ok[n] if not g) or 'nijedan'}")
        if R: print(f"   razmak kontrole na kraju do kraja ključa: {max(R[(ins, l, n, 1)][3] for l in langs for n in ns)} simbola (najviše)")

# ---------------------------------------------------------------- pregled svih stranica (dokument)
def _pregled_lp1():
    """LP1 odjeljci iz scream314 liber_primus.md: (naslov odjeljka, retci s runama kako su zapisani). Uzima uvučene retke koji sadrže runu."""
    out, name, cur = [], None, []
    for line in open(P("scream314_cicada3301", "liber_primus.md"), encoding="utf-8"):
        if line.startswith("# LP2"): break
        if line.startswith("## "):
            if name and cur: out.append((name, cur))
            name, cur = line[3:].strip(), []
        elif line.startswith("    ") and any(ch in IDX for ch in line): cur.append(line[4:].rstrip("\n").replace("\t", " "))
    if name and cur: out.append((name, cur))
    return out

def _pregled_dek(lines, keyfn=None, atb=False, shift=0, F=False, sign=-1):
    """Dešifrira retke runa (zadržava razmake riječi, interpunkciju i prijelome). keyfn(j) = ključ za j-tu runu koja troši ključ;
    F = ᚠ može biti nešifriran interrupter (izbor beam searchom, ključ tada ne napreduje). Vraća (retci otvorenog teksta, interrupteri, score)."""
    c = [IDX[ch] for l in lines for ch in l if ch in IDX]
    if keyfn is None: p = [((28 - x if atb else x) - shift) % 29 for x in c]; sk = set()
    else:
        sk = set(beam_F(c, keyfn, sign)[0]) if F else set(); p, j = [], 0
        for i, x in enumerate(c):
            if i in sk: p.append(0)
            else: p.append((x + sign * keyfn(j)) % 29); j += 1
    it = iter(p); res = []
    for l in lines: res.append("".join(LAT[next(it)] if ch in IDX else (" " if ch == "•" else ch) for ch in l))
    return res, sorted(sk), score("".join(LAT[x] for x in p))

def cmd_pregled(a):
    """Dokument LIBER_PRIMUS_PREGLED.md: sve stranice na jednom mjestu — riješene (rune, metoda, ključ, otvoreni tekst izračunat ovdje) i 55 neriješenih (rune + izravna latinica)."""
    S = segments(); L1 = dict(_pregled_lp1()); o = []; w = o.append
    w("# Liber Primus — sve stranice na jednom mjestu\n")
    w("*Generirano naredbom `python -X utf8 cicada_istrazivanje.py --ext podaci/ext pregled`. Svaki otvoreni tekst ovdje je **izračunan našim kodom** iz runa (ne prepisan iz wikija); "
      "rune LP1 iz `scream314/cicada3301` `liber_primus.md`, rune LP2 iz `krisyotam/cicada3301` `runes-text.txt` (SHA-256 neriješenog dijela `023312066df4…`, isti kao Dukotahov `PROBLEM.json`).*\n")
    w("*English note: an all-in-one view of the Liber Primus — every solved page with its runes, method, key and the plaintext computed by this repository's code, "
      "and all 55 unsolved LP2 pages as runes and direct transliteration. Explanations are in Croatian.*\n")
    w("## Sadržaj\n1. [Abeceda (Gematria Primus)](#1-abeceda-gematria-primus)\n2. [Riješene stranice](#2-riješene-stranice)\n3. [Odakle su dolazili ključevi](#3-odakle-su-dolazili-ključevi)\n"
      "4. [Neriješene stranice LP2 (55)](#4-neriješene-stranice-lp2-55)\n5. [Što je već isključeno](#5-što-je-već-isključeno)\n6. [Kako čitati i kako predložiti ključ](#6-kako-čitati-i-kako-predložiti-ključ)\n")
    w("## 1. Abeceda (Gematria Primus)\n\n29 runa; svaka ima redni broj (0–28, koristi se za šifriranje mod 29), latinično slovo i prost broj (gematrijska vrijednost, za zbrojeve riječi i rečenica).\n")
    w("| # | runa | latinica | prost broj | | # | runa | latinica | prost broj |\n|---|---|---|---|---|---|---|---|---|")
    for i in range(15):
        r = f"| {i} | {ALPHA[i]} | {LAT[i]} | {PRIMES[i]} |"
        r += f" | {i + 15} | {ALPHA[i + 15]} | {LAT[i + 15]} | {PRIMES[i + 15]} |" if i + 15 < 29 else " | | | | |"
        w(r)
    w("\nAbeceda nema K, Q, V, Z: K se piše C, V kao U, Q kao CW, Z kao S; zato otvoreni tekst izgleda „krivo napisan” (`CNOW` = know, `BELIEUE` = believe). "
      "Sedam runa daje dva slova (TH, EO, NG, OE, AE, IA, EA). Šifriranje: **P = C − K (mod 29)** po rednim brojevima; Atbash: P = 28 − C.\n")
    # --- riješene
    w("## 2. Riješene stranice\n")
    w("| stranica | naslov | metoda | ključ | ᚠ-interrupteri | kvadrigram* |\n|---|---|---|---|---|---|")
    D = []
    def add(lbl, tit, met, kl, lines, **kw):
        t, sk, sc = _pregled_dek(lines, **kw); D.append((lbl, tit, met, kl, lines, t, sk, sc))
        w(f"| {lbl} | {tit} | {met} | {kl} | {len(sk) if kw.get('F') else '—'} | {sc:.2f} |")
    sh = lambda lines: max(range(29), key=lambda s: _pregled_dek(lines, atb=True, shift=s)[2])
    k1 = word_to_key("DIVINITY"); k2 = word_to_key("FIRFUMFERENFE")
    add("01", "A WARNING", "Atbash (abeceda naopako)", "—", L1["Runes - 01.jpg"], atb=True)
    add("03–04", "WELCOME", "Vigenère, P = C − K", "DIVINITY", L1["03.jpg"] + L1["04.jpg"], keyfn=lambda j: k1[j % 8], F=True)
    add("05", "SOME WISDOM", "bez šifre (izravno)", "—", L1["05.jpg"])
    s6 = sh(L1["06.jpg"] + L1["09.jpg"]); add("06–09", "A KOAN / AN INSTRUCTION", f"Atbash, pa pomak +{(-s6) % 29} (P = 28 − C + {(-s6) % 29})", "—", L1["06.jpg"] + L1["09.jpg"], atb=True, shift=s6)
    add("10–13", "THE LOSS OF DIVINITY", "bez šifre (izravno)", "—", L1["10.jpg - index.1.jpg"] + L1["13.jpg - index.4.jpg"])
    add("14–15", "A KOAN (circumference)", "Vigenère, P = C − K", "FIRFUMFERENFE (= CIRCUMFERENCE, C→F)", L1["14.jpg - 107.jpg"], keyfn=lambda j: k2[j % 13], F=True)
    add("16", "AN INSTRUCTION", "bez šifre (izravno)", "—", L1["16.jpg - 229.jpg"])
    pr, q = [], 2
    while len(pr) < 400:
        if all(q % d for d in range(2, int(q ** .5) + 1)): pr.append(q)
        q += 1
    seg = lambda s: [l for l in "".join(ALPHA[x] if isinstance(x, int) else ("•" if x == "-" else ("\n" if x == "/" else (x if x in ".0123456789&$§" else "")))
                                            for x in S[s]).split("\n") if l]
    add("LP2 56", "AN END", "P = C − φ(pₙ), φ(p) = p − 1 za proste 2, 3, 5, …", "totient prostih brojeva", seg(55), keyfn=lambda j: (pr[j] - 1) % 29, F=True)
    add("LP2 57", "PARABLE", "bez šifre (izravno)", "—", seg(56))
    w("\n\\* prosječni log₁₀ kvadrigrama po slovu: engleski tekst ≈ −4,2 do −5, slučajan niz ≈ −8 do −9. LP1 str. 00 („Liber Primus”) i 02 („Chapter I: Intus”) "
      "napisane su latinicom (nisu runske). ᚠ-interrupter = runa ᚠ koja stoji nešifrirana, a ključ na njoj ne napreduje (beam ih bira po jezičnom modelu).\n")
    for lbl, tit, met, kl, lines, t, sk, sc in D:
        w(f"### {lbl} — {tit}\n\n**Metoda:** {met}. **Ključ:** {kl}." + (f" **Interrupteri (redni broj rune):** {', '.join(map(str, sk))}." if sk else "") + "\n")
        w("<details><summary>Rune</summary>\n\n```\n" + "\n".join(lines) + "\n```\n</details>\n")
        w("**Otvoreni tekst** (izračunan):\n\n```\n" + "\n".join(t) + "\n```\n")
    # --- ključevi
    tr = sum(len(runes(S[k])) - 1 for k in range(55)); db = sum(x == y for k in range(55) for x, y in zip(runes(S[k]), runes(S[k])[1:]))
    w("""## 3. Odakle su dolazili ključevi

Cicadini ključevi u LP1 i ranijim zagonetkama **nisu bili slučajni** — uvijek su bili skriveni u već objavljenom materijalu (detalji i izvori: `arhiva/agenti_c23/agent4_izvjestaj.md`):

| ključ | gdje se skrivao |
|---|---|
| Atbash (str. 01) | rješavači su probali obrnutu Gematria Primus (objavljena 2013.) |
| **DIVINITY** (str. 03–04) | riječ iz Cicadine pjesme 2013. („Find the *divinity* within and emerge”) |
| **CIRCUMFERENCE** (str. 14–15) | riječ iz iste pjesme („shed our own *circumferences*”) |
| φ(p) = p − 1 (LP2 str. 56) | otvoreni tekst LP1 „SOME WISDOM”: „THE PRIMES ARE SACRED / THE TOTIENT FUNCTION IS SACRED” |
| mala OutGuess slika 2014. | ključ = **otvoreni tekst prethodne stranice** („WELCOME PILGRIM TO THE”) |
| 2013.: `560.13` (Cicada OS) | Cicada je sama dala datoteku i pomak („Dataset:13 Offset:12821”) |
| 2013.: 761.mp3 | ranije objavljena datoteka upotrijebljena kao XOR-ključ |

**Razlika LP2:** 55 neriješenih stranica statistički se ponašaju kao šifrat s **jakim, nasumičnim ključem** (učestalosti runa ravne: χ² unigrama 26,4, Δ χ² 41,4 uz prag 45, E23b/E33) i s pravilom koje izbjegava dvije iste rune zaredom (""" + f"{db} dvojki na {tr} susjednih parova unutar stranica = {db / tr:.2%}, uz slučajan ključ očekivano 3,45 %" + """, „collision-retry”). Kratka ključna riječ ponovljena u krug (kao DIVINITY) ostavila bi periodičnost — nje nema. Ako je ključ i dalje „u nečemu što je Cicada dala”, to je nešto dugo (datoteka, slika, tekst) ili izvedeno (prosti brojevi, funkcija) — upravo to tražimo u skenovima.
""")
    # --- neriješene
    w("## 4. Neriješene stranice LP2 (55)\n")
    w("Rune su prepisane redak po redak kako stoje na stranici; `•` = razmak između riječi, `.` = točka (u transkripciji), ostale oznake (`&`, `$`, `§`, brojke) prenesene su iz transkripcije kakve jesu. "
      "**Izravna latinica** je samo zamjena runa slovima (bez dešifriranja) — za lakše uspoređivanje duljina i oblika riječi, nije smislen tekst.\n")
    w("„Naša str.” = redni broj u našim skenovima (segment transkripcije); izvorna LP2 stranica je ista za 0–49, a za 50–54 je +1 (izvorna str. 50 je tablica brojeva u bazi 60, vidi dolje).\n")
    w("| naša str. | izvorna str. | slika | runa | riječi | duljina prve riječi |\n|---|---|---|---|---|---|")
    for s in range(55):
        os_ = s if s < 50 else s + 1; ws = words(S[s])
        w(f"| {s} | {os_} | {17 + os_}.jpg | {len(runes(S[s]))} | {len(ws)} | {len(ws[0])} |")
    w(f"\nUkupno {sum(len(runes(S[s])) for s in range(55))} runa.\n")
    for s in range(55):
        os_ = s if s < 50 else s + 1; ll = seg(s)
        w(f"### Naša str. {s} (izvorna LP2 str. {os_}, slika {17 + os_}.jpg) — {len(runes(S[s]))} runa\n")
        w("```\n" + "\n".join(ll) + "\n```\n")
        w("<details><summary>Izravna latinica (bez dešifriranja)</summary>\n\n```\n" + "\n".join(_pregled_dek(ll)[0]) + "\n```\n</details>\n")
    w("### Izvorna LP2 str. 50 (slika 67.jpg) — brojevi\n\nStranica nema runa nego 13 × 8 brojeva; u izvoru (`scream314`) zapisani su znamenkama baze 60 i preračunati u dekadske (0–255, dakle bajtovi). "
      "Prema izvoru OutGuess na njoj ne daje ništa.\n")
    # --- isključeno
    w("""## 5. Što je već isključeno

Sažetak (detalji: `ZAKLJUCNI_SAZETAK.md`, `REPORT.md`, `research_ledger.md`). Svaki negativ vrijedi **samo za testirani mehanizam** i jezike za koje je instrument pokazao snagu.

- Jednostavne obitelji ključa (pomaci, afine, periodički ključevi), prirodni jezik kao tekući ključ (engleski, LP1, 307 jezika), PRNG-ovi i hashevi.
- **Svi javno arhivirani Cicadini artefakti** kao ključ — bajtovi datoteka, pikseli slika, payloadi, Cicada OS `560.13` (119 M simbola) — pod KEYSKIP (collision-retry), V-BACK, V-NULL, V-SILENT, V-DELETE i V-TWOLAYER, svaki s pozitivnom kontrolom (i na kraju ključa) i nulom.
- Kompozicije (Atbash, Beaufort, Atbash + 3, ključ unatrag, NOT) s tim izvorima.
- Ograničenja: V-TWOLAYER samo engleski; V-DELETE engleski i francuski; ključ na nekom potpuno novom, neobjavljenom izvoru (OTP) nije moguće isključiti nikakvim skenom.
""")
    w("""## 6. Kako čitati i kako predložiti ključ

- Usporedi oblik: duljine riječi, ponovljene riječi, interpunkciju — kod LP1 su ključne riječi stajale u **već objavljenim** pjesmama i tekstovima.
- Prijedlog ključa (riječ, rečenica, broj, datoteka, pravilo) možemo testirati odmah: šifriramo poznati tekst tim istim ključem (pozitivna kontrola), skeniramo svih 55 stranica i usporedimo s nulom; tek kad je kontrola nađena, a stranica jasno iznad nule, gledamo otvoreni tekst.
- Nijedan rezultat ovdje nije „rješenje” LP2 — sve stranice od 0 do 54 i dalje su neriješene.
""")
    fn = "LIBER_PRIMUS_PREGLED.md"
    with open(fn, "w", encoding="utf-8") as f: f.write("\n".join(o) + "\n")
    for lbl, tit, met, kl, lines, t, sk, sc in D: print(f"  {lbl:7s} {tit:26s} score {sc:6.2f}  int {len(sk):2d}  {' '.join(t)[:70]}")
    print(f"zapisano {fn}: {len(o)} blokova, {sum(len(x) for x in o)} znakova")


# ---------------------------------------------------------------- E88: Runda 55 — curenje dvojki kao otisak postupka (§139)
_E88_LATF = [l[0] for l in LAT]
def _e88_geom():
    """LP2 geometrija: po stranici duljina i maska početaka riječi (prva runa nakon '-', '.', '&', '$', '§'; '/' ne prekida riječ)."""
    G = []
    for s in segments()[:55]:
        ws, sep, n = [], False, 0
        for x in s:
            if isinstance(x, int): ws.append(sep and n > 0); sep = False; n += 1
            elif x in "-.&$§": sep = True
        G.append(np.array(ws, bool))
    return G

def _e88_stats(C, G):
    """C = lista nizova runa po stranicama → (D, D unutar riječi, unigram χ², profil razlika d = 0..28)."""
    allc = np.concatenate(C); u = np.bincount(allc, minlength=29); e = len(allc) / 29
    prof = np.zeros(29, int); D = Dw = 0
    for c, ws in zip(C, G):
        d = (c[1:] - c[:-1]) % 29; prof += np.bincount(d, minlength=29); D += int((d == 0).sum()); Dw += int(((d == 0) & ~ws[1:]).sum())
    return D, Dw, float(((u - e) ** 2 / e).sum()), prof

def _e88_sim(pipe, G, P0, rng, R):
    """R paralelnih simulacija postupka pipe = (V, red, provjera, radnja, reset) na geometriji G → (R × [D, Dw, χ²u], R × profil)."""
    V, red, chk, act, rst = pipe; Vr = V if red == "mod" else 29 * (V // 29)
    PR = np.array(PRIMES) % 29; LF = np.array([ord(x) for x in _E88_LATF])
    allc = []; D = np.zeros(R, int); Dw = np.zeros(R, int); prof = np.zeros((R, 29), int)
    def key(p, m):
        v = rng.integers(0, Vr, m); return v, (p + v) % 29, p + v
    def coll(c, s, v, cp, sp, vp):
        if chk == "izlaz": return c == cp
        if chk == "zbroj": return s == sp
        if chk == "kljuc": return v == vp
        if chk == "prost": return PR[c] == PR[cp]
        return LF[c] == LF[cp]
    U = np.zeros((R, 29), int)
    for ws in G:
        n = len(ws); o = rng.integers(0, len(P0) - n, R); Pm = P0[o[:, None] + np.arange(n)]
        C = np.zeros((R, n), np.int64); cp = sp = vp = None
        for i in range(n):
            p = Pm[:, i]; v, c, s = key(p, R)
            if i > 0 and not (rst and ws[i]):
                m = coll(c, s, v, cp, sp, vp)
                if act == "jednom":
                    if m.any(): v2, c2, s2 = key(p[m], int(m.sum())); v[m], c[m], s[m] = v2, c2, s2
                else:
                    it = 0
                    while m.any() and it < 200:
                        v2, c2, s2 = key(p[m], int(m.sum())); v[m], c[m], s[m] = v2, c2, s2
                        m = coll(c, s, v, cp, sp, vp); it += 1
            C[:, i] = c; cp, sp, vp = c, s, v
        d = (C[:, 1:] - C[:, :-1]) % 29; z = d == 0
        D += z.sum(1); Dw += (z & ~ws[1:][None, :]).sum(1)
        for r in range(R): prof[r] += np.bincount(d[r], minlength=29); U[r] += np.bincount(C[r], minlength=29)
    e = U.sum(1, keepdims=True) / 29; chi = ((U - e) ** 2 / e).sum(1)
    return np.stack([D, Dw, chi], 1), prof

def _e88_grid():
    out, drop = [], []
    for V in (26, 29, 32, 36, 58, 64, 100, 128, 232, 256):
        for red in ("mod", "odb"):
            if red == "odb" and (V < 29 or V % 29 == 0): drop.append((V, red, "odbacivanje nedefinirano ili = mod")); continue
            for chk in ("izlaz", "zbroj", "kljuc", "prost", "latin"):
                for act in ("jednom", "dok"):
                    for rst in (0, 1): out.append((V, red, chk, act, rst))
    return out, drop

def _e88_eval(obs, sims, prof):
    """obs = (D, Dw, χ²u, profil LP2); sims/prof iz _e88_sim → (K1 p, K1w p, K2 ok, K3 p, logL, λ)."""
    D0, Dw0, X0, P0 = obs; Ds, Dws, Xs = sims[:, 0], sims[:, 1], sims[:, 2]
    p2 = lambda x, a: min(1.0, 2 * min((x >= a).mean(), (x <= a).mean()) + 1 / len(x))
    k1 = p2(Ds, D0); k1w = p2(Dws, Dw0); k2 = (Xs >= X0).mean() >= 0.05 and (Xs <= X0).mean() >= 0.05
    E = prof[:, 1:].sum(0).astype(float); E /= E.sum()
    chi = lambda q: float((((q - q.sum() * E) ** 2) / (q.sum() * E)).sum())
    c0 = chi(P0[1:]); cs = np.array([chi(q[1:]) for q in prof]); k3 = float((cs >= c0).mean())
    from scipy.stats import poisson
    mu = max(Ds.mean(), 0.5); logL = float(poisson.logpmf(D0, mu) + (P0[1:] * np.log(E)).sum())
    return k1, k1w, bool(k2), k3, logL, float(Ds.mean() / (12955 / 29))

def cmd_e88(a):
    """E88 (§139): Dukotahova Runda 55 — postoji li dvostupanjski postupak bez parametra koji daje LP2 curenje dvojki (λ ≈ 0,19), unigram i profil razlika.
    Mreža: V × redukcija × provjera × radnja × reset na početku riječi; 200 simulacija po postupku (zadano 40); kontrola = lažni LP2 iz mreže."""
    import time
    t0 = time.time(); R = 200 if a.full else 40; rng = np.random.default_rng(880000)
    G = _e88_geom(); S = segments()[:55]; C0 = [np.array(runes(s)) for s in S]; obs = _e88_stats(C0, G)
    T = _udhr_texts(); P0 = np.array(_e68_runes(T["eng"]))
    L1 = dict(_pregled_lp1()); k1 = word_to_key("DIVINITY"); k2 = word_to_key("FIRFUMFERENFE"); lp1 = []
    for lines, kw in ((L1["Runes - 01.jpg"], dict(atb=True)), (L1["05.jpg"], {}), (L1["10.jpg - index.1.jpg"] + L1["13.jpg - index.4.jpg"], {}), (L1["16.jpg - 229.jpg"], {}),
                      (L1["03.jpg"] + L1["04.jpg"], dict(keyfn=lambda j: k1[j % 8])), (L1["14.jpg - 107.jpg"], dict(keyfn=lambda j: k2[j % 13]))):
        c = [IDX[ch] for l in lines for ch in l if ch in IDX]
        if "keyfn" not in kw: lp1 += [((28 - x if kw.get("atb") else x)) % 29 for x in c]; continue
        sk = set(beam_F(c, kw["keyfn"])[0]); j = 0
        for i, x in enumerate(c):
            if i in sk: lp1.append(0)
            else: lp1.append((x - kw["keyfn"](j)) % 29); j += 1
    P0 = np.concatenate([P0, np.array(lp1)])
    print(f"(0) LP2: D {obs[0]}, unutar riječi {obs[1]}, unigram χ² {obs[2]:.1f}, profil χ² {(lambda q: ((q - q.mean()) ** 2 / q.mean()).sum())(obs[3][1:]):.2f}; otvoreni tekst {len(P0)} runa (UDHR eng + LP1); R = {R}", flush=True)
    grid, drop = _e88_grid(); print(f"   mreža: {len(grid)} postupaka; izbačeno {len(drop)}: " + "; ".join(f"V {v} {r}" for v, r, _ in drop), flush=True)
    res = []
    for k, pipe in enumerate(grid):
        sims, prof = _e88_sim(pipe, G, P0, rng, R); ev = _e88_eval(obs, sims, prof); res.append((pipe, ev, sims[:, 0].mean()))
        if (k + 1) % 40 == 0: print(f"   … {k + 1}/{len(grid)} [{time.time() - t0:.0f} s]", flush=True)
    ok = [(p, e) for p, e, _ in res if e[0] >= 0.05 and e[2] and e[3] >= 0.05]
    near = [(p, e) for p, e, _ in res if 0.097 <= e[5] <= 0.385]
    print(f"\n(1) postupaka unutar faktora 2 od λ = 0,1925: {len(near)}; prolaze K1–K3: {len(ok)} [{time.time() - t0:.0f} s]")
    print("   λ | V red provjera radnja reset | K1 p (D) | K1w p (D unutar riječi) | K2 | K3 p (profil) | logL")
    for p, e in sorted(near, key=lambda x: -x[1][4]):
        print(f"   {e[5]:.3f} | {p[0]:3d} {p[1]} {p[2]:5s} {p[3]:6s} {p[4]} | {e[0]:.3f} | {e[1]:.3f} | {'da' if e[2] else 'ne'} | {e[3]:.3f} | {e[4]:.1f}" + ("  ← PROLAZI" if (p, e) in ok else ""))
    lam = sorted(res, key=lambda x: abs(x[1][5] - 0.1925))[:5]
    print("   najbliži λ (svi): " + "; ".join(f"{p} λ {e[5]:.3f}" for p, e, _ in lam))
    # pozitivna kontrola: lažni LP2 iz postupka najbližeg λ = 0,1925 (po simulaciji) i iz strogog postupka
    ctl = [lam[0][0], (29, "mod", "izlaz", "dok", 0)]
    for cp in ctl:
        rr = np.random.default_rng(889001); Cf = _e88_fake(cp, G, P0, rr); ob = _e88_stats(Cf, G)
        sc = []
        for gi, pipe in enumerate(grid):
            sims, prof = _e88_sim(pipe, G, P0, np.random.default_rng(881000 + gi), max(20, R // 4)); sc.append((_e88_eval(ob, sims, prof), pipe))
        rank = sorted(sc, key=lambda x: -x[0][4]); pos = [p for _, p in rank].index(cp) + 1; me = [e for e, p in sc if p == cp][0]
        print(f"(2) kontrola: lažni LP2 iz {cp} (D {ob[0]}): vlastiti postupak K1 {me[0]:.3f} K2 {'da' if me[2] else 'ne'} K3 {me[3]:.3f} → {'prolazi' if me[0] >= 0.05 and me[2] and me[3] >= 0.05 else 'NE prolazi'}, rang po logL {pos}/{len(grid)}; "
              f"prolazi ukupno {sum(e[0] >= 0.05 and e[2] and e[3] >= 0.05 for e, _ in sc)} postupaka [{time.time() - t0:.0f} s]", flush=True)

def _e88_fake(pipe, G, P0, rng):
    """Jedan lažni LP2 (lista nizova po stranicama) iz postupka pipe — ista logika kao _e88_sim s R = 1."""
    V, red, chk, act, rst = pipe; Vr = V if red == "mod" else 29 * (V // 29)
    PR = np.array(PRIMES) % 29; LF = [ord(x) for x in _E88_LATF]; out = []
    def key(p):
        v = int(rng.integers(0, Vr)); return v, (p + v) % 29, p + v
    def coll(c, s, v, cp, sp, vp):
        return {"izlaz": c == cp, "zbroj": s == sp, "kljuc": v == vp, "prost": PR[c] == PR[cp], "latin": LF[c] == LF[cp]}[chk]
    for ws in G:
        n = len(ws); o = int(rng.integers(0, len(P0) - n)); C = []; cp = sp = vp = None
        for i in range(n):
            p = int(P0[o + i]); v, c, s = key(p)
            if i > 0 and not (rst and ws[i]):
                if act == "jednom":
                    if coll(c, s, v, cp, sp, vp): v, c, s = key(p)
                else:
                    it = 0
                    while coll(c, s, v, cp, sp, vp) and it < 200: v, c, s = key(p); it += 1
            C.append(c); cp, sp, vp = c, s, v
        out.append(np.array(C))
    return out


# ---------------------------------------------------------------- E89: hash s AN END (§139)
E89_HASH = ("36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a84"
            "25893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4")

def _keccak256(data):
    """Keccak-256 (Ethereum; NIJE SHA3-256 — drugačije punjenje). Čista Python izvedba Keccak-f[1600]."""
    RC = [0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000, 0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
          0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A, 0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
          0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A, 0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008]
    ROT = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61], [28, 55, 25, 21, 56], [27, 20, 39, 8, 14]]
    M = (1 << 64) - 1; rl = lambda x, n: ((x << n) | (x >> (64 - n))) & M if n else x
    rate = 136; d = bytearray(data) + b"\x01"
    while len(d) % rate: d.append(0)
    d[-1] |= 0x80; A = [[0] * 5 for _ in range(5)]
    for off in range(0, len(d), rate):
        for i in range(rate // 8): A[i % 5][i // 5] ^= int.from_bytes(d[off + 8 * i: off + 8 * i + 8], "little")
        for rnd in range(24):
            Cc = [A[x][0] ^ A[x][1] ^ A[x][2] ^ A[x][3] ^ A[x][4] for x in range(5)]
            Dd = [Cc[(x - 1) % 5] ^ rl(Cc[(x + 1) % 5], 1) for x in range(5)]
            A = [[A[x][y] ^ Dd[x] for y in range(5)] for x in range(5)]
            B = [[0] * 5 for _ in range(5)]
            for x in range(5):
                for y in range(5): B[y][(2 * x + 3 * y) % 5] = rl(A[x][y], ROT[x][y])
            A = [[B[x][y] ^ ((~B[(x + 1) % 5][y]) & B[(x + 2) % 5][y]) for y in range(5)] for x in range(5)]
            A[0][0] ^= RC[rnd]
    out = b"".join(A[i % 5][i // 5].to_bytes(8, "little") for i in range(4))
    return out

def _secp256k1_pub(k):
    p = 2 ** 256 - 2 ** 32 - 977; Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798; Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
    def add(P1, P2):
        if P1 is None: return P2
        if P2 is None: return P1
        if P1[0] == P2[0] and (P1[1] + P2[1]) % p == 0: return None
        l = (3 * P1[0] * P1[0] * pow(2 * P1[1], -1, p)) % p if P1 == P2 else ((P2[1] - P1[1]) * pow(P2[0] - P1[0], -1, p)) % p
        x = (l * l - P1[0] - P2[0]) % p; return (x, (l * (P1[0] - x) - P1[1]) % p)
    R, Q = None, (Gx, Gy)
    while k:
        if k & 1: R = add(R, Q)
        Q = add(Q, Q); k >>= 1
    return R

def _b58check(payload):
    A = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    raw = payload + hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]; n = int.from_bytes(raw, "big"); s = ""
    while n: n, r = divmod(n, 58); s = A[r] + s
    return "1" * (len(raw) - len(raw.lstrip(b"\0"))) + s

def _e89_addr(k):
    """Privatni ključ (int) → (BTC P2PKH sažeta, BTC nesažeta, ETH)."""
    X, Y = _secp256k1_pub(k); xb, yb = X.to_bytes(32, "big"), Y.to_bytes(32, "big")
    h160 = lambda b: hashlib.new("ripemd160", hashlib.sha256(b).digest()).digest()
    comp = (b"\x03" if Y & 1 else b"\x02") + xb; unc = b"\x04" + xb + yb
    return _b58check(b"\0" + h160(comp)), _b58check(b"\0" + h160(unc)), "0x" + _keccak256(xb + yb)[-20:].hex()

def cmd_e89(a):
    """E89 (§139): hash s AN END — SHA-512 / SHA3-512 / BLAKE2b-512 lokalnog korpusa i tekstnih prikaza LP-a; adrese BTC/ETH ako su polovice privatni ključevi."""
    import time
    t0 = time.time(); H = bytes.fromhex(E89_HASH); alg = ("sha512", "sha3_512", "blake2b"); n = 0; hits = []
    def test(b, lab):
        nonlocal n
        for al in alg:
            n += 1
            if hashlib.new(al, b).digest() == H: hits.append((al, lab))
    # kontrola: provjera samog mehanizma usporedbe (umjetni cilj)
    assert hashlib.new("sha512", b"3301").digest() == hashlib.sha512(b"3301").digest()
    nf = 0; tb = 0
    for root in (P(), os.path.join(os.path.dirname(P()), "ext3"), os.path.join(os.path.dirname(P()), "dl560")):
        for dp, dn, fns in os.walk(root):
            dn[:] = [d for d in dn if d != ".git"]
            for fn in fns:
                fp = os.path.join(dp, fn); b = open(fp, "rb").read(); nf += 1; tb += len(b); test(b, fp)
                if fn.lower().endswith((".txt", ".md", ".asc", ".html", ".json")): test(b.strip(), fp + " (strip)")
    print(f"(1) datoteke: {nf} ({tb / 1e6:.0f} MB) × 3 algoritma [{time.time() - t0:.0f} s]", flush=True)
    S = segments(); txt = []
    for i, s in enumerate(S):
        r = "".join(ALPHA[x] for x in runes(s)); w = "".join(ALPHA[x] if isinstance(x, int) else x for x in s)
        txt += [(r, f"seg {i} rune"), (w, f"seg {i} transkripcija"), (w.replace("-", " ").replace("/", "\n"), f"seg {i} razmaci"), ("".join(LAT[x] for x in runes(s)), f"seg {i} latinica")]
    allr = "".join(ALPHA[x] for s in S[:55] for x in runes(s)); txt += [(allr, "LP2 0–54 rune"), ("".join(ALPHA[x] for s in S for x in runes(s)), "LP2 sve rune")]
    for lbl, tit, met, kl, lines, t, sk, sc in _pregled_svi():
        body = [l.strip() for l in t]
        for sep, sn in (("\n", "nl"), (" ", "sp"), ("", "bez")):
            x = sep.join(body); txt += [(x, f"{lbl} {sn}"), (x.lower(), f"{lbl} {sn} mala"), (x.replace(" ", ""), f"{lbl} {sn} bez razmaka")]
    for x, lab in txt:
        for enc in ("utf-8",): test(x.encode(enc), lab); test((x + "\n").encode(enc), lab + " +nl")
    print(f"(2) tekstni prikazi: {len(txt)} × 2 (s/bez novog retka) × 3 algoritma; ukupno testova {n}; pogodaka {len(hits)} [{time.time() - t0:.0f} s]", flush=True)
    for h in hits: print("   POGODAK:", h)
    # BTC/ETH: kontrola na poznatom vektoru (privatni ključ 1) pa polovice hasha
    print("(3) kontrola izvođenja adresa (privatni ključ = 1):", _e89_addr(1))
    print("    keccak256('') =", _keccak256(b"").hex())
    nmax = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    for lab, b in (("prva polovica", H[:32]), ("druga polovica", H[32:])):
        k = int.from_bytes(b, "big"); print(f"    {lab}: {b.hex()} → " + (" | ".join(_e89_addr(k)) if 0 < k < nmax else "izvan raspona secp256k1"))
    print("    (stanje adresa nije provjereno: sesija nema mrežni pristup preglednicima lanca)")

def _pregled_svi():
    """Riješene stranice kao u cmd_pregled: [(oznaka, naslov, metoda, ključ, retci runa, retci otvorenog teksta, interrupteri, score)]."""
    S = segments(); L1 = dict(_pregled_lp1()); D = []
    def add(lbl, lines, **kw):
        t, sk, sc = _pregled_dek(lines, **kw); D.append((lbl, "", "", "", lines, t, sk, sc))
    k1 = word_to_key("DIVINITY"); k2 = word_to_key("FIRFUMFERENFE")
    add("01", L1["Runes - 01.jpg"], atb=True)
    add("03–04", L1["03.jpg"] + L1["04.jpg"], keyfn=lambda j: k1[j % 8], F=True)
    add("05", L1["05.jpg"])
    add("06–09", L1["06.jpg"] + L1["09.jpg"], atb=True, shift=26)
    add("10–13", L1["10.jpg - index.1.jpg"] + L1["13.jpg - index.4.jpg"])
    add("14–15", L1["14.jpg - 107.jpg"], keyfn=lambda j: k2[j % 13], F=True)
    add("16", L1["16.jpg - 229.jpg"])
    pr, q = [], 2
    while len(pr) < 400:
        if all(q % d for d in range(2, int(q ** .5) + 1)): pr.append(q)
        q += 1
    seg = lambda s: [l for l in "".join(ALPHA[x] if isinstance(x, int) else ("•" if x == "-" else ("\n" if x == "/" else (x if x in ".0123456789&$§" else ""))) for x in S[s]).split("\n") if l]
    add("LP2 56", seg(55), keyfn=lambda j: (pr[j] - 1) % 29, F=True)
    add("LP2 57", seg(56))
    return D

# ---------------------------------------------------------------- E90: C26 (depth) — generator, kalibracija, informacija po runi (§141)
E90_Q = 1.0 - 0.664 / 3.448                     # Dukotahov EXACT_SUPP (≈ 0,8074)
E90_N = 12956; E90_BANDS = ((150, 300), (300, 600), (600, 1000)); E90_GAP = 50
E90_KNJIGE = ("stoker_dracula", "mill_on_liberty", "grimm_fairy_tales", "bunyan_pilgrims_progress", "carroll_sylvie_and_bruno",
              "schopenhauer_world_will", "thucydides_peloponnesian_war", "nietzsche_twilight_idols")
_E90T = {}
def _e90_text():
    """Engleski tok runa za knjige: Gutenbergovi tekstovi iz Dukotahove mape podataka (samo podaci), bez zaglavlja licence; pretvorba E68."""
    if "t" not in _E90T:
        parts = []
        for nm in E90_KNJIGE:
            t = open(P("Dukotah_cicada3301", "liber-primus", "data", "keys", "armada19", nm + ".txt"), encoding="utf-8", errors="ignore").read()
            a = t.find("*** START"); b = t.find("*** END"); t = t[t.find("\n", a) + 1 if a >= 0 else 0: b if b > 0 else len(t)]
            parts.append(_e68_runes(t))
        _E90T["t"] = np.concatenate(parts)
    return _E90T["t"]

def _e90_geom(rng, key_limit):
    """1–3 sadnje (a, b, L): pojas uniformno, L uniformno u pojasu, rasponi disjunktni i ≥ 50 razmaka, |a − b| ≥ L + 50 (prema opisu C26)."""
    n = int(rng.integers(1, 4))
    for _ in range(1000):
        pl, rg, ok = [], [], True
        for _p in range(n):
            lo, hi = E90_BANDS[int(rng.integers(0, 3))]; L = int(rng.integers(lo, hi + (1 if hi == 1000 else 0)))
            for _t in range(200):
                a, b = int(rng.integers(0, key_limit - L)), int(rng.integers(0, key_limit - L)); cand = [(a, a + L), (b, b + L)]
                if abs(a - b) < L + E90_GAP: continue
                if all(x[1] + E90_GAP <= y[0] or y[1] + E90_GAP <= x[0] for x in cand for y in rg): pl.append((a, b, L)); rg += cand; break
            else: ok = False; break
        if ok: return pl
    raise RuntimeError("sadnje")

def _e90_book(seed, reuse):
    """Knjiga C26 (naša reimplementacija): 12.956 runa engleskog, ključ uniforman mod 29, KEYSKIP (c = p + k; na dvojci s vjer. q novi ključ).
    Vraća (C, P, used, sadnje [(a, b, L, i0, i1, j0, j1, parovi)])."""
    import bisect
    rng = np.random.default_rng(seed); T = _e90_text(); off = int(rng.integers(0, len(T))); P_ = T[(off + np.arange(E90_N)) % len(T)]
    K = rng.integers(0, 29, int(E90_N * 1.6) + 1000); geo = _e90_geom(rng, int(0.93 * E90_N))
    if reuse:
        for a, b, L in geo: K[b:b + L] = K[a:a + L]
    C, used, j, cp = [], [], 0, -1; u = rng.random(len(K))
    for p in P_:
        while True:
            c = (p + K[j]) % 29
            if c == cp and u[j] < E90_Q: j += 1; continue
            break
        C.append(int(c)); used.append(j); j += 1; cp = c
    pos = {k: t for t, k in enumerate(used)}; pl = []
    for a, b, L in geo:
        i0, i1 = bisect.bisect_left(used, a), bisect.bisect_left(used, a + L); j0, j1 = bisect.bisect_left(used, b), bisect.bisect_left(used, b + L)
        pr = sorted((pos[k], pos[k + b - a]) for k in range(a, a + L) if k in pos and k + b - a in pos)
        if i0 > j0: i0, i1, j0, j1 = j0, j1, i0, i1; pr = sorted((s, t) for t, s in pr)
        pl.append((a, b, L, i0, i1, j0, j1, pr))
    return np.array(C), P_, np.array(used), pl

def _lse(x, axis):
    m = np.max(x, axis=axis, keepdims=True); m = np.where(np.isfinite(m), m, 0)
    return np.squeeze(m, axis) + np.log(np.sum(np.exp(x - m), axis=axis))

def _e90_true(C, pairs, LM, order):
    """LLR „isti ključ” (pravi hod = parovi (t, s)) naspram neovisnih ključeva, zajednički n-gram reda order dvaju otvorenih tekstova
    (forward po p₁, p₂ = p₁ − d); kontekst strane prekinut gdje ta strana ima neupareni znak (simbol 29 = nepoznato)."""
    o = order; S = 29 ** (o - 1); N = len(pairs)
    t = np.array([a for a, _ in pairs]); s = np.array([b for _, b in pairs]); d = (C[t] - C[s]) % 29
    c1 = np.r_[False, t[1:] == t[:-1] + 1]; c2 = np.r_[False, s[1:] == s[:-1] + 1]
    if o == 1: return float(sum(_lse(LM[0][None, :] + LM[0][(np.arange(29) - dd) % 29][None, :], 1)[0] for dd in d) + N * np.log(29))
    dig = np.array([[(h // 29 ** (o - 2 - k)) % 29 for k in range(o - 1)] for h in range(S)])   # stupac o−2 = najnoviji
    al = np.full(S, -np.inf); run1 = run2 = 0; dh = []
    for n in range(N):
        run1 = run1 + 1 if (n > 0 and c1[n]) else 0; run2 = run2 + 1 if (n > 0 and c2[n]) else 0
        k1 = min(run1, o - 1, n); k2 = min(run2, o - 1, n)
        ctx1 = np.zeros(S, np.int64); ctx2 = np.zeros(S, np.int64)
        for q in range(o - 1):                                    # q = 0 najstariji … o−2 najnoviji
            back = o - 1 - q                                       # koliko koraka unatrag
            v1 = dig[:, q] if back <= k1 else np.full(S, 29)
            v2 = ((dig[:, q] - dh[-back]) % 29) if back <= k2 else np.full(S, 29)
            ctx1 = ctx1 * 30 + v1; ctx2 = ctx2 * 30 + v2
        M = LM[ctx1] + LM[ctx2][:, (np.arange(29) - d[n]) % 29]    # S × 29
        prev = np.zeros(S) if n == 0 else al
        X = (prev[:, None] + M).reshape(29, S // 29, 29) if o > 1 else None
        al = _lse(X, 0).reshape(S) if n > 0 else _lse((np.where(np.arange(S) == 0, 0, -np.inf)[:, None] + M).reshape(29, S // 29, 29), 0).reshape(S)
        dh.append(d[n])
    return float(_lse(al, 0) + N * np.log(29))

def _e90_walk(C, i0, j0, n1, LM2, W=40, r=0.0278):
    """LLR uz NEPOZNAT hod (bigram): HMM po t = i0 … i0+n1−1, stanje (δ, p₁ zadnjeg para ili 29). Prijelazi: normalno (δ), neupareni znak strane 2
    (δ+1, kontekst strane 2 nepoznat), neupareni t (δ−1, bez emisije). Početak δ = 0; s = j0 + (t − i0) + δ."""
    D = 2 * W + 1; NEG = -np.inf; al = np.full((D, 30), NEG); al[W, 29] = 0.0
    ln, ls = np.log(1 - 2 * r), np.log(r); x = np.arange(29); LN29 = np.log(29); Lc = len(C)
    dprev = np.zeros(D, np.int64)
    for t in range(i0, i0 + n1):
        sv = j0 + (t - i0) + np.arange(-W, W + 1); ok = (sv >= 0) & (sv < Lc) & (sv != t)
        dcur = np.where(ok, (C[t] - C[np.clip(sv, 0, Lc - 1)]) % 29, 0)
        new = np.full((D, 30), NEG)
        # normalno: iz (δ, h) u (δ, x); kontekst strane 2 = h − d_prev(δ)
        h = np.arange(30); h2 = np.where(h[None, :] < 29, (h[None, :] - dprev[:, None]) % 29, 29)          # D × 30
        e1 = LM2[h][None, :, :]                                                                             # 1 × 30 × 29
        e2 = LM2[h2][:, :, :]                                                                               # D × 30 × 29 (po kontekstu)
        e2 = np.take_along_axis(e2, np.broadcast_to(((x[None, None, :] - dcur[:, None, None]) % 29), e2.shape), 2)
        sc = al[:, :, None] + ln + e1 + e2 + LN29; nm = _lse(sc, 1)                                         # D × 29
        nm = np.where(ok[:, None], nm, NEG)
        # neupareni znak strane 2: iz (δ, h) u (δ+1, x), kontekst 2 nepoznat
        e2u = LM2[29][(x[None, :] - dcur[:, None]) % 29]                                                     # D × 29
        sc2 = _lse(al[:, :, None] + ls + e1, 1)                                                              # D × 29 (bez e2)
        sh = np.full((D, 29), NEG); sh[1:] = sc2[:-1]; sh = sh + e2u + LN29; sh = np.where(ok[:, None], sh, NEG)
        new[:, :29] = np.logaddexp(nm, sh)
        # neupareni t: iz (δ, h) u (δ−1, 29)
        st = _lse(al, 1) + ls; new[:-1, 29] = np.logaddexp(new[:-1, 29], st[1:])
        al = new; dprev = dcur
    return float(_lse(al.reshape(-1), 0))

_E90B = {}
def _e90_job(job):
    """(vrsta, sjeme knjige s ponavljanjem, indeks sadnje, sjeme nule, redovi) → [L, br. parova, n1, LLR red 1.., LLR hod bigram]."""
    kind, bs, pi, ns, orders = job
    if "LM" not in _E90B:
        eng = np.array([x for w in corpus_words(572154) for x in w], np.int64); _E90B["LM"] = {o: _lm_from(eng, o) for o in (1, 2, 3, 4)}
    LMs = _E90B["LM"]
    if bs not in _E90B: _E90B.clear() if len(_E90B) > 8 else None; _E90B.setdefault("LM", LMs); _E90B[bs] = _e90_book(bs, True)
    C, P_, used, pl = _E90B[bs]; a, b, L, i0, i1, j0, j1, pr = pl[pi]; n1 = i1 - i0
    if kind == "nula":
        C0 = _e90_book(ns, False)[0]; rng = np.random.default_rng(ns + 7)
        li, lj = i1 - i0, j1 - j0; ext = max(li, lj) + 60                      # nula: isti uzorak parova na nepreklapajućim mjestima knjige bez ponavljanja
        while True:
            i0n = int(rng.integers(0, E90_N - ext)); j0n = int(rng.integers(0, E90_N - ext))
            if abs(j0n - i0n) > ext: break
        pr = [(t - i0 + i0n, s - j0 + j0n) for t, s in pr]; C, i0, j0 = C0, i0n, j0n
    out = [L, len(pr), n1] + [_e90_true(C, pr, LMs[o], o) for o in orders] + [_e90_walk(C, i0, j0, n1, LMs[2])]
    return job, np.array(out, float)

def cmd_e90(a):
    """E90 (§141, C26 Faza 1): generator knjiga (reimplementacija opisa C26), reprodukcija kalibracije (strop i „pravi hod + pretraga 8,4·10⁷”),
    LLR po runi za zajednički n-gram dvaju tekstova (redovi 1–3, --full i 4) uz pravi hod i bigram uz nepoznat hod; predviđeni recall i potrebni L."""
    import time
    from scipy.stats import norm
    t0 = time.time(); nb = 120 if a.full else 20; orders = (1, 2, 3, 4) if a.full else (1, 2, 3)
    jobs = []
    for k in range(nb):
        pl = _e90_book(9000000 + k, True)[3]
        for pi in range(len(pl)):
            jobs.append(("sadnja", 9000000 + k, pi, 0, orders)); jobs.append(("nula", 9000000 + k, pi, 9500000 + 10 * k + pi, orders))
    print(f"(0) {nb} knjiga s ponavljanjem: {len(jobs) // 2} sadnji, isto toliko nula (iste geometrije u knjizi bez ponavljanja); redovi {orders} + hod (bigram) [{time.time() - t0:.0f} s]", flush=True)
    R = {}
    with _e51_pool(a.img) as pool:
        for j, r in _ck_imap(pool, jobs, "e90_full" if a.full else "e90", fn=_e90_job):
            R[j[:4]] = r
            if len(R) % 40 == 0: print(f"   … {len(R)}/{len(jobs)} [{time.time() - t0:.0f} s]", flush=True)
    S = np.array([R[j[:4]] for j in jobs if j[0] == "sadnja"]); Z = np.array([R[j[:4]] for j in jobs if j[0] == "nula"])
    names = [f"red {o}" + (" (razlika unigrama)" if o == 1 else "") + " — pravi hod" for o in orders] + ["red 2 — nepoznat hod"]
    band = lambda L: 0 if L < 300 else (1 if L < 600 else 2)
    zs = {"strop (1 test)": norm.isf(0.05), "pretraga 8,4·10⁷": norm.isf(0.05 / 8.4e7), "pretraga 8,4·10⁷ × 8 duljina": norm.isf(0.05 / (8.4e7 * 8))}
    print(f"\n(1) LLR po runi (sredina ± sd po runi = sd/√n) — sadnje naspram nula [{time.time() - t0:.0f} s]")
    for m, nm in enumerate(names):
        col = 3 + m; nn = S[:, 2] if m == len(names) - 1 else S[:, 1]; nz = Z[:, 2] if m == len(names) - 1 else Z[:, 1]
        m1, m0 = S[:, col].sum() / nn.sum(), Z[:, col].sum() / nz.sum()
        s1 = np.sqrt(((S[:, col] - m1 * nn) ** 2).sum() / nn.sum()); s0 = np.sqrt(((Z[:, col] - m0 * nz) ** 2).sum() / nz.sum())
        print(f"   {nm}: sadnja {m1:+.4f} (sd {s1:.3f}), nula {m0:+.4f} (sd {s0:.3f}), razlika {m1 - m0:.4f} nat/runa")
        for lab, z in zs.items():
            hit = S[:, col] > m0 * nn + z * s0 * np.sqrt(nn); rec = [hit[np.array([band(L) == b for L in S[:, 0]])].mean() for b in range(3)]
            big = hit[S[:, 0] >= 300].mean()
            nreq = ((z * s0 + norm.isf(0.2) * s1) / max(m1 - m0, 1e-9)) ** 2
            print(f"      {lab:28s}: recall 150–300 {rec[0]:.2f} | 300–600 {rec[1]:.2f} | 600–1000 {rec[2]:.2f} | L ≥ 300 {big:.2f}; potrebno za 0,8 ≈ {nreq:,.0f} parova")
    print("\n   Dukotahova kalibracija (red 1, pravi hod): strop 0,93 / 1,00 / 1,00 (L ≥ 300: 1,00); pravi hod + pretraga 0,00 / 0,21 / 0,58 (L ≥ 300: 0,42)")

# ---------------------------------------------------------------- E93: Runda 57 (Dukotah C33), riječno indeksirani retci pod b′
E93_DUK = os.environ.get("E93_DUK", "/home/user/dukotah/cicada3301")
_E93_AL = {"V": "U", "K": "C", "Z": "S", "Q": "C"}
_E93_LS = sorted(range(29), key=lambda i: -len(LAT[i]))
_E93 = {}

def _e93_w2r(w, letter=False):
    """Riječ → rune. Digrafno: pohlepno najdulji LAT (kao Dukotahov eng_to_idx, aliasi K,Q→C, V→U, Z→S); slovno (M3L): jedno slovo = jedna runa."""
    w = w.upper(); out = []; i = 0
    while i < len(w):
        ch = w[i]
        if not ch.isalpha(): i += 1; continue
        if not letter:
            for r in _E93_LS:
                if w.startswith(LAT[r], i): out.append(r); i += len(LAT[r]); break
            else:
                a = _E93_AL.get(ch)
                if a: out.append(LAT.index(a))
                i += 1
        else:
            a = _E93_AL.get(ch, ch)
            if a in LAT: out.append(LAT.index(a))
            i += 1
    return out

def _e93_lp1():
    """LP1 rječnik (726 riječi, kao round37 enciphers_u2_u3.py; Dukotahovi podaci, njegov kod se ne pokreće) i tablice vrijednosti."""
    if "lp1" in _E93: return _E93["lp1"]
    import json, hashlib
    pth = lambda *a: os.path.join(E93_DUK, "liber-primus", *a)
    fcl = pth("analysis", "round36", "O4-clue-coverage", "clues.json")
    cl = {c["id"]: c for c in json.load(open(fcl, encoding="utf-8"))}
    ids = sorted([k for k in cl if k.startswith("LP1-0.")], key=lambda s: [int(x) for x in s[4:].split(".")])
    toks = lambda text: [w.replace("'", "") for w in re.findall(r"[A-Z']+", text.upper()) if w.replace("'", "")]
    rr = lambda w: _e93_w2r(w.replace("ING", "NG"))
    SENTS = [toks(cl[i]["text"]) for i in ids]; W = [w for s in SENTS for w in s]; WR = [rr(w) for w in W]
    K0 = np.array([r for rs in WR for r in rs], np.int64)
    flin = pth("data", "keys", "armada18", "cicada_koans_and_lp_sections.txt")
    LINES = [toks(l) for l in open(flin, encoding="utf-8").read().split("\n") if toks(l)]
    vs = lambda rs, ch: sum(PRIMES[i] for i in rs) if ch == "prime" else sum(rs)
    SEQ = {}
    for ch in ("prime", "index"):
        word = [vs(r, ch) for r in WR]
        SEQ[ch] = {"word": word, "line": [sum(vs(rr(w), ch) for w in l) for l in LINES],
                   "sentence": [sum(vs(rr(w), ch) for w in s) for s in SENTS], "cumul": list(np.cumsum(word))}
    fm = pth("analysis", "round38", "C1-semantic-road", "lp1_meaning_index.json")
    fs = pth("analysis", "round39", "C1-sense-similarity", "lp1_sense_index.json")
    M = json.load(open(fm, encoding="utf-8")); S = json.load(open(fs, encoding="utf-8"))
    TAB = {}
    for res, nm in (("A", "WORDNET"), ("B", "FREQRANK")):
        for red in ("R29", "R28", "D29"): TAB[f"{nm}-{red}"] = [row[res][red] for row in M["rows"]]
    for v, red in (("D", "R29"), ("L", "R29"), ("L", "R28")): TAB[f"SENSE-{v}-{red}"] = [row[v][red] for row in S["rows"]]
    sha = {os.path.basename(f): hashlib.sha256(open(f, "rb").read()).hexdigest()[:16] for f in (fcl, flin, fm, fs)}
    chk = {"n_words": len(W), "K0": len(K0), "A_cov": M.get("A_covered"), "B_cov": M.get("B_covered"), "n_rows": (len(M["rows"]), len(S["rows"])),
           "1009": [sum(vs(rr(w), "prime") for w in s) for s in SENTS if " ".join(s) == "EXCEPT WHAT YOU KNOW TO BE TRUE"]}
    _E93["lp1"] = dict(W=W, WR=WR, K0=K0, SEQ=SEQ, VALp=SEQ["prime"]["word"], TAB=TAB, sha=sha, chk=chk)
    return _E93["lp1"]

# ---- dekoder: DP po poziciji otvorenog teksta i, stanje (riječ w, broj ponavljanja e); ključ na indeksu j = i + adv·e
def _e93_combos(adv, R=3, AW=3):
    """Prijelazi keyskip DP-a: (aw, r, a_0..a_r) — r preskočenih ključeva + završni; a_u = pomak riječi u-tog ključa lanca od prethodne riječi
    (a_0 ∈ {0, 1}, neopadajuće, korak ≤ adv jer neiskorišteni ključ između može nositi cijelu riječ, a_r = aw ≤ AW)."""
    out = []
    def rec(seq, r):
        if len(seq) == r + 1:
            if seq[-1] <= AW: out.append((seq[-1], r, tuple(seq)))
            return
        for st in range(adv + 1): rec(seq + [seq[-1] + st], r)
    for r in range(R + 1):
        for a0 in (0, 1): rec([a0], r)
    return sorted(set(out))

def _e93_sh(X, dw, de, fill):
    """Y[..., w, e] = X[..., w − dw, e − de] (izvan = fill)."""
    Y = np.full_like(X, fill)
    if dw < X.shape[-2] and de < X.shape[-1]: Y[..., dw:, de:] = X[..., :X.shape[-2] - dw, :X.shape[-1] - de]
    return Y

def _e93_dp(C, M, KV, sg, adv, LM, kind, logq=float(np.log(0.8075)), E=16, path=False):
    """C (L,) šifrat jedinice; M (W, J) bool dopušteni indeks riječi za indeks ključa j; kind 'dir': KV (B, W), p = C − KV;
    kind 'ks': KV (B, W, J), p = C − sg·KV, keyskip s korakom adv (ponavljanja r ≤ 3, trošenje ključa; svaki ključ lanca ima svoju riječ,
    _e93_combos), E stanja ponavljanja. → (B,) najbolji log-LM po runi [, put (L,) za B = 1]. Referentna numpy inačica (C: _e93_ks)."""
    C = np.asarray(C, np.int64); L = len(C); Wn = M.shape[0]; B = KV.shape[0]; NEG = -1e30
    if kind == "dir": E = 1
    CT0 = 29 * 900 + 29 * 30 + 29
    F = np.full((B, Wn, E), NEG); ctx = np.full((B, Wn, E), CT0, np.int64)
    sgv = np.asarray(sg, np.int64).reshape(B, 1, 1) if kind == "ks" else None
    combos = [(0, 0, (0,)), (1, 0, (1,))] if kind == "dir" else _e93_combos(adv)
    choice = [] if path else None
    ar = np.arange(E)
    for i in range(L):
        if kind == "dir":
            p = np.broadcast_to((C[i] - KV[:, :, None]) % 29, (B, Wn, E)); Mi = np.broadcast_to(M[:, i][None, :, None], (1, Wn, E))
        else:
            jj = np.minimum(i + adv * ar, KV.shape[2] - 1); Ki = KV[:, :, jj]; p = (C[i] - sgv * Ki) % 29; Mi = M[:, jj][None, :, :]
        best = np.full((B, Wn, E), NEG); bctx = np.full((B, Wn, E), CT0, np.int64); bch = np.zeros((B, Wn, E), np.int16) if path else None
        if i == 0:
            ok = Mi[:, :1, :1]; best[:, :1, :1] = np.where(ok, LM[CT0, p[:, :1, :1]], NEG); bctx[:, :1, :1] = (CT0 % 900) * 30 + p[:, :1, :1]
        else:
            for ic, (aw, r, seq) in enumerate(combos):
                if r > E - 1: continue
                Fp = _e93_sh(F, aw, r, NEG); Cp = _e93_sh(ctx, aw, r, CT0)
                ok = Mi.copy()
                for u in range(r):                                              # u-ti ključ lanca: riječ w − (aw − a_u), indeks e − (r − u)
                    dw, de = aw - seq[u], r - u
                    ok = ok & _e93_sh(Mi, dw, de, False) & ((p + sgv * _e93_sh(Ki, dw, de, 0)) % 29 == C[i - 1])
                cand = np.where(ok, Fp + LM[Cp, p] + r * logq, NEG)
                upd = cand > best
                best = np.where(upd, cand, best); bctx = np.where(upd, (Cp % 900) * 30 + p, bctx)
                if path: bch = np.where(upd, ic, bch)
        F, ctx = best, bctx
        if path: choice.append(bch[0].copy())
    fl = F.reshape(B, -1); sc = fl.max(1) / L
    if not path: return sc
    w, e = np.unravel_index(int(fl[0].argmax()), (Wn, E)); out = np.zeros(L, np.int64)
    for i in range(L - 1, -1, -1):
        if kind == "dir": out[i] = (C[i] - KV[0, w]) % 29
        else: out[i] = (C[i] - int(sgv[0, 0, 0]) * KV[0, w, min(i + adv * e, KV.shape[2] - 1)]) % 29
        aw, r, _ = combos[int(choice[i][w, e])]; w -= aw; e -= r
    return sc, out

# ---- geometrija: jedinica = glava stranice (C0 / CS / CE), blokovi = rečenice ('.'); duljine riječi unutar rečenice nepoznate (b′)
def _e93_stream():
    """Globalni tok LP2 (55 str.): rune, granice riječi (početak riječi), kraj rečenice, početci stranica."""
    if "st" in _E93: return _E93["st"]
    R, ws, se, pst = [], [], [], []; sep = True
    for s in segments()[:55]:
        pst.append(len(R))
        for x in s:
            if isinstance(x, int): R.append(x); ws.append(sep); se.append(False); sep = False
            elif x in "-&$§": sep = True
            elif x == ".":
                sep = True
                if se: se[-1] = True
    pst.append(len(R))
    _E93["st"] = (np.array(R, np.int64), np.array(ws, bool), np.array(se, bool), pst)
    return _E93["st"]

def _e93_unit(page, conv="C0", Lw=240):
    """→ (C, blokovi [(a, e, n, točno)], opis). C0 = početak stranice; CS = iza prvog razdjelnika na stranici; CE = početak riječi prelomljene s prethodne stranice."""
    R, ws, se, pst = _e93_stream(); a0 = pst[page]; end = pst[page + 1]
    if conv == "CS":
        while a0 < end and not ws[a0]: a0 += 1
    elif conv == "CE":
        while a0 > 0 and not ws[a0]: a0 -= 1
    e0 = min(a0 + Lw, end)
    return R[a0:e0].copy(), _e93_blocks(ws[a0:e0], se[a0:e0], e0 < end and not ws[e0] if e0 < len(ws) else False), (page, conv, a0, e0)

def _e93_blocks(ws, se, cut):
    """Blokovi iz tiskanih granica: (a, e, n tiskanih riječi, točno=rečenica završava '.' unutar jedinice)."""
    L = len(ws); out = []; a = 0; n = 0
    for i in range(L):
        if i == a or ws[i]: n += 1
        if se[i] or i == L - 1:
            out.append((a, i + 1, n, bool(se[i]))); a = i + 1; n = 0
    return out

def _e93_mask(blocks, Lw, Jx, slack=2):
    """b′: indeks riječi w dopušten za ključ j ako pripada bloku od j; završni nepotpun blok: n + slack riječi. → (M (W, Jx), W)."""
    rng = []; f = 0
    for k, (a, e, n, ex) in enumerate(blocks):
        cap = n if (ex or k < len(blocks) - 1) else n + slack
        rng.append((a, e, f, f + cap - 1)); f += n if (ex or k < len(blocks) - 1) else cap
    Wn = f; M = np.zeros((Wn, Jx), bool)
    for a, e, lo, hi in rng: M[lo:hi + 1, a:e] = True
    a, e, lo, hi = rng[-1]; M[lo:hi + 1, e:] = True
    return M, Wn

def _e93_mask_exact(lens, Jx):
    """(a): granice poznate (duljine u jedinicama indeksa ključa)."""
    Wn = len(lens); M = np.zeros((Wn, Jx), bool); a = 0
    for w, l in enumerate(lens): M[w, a:a + l] = True; a += l
    M[Wn - 1, a:] = True
    return M, Wn

# ---- otvoreni tekst sadnji: Gutenbergove knjige (E90), zadnjih 15 % svake knjige (LM se uči na prvih 85 %)
def _e93_books(letter):
    key = ("bk", letter)
    if key in _E93: return _E93[key]
    tr, te = [], []
    for nm in E90_KNJIGE:
        t = open(P("Dukotah_cicada3301", "liber-primus", "data", "keys", "armada19", nm + ".txt"), encoding="utf-8", errors="ignore").read()
        a = t.find("*** START"); b = t.find("*** END"); t = t[t.find("\n", a) + 1 if a >= 0 else 0: b if b > 0 else len(t)]
        cut = int(len(t) * 0.85)
        for part, dst in ((t[:cut], tr), (t[cut:], te)):
            for s in re.split(r"[.!?;:]+", part):
                ws = [r for r in (_e93_w2r(w, letter) for w in re.findall(r"[A-Za-z']+", s)) if r]
                if ws: dst.append(ws)
    _E93[key] = (tr, te); return _E93[key]

def _e93_lms():
    """(runski digrafni kvadrigram E51, slovni kvadrigram iz 85 % knjiga)."""
    if "lm" not in _E93:
        tr, _ = _e93_books(True)
        _E93["lm"] = (_e51_lm(4), _lm_from(np.array([x for s in tr for w in s for x in w], np.int64), 4))
    return _E93["lm"]

def _e93_plant(rng, letter, Lw=240, mid=False):
    """→ (P (Lw,), prave duljine riječi u jedinici [prvi ulomak = riječ 0], tiskani blokovi za b′)."""
    _, te = _e93_books(letter)
    while True:
        s0 = int(rng.integers(0, len(te) - 200)); sents = []; tot = 0; k = s0
        while tot < Lw + 20: sents.append(te[k]); tot += sum(len(w) for w in te[k]); k += 1
        first = sents[0]
        if not mid or len(first) >= 4: break
    lens_sent = [[len(w) for w in s] for s in sents]
    P_all = [x for s in sents for w in s for x in w]
    off = 0; first_n = len(first)
    if mid:                                                             # rez na tiskanoj granici izmiješane prve rečenice
        pr = list(rng.permutation(lens_sent[0])); c = int(rng.integers(1, len(pr) - 1)); off = int(sum(pr[:c])); first_n = len(pr) - c
    P = np.array(P_all[off:off + Lw], np.int64)
    # prave duljine od početka jedinice (ulomak prave riječi = riječ 0)
    tl = [l for s in lens_sent for l in s]; cum = np.cumsum([0] + tl); lens = []
    for k in range(len(tl)):
        a, b = max(cum[k], off), min(cum[k + 1], off + Lw)
        if b > a: lens.append(int(b - a))
    # tiskani blokovi (b′): rečenice; prvi blok = ostatak prve rečenice s tiskanim brojem riječi
    blocks = []; a = 0; ssum = np.cumsum([0] + [sum(l) for l in lens_sent])
    for k in range(len(sents)):
        A, Bk = max(ssum[k], off) - off, min(ssum[k + 1], off + Lw) - off
        if Bk <= A: continue
        n = first_n if k == 0 else len(sents[k]); ex = ssum[k + 1] <= off + Lw
        if not ex:                                                      # zadnja rečenica prerezana: tiskane riječi do reza
            pr = list(rng.permutation(lens_sent[k])); c = np.cumsum(pr); n = int((c < Bk - A).sum()) + 1
        blocks.append((int(A), int(Bk), int(n), bool(ex)))
    return P, lens, blocks

# ---- retci (prostori ključeva kao u Dukotahovim PREREG datotekama; ρ1) i tablice ključa za skup postavki
def _e93_cells():
    """→ popis ćelija: (redak, ime, vrsta 'dir'|'ks', adv, popis postavki, izvor vrijednosti)."""
    d = _e93_lp1(); out = []
    for ch in ("prime", "index"):
        for nm in ("word", "line", "sentence", "cumul"):
            for m in (29, 28):
                for adv in (1, 2):
                    out.append(("U2b", f"U2b-{ch}-{nm}-m{m}-ks{adv}", "ks", adv, [("U2b", o, sg) for o in range(8) for sg in (1, -1)], (ch, nm, m)))
    for Mo in (29, 28):
        for mode in ("A1", "A2"): out.append(("U3", f"U3-r1-M{Mo}-{mode}", "dir", 0, [(mode, s, sig) for s in range(29) for sig in (1, -1)], ("U3", Mo)))
        for adv in (1, 2): out.append(("U3", f"U3-r1-M{Mo}-A3-ks{adv}", "ks", adv, [("A3", s, sig, sg) for s in range(29) for sig in (1, -1) for sg in (1, -1)], ("U3", Mo)))
    for tn in d["TAB"]:
        row = tn.split("-")[0]
        for mode in ("A1", "A2"): out.append((row, f"{tn}-{mode}", "dir", 0, [(mode, s, sig) for s in range(29) for sig in (1, -1)], ("TAB", tn)))
        out.append((row, f"{tn}-A3-ks1", "ks", 1, [("A3", s, sig, sg) for s in range(726) for sig in (1, -1) for sg in (1, -1)], ("TAB", tn)))
    return out

def _e93_vals(src, perm=None):
    d = _e93_lp1()
    if src[0] == "U3": v = np.array(d["VALp"], np.int64) % src[1]
    elif src[0] == "TAB": v = np.array(d["TAB"][src[1]], np.int64)
    else: ch, nm, m = src; v = np.array(d["SEQ"][ch][nm], np.int64) % m
    return v if perm is None else v[perm % len(v)]

def _e93_kv(cell, sets, Wn, Jx, vals):
    """→ (KV, sg) za postavke sets (B). dir: KV (B, W) = σ·pomak; ks: KV (B, W, Jx) = K0[(off + j + J_w) mod |K0|]."""
    row, nm, kind, adv, _, src = cell; K0 = _e93_lp1()["K0"]; n = len(vals); w = np.arange(Wn); B = len(sets)
    if kind == "dir":
        KV = np.zeros((B, Wn), np.int64)
        for b, (mode, s, sig) in enumerate(sets):
            dd = vals[(s + w) % n]; sh = dd if mode == "A1" else np.cumsum(dd)
            KV[b] = (sig * sh) % 29
        return KV, None
    j = np.arange(Jx); KV = np.zeros((B, Wn, Jx), np.int64); sg = np.zeros(B, np.int64)
    for b, st in enumerate(sets):
        if st[0] == "U2b":
            _, o, sgb = st; J = np.cumsum(vals[w % n]); off = o
        else:
            _, s, sig, sgb = st; J = sig * np.cumsum(vals[(s + w) % n]); off = 0
        KV[b] = K0[(off + j[None, :] + J[:, None]) % len(K0)]; sg[b] = sgb
    return KV, sg

def _e93_enc(P, lens, kind, adv, KV, sg, rng, q=0.83):
    """Šifriranje na PRAVIM granicama (duljine lens u jedinicama indeksa ključa); keyskip kao Dukotahov enc_exact/enc_pair (q 0,83)."""
    wof = np.repeat(np.arange(len(lens)), lens); L = len(P)
    if kind == "dir": return (P + KV[wof[:L]]) % 29
    Jx = KV.shape[1]; wj = np.concatenate([wof, np.full(Jx, len(lens) - 1)])[:Jx]
    K = KV[wj, np.arange(Jx)]; out = []; jj = 0
    for x in P:
        c = (x + sg * K[jj]) % 29
        while out and c == out[-1] and rng.random() < q: jj += adv; c = (x + sg * K[jj]) % 29
        out.append(int(c)); jj += 1
    return np.array(out, np.int64)

_E93_C = r'''
// E93: isto kao _e93_dp (kind 'ks'). KV (B x Wn x Jx); M (Wn x Jx); prijelazi CW (aw), CR (r), CA (a_0..a_3); CH (L x Wn x E) izbor za put (B = 1) ili NULL.
#include <stdint.h>
#include <stdlib.h>
static inline int m29(long x){ x%=29; return x<0?(int)x+29:(int)x; }
void e93_ks(int L,int Wn,int E,int Jx,int B,const int64_t *C,const uint8_t *M,const int64_t *KV,const int64_t *SG,int adv,const float *LM,double logq,
            int NC,const int32_t *CW,const int32_t *CR,const int32_t *CA,double *out,int16_t *CH,int32_t *END){
  const double NEG=-1e30; const int CT0=29*900+29*30+29;
  double *F=malloc(8L*Wn*E),*G=malloc(8L*Wn*E); int32_t *X=malloc(4L*Wn*E),*Y=malloc(4L*Wn*E);
  for(int b=0;b<B;b++){ const int64_t *K=KV+(long)b*Wn*Jx; int sg=(int)SG[b];
    for(int s=0;s<Wn*E;s++){ F[s]=NEG; X[s]=CT0; }
    for(int i=0;i<L;i++){
      for(int w=0;w<Wn;w++) for(int e=0;e<E;e++){
        int j=i+adv*e; if(j>Jx-1) j=Jx-1; int p=m29(C[i]-(long)sg*K[(long)w*Jx+j]);
        double best=NEG; int bx=CT0, bc=0;
        if(M[(long)w*Jx+j]){
          if(i==0){ if(w==0&&e==0){ best=LM[CT0*29+p]; bx=(CT0%900)*30+p; } }
          else for(int c=0;c<NC;c++){ int aw=CW[c], r=CR[c]; if(r>E-1) continue; int wp=w-aw, ep=e-r; if(wp<0||ep<0) continue;
            double fp=F[wp*E+ep]; if(fp<=NEG) continue;
            int ok=1;
            for(int u=0;u<r&&ok;u++){ int wu=w-(aw-CA[c*4+u]), eu=e-(r-u); int ju=i+adv*eu; if(ju>Jx-1) ju=Jx-1;
              if(wu<0||!M[(long)wu*Jx+ju]||m29(p+(long)sg*K[(long)wu*Jx+ju])!=C[i-1]) ok=0; }
            if(!ok) continue;
            double v=fp+LM[(long)X[wp*E+ep]*29+p]+r*logq;
            if(v>best){ best=v; bx=(X[wp*E+ep]%900)*30+p; bc=c; } } }
        G[w*E+e]=best; Y[w*E+e]=bx; if(CH) CH[((long)i*Wn+w)*E+e]=(int16_t)bc; }
      double *f=F; F=G; G=f; int32_t *x=X; X=Y; Y=x; }
    double m=NEG; int ms=0; for(int s=0;s<Wn*E;s++) if(F[s]>m){ m=F[s]; ms=s; } out[b]=m/L; if(END) END[b]=ms; }
  free(F); free(G); free(X); free(Y); }
'''
def _e93_ks(C, M, KV, sg, adv, LM, E=16, logq=float(np.log(0.8075)), path=False):
    """C jezgra za _e93_dp(kind="ks") (isti prijelazi _e93_combos); path = put za B = 1; bez biblioteke numpy."""
    import ctypes
    if "lib" not in _E93: _E93["lib"] = _c_lib(_E93_C, "e93")
    lib = _E93["lib"]
    if lib is None: return _e93_dp(C, M, KV, sg, adv, LM, "ks", logq=logq, E=E, path=path)
    B, Wn, Jx = KV.shape; L = len(C); out = np.zeros(B); cb = _e93_combos(adv)
    CW = np.array([c[0] for c in cb], np.int32); CR = np.array([c[1] for c in cb], np.int32)
    CA = np.array([list(c[2]) + [0] * (4 - len(c[2])) for c in cb], np.int32).ravel()
    Cc = np.ascontiguousarray(C, np.int64); Mc = np.ascontiguousarray(M, np.uint8); Kc = np.ascontiguousarray(KV, np.int64)
    Sc = np.ascontiguousarray(sg, np.int64); LMc = np.ascontiguousarray(LM, np.float32)
    CH = np.zeros((L, Wn, E), np.int16) if path else None; END = np.zeros(B, np.int32)
    P_ = lambda a, t: a.ctypes.data_as(ctypes.POINTER(t))
    lib.e93_ks(L, Wn, E, Jx, B, P_(Cc, ctypes.c_int64), P_(Mc, ctypes.c_uint8), P_(Kc, ctypes.c_int64), P_(Sc, ctypes.c_int64), adv,
               P_(LMc, ctypes.c_float), ctypes.c_double(logq), len(cb), P_(CW, ctypes.c_int32), P_(CR, ctypes.c_int32), P_(CA, ctypes.c_int32),
               P_(out, ctypes.c_double), P_(CH, ctypes.c_int16) if path else None, P_(END, ctypes.c_int32))
    if not path: return out
    w, e = divmod(int(END[0]), E); pt = np.zeros(L, np.int64)
    for i in range(L - 1, -1, -1):
        pt[i] = (C[i] - int(sg[0]) * KV[0, w, min(i + adv * e, Jx - 1)]) % 29; aw, r, _ = cb[int(CH[i, w, e])]; w -= aw; e -= r
    return out, pt

E93_UNITS = ((0, "C0"), (1, "C0"), (1, "CS"), (1, "CE"), (2, "C0"), (2, "CS"), (2, "CE"))
def _e93_grp(cell):
    row, nm, kind, adv, _, _ = cell
    return (row, ("ks%d" % adv) if row == "U2b" else (nm.split("-")[-1] if kind == "dir" else "A3ks%d" % adv))

def _e93_score(C, M, KV, sg, adv, kind, path=False):
    """Statistika = max po dva LM-a (digrafni runski, slovni); s putem za B = 1 → (skor, put boljeg LM-a)."""
    LMs = _e93_lms()
    if path:
        r = [(_e93_ks(C, M, KV, sg, adv, LM, path=True) if kind == "ks" else _e93_dp(C, M, KV, sg, adv, LM, kind, path=True)) for LM in LMs]
        k = int(r[1][0][0] > r[0][0][0]); return r[k][0][0], r[k][1]
    f = (lambda LM: _e93_ks(C, M, KV, sg, adv, LM)) if kind == "ks" else (lambda LM: _e93_dp(C, M, KV, sg, adv, LM, kind))
    return np.maximum(f(LMs[0]), f(LMs[1]))

def _e93_batch(C, M, Wn, Jx, cell, sets, vals, bs=200):
    out = []
    for a in range(0, len(sets), bs):
        KV, sg = _e93_kv(cell, sets[a:a + bs], Wn, Jx, vals); out.append(_e93_score(C, M, KV, sg, cell[3], cell[2]))
    return np.concatenate(out)

def _e93_nulsets(cells, rng, n):
    """n slučajnih (ćelija, postavka, permutirane vrijednosti) iz skupine."""
    out = []
    for _ in range(n):
        c = cells[int(rng.integers(len(cells)))]; v = _e93_vals(c[5]); out.append((c, c[4][int(rng.integers(len(c[4])))], v[rng.permutation(len(v))]))
    return out

def _e93_nul(C, M, Wn, Jx, cells, rng, n):
    """Skorovi n nul-dekodiranja (slučajni rasporedi iste skupine) na šifratu C; grupirano po ćeliji radi skupnog izračuna."""
    out = []
    for c, st, v in _e93_nulsets(cells, rng, n):
        KV, sg = _e93_kv(c, [st], Wn, Jx, v); out.append((c, KV, sg))
    res = []
    for c0 in {id(c): c for c, _, _ in out}.values():
        grp = [(KV, sg) for c, KV, sg in out if c is c0]
        for a in range(0, len(grp), 200):
            g = grp[a:a + 200]; KV = np.concatenate([x[0] for x in g]); sg = None if g[0][1] is None else np.concatenate([x[1] for x in g])
            res.append(_e93_score(C, M, KV, sg, c0[3], c0[2]))
    return np.concatenate(res)

def _e93_gum(ns, m=20):
    """Gumbel iz blok-maksimuma (m = 20) → (loc, β) za jedno dekodiranje × m; max-stabilnost: loc_N = loc + β ln(N/m)."""
    from scipy.stats import gumbel_r
    bm = ns[:len(ns) // m * m].reshape(-1, m).max(1); loc, b = gumbel_r.fit(bm); return float(loc), float(b), m

def _e93_pN(x, g, N):
    from scipy.stats import gumbel_r
    loc, b, m = g; return float(gumbel_r.sf(x, loc + b * np.log(max(N, m) / m), b))

def _e93_job(job):
    """Poslovi: ('a', ćelija_i, seed) Faza 0; ('pl', ćelija_i, seed, k) sadnja b′;
    ('nul', skupina, unit_i, seed, n) nula na LP2; ('lp', ćelija_i, unit_i) stvarni sken."""
    cells = _e93_cells(); t = job[0]
    if t in ("a", "pl"):
        cell = cells[job[1]]; rng = np.random.default_rng(job[2]); row, nm, kind, adv, sets, src = cell; out = []
        for k in range(job[3] if t == "pl" else 2):
            letter = (k % 2 == 0); mid = (t == "pl" and k % 3 == 2)
            P_, lens, blocks = _e93_plant(rng, letter, 240, mid); Jx = 240 + adv * 16 + 8
            M, Wm = (_e93_mask_exact(lens, Jx) if t == "a" else _e93_mask(blocks, 240, Jx)); Wn = max(Wm, len(lens))
            Mp = np.zeros((Wn, Jx), bool); Mp[:Wm] = M
            st = sets[int(rng.integers(len(sets)))]; KV, sg = _e93_kv(cell, [st], Wn, Jx, _e93_vals(src))
            C = _e93_enc(P_, lens, kind, adv, KV[0], None if sg is None else int(sg[0]), rng)
            sc, pt = _e93_score(C, Mp, KV, sg, adv, kind, path=True)
            out.append((letter, mid, float(sc), float((pt == P_).mean())))
        return out
    if t == "nul":
        grp = job[1]; cs = [c for c in cells if _e93_grp(c) == grp]; rng = np.random.default_rng(job[3]); adv = cs[0][3]
        C, bl, _ = _e93_unit(*E93_UNITS[job[2]]); Jx = len(C) + adv * 16 + 8; M, Wn = _e93_mask(bl, len(C), Jx)
        return _e93_nul(C, M, Wn, Jx, cs, rng, job[4])
    if t == "lp":
        cell = cells[job[1]]; adv = cell[3]; C, bl, _ = _e93_unit(*E93_UNITS[job[2]]); Jx = len(C) + adv * 16 + 8; M, Wn = _e93_mask(bl, len(C), Jx)
        return _e93_batch(C, M, Wn, Jx, cell, cell[4], _e93_vals(cell[5]))

def _e93_w(job): return job, _e93_job(job)

def _e93_run(pool, jobs, name):
    """_ck_imap po redu poslova; rezultati kao np.array (redak sadnje = [slovno, sredina, skor, oporavak])."""
    res = {repr(j): np.asarray(v, float) for j, v in _ck_imap(pool, jobs, name, fn=_e93_w)}
    return [res[repr(j)] for j in jobs]

def _e93_path(ci_, ui, st):
    """Put (otvoreni tekst) najboljeg LP2 kandidata."""
    cell = _e93_cells()[ci_]; adv = cell[3]; C, bl, _ = _e93_unit(*E93_UNITS[ui]); Jx = len(C) + adv * 16 + 8; M, Wn = _e93_mask(bl, len(C), Jx)
    KV, sg = _e93_kv(cell, [st], Wn, Jx, _e93_vals(cell[5])); sc, pt = _e93_score(C, M, KV, sg, adv, cell[2], path=True)
    return sc, "".join(LAT[x] for x in pt)

def cmd_e93(a):
    """E93 — Runda 57 (Dukotah C33, plan §143): riječno indeksirani retci (U2b, U3 ρ1, WORDNET, FREQRANK, SENSE; R47-L2 = jedinice CS/CE)
    pod izmiješanim duljinama riječi unutar rečenice (b′), polu-Markovljev dekoder segmentacije + keyskip; samo engleski."""
    import multiprocessing as mp, time
    t0 = time.time(); full = a.full; d = _e93_lp1(); cells = _e93_cells()
    print("(0) podaci (Dukotahovi, sha256[:16]):", d["sha"]); print("    provjere:", d["chk"], "(očekivano 726 riječi, 1009, A 468, B 715)")
    grps = sorted({_e93_grp(c) for c in cells}); rows = sorted({c[0] for c in cells})
    Nrow = {r: sum(len(c[4]) for c in cells if c[0] == r) * len(E93_UNITS) for r in rows}
    Ngu = {g: sum(len(c[4]) for c in cells if _e93_grp(c) == g) for g in grps}
    print(f"    {len(cells)} ćelija, {len(grps)} skupina (redak × način), {len(E93_UNITS)} jedinica; dekodiranja po retku:", Nrow, "ukupno", sum(Nrow.values()))
    for u in E93_UNITS:
        C, bl, info = _e93_unit(*u); print("    jedinica", info, "blokovi (a, e, riječi, potpun):", bl)
    npl, nnul = (20, 4000) if full else (3, 400)
    nj = int(os.environ.get("JEZGRE", "2")); ck = "e93" + ("_full" if full else "")
    with mp.Pool(nj) as pool:
        # Faza 0
        r0 = _e93_run(pool, [("a", i, 930000 + i) for i in range(len(cells))], ck + "_a")
        bad = [(cells[i][1], [round(x[3], 3) for x in r]) for i, r in enumerate(r0) if min(x[3] for x in r) < 0.90]
        rec0 = [x[3] for r in r0 for x in r]
        print(f"(1) Faza 0, režim (a), granice poznate: {len(rec0)} sadnji, oporavak min {min(rec0):.3f} medijan {np.median(rec0):.3f}; ćelije ispod 0,90: {bad if bad else 'nijedna'} [{time.time()-t0:.0f} s]")
        okrow = {r for r in rows if not any(cells[i][0] == r and min(x[3] for x in r0[i]) < 0.90 for i in range(len(cells)))}
        # nula na LP2 po (skupina, jedinica) — isto pravilo odluke za kontrole i za stvarni sken
        uis = list(range(len(E93_UNITS))) if full else [0]; npair = len(grps) * len(E93_UNITS)
        nj_ = [("nul", g, ui, 933000 + 100 * k + ui, nnul) for k, g in enumerate(grps) for ui in uis]
        rnl = _e93_run(pool, nj_, ck + "_nul")
        GN = {(j[1], j[2]): _e93_gum(ns) for j, ns in zip(nj_, rnl)}
        from scipy.stats import gumbel_r
        thr = {g: max(float(gumbel_r.isf(0.01 / npair, GN[(g, ui)][0] + GN[(g, ui)][1] * np.log(Ngu[g] / GN[(g, ui)][2]), GN[(g, ui)][1])) for ui in uis) for g in grps}
        print(f"(2) nula na LP2: {nnul} slučajnih rasporeda po (skupina, jedinica) (permutirane tablice), Gumbel iz blok-maksimuma m = 20, max-stabilnost do N skupine; "
              f"prag odluke = p × {npair} < 0,01 (najstroži po jedinicama) [{time.time()-t0:.0f} s]")
        # kontrole b′
        rp = _e93_run(pool, [("pl", i, 931000 + i, npl) for i in range(len(cells))], ck + "_pl")
        print(f"(3) kontrole b′ ({npl} sadnji po ćeliji, 1/2 slovne, 1/3 od sredine rečenice; prepoznata = oporavak ≥ 0,80 i skor > prag skupine):")
        run = []
        for g in grps:
            for i in [i for i, c in enumerate(cells) if _e93_grp(c) == g]:
                r = rp[i]; okn = sum(1 for x in r if x[3] >= 0.80 and x[2] > thr[g]); sh = okn / len(r)
                dec = "pokreće se" if sh >= 0.80 else ("nije presudivo" if sh < 0.60 else "ispod Q1")
                if sh >= 0.80 and cells[i][0] in okrow: run.append(i)
                print(f"    {cells[i][1]:28s} prag {thr[g]:.3f}  prepoznato {okn}/{len(r)} = {sh:.2f}  oporavak med {np.median(r[:, 3]):.3f} min {r[:, 3].min():.3f}  skor med {np.median(r[:, 2]):.3f} → {dec}", flush=True)
        print(f"    ćelija za LP2: {len(run)}/{len(cells)} [{time.time()-t0:.0f} s]")
        if not full: run = [i for i in run if cells[i][2] == "dir"][:4] + [i for i in run if cells[i][2] == "ks"][:2]   # zadano: provjera tijeka
        lj = [("lp", i, ui) for i in run for ui in uis]
        rl = _e93_run(pool, lj, ck + "_lp")
    best = {}
    for (_, i, ui), sc in zip(lj, rl):
        g = _e93_grp(cells[i]); k = int(np.argmax(sc))
        if (g, ui) not in best or sc[k] > best[(g, ui)][0]: best[(g, ui)] = (float(sc[k]), i, k)
    ngu = npair; res = []
    for (g, ui), (x, i, k) in best.items():
        N = sum(len(cells[j][4]) for j in run if _e93_grp(cells[j]) == g); p = _e93_pN(x, GN[(g, ui)], N); res.append((p * ngu, g, ui, x, i, k, N))
    res.sort()
    ntot = sum(len(cells[i][4]) for i in run) * len(uis)
    print(f"(4) LP2 b′: {ntot} dekodiranja u {len(best)} parova (skupina × jedinica) od {ngu}; p × {ngu} (Bonferroni preko svih parova):")
    for pq, g, ui, x, i, k, N in res[:8]:
        print(f"    {g[0]:9s} {g[1]:6s} jedinica {E93_UNITS[ui]}  max {x:.3f}  (ćelija {cells[i][1]}, postavka {cells[i][4][k]}, N {N})  p × {ngu} = {min(pq, 1):.3g}")
    pq, g, ui, x, i, k, N = res[0]; sc, txt = _e93_path(i, ui, cells[i][4][k])
    print(f"    put najboljeg (LM {sc:.3f}): {txt[:120]}")
    print(f"    odluka: {'KANDIDAT (provjera puta)' if pq < 0.01 else 'nema kandidata (p × N ≥ 0,01)'} [{time.time()-t0:.0f} s]")


# ================================================================ E94 — Runda 57 Faza 2 (plan §145): G3 (cw/dw, A1/A2) i R14 (W1–W4) pod b′
# Pomak riječi ovisi o sadržaju PRETHODNE riječi (šifrirane ili dešifrirane) → DP po runi sa stanjem (riječ k, položaj u riječi b, pomak s).
E94_LB = 16                      # najveća duljina riječi (LP2 max 14)
E94_VMAX = E94_LB * 109          # najveći zbroj kanala riječi
_E94 = {}

def _e94_dp(C, tfC, M, g, mode, src, chv, sg, s0, LM, path=False):
    """Numpy referenca (jedno dekodiranje). C sirovi šifrat (zbroj cw), tfC šifrat za otvoreni tekst (Atbash ili ne): P = tfC − sg·s;
    M (Wn, ≥L) dopušten indeks riječi po poziciji; g (VMAX+1,) tablica pomaka; mode 'A1' s' = g[v], 'A2' s' = s + g[v];
    src 'cw' v = Σ chv[C] dovršene riječi, 'dw' v = Σ chv[P]. → skor po runi [, put]."""
    C = np.asarray(C, np.int64); tfC = np.asarray(tfC, np.int64); L = len(C); Wn = M.shape[0]; LB = E94_LB; NEG = -1e30
    CT0 = 29 * 900 + 29 * 30 + 29; chv = np.asarray(chv, np.int64); g = np.asarray(g, np.int64)
    S = np.arange(29); Pm = (tfC[:, None] - sg * S[None, :]) % 29                      # (L, 29) otvoreni tekst pod pomakom s
    CS = np.concatenate([[0], np.cumsum(chv[C])]); PS = np.vstack([np.zeros(29, np.int64), np.cumsum(chv[Pm], 0)])   # (L+1, 29)
    F = np.full((Wn, LB, 29), NEG); X = np.full((Wn, LB, 29), CT0, np.int64); BP = [] if path else None
    for i in range(L):
        G = np.full((Wn, LB, 29), NEG); Y = np.full((Wn, LB, 29), CT0, np.int64); bp = np.full((Wn, 29), -1, np.int64) if path else None
        p = Pm[i]
        if i == 0:
            if M[0, 0]: G[0, 0, s0] = LM[CT0, p[s0]]; Y[0, 0, s0] = (CT0 % 900) * 30 + p[s0]
        else:
            # nastavak riječi
            v = F[:, :-1, :] + LM[X[:, :-1, :], p[None, None, :]]
            G[:, 1:, :] = np.where(F[:, :-1, :] > NEG / 2, v, NEG); Y[:, 1:, :] = (X[:, :-1, :] % 900) * 30 + p[None, None, :]
            # nova riječ: iz (k−1, b', s') → (k, 0, s_new)
            for k in range(1, Wn):
                for bq in range(LB):
                    a = i - 1 - bq
                    if a < 0: continue
                    for sq in range(29):
                        f = F[k - 1, bq, sq]
                        if f <= NEG / 2: continue
                        vv = (CS[i] - CS[a]) if src == "cw" else (PS[i, sq] - PS[a, sq])
                        sn = int(g[vv]) % 29 if mode == "A1" else (sq + int(g[vv])) % 29
                        x = f + LM[X[k - 1, bq, sq], p[sn]]
                        if x > G[k, 0, sn]: G[k, 0, sn] = x; Y[k, 0, sn] = (X[k - 1, bq, sq] % 900) * 30 + p[sn]; (bp.__setitem__((k, sn), bq * 29 + sq) if path else None)
        G[~M[:, i]] = NEG
        F, X = G, Y
        if path: BP.append(bp)
    sc = F.max() / L
    if not path: return sc
    k, b, s = np.unravel_index(int(F.argmax()), F.shape); out = np.zeros(L, np.int64)
    for i in range(L - 1, -1, -1):
        out[i] = Pm[i, s]
        if b > 0: b -= 1
        elif i > 0: c = int(BP[i][k, s]); b, s = divmod(c, 29); k -= 1
    return sc, out

_E94_C = r'''
// E94: isto kao _e94_dp; B dekodiranja s vlastitom tablicom G (B x V), SG, S0. mode 1 = A1, 2 = A2; src 0 = cw, 1 = dw.
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
void e94_dp(int L,int Wn,int LB,int V,int B,const int64_t *C,const int64_t *TF,const uint8_t *M,int Jx,const int32_t *G,const int32_t *SG,const int32_t *S0,
            int mode,int src,const int32_t *CHV,const float *LM,double *out,int16_t *BP,int32_t *END){
  const double NEG=-1e30; const int CT0=29*900+29*30+29; long NS=(long)Wn*LB*29;
  double *F=malloc(8*NS),*H=malloc(8*NS); int32_t *X=malloc(4*NS),*Y=malloc(4*NS);
  int32_t *CS=malloc(4L*(L+1)), *PS=malloc(4L*(L+1)*29); int *P=malloc(sizeof(int)*L*29);
  for(int b=0;b<B;b++){ const int32_t *g=G+(long)b*V; int sg=SG[b], s0=S0[b];
    for(int i=0;i<L;i++) for(int s=0;s<29;s++){ long x=(TF[i]-(long)sg*s)%29; if(x<0)x+=29; P[i*29+s]=(int)x; }
    CS[0]=0; for(int i=0;i<L;i++) CS[i+1]=CS[i]+CHV[C[i]];
    for(int s=0;s<29;s++) PS[s]=0;
    for(int i=0;i<L;i++) for(int s=0;s<29;s++) PS[(i+1)*29+s]=PS[i*29+s]+CHV[P[i*29+s]];
    for(long z=0;z<NS;z++){ F[z]=NEG; X[z]=CT0; }
    for(int i=0;i<L;i++){
      const int *p=P+i*29;
      for(long z=0;z<NS;z++){ H[z]=NEG; Y[z]=CT0; }
      if(i==0){ if(M[0]){ H[s0]=LM[(long)CT0*29+p[s0]]; Y[s0]=(CT0%900)*30+p[s0]; } }
      else for(int k=0;k<Wn;k++){ if(!M[(long)k*Jx+i]) continue;
        double *Hk=H+(long)k*LB*29; int32_t *Yk=Y+(long)k*LB*29; const double *Fk=F+(long)k*LB*29; const int32_t *Xk=X+(long)k*LB*29;
        for(int bb=1;bb<LB;bb++) for(int s=0;s<29;s++){ double f=Fk[(bb-1)*29+s]; if(f<=NEG/2) continue; int xc=Xk[(bb-1)*29+s];
          Hk[bb*29+s]=f+LM[(long)xc*29+p[s]]; Yk[bb*29+s]=(xc%900)*30+p[s]; }
        if(k>0){ const double *Fq=F+(long)(k-1)*LB*29; const int32_t *Xq=X+(long)(k-1)*LB*29;
          for(int bq=0;bq<LB;bq++){ int a=i-1-bq; if(a<0) break;
            for(int sq=0;sq<29;sq++){ double f=Fq[bq*29+sq]; if(f<=NEG/2) continue;
              int v= src==0 ? CS[i]-CS[a] : PS[i*29+sq]-PS[a*29+sq]; if(v>=V) v=V-1;
              int sn= mode==1 ? g[v]%29 : (sq+g[v])%29; int xc=Xq[bq*29+sq];
              double x=f+LM[(long)xc*29+p[sn]];
              if(x>Hk[sn]){ Hk[sn]=x; Yk[sn]=(xc%900)*30+p[sn]; if(BP) BP[((long)i*Wn+k)*29+sn]=(int16_t)(bq*29+sq); } } } } }
      double *t=F; F=H; H=t; int32_t *u=X; X=Y; Y=u; }
    double m=NEG; long ms=0; for(long z=0;z<NS;z++) if(F[z]>m){ m=F[z]; ms=z; } out[b]=m/L; if(END) END[b]=(int32_t)ms; }
  free(F); free(H); free(X); free(Y); free(CS); free(PS); free(P); }
'''

def _e94_k(C, tfC, M, G, SG, S0, mode, src, chv, LM, path=False):
    """C jezgra (B dekodiranja); bez prevoditelja → numpy _e94_dp. → (B,) skor [, put za B = 1]."""
    import ctypes
    if "lib" not in _E94: _E94["lib"] = _c_lib(_E94_C, "e94")
    lib = _E94["lib"]; G = np.atleast_2d(np.asarray(G)); B = G.shape[0]
    if lib is None:
        r = [_e94_dp(C, tfC, M, G[b], mode, src, chv, int(SG[b]), int(S0[b]), LM, path=path) for b in range(B)]
        return (np.array([r[0][0]]), r[0][1]) if path else np.array(r)
    L = len(C); Wn, Jx = M.shape; V = G.shape[1]; out = np.zeros(B); END = np.zeros(B, np.int32)
    BP = np.full((L, Wn, 29), -1, np.int16) if path else None
    Cc = np.ascontiguousarray(C, np.int64); Tc = np.ascontiguousarray(tfC, np.int64); Mc = np.ascontiguousarray(M, np.uint8)
    Gc = np.ascontiguousarray(G, np.int32); SGc = np.ascontiguousarray(SG, np.int32); S0c = np.ascontiguousarray(S0, np.int32)
    CH = np.ascontiguousarray(chv, np.int32); LMc = np.ascontiguousarray(LM, np.float32)
    P_ = lambda a, t: a.ctypes.data_as(ctypes.POINTER(t))
    lib.e94_dp(L, Wn, E94_LB, V, B, P_(Cc, ctypes.c_int64), P_(Tc, ctypes.c_int64), P_(Mc, ctypes.c_uint8), Jx, P_(Gc, ctypes.c_int32),
               P_(SGc, ctypes.c_int32), P_(S0c, ctypes.c_int32), 1 if mode == "A1" else 2, 0 if src == "cw" else 1, P_(CH, ctypes.c_int32),
               P_(LMc, ctypes.c_float), P_(out, ctypes.c_double), P_(BP, ctypes.c_int16) if path else None, P_(END, ctypes.c_int32))
    if not path: return out
    k, rem = divmod(int(END[0]), E94_LB * 29); b, s = divmod(rem, 29); pt = np.zeros(L, np.int64); sg = int(SG[0])
    for i in range(L - 1, -1, -1):
        pt[i] = (int(tfC[i]) - sg * s) % 29
        if b > 0: b -= 1
        elif i > 0: c = int(BP[i, k, s]); b, s = divmod(c, 29); k -= 1
    return out, pt

# ---- retci: ćelija = (obitelj, ime, src, kanal, način, vrsta g, M) ; postavke: G3 σ ±; R14 (sign, atbash)
def _e94_phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0: m //= p
            r -= r // p
        p += 1
    if m > 1: r -= r // m
    return r

def _e94_cells():
    if "cells" in _E94: return _E94["cells"]
    out = []
    for src in ("cw", "dw"):
        for ch in ("prime", "index"):
            for M_ in (29, 28):
                for dk in ("self", "cb"):
                    for mode in ("A1", "A2"):
                        out.append(("G3", f"G3-{src}-{ch}-M{M_}-{dk}-{mode}", src, ch, mode, dk, M_))
    for W, src, mode, dk in (("W1", "cw", "A1", "self"), ("W2", "dw", "A1", "self"), ("W3", "cw", "A2", "self"), ("W4", "cw", "A1", "phi")):
        out.append(("R14", f"R14-{W}", src, "prime", mode, dk, 29))
    _E94["cells"] = out; return out

def _e94_sets(cell):
    """G3: (σ,) ; R14: (sign, atbash). P = tf(C) − sg·s → G3 sg = σ, R14 sg = −sign."""
    return [(1,), (-1,)] if cell[0] == "G3" else [(sg, at) for sg in (1, -1) for at in (0, 1)]

def _e94_g(cell, T=None):
    """Tablica pomaka g[v], v = 0 … VMAX; T (726,) = slučajna funkcija za nulu."""
    fam, nm, src, ch, mode, dk, M_ = cell; v = np.arange(E94_VMAX + 1)
    if T is not None: return (np.asarray(T)[v % 726] % M_).astype(np.int32)
    if dk == "self": return (v % M_).astype(np.int32)
    if dk == "cb": VALp = np.asarray(_e93_lp1()["VALp"]); return (VALp[v % len(VALp)] % M_).astype(np.int32)
    return np.array([_e94_phi(int(x)) % 29 if x > 0 else 0 for x in v], np.int32)

def _e94_chv(ch): return np.array(PRIMES if ch == "prime" else list(range(29)), np.int32)

def _e94_par(cell, st, g):
    """→ (sg, atbash, s0) za postavku. G3: s0 = g[0] (d_0 = dval(0)); R14: s0 = 0."""
    if cell[0] == "G3": return int(st[0]), 0, int(g[0]) % 29
    return -int(st[0]), int(st[1]), 0

def _e94_enc(P, lens, cell, st, g):
    """Šifriranje na PRAVIM granicama (inverz dekodera): tfC = P + sg·s; C = tf⁻¹(tfC)."""
    fam, nm, src, ch, mode, dk, M_ = cell; sg, at, s = _e94_par(cell, st, g); chv = _e94_chv(ch); out = []; u = 0
    for l in lens:
        if u >= len(P): break
        seg = P[u:u + l]; tf = (seg + sg * s) % 29; c = (28 - tf) if at else tf; out.extend(int(x) for x in c)
        v = int(chv[c].sum()) if src == "cw" else int(chv[seg].sum()); v = min(v, E94_VMAX)
        s = int(g[v]) % 29 if mode == "A1" else (s + int(g[v])) % 29; u += l
    return np.array(out, np.int64)

def _e94_score(C, M, cell, sts, gs, path=False):
    """Max po dva LM-a; sts postavke, gs tablice (po postavci). Grupirano po atbash (tfC)."""
    LMs = _e94_lms(); fam, nm, src, ch, mode, dk, M_ = cell; chv = _e94_chv(ch)
    pars = [_e94_par(cell, st, g) for st, g in zip(sts, gs)]
    if path:
        sg, at, s0 = pars[0]; tf = (28 - C) if at else C
        r = [_e94_k(C, tf, M, gs[0][None], [sg], [s0], mode, src, chv, LM, path=True) for LM in LMs]
        k = int(r[1][0][0] > r[0][0][0]); return r[k][0][0], r[k][1]
    out = np.full(len(sts), -1e30)
    for at in (0, 1):
        ix = [i for i, p in enumerate(pars) if p[1] == at]
        if not ix: continue
        tf = (28 - C) if at else C; G = np.stack([gs[i] for i in ix]); SG = [pars[i][0] for i in ix]; S0 = [pars[i][2] for i in ix]
        out[ix] = np.maximum(_e94_k(C, tf, M, G, SG, S0, mode, src, chv, LMs[0]), _e94_k(C, tf, M, G, SG, S0, mode, src, chv, LMs[1]))
    return out

def _e94_lms(): return _e93_lms()

# ---- jedinice: G3 = str. 0–5 (C0; CS/CE na 1, 2, 4, 5), prozor 240; R14 = svih 55 stranica, cijela stranica
E94_UNITS = ((0, "C0"), (1, "C0"), (1, "CS"), (1, "CE"), (2, "C0"), (2, "CS"), (2, "CE"), (3, "C0"),
             (4, "C0"), (4, "CS"), (4, "CE"), (5, "C0"), (5, "CS"), (5, "CE"))
def _e94_units(fam): return [(p, c, 240) for p, c in E94_UNITS] if fam == "G3" else [(p, "C0", 10 ** 6) for p in range(55)]
def _e94_grp(cell): return (cell[0], f"{cell[2]}-{cell[4]}") if cell[0] == "G3" else (cell[0], cell[1][4:])

def _e94_lpunit(fam, ui):
    C, bl, info = _e93_unit(*_e94_units(fam)[ui]); M, Wn = _e93_mask(bl, len(C), len(C)); return C, M, info

def _e94_plantjob(cell, rng, k, exact):
    """Sadnja k ćelije: G3 240 runa; R14 duljina stranice (3k mod 55). → (slovno, sredina, skor, oporavak)."""
    letter = (k % 2 == 0); mid = (not exact and k % 3 == 2)
    Lw = 240 if cell[0] == "G3" else len(_e93_unit((3 * k) % 55, "C0", 10 ** 6)[0])
    P_, lens, blocks = _e93_plant(rng, letter, Lw, mid)
    if max(lens) > E94_LB: return (letter, mid, float("nan"), float("nan"))
    sts = _e94_sets(cell); st = sts[int(rng.integers(len(sts)))]; g = _e94_g(cell)
    C = _e94_enc(P_, lens, cell, st, g); L = len(C)
    M, Wn = _e93_mask_exact(lens, L) if exact else _e93_mask(blocks, L, L)
    sc, pt = _e94_score(C, M, cell, [st], [g], path=True)
    return (letter, mid, float(sc), float((pt == P_[:L]).mean()))

def _e94_nul(C, M, cells, rng, n):
    """n nul-dekodiranja: slučajna ćelija skupine, slučajna postavka, slučajna funkcija T (726 vrijednosti u 0…M−1)."""
    draws = [(int(rng.integers(len(cells))), None, None) for _ in range(n)]
    draws = [(ci, _e94_sets(cells[ci])[int(rng.integers(len(_e94_sets(cells[ci]))))], rng.integers(0, cells[ci][6], 726)) for ci, _, _ in draws]
    out = np.zeros(n)
    for ci in sorted({d[0] for d in draws}):
        ix = [i for i, d in enumerate(draws) if d[0] == ci]
        for a in range(0, len(ix), 200):
            jj = ix[a:a + 200]; out[jj] = _e94_score(C, M, cells[ci], [draws[i][1] for i in jj], [_e94_g(cells[ci], draws[i][2]) for i in jj])
    return out

def _e94_job(job):
    """('a', ćelija, seed) Faza 0; ('pl', ćelija, seed, n) sadnje b′; ('nul', obitelj, skupina, jedinica, seed, n); ('lp', ćelija, jedinica)."""
    cells = _e94_cells(); t = job[0]
    if t in ("a", "pl"):
        cell = cells[job[1]]; rng = np.random.default_rng(job[2])
        return [_e94_plantjob(cell, rng, k, t == "a") for k in range(job[3] if t == "pl" else 4)]
    if t == "nul":
        fam, grp, ui = job[1], job[2], job[3]; cs = [c for c in cells if _e94_grp(c) == (fam, grp)]
        C, M, _ = _e94_lpunit(fam, ui); return _e94_nul(C, M, cs, np.random.default_rng(job[4]), job[5])
    if t == "lp":
        cell = cells[job[1]]; C, M, _ = _e94_lpunit(cell[0], job[2]); sts = _e94_sets(cell); g = _e94_g(cell)
        return _e94_score(C, M, cell, sts, [g] * len(sts))

def _e94_w(job): return job, _e94_job(job)

def _e94_run(pool, jobs, name):
    res = {repr(j): np.asarray(v, float) for j, v in _ck_imap(pool, jobs, name, fn=_e94_w)}
    return [res[repr(j)] for j in jobs]

def _e94_path(ci_, ui, st):
    cell = _e94_cells()[ci_]; C, M, _ = _e94_lpunit(cell[0], ui); sc, pt = _e94_score(C, M, cell, [st], [_e94_g(cell)], path=True)
    return sc, "".join(LAT[x] for x in pt)

def cmd_e94(a):
    """E94 — Runda 57 Faza 2 (plan §145): G3 cw/dw A1/A2 (str. 0–5, R47 CS/CE) i R14 W1–W4 (55 str.) pod b′; DP (riječ, položaj, pomak); samo engleski."""
    import multiprocessing as mp, time
    from scipy.stats import gumbel_r
    t0 = time.time(); full = a.full; cells = _e94_cells(); fams = ("G3", "R14")
    grps = sorted({_e94_grp(c) for c in cells}); U = {f: len(_e94_units(f)) for f in fams}
    Ng = {g: sum(len(_e94_sets(c)) for c in cells if _e94_grp(c) == g) for g in grps}
    npair = sum(U[g[0]] for g in grps)
    print(f"(0) {len(cells)} ćelija, skupine (N po jedinici): {Ng}; jedinica G3 {U['G3']}, R14 {U['R14']}; parova {npair}; VALp provjera:", _e93_lp1()["chk"]["n_words"])
    npl = 20 if full else 3; nn = {"G3": 4000, "R14": 2000} if full else {"G3": 400, "R14": 200}; ch = 1000 if full else 200
    nj = int(os.environ.get("JEZGRE", "2")); ck = "e94" + ("_full" if full else "")
    with mp.Pool(nj) as pool:
        r0 = _e94_run(pool, [("a", i, 940000 + i) for i in range(len(cells))], ck + "_a")
        rec0 = [x[3] for r in r0 for x in r if x[3] == x[3]]; bad = [cells[i][1] for i, r in enumerate(r0) if np.nanmin(r[:, 3]) < 0.90]
        print(f"(1) Faza 0, režim (a): {len(rec0)} sadnji, oporavak min {min(rec0):.3f} medijan {np.median(rec0):.3f}; ispod 0,90: {bad if bad else 'nijedna'} [{time.time()-t0:.0f} s]", flush=True)
        uis = {f: (list(range(U[f])) if full else [0]) for f in fams}
        nj_ = [("nul", g[0], g[1], ui, 943000 + 1000 * k + 10 * ui + q, ch) for k, g in enumerate(grps) for ui in uis[g[0]] for q in range(nn[g[0]] // ch)]
        rnl = _e94_run(pool, nj_, ck + "_nul"); NS = {}
        for j, ns in zip(nj_, rnl): NS.setdefault((j[1], j[2], j[3]), []).append(ns)
        mm = {"G3": 20, "R14": 20 if nn["R14"] >= 2000 else 10}
        GN = {k: _e93_gum(np.concatenate(v), mm[k[0]]) for k, v in NS.items()}
        thr = {}
        for (f, gname, ui), gm in GN.items(): thr[(f, gname, ui)] = float(gumbel_r.isf(0.01 / npair, gm[0] + gm[1] * np.log(max(Ng[(f, gname)], gm[2]) / gm[2]), gm[1]))
        thrG = {g: max(thr[(g[0], g[1], ui)] for ui in uis[g[0]]) for g in grps if g[0] == "G3"}
        print(f"(2) nula na LP2: G3 {nn['G3']} / R14 {nn['R14']} slučajnih funkcija g po (skupina, jedinica); Gumbel iz blok-maksimuma; prag = p × {npair} < 0,01 [{time.time()-t0:.0f} s]", flush=True)
        rp = _e94_run(pool, [("pl", i, 941000 + i, npl) for i in range(len(cells))], ck + "_pl")
        print(f"(3) kontrole b′ ({npl} sadnji po ćeliji; prepoznata = oporavak ≥ 0,80 i skor > prag; G3 najstroža jedinica, R14 prag stranice 3k mod 55):")
        run = []
        for i, c in enumerate(cells):
            r = rp[i]; g = _e94_grp(c); ok = []
            for k, x in enumerate(r):
                if x[3] != x[3]: ok.append(False); continue
                t_ = thrG[g] if c[0] == "G3" else thr.get((g[0], g[1], (3 * k) % 55), thr.get((g[0], g[1], 0)))
                ok.append(x[3] >= 0.80 and x[2] > t_)
            sh = sum(ok) / len(r); dec = "pokreće se" if sh >= 0.80 else ("nije presudivo" if sh < 0.60 else "ispod Q1")
            if sh >= 0.80 and c[1] not in bad: run.append(i)
            tt = f"{thrG[g]:.3f}" if c[0] == "G3" else "po str."
            print(f"    {c[1]:28s} prag {tt}  prepoznato {sum(ok)}/{len(r)} = {sh:.2f}  oporavak med {np.nanmedian(r[:, 3]):.3f} min {np.nanmin(r[:, 3]):.3f}  skor med {np.nanmedian(r[:, 2]):.3f} → {dec}", flush=True)
        print(f"    ćelija za LP2: {len(run)}/{len(cells)} [{time.time()-t0:.0f} s]")
        lj = [("lp", i, ui) for i in run for ui in uis[cells[i][0]]]
        rl = _e94_run(pool, lj, ck + "_lp")
    best = {}
    for (_, i, ui), sc in zip(lj, rl):
        g = _e94_grp(cells[i]); k = int(np.argmax(sc))
        if (g, ui) not in best or sc[k] > best[(g, ui)][0]: best[(g, ui)] = (float(sc[k]), i, k)
    res = []
    for (g, ui), (x, i, k) in best.items(): res.append((_e93_pN(x, GN[(g[0], g[1], ui)], Ng[g]) * npair, g, ui, x, i, k))
    res.sort(key=lambda r: r[0])
    print(f"(4) LP2 b′: {len(lj)} poslova, {len(best)} parova od {npair}; p × {npair}:")
    for pq, g, ui, x, i, k in res[:8]:
        print(f"    {g[0]:4s} {g[1]:10s} jedinica {_e94_units(g[0])[ui][:2]}  max {x:.3f}  (ćelija {cells[i][1]}, postavka {_e94_sets(cells[i])[k]})  p × {npair} = {min(pq, 1):.3g}")
    if res:
        pq, g, ui, x, i, k = res[0]; sc, txt = _e94_path(i, ui, _e94_sets(cells[i])[k])
        print(f"    put najboljeg (LM {sc:.3f}): {txt[:120]}")
        print(f"    odluka: {'KANDIDAT (provjera puta)' if pq < 0.01 else 'nema kandidata (p × N ≥ 0,01)'} [{time.time()-t0:.0f} s]")


# ================================================================ E95 — Runda 57 Faza 3 (plan §143): R44 7-gram pod b′
def _e95_sent(i):
    """Rečenica (globalno, granica '.') koja sadrži runu i → (a, e, tiskane duljine riječi)."""
    R, ws, se, pst = _e93_stream(); a = i
    while a > 0 and not se[a - 1]: a -= 1
    e = i
    while e < len(R) - 1 and not se[e]: e += 1
    st = list(np.flatnonzero(ws[a:e + 1])) + [e + 1 - a]
    if st[0] != 0: st = [0] + st                                   # rečenica počinje usred riječi (prijelom) — prvi ulomak kao riječ
    return a, e + 1, np.diff(st)

def _e95_prob(site, n7, lens, a, R_=10 ** 6, seed=95):
    """P(tiskani uzorak granica na runama site … site+n7−1 jednak opaženom | duljine izmiješane unutar rečenice) Monte Carlo + točno brojanje."""
    R, ws, se, pst = _e93_stream(); obs = ws[site:site + n7].astype(int); rng = np.random.default_rng(seed)
    hit = 0; B = 20000; pats = {}
    for _ in range(R_ // B):
        P = np.argsort(rng.random((B, len(lens))), 1); L = np.asarray(lens)[P]; S = np.cumsum(L, 1) - L     # početci riječi
        st = np.zeros((B, int(lens.sum()) + 1), bool); np.put_along_axis(st, S, True, 1)
        w = st[:, site - a: site - a + n7]; ok = (w == obs[None, :]).all(1); hit += int(ok.sum())
        code = (w.astype(np.int64) << np.arange(n7)[None, :]).sum(1)
        for k, v in zip(*np.unique(code, return_counts=True)): kk = "".join(str((int(k) >> t) & 1) for t in range(n7)); pats[kk] = pats.get(kk, 0) + int(v)
    return hit / R_, "".join(map(str, obs)), {k: v / R_ for k, v in pats.items()}

def cmd_e95(a):
    """E95 — Runda 57 Faza 3 (plan §143): R44 7-gram DJUBEIAE (str. 27:28 i 54:70) — vjerojatnost istog tiskanog uzorka razmaka pod b′."""
    R, ws, se, pst = _e93_stream(); g = [23, 11, 1, 17, 18, 10, 25]
    h7 = [i for i in range(len(R) - 6) if list(R[i:i + 7]) == g]; h6 = [i for i in range(len(R) - 5) if list(R[i:i + 6]) == g[:6]]
    print(f"(0) 7-gram u LP2 (55 str., {len(R)} runa): {h7}; 6-gram: {h6} (drugo mjesto: 7. runa = str. 55 poz. 0, izvan toka)")
    out = {}
    for site in h6:
        a_, e_, lens = _e95_sent(site); n7 = min(7, e_ - site)
        p, obs, pats = _e95_prob(site, n7, lens, a_)
        if n7 < 7: pats = {k + "1": v for k, v in pats.items()}                                   # 7. runa = početak nove rečenice (str. 55)
        out[site] = (p, obs, n7, pats); top = [(k, round(v, 4)) for k, v in sorted(pats.items(), key=lambda kv: -kv[1])[:4]]
        print(f"    mjesto {site} (str. {int(np.searchsorted(pst, site, side='right')) - 1}): rečenica [{a_}, {e_}) {len(lens)} riječi, duljine {[int(x) for x in lens]}; "
              f"opaženi uzorak {obs} ({n7} runa{'; zatim kraj rečenice i stranice' if n7 < 7 else ''}); P(isti | b′) = {p:.4g}; najčešći uzorci {top}")
    pA = out[h6[0]][0]; pB = out[h6[1]][0]; QA = out[h6[0]][3]; QB = out[h6[1]][3]; peq = sum(v * QB.get(k, 0.0) for k, v in QA.items())
    print(f"(1) P(oba mjesta pokazuju opaženi uzorak | b′, neovisna miješanja) = {pA:.4g} × {pB:.4g} = {pA * pB:.3g}")
    print(f"(2) P(dva neovisno izmiješana uzorka su jednaka, bilo koji uzorak | b′) = {peq:.4g}; uz čitanje „isti otvoreni tekst, razmaci u redu” jednakost je sigurna "
          f"→ omjer vjerodostojnosti ≈ {1 / max(peq, 1e-12):.3g} : 1 u korist tiskanih razmaka (jedno opažanje, uvjetovano čitanjem „isti otvoreni tekst”; 1/P(oba = opaženi) = {1 / max(pA * pB, 1e-12):.3g} precjenjuje)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["all", "data", "known", "stats", "e8", "e9", "e10", "e11", "e12", "e13", "e14", "e15", "e17", "e18", "e19", "e20", "e16", "e21", "e22", "e23", "e23b", "e24", "e25", "e26", "retry", "e27", "e28", "e29", "e30", "e31", "e32", "e33", "e34", "e35", "e36", "e37", "e38", "img", "e40", "e41", "e42", "e43", "e44", "e45", "e46", "e47", "e48", "e49", "e50", "e51", "e52", "e53", "e54", "e55", "e56", "e57", "e58", "e59", "e60", "e61", "e62", "e63", "e64", "e65", "e66", "e67", "e68", "e69", "e70", "e71", "e72", "e73", "e74", "e75", "e76", "e77", "e78", "e79", "e80", "e81", "e82", "e83", "e84", "e85", "e86", "e87", "pregled", "e88", "e89", "e90", "e93", "e94", "e95"])
    ap.add_argument("--ext", default="ext"); ap.add_argument("--reps", type=int, default=1000); ap.add_argument("--full", action="store_true"); ap.add_argument("--img", default=None)
    a = ap.parse_args(); EXT = a.ext
    for name in (["data", "known", "stats", "e8", "e9", "e10", "e11", "e12", "e13", "e14", "e15", "e17", "e18", "e19", "e20", "e16", "e21", "e22", "e23", "e23b", "e24", "e25", "e26", "retry", "e27", "e28", "e29", "e30", "e31", "e32", "e33", "e34", "e35", "e36", "e37", "e38", "img", "e40", "e41", "e42", "e43", "e44", "e45", "e46", "e47", "e48", "e49", "e50", "e51", "e52", "e53", "e54", "e55", "e56", "e57", "e58", "e59", "e60", "e61", "e62", "e63", "e64", "e65", "e66", "e67", "e68", "e69", "e70", "e71", "e72", "e73", "e74", "e75", "e76", "e77", "e78", "e79", "e80", "e81", "e82", "e83", "e84", "e85", "e86", "e87", "pregled", "e88", "e89", "e90", "e93", "e94", "e95"] if a.cmd == "all" else [a.cmd]):
        print(f"\n===== {name} ====="); globals()["cmd_" + name](a)
