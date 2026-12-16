# Izvještaj (agent 2): realni generatori ključa i postupci šifriranja naspram otiska LP2

Datum: 2026-12-09. Projekt nije mijenjan; sav kod i izlazi su u `<radni direktorij>/agent2/`.
Kod: `simlib.py` (okvir, statistike), `run_models.py` (32 modela × 500 replika → `out_500.txt`, `res_500_all.json`), `lagspec.py` (family-wise kalibracija, analitičke granice; 2.000 replika), `lag5lp.py`, `lag3bound.py`, `shiftscan.py` (1.000 replika), `sessions_grid.py` (15 konfiguracija × 200).

## 1. Metoda

- **Otvoreni tekst:** engleske runske riječi iz `baseline-rune-words.txt`, **točno istih duljina i redoslijeda kao 2.928 riječi LP2** i raspoređene u 55 stranica LP2 (12.956 runa). Za svaku duljinu riječi uzimaju se uzastopne riječi korpusa od nasumičnog početka (kao E14). Ograničenje: nema konteksta preko granica riječi. To ne utječe na modele s uniformnim ključem, jer u njima otvoreni tekst ne ulazi u statistike.
- **Šifra:** C = P + K mod 29 s pravilom protiv dvojki. Osnovno je pravilo collision-retry koje troši ključ (q = 0,8075, kao `_encrypt_retry`). Kolizija se provjerava prema prethodnoj vidljivoj runi, kroz cijeli tok.
- **Statistike** (iste definicije kao `stats`, `e33`, `e38`; vrijednosti za LP2 reproducirane u ovoj sesiji):

| oznaka | statistika | LP2 |
|---|---|---|
| dbl | dvojke unutar stranica | **86** |
| uni | χ² učestalosti runa | **26,36** |
| d1 | Δ₁ χ² | **41,38** |
| d2 | Δ₂ χ² | **19,97** |
| w5 | lag 5 unutar riječi | **0,0492** |
| x5 | lag 5 preko granica riječi | **0,0340** |
| S_k | oblik razlika na lagu k (T iz `_shape_setup`, unutar stranica) | **S3 = −2,06·10⁻⁴** |
| Sw3 | isti oblik, samo unutar riječi | **−3,21·10⁻⁴** |
| T7 | Pearson r₁ razmaka dvojki | **0,380** |
| T7s | Spearmanova verzija T7 | **0,268** |
| pgchi | heterogenost dvojki po stranicama (χ², 55 stranica) | **58,5** |

  Sve vrijednosti LP2 odgovaraju §3, §9, §16 i §42.
- **z** = (LP2 − sredina modela) / sd modela uz 500 replika po modelu. Empirijski p je jednostran, a najmanji mogući p je 1/501 ≈ 0,002.
- **Pozitivne kontrole:** (a) model bez pravila daje 445 ± 21 dvojki (z = −17), dakle instrument vidi pravilo; (b) ključ jednak otvorenom tekstu (`ptautokey`) daje uni z = −10, što odgovara §42; (c) per-word isti ključ daje uni z = −3,8 i Δ₁ z = −3,6; (d) hipotetski mehanizam `copy5` (kod kolizije upiši C[i−5]) dostiže w5 i prelazi ga (z = −2,1), dakle instrument vidi i lag-5 mehanizam.
- **Nula:** osnovni model (uniformni ključ + retry).

## 2. Rezultati: z LP2 naspram modela (500 replika)

| model | dbl | uni | d1 | d2 | w5 | S1 | S3 | Sw3 | T7 | T7s | pgchi | ocjena |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| uniformni ključ (rejection / os.urandom s odbacivanjem / gpg / openssl / AES-CTR) + retry | −0,3 | 0,0 | +2,1 | −1,1 | **+3,7** | +0,5 | **−3,1** | −2,9 | **+3,8** | +2,5 | +0,4 | najbolji osnovni model; ne objašnjava w5, S3 ni T7 |
| bez pravila | **−17,2** | −0,2 | +1,8 | −1,1 | +3,8 | +0,3 | −3,4 | −3,2 | +8,2 | +5,7 | +0,6 | ODBAČENO (§3, §15) |
| retry q = 1 (deterministički softver) | 0 dvojki | 0,0 | +1,8 | −1,1 | +3,3 | +0,4 | −3,3 | −2,9 | – | – | – | ODBAČENO (0 dvojki, §15c) |
| redraw q = 0,81 | −0,2 | 0,0 | +2,0 | −1,1 | +3,6 | +0,4 | −3,2 | −3,0 | +3,9 | +2,7 | +0,4 | spojivo kao uniformni (§12b) |
| retry koji gleda 2 / 3 unatrag | −0,5 / −0,8 | 0,2 / 0,5 | +2,0 / +2,1 | **−17,1 / −17,3** | +3,7 / +3,3 | +0,4 | −3,3 / −2,7 | | +3,9 | +2,5 / +2,7 | +0,5 | **ODBAČENO** (w2 = 0,7 % prema LP2 3,5 %; z ≈ +29) |
| retry samo unutar riječi | −1,4 | 0,0 | +1,8 | −1,1 | +3,6 | +0,3 | −3,1 | −2,9 | +3,9 | +2,7 | +0,5 | ODBAČENO: model daje 0 dvojki unutar riječi, LP2 ima 60/9.640 (§14) |
| Python `random.randrange(29)` (MT19937) | −0,2 | +0,1 | +2,0 | −1,1 | +3,6 | +0,4 | −3,4 | −3,4 | +3,6 | +2,6 | +0,5 | statistički identičan uniformnom (sjemenke: §34) |
| Python 2.7 `int(random()*29)` | −0,2 | 0,0 | +2,2 | −1,1 | +3,8 | +0,4 | −3,2 | −3,1 | +3,8 | +2,5 | +0,4 | identičan uniformnom |
| bajt mod 29 (`os.urandom % 29`) | −0,3 | −0,1 | +1,8 | −1,1 | +3,7 | +0,4 | −3,2 | −3,1 | +3,6 | +2,6 | +0,5 | spojivo (kao §42) |
| 2d6 → (6a + b) mod 29 | −0,3 | **−2,3** (p ≤ 0,002) | +2,1 | −1,1 | +3,5 | +0,2 | −3,2 | −3,1 | +3,9 | +2,7 | +0,5 | ODBAČENO u testiranom modelu (unigram) |
| 2d10 (00–99) mod 29 | −0,2 | −0,3 | +2,1 | −1,2 | +3,7 | +0,4 | −3,3 | −3,1 | +3,9 | +2,7 | +0,5 | spojivo |
| base64 indeks mod 29 | −0,2 | −1,0 | +1,9 | −1,1 | +3,4 | +0,3 | −3,1 | −3,0 | +3,8 | +2,7 | +0,4 | spojivo (unigram slab test) |
| špil od 29 / 58 karata bez vraćanja | 0,0 / −0,1 | 0,0 / +0,1 | +1,6 / +1,9 | −1,1 | +3,9 / +3,8 | **+1,6** / +1,0 | −2,5 / −2,9 | −2,7 / −3,0 | +3,8 | +2,6 / +2,4 | +0,5 | ne objašnjava S3; kvari S1 |
| 52 karte mod 29 | −0,2 | −1,3 | +1,9 | −1,2 | +3,9 | +1,0 | −2,8 | −3,0 | +3,5 | +2,5 | +0,4 | slabo spojivo |
| „ljudski” ključ: izbjegava zadnju 1 / zadnje 3 vrijednosti | 0,0 | 0,0 / +0,1 | +1,9 / +1,6 | −1,1 | +3,5 / +3,6 | **+1,6 / +1,7** | −3,1 / −2,6 | −3,1 / −2,7 | +3,7 | +2,5 / +2,6 | +0,4 | ne objašnjava S3; kvari S1 |
| „ljudski” ključ s 10 % koraka ±1 | −0,2 | 0,0 | **+1,0** | −1,0 | +3,6 | +0,3 | −3,1 | −3,0 | +3,7 | +2,5 | +0,6 | podiže Δ₁, ali obrazac ne odgovara (corr 0,13) |
| RC4 bajt mod 29 / odbacivanje / reset po stranici / po riječi | −0,2 … −0,3 | −0,1 … +0,0 | +1,8 … +2,0 | −1,1 | +3,7 … +3,9 | +0,3 … +0,5 | −3,2 … −3,5 | −3,1 … −3,3 | +3,5 … +4,0 | +2,4 … +2,7 | +0,4 | identičan uniformnom; pristranosti RC4 nevidljive pri n = 13k |
| LFSR (31 bit, 5 bita po simbolu, odbacivanje) | −0,2 | 0,0 | +1,9 | −1,1 | +3,7 | +0,3 | −3,3 | −3,0 | +3,6 | +2,6 | +0,4 | identičan uniformnom |
| LFSR „naivni” (posmak za 1 bit, 5-bitni prozor mod 29) | −0,8 | **−2,2** | +1,0 | −1,2 | +3,6 | −1,1 | −3,2 | −3,0 | +3,9 | +2,6 | +0,5 | ODBAČENO u testiranom modelu |
| ključ ispočetka na svakoj riječi, isti tok | −0,1 | **−3,8** (uni 2.490) | **−3,6** | −3,6 | +1,7 | +0,1 | −2,4 | −1,0 | +3,6 | +2,5 | +0,3 | ODBAČENO (§4, §12) |
| svaka riječ svježi slučajni ključ | −0,2 | 0,0 | +2,0 | −1,2 | +3,7 | +0,4 | −3,2 | −3,0 | +3,9 | +2,6 | +0,4 | = OTP |
| transpozicija + Vigenère, ključna riječ 26 / 97 | −0,2 | **−2,4 / −2,3** (uni 384 / 125) | | | +3,5 / +3,7 | | | | +3,7 | +2,5 / +2,7 | +0,5 | ODBAČENO (unigram) |
| plaintext autokey (primer 8) | −0,5 | **−10,0** | | | +3,2 | | −5,4 | | +3,9 | +2,7 | +0,4 | ODBAČENO (§42) |
| sesije: q se mijenja (0,97 / 0,65; sredina 1.000 runa) | 0,0 | 0,1 | +2,0 | −1,2 | +3,7 | +0,4 | −3,4 | −3,3 | **+1,0** | **+1,0** | **−2,0** (p ≤ 0,018) | jedini model koji pomiče T7, ali kvari homogenost (vidi §4) |

**Zajednički obrazac.** Svaki realni generator s gotovo uniformnim ključem (OTP, urandom, MT, RC4, LFSR, gpg/openssl/AES) daje gotovo iste brojke. Ti modeli objašnjavaju dvojke, unigram i Δ₂. Δ₁ je uvijek malo iznad (z ≈ +2, p ≈ 0,03, kao §42/§48). **Lag-5, lag-3 i T7 ne objašnjava nijedan od njih.** Grubo pristrani izvori (2d6 mod 29, naivni LFSR, ključ ponovljen po riječi, Vigenère s ključnom riječi ≤ 97, autokey) odbacuju se već učestalošću runa.

## 3. Mogu li mehanizmi s memorijom dati lag-3 ili lag-5?

### Lag-5 unutar riječi

- **Kalibracija** (osnovni model, 2.000 replika): lokalni z = +3,63, p = 0,0005. Family-wise preko lagova 2–10 unutar riječi p = **0,007**. Kontrast w5 − x5 ima z = +3,36, p = 0,0005.
- **Ključ neovisan o otvorenom tekstu** daje C-razlike oblika D_C = D_P ⊛ D_K. Linearno programiranje (`lag5lp.py`) pokazuje da se višak na d = 0 bez engleskog oblika (|odstupanje| ≤ 0,004 na d ≠ 0) može dobiti samo uz krajnje strukturiranu razdiobu razlika ključa na lagu 5. Takva razdioba ima ≈ 70 % mase na pet vrijednosti ({15, 24, 0, 26, 22}). Nijedan realni generator to ne daje.
- **„Retry” koji gleda više runa unatrag** potiskuje jednakosti na lagovima 2–3. LP2 nema to potiskivanje (Δ₂ z = −17; vidi tablicu). Takav retry dakle smanjuje jednakosti, a ne povećava ih.
- **Jedino rješenje** je da šifrant izravno upisuje već napisanu runu (`copy5`, C_i := C_{i−5}). To je hipotetski i nerealan postupak, koji uz to s q = 0,81 premašuje w5 (z = −2,1).
- **Zaključak:** ODBAČENO U TESTIRANOM MODELU za sve realne generatore. Lag-5 ostaje NEPOTVRĐENO (vjerojatno slučaj; family-wise p ≈ 0,007 samo za lagove 2–10, uz to je statistika izabrana post hoc; §9 navodi 0,002–0,18).

### Lag-3 (anti-engleski oblik)

- **Analitička granica** (`lag3bound.py`). Ključ koji nikad ne ponavlja vrijednost na lagu 3 (ljudski ključ, špil karata) može dati najviše **S3 = −5,4·10⁻⁵**, a LP2 ima **−2,06·10⁻⁴**, četiri puta više. Simulacije to potvrđuju: špil 29 daje −4,4·10⁻⁵, a „ljudski, zadnja 3” −4,2·10⁻⁵. Pritom se pokvari S1 (z ≈ +1,6), jer isti mehanizam djeluje i na lagu 1.
- **Što bi trebalo.** Za opaženi S3 neovisni ključ morao bi imati razlike K_i − K_{i−3} koncentrirane na jednoj vrijednosti (±4, tj. j = 4 ili 25), za ≈ 10–20 % pozicija. Takav je ključ „progresivan s periodom 3”.
- **Skeniranje pomaknutih predložaka** (`shiftscan.py`, 1.000 replika): na lagu 3 predložak j = 4 ima z = **+3,63**, a j = 0 ima z = −2,95. Isti predznak vrijedi u obje polovice knjige: str. 0–26 z = +1,9, str. 27–54 z = +3,4. **Family-wise preko 10 lagova × 29 pomaka p = 0,067** (podudara se s §50/§59, p ≈ 0,06). Taj nalaz nije neovisan o S3: to je isti podatak, samo drukčije opisan.
- **Plaintext-ovisna odbacivanja.** Odbacivanje „C_i = C_{i−3}” daje, po analitičkoj procjeni (nije simulirano), negativan S3 tek ≈ −2,5·10⁻⁵·f, dakle premalo.
- **Zaključak:** nijedan realni mehanizam ne daje lag-3 bez kršenja drugih statistika; ODBAČENO U TESTIRANOM MODELU (uz §59). Hipoteza „K_i − K_{i−3} = ±4 na ~15 % pozicija” ima status POTENCIJALNO ZANIMLJIVO, ali je post hoc i nema snage (p = 0,067).
- **Neovisnost anomalija:** u nuli su lag-5, S3 i T7 međusobno nekorelirani (|r| < 0,03). Zato ih nijedan zajednički mehanizam iz ovog kataloga ne povezuje.

## 4. T7 i „ljudski” postupak

- **Nijedan stacionarni generator ne daje T7:** T7 ≈ −0,01 ± 0,10 u svim modelima, LP2 0,38, p ≈ 0,002.
- **Zašto ljudski postupak.** Udio preživjelih dvojki od 19 % prirodan je za čovjeka koji ponekad ne primijeti dvojku. Softver bi imao q = 1 i 0 dvojki.
- **Model sesija** (q ∈ {qhi, qlo} po sesijama, 15 konfiguracija × 200 replika) može dati T7 ≥ 0,38 u do 28 % replika (0,97/0,65, sesije od 3.000 runa). Tada su dvojke po stranicama heterogenije od LP2 (pgchi 96 ± 33; LP2 58,5). **U nijednoj konfiguraciji nijedna replika (0/200) nije istodobno zadovoljila T7 ≥ LP2, T7s ≥ LP2 i pgchi ≤ LP2.**
- **Zaključak:** dvostanjski model sesija ODBAČEN U TESTIRANOM MODELU kao potpuno objašnjenje T7. Ideja ručnog postupka s promjenjivom pažnjom ostaje POTENCIJALNO ZANIMLJIVA. Granice: samo dva stanja, geometrijske sesije, jedna nula za homogenost.

## 5. Odgovor na pitanje

- **Najvjerojatniji postupak:** visokoentropijski uniformni izvor ključa. Bilo koji od urandom/odbacivanje, MT `randrange`, RC4, LFSR s nepreklapajućim bitovima, gpg/openssl ili ispravno korištene kocke (2d10 mod 29, 2d6 s odbacivanjem) daje gotovo identičan otisak. **Ove statistike ne mogu razlikovati te izvore.** Isključeni su grubo pristrani i strukturirani izvori: 2d6 mod 29, naivni LFSR, ključ ponovljen po riječi, Vigenère s ključnom riječi, autokey.
- **Postupak protiv dvojki** najbolje odgovara ručnom (ljudskom) „ako je isto, uzmi sljedeći”, koji promaši ≈ 19 % slučajeva. Softver bi imao q = 1, a retry koji gleda 2–3 unatrag te retry samo unutar riječi su isključeni.
- **Lag-5, lag-3 i T7** ne nastaju ni iz jednog testiranog realnog generatora. Svaki je pojedinačno na razini 0,002–0,07, nakon korekcije za izbor laga/predloška. Mehanizmi koji bi ih proizveli su nerealni: upisivanje ranije rune, ključ s ~70 % mase na pet razlika, progresivni ključ s periodom 3.

## 6. Prijedlozi testova za glavni projekt

1. **E52 – katalog generatora:** ugraditi ovu bateriju (kod u `simlib.py` i `run_models.py`) kao naredbu, s family-wise kalibracijom i istim statistikama. Tako je svaka buduća hipoteza o postupku brzo provjerljiva (≈ 10 ms po simulaciji).
2. **Lokalna kovarijacija anomalija:** u prozorima od ≈ 500 runa korelirati lokalnu stopu dvojki (T7 / „pustinje”) s lokalnim S3, w5 i Δ₁ χ². Nula je permutacija prozora. Ako je u pozadini ljudski postupak s promjenjivom pažnjom, anomalije bi trebale kovarirati. Ako ne kovariraju, to podupire tumačenje slučajnošću.
3. **ABC prilagodba nestacionarnog q:** kontinuirani ili AR(1) q, više stanja, ili q ovisan o stranici/retku, prilagođen istodobno na dbl, T7, T7s, pgchi i „pustinjski” scan (§16). Ishod odlučuje može li ručni postupak uopće objasniti T7. Ako ne može, preživljavanje dvojki ovisi o skrivenom (ključnom) stanju s dugim dosegom.

## 7. Ograničenja

- Otvoreni tekst je bez konteksta preko granica riječi; za modele s uniformnim ključem to nije bitno.
- Za svaki model 500 replika, pa je p ≥ 0,002.
- Modeli „ljudskog” ključa i sesija samo su jednostavne parametrizacije.
- RC4 i LFSR implementirani su vlastitim kodom (nisu pokretani preuzeti programi).
- Stvarni sjemeni PRNG-ova ovdje nisu testirani; sjemenke su pokrivene u §34.
- `wordonly` nema izravnu statistiku dvojki unutar riječi u izvodu od 500 replika (dodana kasnije). Po konstrukciji (q = 1, retry samo unutar riječi) taj model ima 0 dvojki unutar riječi, a LP2 ih ima 60 (§14).
