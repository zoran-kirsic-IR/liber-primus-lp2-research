# CICADA 3301 / LIBER PRIMUS — kumulativni istraživački zapis (ciklusi 1–24)

Datum: 2026-12-04 · Kod: `cicada_istrazivanje.py` (jedna datoteka; `python3 cicada_istrazivanje.py all --ext ext --reps 600`, ~1,5 min; pojedinačno: data, known, stats, e8…e15, e17, e18, e19, e20, e16, e21, e22, e23, e23b, e24, e25, e26, retry, e27, e28, e29, e30, e31, e32, e33, e34, e35, e36, e37, e38, img, e40, e41, e42, e43, e44, e45, e46, e47, e48, e49, e50, e51, e52, e53, e54, e55, e56, e57, e58; slike: `--img MAPA`; `e13 --full` ≈ 12 min; `e48` ≈ 8 min, `e48 --full` ≈ 35 min; `e49` ≈ 7,5 min, `e49 --full` ≈ 45 min; e49 traži `ext3/cij`, vidi §64; `e50` ≈ 30 min, `e50 --full` ≈ 2 h; `e51` ≈ 10 min, `e51 --full` ≈ 4,5 h na 4 jezgre izmjereno (prije blokovne obrade; sada procjena ≈ 2–2,5 h); `e52 --full` ≈ 3,9 h i `e56 --full` ≈ 5,6 h na 4 jezgre izmjereno (kontrolne točke u `podaci/ckpt/`, §86); `e57` ≈ 20 min, `e57 --full` ≈ 10,5 h; `e58` ≈ 45 min, `e58 --full` ≈ 7,5 h (traži `podaci/dl560/560.13`, §87); `e59` ≈ 27 min, `e59 --full` ≈ 12 h na 4 jezgre (≈ 26 s po skenu + 1,7 h nula; §90))
Numeracija: LP2 originalne stranice 0–57; **segment** = dio transkripcije između `%` (seg 0–49 = str. 0–49, seg 50–54 = str. 51–55, seg 55 = AN END/str. 56, seg 56 = PARABLE/str. 57).

## 0. Stanje javnog istraživanja (provjereno 2026-12-04)

- **Nema potvrđenog novog dešifriranja.** Neriješeno: LP2 seg 0–54, 12.956 runa.
- Dukotah/cicada3301, zadnji commit 2026-12-01 (nakon Round 48):
  - **C11 riješen (Carcey, issue #21):** hidden-step beam (pokazivač ključa, prethodni cipher simbol, 4-gram kontekst) čita konstrukcije V-DELETE (73/80) i V-SILENT (80/80) *kad je ključ poznat*. Dakle instrument za te modele sada postoji; re-adjudikacija starih negativa je otvoreni izazov **C16**.
  - **C5 cilj srušen (#19):** 4-parametarski modulirani renewal generator dostiže C5 kriterij na 17/20 tokova koji T7 nose slučajno → kriterij ne razlikuje mehanizme pri n = 86. Zamijenjen s C5b.
  - Novi izazovi: C13 (V-TWOLAYER, 0/40), C14 (srušiti cilj), C15 (dovršiti jedan od 13 računski oblikovanih `never-run`/`partially-run` redaka ledgera).
  - LEDGER.json: 425 redaka.
- Tvrdnja o „5 novih stranica / RSA blok" (17.11.2026.) i dalje nepotvrđena; nisam je pronašao.
- Postoji i projekt `open-liber-primus` (ažuriran 2026-12-01) — **nije pregledan** u ovom ciklusu.

## 1. Validacija podataka — POTVRĐENO

| Provjera | Rezultat |
|---|---|
| runes-text.txt git blob | `43bfeb6bf8dabaf25b0446cc519f8d91d205d8a7` ✔ |
| SHA-256 (indeksi seg 0–54, zarezom spojeni) | `023312066df471005264b9cbe7997cb77d2a9a6a2dc9b3316d22674023af1585` ✔ |
| Neriješenih runa / riječi | 12.956 / 2.928 ✔ |
| Duljine seg 0–2 | 262, 266, 201 (= 729 = 27²) ✔ |

## 2. Poznata rješenja — POTVRĐENO (neovisni kod, slijepi F-beam)

Konvencija: **P = C − K (mod 29)**, ključ u izravnim indeksima runa.

| Stranica | Metoda | Ključ (indeksi) | F-interrupteri (pozicije u ciphertextu) |
|---|---|---|---|
| WELCOME (03.jpg) | Vigenère | DIVINITY = [23,10,1,10,9,10,16,26] | 48, 74, 84, 132, 159, 160, 250 |
| KOAN 2 (14.jpg) | Vigenère | FIRFUMFERENFE = [0,10,4,0,1,19,0,18,4,18,9,0,18] | 49, 58 |
| AN END (LP2 56) | k_i = (p_i − 1) mod 29 | φ niz prostih | 56 (jedan) |
| PARABLE (LP2 57) | izravno | — | — |
| 06/09.jpg | Atbash (28−x) pa +3 | — | — |
| 05, 10, 13, 16.jpg | izravno | — | — |

Napomene: FIRFUMFERENFE je doslovno riječ s F na mjestu C (F = 0 ⇒ ti elementi ključa ne pomiču). Beam je F-interruptere pronašao **bez** poznavanja plaintexta. Krivi predznak (P = C + K) daje šum (score ≈ −7,1 do −7,4 naspram −4,2 do −4,5).

## 3. Reprodukcija statistike — REPRODUCIRANO (točno)

- Duplikati: **86 / 12.901 = 0,667 %** (uniformno 3,448 %).
- Δ histogram identičan našem zapisu; χ²(Δ = 1..28) = **42,056**, df 27.
- Unutar riječi, lag 1–10: identično tablici (lag 5: **102 / 2.073 = 4,92 %**).
- **T7: r₁ = +0,3800** nad 85 razmaka (globalni tok, 86 duplikata). Permutacijski p (permutacija redoslijeda razmaka, 6.000 rep.) = **0,00033**. Usklađeno s Dukotah p ≈ 0,001 / 0,0006.

## 4. E8 — hipoteza H8: „svaka riječ ima vlastiti ključ perioda 5" — ODBAČENO U TESTIRANOM MODELU

**Hipoteza.** Signal na razmaku 5 unutar riječi nastaje jer je svaka riječ šifrirana vlastitim (različitim) ključem duljine 5. Tada je D₅ = (C_{i+5} − C_i) mod 29 = (P_{i+5} − P_i) mod 29, pa **cijeli** histogram D₅ (ne samo ćelija 0) mora imati oblik engleskih razlika na lagu 5.

**Statistika.** T_shape(k) = Σ_{d≠0} (obs_k[d] − 1/29)·(eng_k[d] − 1/29). Engleski profil iz runskog korpusa (relikd baseline-rune-words, War & Peace, 1. polovica), plantovi iz 2. polovice (disjunktno).
**Null:** Markovljev lanac s opaženom Δ₁ raspodjelom (čuva potiskivanje duplikata), iste duljine riječi, 600 rep.
**Pozitivna kontrola:** engleske riječi istih duljina; udio f riječi s ključem perioda 5, ostale OTP + anti-repeat filtar (0,813).

| Model | D₅ = 0 | Z_shape(k=5) |
|---|---|---|
| f = 0 | ≈ 71 | +0,20 ± 1,03 |
| f = 0,25 | ≈ 84 | +3,04 ± 0,89 |
| f = 0,50 | ≈ 93 | +6,13 ± 1,10 |
| f = 0,67 | ≈ 105 | +8,20 ± 0,90 |
| **LP2 stvarno** | **102** | **+0,62** |

**Zaključak.** Da je višak (102 umjesto ≈71) proizveo periodički ključ unutar riječi, oblik bi bio ≈ +8σ; opaženo +0,6σ. Višak je **ograničen na ćeliju d = 0** — jednake rune na razmaku 5 bez engleskog otiska. Isto vrijedi za sve lagove 1–10 (Z_shape: 0,05 · −0,67 · −2,46 · −1,48 · 0,62 · −0,18 · −0,59 · −1,07 · 1,04 · −0,62): nijedan lag ne nosi engleski oblik razlika.
**Posljedica.** Odbačena je cijela klasa „plaintext procuri kroz kratki periodički ključ po riječi" (period 2–10) za udio riječi ≳ 25 % (snaga najveća za male k). Lag-5 višak je ili slučajnost (korigirano p ≈ 0,002–0,18, ovisno o statistici) ili artefakt generatora/filtra neovisan o plaintextu.
**Ograničenja.** Ne isključuje ključ periodičan preko granica riječi s plaintext-ovisnim pomakom, ni modele s brisanjem/skrivenim stanjima.

## 5. E9 — anatomija riješenog teksta: prosti zbrojevi rečenica — POTVRĐENO (snažan efekt)

**Pravilo (fiksirano prije mjerenja).** Rečenica = tekst između ⁘ ili ⁜; vrijednost = Σ prostih vrijednosti runa (Gematria Primus). Izvor: relikd `pages/solved_*.txt` (9 sekcija, 102 rečenice, 740 riječi).
**Null:** pseudorečenice od uzastopnih riječi runskog engleskog korpusa s istim brojem riječi, 600–4.000 rep.

| Skup | n | udio prostih | null | p |
|---|---|---|---|---|
| sve rečenice | 102 | **0,441** | 0,146 ± 0,034 | < 0,002 (0 null pogodaka; ≈ 8,7σ) |
| bez A WARNING | 92 | 0,391 | 0,144 ± 0,037 | < 0,002 |
| rečenice + klauze (⁚) | 139 | 0,388 | 0,148 ± 0,031 | < 0,002 |
| **riječi** | 740 | 0,185 | 0,185 (korpus) | 0,52 — **nema efekta** |

Po sekcijama: WARNING 9/10, PARABLE 4/4, jpg229 (AN INSTRUCTION) 5/6, WELCOME 8/15, LOSS OF DIVINITY 9/25, WISDOM 4/10, jpg107-167 2/7, AN END 1/3, **KOAN 1 3/22 (≈ slučaj)**.

**Interpretacija.** Autori su (barem u kratkim, aforističnim sekcijama) birali formulaciju tako da **zbroj rečenice bude prost** — na razini riječi toga nema. Za A WARNING ovo je u zajednici poznato (oznake `*` u transkripcijama); kvantifikacija preko svih sekcija s odgovarajućim nullom naš je rezultat. Nisam našao tu provjeru u Dukotah ledgeru (R10/R11/R37 testiraju zbrojeve kao *ključ*, ne kao *svojstvo plaintexta*).
**Zašto je korisno za LP2.** Daje **neovisan validator kandidata**, neovisan o n-gram modelu: ispravno dešifriran LP2 tekst (barem aforistični dijelovi) trebao bi imati udio prostih rečeničnih zbrojeva znatno iznad ≈15 %. Kandidat koji „dobro zvuči" ali ima ≈15 % ne nosi autorov potpis. Sažeci 1033/3301 i magični kvadrati već pokazuju da autori **namjerno grade brojevne odnose u tekstu**.
**Ograničenja.** Ovisi o transkripciji interpunkcije (relikd); mali n po sekciji; KOAN 1 ne pokazuje efekt, pa pravilo nije univerzalno.

## 6. Brze provjere iz prompta

- π(809) = 140, π(331) = 67, π(91) = 24; 140 − 67 = 73 (L), 67 − 24 = 43 (P) — **REPRODUCIRANO** (retrospektivno odabrano pravilo, ne dokaz namjere).
- DIVINITY: Σ = 376, φ(376) = 184, 376 mod 29 = 28 (ᛠ) — **REPRODUCIRANO**; pojedinačna podudarnost, **NEPOTVRĐENO** kao trag.

# CIKLUS 2

## 7. E10 — je li pravopis biran radi prostih zbrojeva? — ODBAČENO

U svim riješenim sekcijama s interpunkcijom (relikd `solved_*.txt`) pravopis digrafskih runa je **potpuno deterministički, pohlepno spajanje**:
TH → ᚦ (115×), NG/ING → ᛝ (31×; THNGS, NOTHNG, BENG, BELONG), IO → ᛡ (16×; INSTRUCTIAN, FUNCTIAN, CONSCIAUSNESS), EA → ᛠ (20×), AE → ᚫ (2×). **Nijedan** par slova T-H, E-O, N-G, O-E, A-E, I-A, I-O, E-A nije ostavljen razdvojen.
**Zaključak.** Autori nisu koristili pravopisnu slobodu za podešavanje zbrojeva, nego su (ako su podešavali) **birali riječi i formulacije**. Usput dobivamo točno pravilo za pretvorbu engleskog u Runeglish (bitno za jezične modele, cribove i plantove): najdulje podudaranje, ING i NG → ᛝ, IO i IA → ᛡ.

## 8. E11 — „prime-sentence" validator i screen ključeva — instrument POTVRĐEN, screen ODBAČEN UZ OGRANIČENJE

**Instrument.** LP2 rečenica = runski tok između `.` (provjereno na AN END: `.` odgovara ⁘/⁜). LP2 seg 0–54 ima **175 rečenica** (medijan 54 rune). Statistika = udio rečenica s prostim gematrijskim zbrojem otvorenog teksta.
- Null (slučajni ključ, 2.000 rep.): **0,130 ± 0,025**; neutralni engleski ≈ 0,146.
- Kontrola implementacije: riješeni tekst kroz isti kod **0,441** ✔.
- Kontrola desinkronizacije: isti tekst šifriran φ-ključem s F-interrupterima, dekodiran bez F-pravila → **0,225** (signal se prepolovi, ali ostaje jer su razlike prostih brojeva mali parni pomaci).
- Pravilo „svaki ciphertext ᚠ je interrupter" uništava signal (0,127) — **neupotrebljivo**.

**Screen (18.732 konfiguracije):** konstantni pomak (29), φ(p) i p mod 29 kontinuirano (pomaci 0–2999 / 0–999), φ i p s resetom po stranici (0–299), Fibonacci (kont./stranica), 26 tematskih riječi kao Vigenère (kont./stranica); × predznak × Atbash.
Najbolje: 0,234 (φ, pomak 1699, z = +4,2); **Bonferroni p ≈ 0,23 → nema signala**. Dodatni screen s F-skip dekoderom (24.000 konf.; zasebna skripta, nije u glavnoj datoteci): najbolje 0,246, p ≈ 0,03 prije korekcije za dva screena i jako korelirane obitelji → nije značajno; taj dekoder ionako nema snagu. Pomaci vezani uz 3301 (464. prosti broj; o = 463/464): na razini nulla (0,09–0,17).

**Zaključak.** Ako LP2 otvoreni tekst zadržava naviku prostih rečenica (≥ 0,30), testirani konstantni ključevi i ključevi s resetom po stranici bez F-desinkronizacije bili bi pronađeni (z ≥ 7) — **odbačeni su**. Za kontinuirane ključeve s nepoznatim F-interrupterima očekivani signal pada na ≈ 0,22 (z ≈ 3,8), što je unutar maksimuma nulla za ovaj broj testova → **neodlučeno**.
**Vrijednost.** Ovo je kriterij **neovisan o engleskom jezičnom modelu**. Radi i ako otvoreni tekst ima neobičan pravopis ili jezik, pa se može koristiti kao drugi, neovisni filtar za bilo koji kandidat (npr. tvrdnju 27 × 27).

## 9. E12 — karakterizacija viška na razmaku 5 — POTENCIJALNO ZANIMLJIVO (eksplorativno)

| Mjera | Rezultat |
|---|---|
| unutar riječi / preko granica | 102/2.073 = **4,92 %** / 361/10.608 = **3,40 %**; χ² p = 0,001 |
| po duljini riječi | 6: 3,2 % · 7: 4,4 % · 8: 4,6 % · 9: 4,9 % · **10+: 6,2 %** |
| po početnoj poziciji i | 0: 4,3 % · 1: 4,9 % · 2: 5,3 % · 3: 5,5 % · 4+: 6,2 % |
| po stranicama | homogeno (χ² = 56,7, df 54); 1. polovica 5,1 %, 2. polovica 4,7 % |
| vrijednosti runa u podudarnostima | približno uniformno (χ² p = 0,045; S = 11×) |
| duge riječi (≥ 9), D₅ = 0 | 5,8 % ≈ engleski 5,6 %, ali **Z_shape = +1,5** naprema **+7,0** očekivanih uz f = 1 → per-word periodički ključ ponovno odbačen |
| IoC razlika D_k, k = 1–60 (ciphertext autokey s lagom k) | maksimum izvan k = 1 je 0,03456 (k = 11); engleski ≈ 0,06 → **aditivni ciphertext autokey s lagom 1–60 odbačen** |

**Tumačenje.** Višak raste s duljinom riječi i položajem u riječi te je jednak u obje polovice knjige, ali **nema engleskog otiska**. To odgovara mehanizmu koji radi unutar riječi i ponekad ponovi izlazni simbol od pet koraka ranije, neovisno o otvorenom tekstu. Primjer bi bio filtar ili generator čije se stanje resetira na granici riječi i ima memoriju duljine 5. Ukupni dokaz je umjeren (lag 5 izabran iz više lagova; korigirano p ≈ 0,002–0,18).

# CIKLUS 3

## 10. E13 — zatvaranje F-rupe iz E11

**E13a — DP koji bira F-interruptere tako da maksimizira broj prostih rečenica — ODBAČENO kao instrument.**
Kontrola (riješeni tekst, 102 rečenice, φ-šifriran s interrupterima): pravi ključ 70/102, slučajni ključevi **61,4 ± 2,4** (max 66), krivi φ pomaci 62–72. Sloboda izbora omogućuje da gotovo svaki ključ „napravi" proste rečenice: kriterij je prenaučen i ne razlikuje ključeve. *Pouka:* kriterij koji se koristi za validaciju ne smije biti i cilj optimizacije.

**E13b — F-odluke donosi engleski quadgram beam (širina 8), a udio prostih rečenica mjeri se neovisno — instrument POTVRĐEN.**
| Kontrola | Rezultat |
|---|---|
| pravi ključ (φ + 48 interruptera) | prime-rate **0,441**, **100 %** točnih runa, LM −4,67 |
| slučajni ključevi (30) | 0,138 ± 0,030 (max 0,206) |

Beam ne zna ništa o prostim brojevima, pa nema prenaučenosti: to su dva neovisna kriterija (engleski LM i potpis prostih rečenica).

**E13c — screen LP2 seg 0–54 (175 rečenica) — ODBAČENO U TESTIRANOM MODELU.**
- Konfiguracije: 16.400 = φ(p) kontinuirano (pomaci 0–2999) i p mod 29 kontinuirano (0–999), × {C − K, C + K} × {bez/sa Atbash}, plus φ s resetom po stranici (0–99).
- Null: 300 slučajnih ključeva kroz isti beam daje **0,132 ± 0,025** (max 0,211). LM null: −8,873 ± 0,027.
- Najbolji prime-rate je **0,223** (φ o = 1677, z = +3,6; susjedni pomaci 1672–1674 slični jer su φ ključevi jako korelirani). Bonferroni p ≈ 1. Najbolji LM je −8,762 (pravi ključ na kontroli ≈ −4,7).
- U glavnoj datoteci (`e13 --full`) reproducira se varijanta C − K; puni screen pokrenut je zasebnom skriptom.

**Zaključak.** Za φ i proste ključeve (kontinuirane, uz pomake do 3.000) rupa iz E11 je zatvorena. Ni s ispravnim tretmanom F-interruptera nijedan ključ ne daje ni engleski tekst ni potpis prostih rečenica.
**Ograničenja.** Atbash varijante imaju smanjenu snagu (beam odlučuje na tekstu prije Atbasha). Beam pretpostavlja engleski. Pretpostavlja se da se ključ kod interruptera ne troši (kao u LP1 i AN END).

## 11. Usputno: raspodjela duljina riječi

Zamijenjeno detaljnijom analizom u §13 (E15).

# CIKLUS 4

## 12. E14 — modeli za lag-5 i T7

**(a) Per-word bijekcija (bilo koja supstitucija po riječi, ne samo pomak) — ODBAČENO.** Takva šifra čuva obrazac ponavljanja unutar riječi (izomorfi), a ne ostavlja engleski oblik razlika, pa je E8 ne bi otkrio. Predviđa da je stopa jednakosti na lagu k jednaka engleskoj (ponderirano LP2 duljinama i položajima):

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| LP2 | 0,0063 | 0,0347 | 0,0370 | 0,0410 | 0,0492 | 0,0245 | 0,0421 | 0,0268 |
| engleski | 0,0372 | 0,0361 | 0,0544 | 0,0505 | 0,0577 | 0,0597 | 0,0597 | 0,0693 |
| f̂ | — | +0,15 | +0,13 | +0,40 | +0,63 | −0,40 | +0,30 | −0,22 |

Zajednički udio „bijektivnih" riječi nije konzistentan po lagovima (LR = 17,5, df 6, p = 0,008), a k = 1 ga potpuno isključuje (bijekcija bi zadržala engleske dvojke od 3,7 %, opaženo 0,63 %).

**(b) M0 = iid uniformno + „redraw" dvojke (q = 0,813, filtar slijep za granice riječi), 1.000 simulacija na stvarnoj strukturi stranica i riječi.**
| statistika | opaženo | M0 | p(≥) |
|---|---|---|---|
| broj dvojki | 86 | 85,8 ± 9,0 | 0,52 ✔ |
| lag-5 unutar riječi | 0,0492 | 0,0345 ± 0,0040 | **0,001** |
| kontrast unutar − preko | 0,0152 | 0,000 ± 0,004 | **0,001** |
| nagib po duljini (≥ 10 naspram ≤ 7) | 0,0228 | 0,000 ± 0,011 | 0,023 |
| T7 | 0,380 | −0,013 ± 0,103 | **0,002** |

M0 objašnjava samo broj dvojki. Lag-5 unutar riječi i T7 nisu objašnjeni. Eksplorativno: dvojke su nešto bliže lag-5 podudarnostima nego u M0 (srednja udaljenost 70,6 naspram 92,7 ± 18,5; p = 0,09), što je slab nagovještaj da bi dvije anomalije mogle biti povezane.

**(c) Running key (engleski otvoreni tekst + engleski ključni tekst, neporavnati) — ODBAČENO za lag-5.** Predviđa ≈ 3,6 % jednakosti na svim lagovima (k = 1: 3,63 %, k = 5: 3,59 %) — ne daje ni potiskivanje dvojki ni lag-5 višak. Opažene stope preko granica riječi za k = 2–5 (3,28 / 3,21 / 3,35 / 3,40 %) čak su malo ispod 1/29, dok su unutar riječi iznad. Kontrast unutar − preko riječi pozitivan je na lagovima 2–5.

## 13. E15 — manjak dvorunskih riječi — POTVRĐENO (snažan efekt), mehanizam NEPOTVRĐEN

*Dopuna (ciklus 10): isti nalaz (15,5 % naspram 24,1 %) objavljen je već 12. 11. 2026. na Pastebinu — ovo je neovisna reprodukcija, ne novo otkriće.*

Pretvorba engleskog u runske duljine po pravilu iz E10.

| duljina | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10+ | srednja |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **LP2** | 3,4 | **15,9** | 24,8 | 17,6 | 10,9 | 8,6 | 7,3 | 5,4 | 2,6 | 3,6 | 4,42 |
| War & Peace | 4,1 | 22,4 | 23,4 | 15,7 | 10,2 | 9,2 | 5,9 | 4,3 | 2,5 | 2,3 | 4,11 |
| Emerson, Self-Reliance | 3,3 | 26,2 | 23,6 | 15,0 | 9,1 | 7,7 | 5,6 | 3,6 | 2,8 | 3,2 | 4,06 |
| LP1 riješeni | 3,8 | 24,1 | 23,6 | 17,7 | 7,7 | 8,8 | 6,4 | 3,4 | 2,2 | 2,4 | 4,03 |

LP2 se razlikuje od svih registara (χ² p = 3·10⁻¹⁹ / 9·10⁻²⁹ / 2·10⁻⁵). Nedostaje oko **6–10 postotnih bodova dvorunskih riječi**; u Runeglishu su to THE (ᚦᛖ), OF, TO, IN, IS, IT, BE, AS… Broj različitih dvorunskih riječi (367 od 465) odgovara slučajnom izvlačenju iz 841 bigrama (očekivano ≈ 357), pa nema ponovljenih šifriranih riječi.

Modeli (fit χ² prema LP2, df 8):
| model | War & Peace | Emerson |
|---|---|---|
| DROP (izostavi udio δ dvorunskih riječi) | δ = 0,34, χ² = 36,7 | δ = 0,48, χ² = 27,0 |
| **MERGE2** (dvorunska riječ spojena sa sljedećom, vjer. μ) | μ = 0,28, **χ² = 21,8** | μ = 0,36, **χ² = 22,8** |
| MERGEANY (bilo koja granica nestane) | χ² = 64,6 | χ² = 161 |

Najbolje pristaje MERGE2, ali nijedan model nije savršen (p ≈ 0,004). Nasumično nestajanje granica isključeno je. **Posljedica:** ili je LP2 otvoreni tekst stilski siromašan kratkim funkcijskim riječima, ili su u šifriranom tekstu neke kratke riječi spojene sa sljedećom. U drugom slučaju dekoderi koji pretpostavljaju da su `-` granice otvorenog teksta (reset ključa po riječi, word-level LM) rade s krivom segmentacijom za ≈ 30 % dvorunskih riječi.

# CIKLUS 5 — hipoteza „brojevi su smjer" (redoslijed čitanja / navigacija)

**Ispravak numeracije (korisnik):** Fibonaccijev 4 × 4 kvadrat nalazi se na **LP2 stranici 15** (kombinirano 32), ne na LP2 stranici 32. Formula je provjerena: aₙ = |3301 − p(Fₙ + 1)| uz F = 0, 1, 2, 3, 5, 8, …, 987 daje točno 3299, 3298, 3296, 3294, 3288, 3278, 3258, 3222, 3152, 3038, 2838, 2472, 1820, 708, 1206, 4516 — **REPRODUCIRANO**. Dukotah R44-P2 već je testirao tu tablicu kao raspored ključa (670.120 dekodiranja) — negativno.

## 14. E17 — tri ograničenja za navigacijske hipoteze

**(1) Čista transpozicija je matematički isključena — POTVRĐENO.** IoC i učestalost runa ne ovise o redoslijedu čitanja. LP2: IoC = **0,03448** (= 1/29); runski engleski: **0,0610**. Nijedan redoslijed čitanja (gematrijski skokovi, Fibonacci po 2D rasporedu, spirale, kružna struktura) ni redoslijed + monoalfabetska supstitucija ne mogu iz LP2 dati engleski tekst. Svaka stranica je također ravna (najveći IoC 0,0379; null max 0,0389). **Navigacija može biti najviše jedan sloj iznad polialfabetske šifre.**

**(2) Generator je radio u vidljivom redoslijedu — POTVRĐENO.** Potiskivanje dvojki ovisi o redoslijedu, pa ga mjerim preko svake vrste granice:

| prijelaz | dvojke | stopa | p (< 1/29) |
|---|---|---|---|
| unutar riječi | 60/9.640 | 0,62 % | 2·10⁻⁷⁷ |
| preko granice riječi | 21/2.585 | 0,81 % | 2·10⁻¹⁸ |
| **preko prijeloma retka** | 4/539 | **0,74 %** | **4·10⁻⁵** |
| preko kraja rečenice | 1/137 | 0,73 % | 0,05 |
| preko granice stranice | 0/54 | 0 % | 0,15 (očekivano 1,9) |

Proces koji je odlučivao o svakoj runi „vidio" je svoju lijevu susjednu runu u vidljivom rasporedu, i to preko prijeloma retka (a vjerojatno i stranice). **Navigacija primijenjena na ciphertext nakon šifriranja time je isključena** — ona bi vratila dvojke na ≈ 3,45 %. Ostaju samo dvije mogućnosti: (a) redoslijed je primijenjen na otvoreni tekst prije šifriranja; (b) navigacija određuje ključ ili operaciju, a ne položaj rune.

**(3) Mogućnost (a): screen neovisan o redoslijedu — ODBAČENO U TESTIRANOM MODELU.** Ako je otvoreni tekst premješten prije šifriranja, ispravan ključ i dalje daje engleski IoC ≈ 0,061, ma kakav bio redoslijed. Kontrola: nasumično premješten riješeni tekst, φ-šifriran → dekodiran **0,0614** ✔.
Screen 13.200 konfiguracija bez interruptera (φ i p kontinuirano, pomaci 0–2999; φ i p s resetom po stranici, 0–299; ±): najbolji IoC **0,03459** — jednak family-wise nullu (0,03458 ± 0,00001), daleko od 0,061.
*Ograničenje:* s F-interrupterima kontinuirani ključ se desinkronizira i IoC se izgubi (kontrola: 0,0344), pa je ovaj test odlučujući samo za ključeve bez interruptera.

**(4) Mogućnost (b): ključ s gematrijskim pokazivačem („brojevi su smjer" za ključ) — ODBAČENO U TESTIRANOM MODELU.**
Model: kᵢ = T[ptrᵢ] mod 29, T ∈ {pₙ, pₙ − 1}; ptr se pomiče za gematrijsku vrijednost prethodne rune (prosta vrijednost ili indeks + 1), pri čemu je pokretač prethodna runa ciphertexta ili otvorenog teksta; varijanta **„ᚠ okreće smjer"**; ±. Početne pozicije 0–399 te 463, 464, 1033, 3301.
- Kontrola: riješeni tekst šifriran ovim pravilom → dekodirano **100 %**, IoC 0,0614 ✔.
- LP2: 12.928 konfiguracija; najbolji IoC **0,03456** (null 0,03448 ± 0,00002 → z ≈ 4, očekivano za ovaj broj testova); LM −7,55 naspram šuma −7,52 ± 0,05.
- **Usputno važno:** ovakva šifra sama daje 3,4–3,9 % dvojki, pa *ne objašnjava* potiskivanje dvojki u LP2. To vrijedi za svaki gematrijski ili pokazivački generator bez eksplicitnog filtra.

**Zaključak ciklusa.** Ideja „Liber Primus kao labirint" preživljava samo u obliku u kojem navigacija bira ključ ili operaciju (dinamički algoritam), a ne položaj rune. To je ujedno jedini oblik spojiv s potiskivanjem dvojki preko redaka: algoritam koji bira runu mora znati prethodnu vidljivu runu.

# CIKLUS 6 — „filozofski sadržaj određuje operaciju"

## 15. E18 — dinamički izbor operacije

**(a) Jedini oblik izmjene operacija koji objašnjava manjak dvojki je „fallback": operacija se mijenja samo kad bi nastala dvojka.** Preusmjereni događaji (≈ 445 − 86 = 359) ostavljaju otisak u raspodjeli Δ = Cᵢ − Cᵢ₋₁, ovisno o zamjenskoj operaciji. Test ne ovisi o ključu (χ², df 27; opaženo naspram uniformnog χ² = 42,1):

| zamjenska operacija | χ² | ocjena |
|---|---|---|
| novi slučajni znak (redraw) | 42,1 | spojivo |
| dvostruki ključ (C = P + 2k) | 40,9 | spojivo |
| Beaufort (Δ = −2P) | 46,2 | blago nepovoljno |
| Atbash + ključ (Δ = 28 − 2P) | 47,1 | blago nepovoljno |
| otvoreni tekst + 1 | 49,7 | nepovoljno |
| sljedeći φ element | 64,8 | **ODBAČENO** (p = 6·10⁻⁵) |
| konstantni pomak +1 / +2 / +3 | 203 / 159 / 222 | **ODBAČENO** (p < 10⁻²⁰) |

**Zaključak:** zamjenska operacija mora izgledati kao svježi ključ — ne smije nositi otisak otvorenog teksta ni fiksnog pomaka. To odgovara Dukotahovu redraw modelu.

**(b) Izbor operacije prema prethodnoj vidljivoj runi (ne samo kod dvojki) — ODBAČENO U TESTIRANOM MODELU.** Operacije V (C − k), B (k − C), AV (28 − (C − k)); skupovi {V,B}, {V,AV}, {V,B,AV}; selektori: indeks mod 2/3, prosta vrijednost mod 3/4, „ᚠ prebacuje"; ključ φ ili p kontinuirano (pomaci 0–999); pokretač ciphertext, a za pomake 0–59 i otvoreni tekst. Kontrola: 100 % ✔. LP2: **31.800 konfiguracija**, najbolji IoC 0,03458 (null 0,03448 ± 0,00002; family-wise maksimum ≈ 0,03458) — šum. Takve šifre same daju 3,3–3,5 % dvojki, pa ni one ne objašnjavaju LP2.

**(c) Važna posljedica za sve ranije screenove.** Fallback (bilo koje vrste) mijenja samo ≈ 3,3 % pozicija. Kontrola: s ispravnim ključem obični Vigenère dekoder i dalje daje **96,8 %** točnih runa (IoC 0,060). Zato **E11, E13 i E17 vrijede i ako LP2 koristi fallback/redraw mehanizam** — postojanje mehanizma protiv dvojki ne skriva ispravan ključ.
Deterministički fallback primijenjen uvijek daje premalo dvojki (0,02–0,12 % naspram opaženih 0,67 %). Opaženih 86 zahtijeva da ≈ 19 % potencijalnih dvojki „preživi".

**(d) Preživjele dvojke ravnomjerno su raspoređene po runama** (χ² p = 0,54; najviše 7 za AE, nijedna za B — u skladu sa slučajem). Nema pravila izuzeća za određene rune; preživljavanje izgleda slučajno (vjerojatnosno ili ovisno o ključu), a ne vezano uz vrijednost rune.

**Zaključak ciklusa.** „Operacija ovisna o sadržaju" preživljava samo kao fallback koji djeluje kao svježi ključ i koji ne uhvati ≈ 19 % dvojki. To je najkonkretniji opis mehanizma koji podaci dopuštaju: šifrant je gledao prethodnu vidljivu runu (E17) i u ≈ 81 % slučajeva, kad bi nastala dvojka, uzeo novi, ključu nalik znak. Ključna obitelj time ostaje nepoznata, ali sve dosadašnje negativne provjere ostaju valjane.

# CIKLUS 7 — odakle ≈ 19 % preživjelih dvojki i što je zapravo T7

## 16. E19 — struktura 86 preživjelih dvojki

**(1) T7 je stvaran, ali u Pearsonovom obliku ga uglavnom nose tri velika razmaka — REPRODUCIRANO S OGRANIČENJEM.**
| mjera | opaženo | bez 3 najveća razmaka (zamijenjena medijanom) | M0 p |
|---|---|---|---|
| Pearson r₁ | +0,380 | **+0,087** | < 0,001 |
| Spearman (rangovi) | +0,268 | +0,164 (perm. p = 0,047) | 0,006 |
| Kendall | +0,188 | — | — |

Najveći razmaci dolaze u nizovima: **400 → 712 → 537** (stranice 11 → 18) i **553 → 390** (stranice 4 → 8); treći je 662 (str. 36 → 39). Pearsonova vrijednost +0,38 uglavnom dolazi od tih „pustinja dvojki"; rangovna verzija pokazuje skromniji, ali i dalje značajan učinak redoslijeda (Spearman p ≈ 0,006). Autokorelacija razmaka na lagovima 2–4 je ≈ 0 ili negativna (+0,02 / −0,14 / −0,13).

**(2) „Pustinja" (najveći zbroj 3 uzastopna razmaka = 1.649 runa s 2 unutarnje dvojke umjesto ≈ 11):** scan test protiv M0 p = **0,06** — na granici, sama po sebi nije značajna.

**(3) Kratki razmaci:** nijedne dvije dvojke nisu bliže od 6 runa (M0 očekuje 2,8 razmaka ≤ 5; p = 0,065). Slab nagovještaj „refraktornog razdoblja" nakon dvojke — **NEPOTVRĐENO**.

**(4) Periodičnost položaja dvojki** (globalna pozicija i pozicija u stranici mod L, L = 2–60, 118 testova): najmanji p = 0,0007 (L = 30, u stranici) — iznad Bonferroni praga 0,00042 → **nema periodičnosti**. Preživljavanje ne ovisi o fazi periodičnog ključa duljine ≤ 60.

**(5) Homogenost po unaprijed definiranim cjelinama iz transkripcije** (granice nisu birane prema dvojkama):
- `$`-sekcije (8): stope 0,55 / 0,53 / 0,52 / 0,53 / 1,08 / 0,91 / 0,72 / 0,64 %; χ² = 5,6, MC p = **0,69**.
- `&`-segmenti (17): MC p = **0,85**.
- Stranice: χ² = 58,5, df 54 — homogeno.
→ Nema dokaza da sekcije ili poglavlja imaju različite parametre filtra. Prve četiri sekcije imaju nešto nižu stopu od zadnje četiri (0,53 % naspram 0,77 %, z ≈ 1,7, post hoc) — **POTENCIJALNO ZANIMLJIVO, NEPOTVRĐENO**.
*Napomena protiv numerologije:* zadnja sekcija ima točno 3.301 prijelaz unutar stranica — to je artefakt moje konvencije brojanja (isključeni prijelazi preko stranica), ne trag.

**Zaključak.** Preživljavanje ≈ 19 % dvojki izgleda bez memorije i bez strukture na testiranim razinama: ne ovisi o runi (E18d), periodičnoj fazi ≤ 60, stranici ni sekciji. Najbolji opis ostaje vjerojatnosni redraw (q ≈ 0,81) ili uvjet ovisan o nepoznatom, neperiodičnom ključu. **T7** treba čitati prvenstveno kao posljedicu dvaju dugih područja s vrlo malo dvojki (str. 4–8 i 11–18) uz blagi dodatni učinak redoslijeda; preporuka je ubuduće prijavljivati i rangovnu (Spearman) verziju.

# CIKLUS 8

## 17. E20 — jesu li „pustinjske" stranice drukčije? — ODBAČENO (nema razlike)

Stranice seg 4–8 i 11–18 (odabrane prema dvojkama, dakle post hoc) uspoređene s ostatkom po statistikama koje **nisu** korištene za odabir. Null: blok-permutacija (dva slučajna nepreklapajuća bloka od 5 i 8 susjednih stranica), 1.000 rep.

| statistika | razlika | p |
|---|---|---|
| dvojke (kontrola odabira) | −0,45 pp | 0,02 (očekivano, jer su tako odabrane) |
| Δ(1..28) raspodjela | χ² 31,3 | 0,75 |
| učestalost runa | χ² 37,0 | 0,07 |
| lag-5 unutar riječi | +0,2 pp | 0,84 |
| lag-2..4 unutar riječi | +0,5 pp | 0,81–0,86 |
| srednja duljina riječi / udio dvorunskih | −0,06 / −0,7 pp | 0,57–0,59 |
| točke na 100 runa | +0,31 | 0,16 |

Ništa ne preživljava korekciju (7 testova). Pustinje **nisu** dio drukčije šifrirane cjeline — osim niže stope dvojki ne razlikuju se ni po čemu mjerljivom. To podupire tumačenje iz E19: T7 je uglavnom slučajna varijacija preživljavanja dvojki uz blag učinak redoslijeda.

**Stranice s crvenim inicijalom** (drop-cap; Dukotah R22-D: originalne str. 0, 3, 6, 7, 8, 15, 23, 27, 33, 39, 40, 53, 54 → seg 0, 3, 6, 7, 8, 15, 23, 27, 33, 39, 40, 52, 53; skup unaprijed definiran slikom) naspram ostalih: jedina razlika je **lag-5 unutar riječi niži za 2,8 pp** (p = 0,014; nakon korekcije za 7 testova ≈ 0,10). Lag-5 višak (E12) mogao bi biti smješten izvan stranica s inicijalom — **POTENCIJALNO ZANIMLJIVO, NEPOTVRĐENO**.

## 18. E16 — potpis spajanja kratkih riječi (MERGE2) — NEODLUČENO (test nema snage)

U riječima duljine 5–9 uspoređeni su parovi (i, i + k) koji prelaze položaj 2 (gdje bi bila skrivena granica) s ostalim parovima: lag 2: 3,33 % / 3,30 %; lag 3: 3,58 / 3,21 %; lag 4: 3,77 / 4,72 %; zajedno z = +0,14 — nema razlike. Ipak, očekivani učinak uz μ ≈ 0,3 je samo ≈ 0,1–0,2 pp, jer je i sama razlika unutar − preko granica riječi mala (≈ 0,5 pp). Test ne može razlikovati MERGE2 od DROP-a. Manjak dvorunskih riječi (E15) ostaje činjenica s nepoznatim uzrokom.

## 19. Stanje nakon 8 ciklusa

Statistički putovi koji ne zahtijevaju ključ sve su bliže iscrpljenju: svaka nova podjela podataka daje rezultate na razini p ≈ 0,01–0,1 koji ne prežive korekciju. Najvrjedniji rezultati projekta su:
1. **E9** — prosti zbrojevi rečenica u riješenom tekstu (≈ 8,7σ) i iz toga izveden validator (E11/E13b) neovisan o engleskom LM-u.
2. **E17** — potiskivanje dvojki vrijedi preko prijeloma retka: generator je radio u vidljivom redoslijedu; navigacija nad ciphertextom isključena.
3. **E18c** — fallback mijenja samo ≈ 3 % pozicija, pa su raniji screenovi ključeva robusni.
4. **E15** — snažan manjak dvorunskih riječi u LP2.
5. **E19** — T7 je u Pearsonovom obliku osjetljiv na outliere; preporučena rangovna verzija.
6. **E8, E14, E17c, E18b** — preciznim modelima i kontrolama odbačene cijele klase (per-word ključevi i bijekcije, running key, gematrijski pokazivači, izbor operacije prema prethodnoj runi).

**Prijedlog daljnjeg rada:**
- **A. Doprinos zajednici:** sažeti E9/E11, E17, E18c, E15 i E19 u GitHub issue ili PR za Dukotah projekt (izazovi C14–C16), kako bi ih drugi neovisno provjerili.
- **B. Nove ključne obitelji uz E13b validator:** LP1 tekst kao running key s ispravnim F-tretmanom; ključevi izvedeni iz brojeva u LP1/LP2 (magični kvadrati, 3301/1033, tablica sa str. 15) kroz prime-sentence kriterij.
- **C. Pregled `open-liber-primus` i Carceyjeva C11 dekodera.**

# CIKLUS 9 — smjer B: novi izvori ključa kroz E13b

## 20. E21 — LP1 tekst, kvadrat SOME WISDOM, tablica sa str. 15, 3301/1033 — ODBAČENO U TESTIRANOM MODELU

**Instrument:** E13b — F-odluke donosi engleski quadgram beam (širina 8); kriteriji su udio prostih rečenica (neovisan) i LM. Null (300 slučajnih ključeva, E13c): prime 0,132 ± 0,025, LM −8,873 ± 0,027 (max −8,804).
**Kontrola:** riješeni tekst šifriran LP1 ciphertextom kao running keyem s interrupterima → dekodirano **100 %**, LM −4,66 ✔.
**Validacija podataka:** kvadrat SOME WISDOM pretvoren u gematrijske vrijednosti ima sve retke i stupce = **1033** ✔ (potvrđuje transkripciju i gematriju).

Unaprijed popisani ključevi (ciklički, P = C ∓ K):
| obitelj | konf. | max prime (z) | max LM |
|---|---|---|---|
| K1 LP1 otvoreni tekst (2.799 runa), svi pomaci | 5.598 | 0,229 (+3,8) | −8,790 |
| K3 LP1 otvoreni tekst → prosta vrijednost mod 29 | 5.598 | 0,229 (+3,8) | −8,807 |
| K2 LP1 ciphertext (2.614 runa), svi pomaci | 5.228 | 0,211 (+3,1) | −8,791 |
| K4 kvadrat SOME WISDOM (red / stupac), 25 rotacija | 100 | 0,166 | −8,815 |
| K5 tablica str. 15 (spiralno / po redovima), 16 rotacija | 64 | 0,160 | −8,828 |
| K6 znamenke 3301 / 1033 | 16 | 0,149 | −8,927 |

Ukupno **16.604 konfiguracije**; najbolji rezultati odgovaraju očekivanom maksimumu nulla (Bonferroni p ≈ 1). Ispravan ključ dao bi prime ≈ 0,44 i LM ≈ −4,7.
**Ograničenja.** Running key je samo ciklički i kontinuiran (bez reseta po stranici); LP1 otvoreni tekst nije potpun (nedostaju INTUS i dijelovi koji nisu u relikd `solved_*`). Running key s LP1 tekstom Dukotah je već ispitao (R11/R37); E21 dodaje drugi, neovisan kriterij. U glavnoj datoteci `e21` po defaultu uzima svaki 50. pomak; `--full` ponavlja sve (≈ 18 min).

## 21. Sljedeći koraci (nakon ciklusa 9)

1. **Doprinos zajednici (A):** pripremiti tekst GitHub issuea za Dukotah projekt s E9/E11/E13b, E17, E18c, E15 i E19 i uputom za reprodukciju.
2. **Varijante E21:** running key s resetom po stranici / po `$`-sekciji; poravnanje LP1 sekcija sa LP2 sekcijama (prva LP1 sekcija → prva LP2 sekcija…).
3. **Pregled `open-liber-primus` i C11 dekodera (C).**

# CIKLUS 10 — varijante E21, usporedba, pregled GitHuba

## 22. E22 — reset ključa po jedinici i poravnanje sekcija — ODBAČENO U TESTIRANOM MODELU

Isti instrument kao E21 (F-odluke engleskim beamom; kriteriji: prosti zbrojevi rečenica + LM). Jedinice LP2: 55 stranica; 8 `$`-sekcija (početci na runama 0, 729, 1874, 3612, 5506, 6527, 7960, 9640). LP1 sekcije: WARNING 184, WELCOME 515, WISDOM 157, KOAN 780, LOSS OF DIVINITY 755, KOAN 2 (jpg107-167) 319, AN INSTRUCTION 89 runa.
- **V1 reset po stranici:** ključ = LP1 otvoreni tekst / prosta vrijednost / LP1 ciphertext, isti pomak o na svakoj stranici, svi pomaci, ±.
- **V2 reset po `$`-sekciji:** isto, ključ kreće ispočetka na početku svake sekcije.
- **V3 poravnanje:** LP2 sekcija k ↔ LP1 sekcija k (ciklički unutar sekcije; osma LP2 sekcija → prva LP1), izravan i obrnut redoslijed, pomaci 0–149, ±.

**Kontrole** (riješeni tekst šifriran svakom varijantom s interrupterima): reset po stranici **99,9 %**, po sekciji **100 %**, poravnanje **100 %** ✔.

**Usporedba svih varijanti** (puni run: 34.048 konfiguracija; null = slučajni ključevi s istom strukturom jedinica, 100 + 100):

| varijanta | konf. | max prime (z) | max LM (z) |
|---|---|---|---|
| E21 kontinuirano (LP1 otv./prosta/cipher) | 16.424 | 0,229 (+3,8) | −8,790 (+3,1)* |
| V1 reset po stranici (3 obitelji) | 16.424 | 0,229 (+4,1) | −7,246 (+3,9) |
| V2 reset po sekciji (3 obitelji) | 16.424 | 0,234 (+4,0) | −7,231 (+3,6) |
| V3 poravnanje sekcija (2 obitelji × 2 smjera) | 1.200 | 0,223 (+3,6) | −7,261 (+2,6) |
| null (slučajni ključ) | — | 0,128 ± 0,025 (max 0,200) | −7,35 ± 0,03 (max −7,27) |
| **ispravan ključ (kontrola)** | — | **≈ 0,44** | **≈ −4,4** |

\* E21 koristi LM beama (druga skala; null −8,87 ± 0,03, ispravno ≈ −4,7).

**Zaključak usporedbe.** Nijedna varijanta se ne izdvaja; svi maksimumi (z ≈ 3,6–4,1) odgovaraju očekivanom maksimumu nulla za 1.200–16.000 testova (Bonferroni p ≈ 1). Ispravan ključ dao bi z ≈ +12 po oba kriterija. **LP1 tekst nije ključ za LP2 ni kontinuirano, ni s resetom po stranici ili sekciji, ni poravnat po sekcijama** — u granicama: Vigenère/Beaufort-tip (P = C ∓ K), ključ se troši rune po runu, ᚠ-interrupteri, nepotpun LP1 tekst (bez INTUS).

## 23. E23 — tokovi prostih brojeva i φ ostavljaju otisak u Δ — novi argument protiv njih — ODBAČENO U TESTIRANOM MODELU

**Ideja.** Za ključ kᵢ = pₙ ili pₙ − 1 vrijedi Δ = Cᵢ − Cᵢ₋₁ = ΔP ± (razmak između uzastopnih prostih brojeva). Razmaci su parni i mali (najčešći ostatak mod 29 je 6), pa ključ ne „razmaže" engleske razlike ΔP i Δ postaje neravnomjeran. LP2 ima ravnomjeran Δ (χ² = 41,4 za Δ = 1..28).
**Simulacija** (riješeni engleski tekst, duljina LP2, φ tok, ±, sa i bez collision-retry pravila q = 0,8075):

| početak toka | bez retry | s retry |
|---|---|---|
| p ≈ 2 | 122 ± 15 | 82–98 ± 16 |
| p ≈ 7.927 | 118 ± 17 | 92 ± 17 |
| p ≈ 104.743 | 106 ± 18 | 76–83 ± 9–12 |
| p ≈ 1,3·10⁶ | 87 ± 13 | 70 ± 10 |
| p ≈ 2,0·10⁶ | 83 ± 13 | 63–81 ± 15–21 |
| kontrola: slučajni ključ + retry | — | 26–29 ± 7–9 |
| **LP2** | | **41,4** |

U ≈ 290 simulacija tokova pₙ / pₙ − 1 **nijedna** nije bila ravna kao LP2 (najmanje 50,3). Slučajni ključ s retry pravilom daje 26–29.
**Važno za open-liber-primus:** njihova „najbolje pristajuća ideja" (#25: collision-retry + tokovi prostih brojeva/φ) prolazi njihove testove broja dvojki i IoC-a, ali **ne prolazi Δ-test**. Za tokove koji počinju ispod p ≈ 2·10⁶ s engleskim otvorenim tekstom, prost/φ tok nije ključ LP2. Ovaj argument ne ovisi o F-interrupterima ni o dekoderu, nego samo o raspodjeli razmaka prostih brojeva.
**Ograničenja.** Otvoreni tekst pretpostavljen engleski (Runeglish); tokovi s vrlo velikim početkom (> 2·10⁶) imaju širu raspodjelu razmaka i blaži otisak; nije testirano za nekonsekutivne tokove (npr. svaki n-ti prosti broj).

## 24. Pregled GitHuba i weba (2026-12-05)

Nijedna nova dešifrirana stranica nije objavljena.
- **Dukotah/cicada3301:** nema novih commitova nakon 2026-12-01.
- **open-liber-primus** (v2.0, 2026-12-01): 84 „class testa" koji isključuju cijele klase šifri; glavni otvoreni trag je manjak dvojki, a najbolja hipoteza collision-retry pravilo (kod nas E18 i E23). Imaju otvoren zadatak „Doublet rate by boundary type" (prijedlog #303) — to je upravo naš **E17** (dvojke preko prijeloma retka, stranice, rečenice).
- **Pastebin, 12. 11. 2026** („Fable 5.2", AI): već navodi **15,5 % dvorunskih riječi naspram 24,1 %** i rjeđe točke u neriješenom dijelu — naš **E15 nije nov**, nego neovisna reprodukcija.
- **ozkilim/liber-primus** (swarm, 29. 11.): ideje „osnovni ključevi" i „podrijetlo manjka dvojki" označene kao mrtve.
- **2retooz… 27 × 27** (zadnja izmjena 22. 11.): i dalje tvrdnja o čitanju str. 0–2 putanjom kroz 27 × 27; bez neovisne potvrde (prompt §8B).
- **fabmas787/trithemius** (2. 12.): alati (C99 engine, solveri), bez tvrdnje o rješenju.
- GitHub API za tuđe repozitorije nije dostupan iz ove sesije; repozitoriji su pregledani kloniranjem.

## 25. Sljedeći koraci (nakon ciklusa 10)

1. **E23b:** proširiti Δ-test na druge „matematičke" tokove (Fibonacci mod 29, svaki n-ti prosti, φ(n), π(n), znamenke) — brz, o ključu neovisan filtar koji kaže koje obitelji uopće mogu dati ravan Δ.
2. **E9 + E23 kao par filtara:** kandidat ključ mora dati ravan Δ (E23) i prosti potpis rečenica (E9/E13b).
3. Pregledati `open-liber-primus` class testove i usporediti s našim isključenjima.

# CIKLUS 11 — Δ-filtar za matematičke nizove i screen preživjelih

## 26. E23b — koje obitelji ključeva uopće mogu dati ravan Δ? — POTVRĐENO (analitički filtar)

**Metoda.** Ako je ključ aditivan (P = C ∓ K), vrijedi Δ = ΔP ± Δk, gdje je Δk razlika susjednih elemenata ključa. Raspodjela Δ je konvolucija engleske raspodjele ΔP (runski W&P) i raspodjele Δk. Očekivani χ²(Δ = 1..28) ≈ 27 + λ, λ = T · 28 · Σ (q_d − 1/28)², T = 12.815. Analitika je validirana simulacijom: φ prostih analitički 105, simulirano 125 ± 18 (analitika je konzervativna); Fibonacci 146 / 154 ± 10; slučajni ključ 27 / 25 ± 6. **LP2: 41,4.**

| obitelj ključa | očekivani χ² | ocjena |
|---|---|---|
| n², trokutni, σ(n), φ(n), pₙ², 2ⁿ, slučajni | 27–29 | spojivo |
| running key LP1 / engleski, svaki 5. i 7. prosti | 32–35 | spojivo |
| znamenke e i π (baza 10), svaki 3. prosti, d(n) | 41–52 | spojivo |
| svaki 2. prosti, razmaci prostih, pₙ od p ≈ 10⁶ | 60–80 | granično |
| **pₙ, pₙ − 1 (φ prostih), Fibonacci, Lucas, 3301ⁿ, π(n), n** | **105–1.517** | **ODBAČENO** |

**Zaključak.** Bez ikakvog dekodiranja isključene su kao aditivni ključ LP2 (uz engleski otvoreni tekst) upravo obitelji koje se u zajednici najčešće testiraju: **uzastopni prosti brojevi i φ prostih (metoda stranice AN END), Fibonacci, Lucas, progresivni Cezar, potencije 3301, π(n)**. Vrijedi i uz collision-retry pravilo (E23). Filtar ne ovisi o F-interrupterima, dekoderu ni početnom pomaku, osim kod prostih brojeva vrlo velikog početka.
**Ograničenje.** Pretpostavlja aditivnu šifru (Vigenère/Beaufort) i engleski Runeglish; ne vrijedi za nelinearne operacije ni za ključ koji se ne troši jednoliko.

## 27. E24 — screen obitelji koje prolaze filtar — ODBAČENO U TESTIRANOM MODELU

E13b instrument (F-odluke engleskim beamom; prosti zbrojevi rečenica + LM), 12 obitelji (φ(n), σ(n), d(n), n², trokutni, pₙ², svaki 3./5./7. prosti, 2ⁿ, znamenke π i e), početni pomaci 0–499 (2ⁿ: svih 28), ±: **11.056 konfiguracija**.
- Najbolji prime-rate: 0,223 (svaki 7. prosti, z = +3,6); najbolji LM: −8,769 (d(n), z = +3,9). Bonferroni p ≈ 1 / 0,67.
- Ispravan ključ: ≈ 0,44 / ≈ −4,7. → **Nijedna obitelj nije ključ** (aditivno, kontinuirano, uz ᚠ-interruptere).

## 28. Stanje i sljedeći koraci (nakon ciklusa 11)

Kombinacija E23b (filtar bez dekodiranja) i E24 (dekodiranje preživjelih) zatvara „jednostavne matematičke nizove kao aditivni ključ" za cijeli LP2. Ono što preostaje u skladu je sa svim mjerenjima:
- **ključ koji izgleda slučajno** (OTP, hash ili PRNG izlaz, ključni tekst nepoznat), uz collision-retry pravilo (E18, E19) — u skladu s ravnim Δ, IoC-om i 0,67 % dvojki;
- **neaditivne ili višeslojne operacije**, na koje Δ-filtar ne primjenjuje.

Sljedeći koraci:
1. **E25 — 512-bitni hash i AN END:** provjeriti hipotezu da je ključ LP2 izveden iz kriptografske hash funkcije (npr. iterirani SHA-512/whirlpool niz bajtova mod 29) — testirati poznate sjemenke (naslovi, 3301, 1033, „DIVINITY", LP1 tekst) kroz Δ-filtar i E13b.
2. Pregled class testova open-liber-primusa i dopuna naših isključenja u njihovom formatu (lokalno, bez objave).

# CIKLUS 12 — ključ iz hash funkcija i usporedba s open-liber-primusom

## 29. E25 — ključ izveden iz kriptografske hash funkcije — ODBAČENO U TESTIRANOM MODELU

**Model.** Ključni tok = bajtovi hash funkcije pretvoreni u 0–28:
- **Sjemenke (31, unaprijed popisane):** 3301, 1033, DIVINITY, CIRCUMFERENCE, FIRFUMFERENFE, INTUS, LIBER PRIMUS, PARABLE, AN END, INSTAR, EMERGENCE, KOAN, naslovi LP1, CICADA(3301), PRIMES, TOTIENT, TRUTH, SELF, PILGRIM, SHED, MOBIUS, DEEP WEB, WISDOM, ENLIGHTENMENT te **512-bitni hash sa stranice AN END** (`36367763ab73…c2a8b4`, provjeren u scream314 i relikd transkripciji).
- **Kodiranje:** velika slova, mala slova, runski UTF-8 (pretvorba po pravilu E10), za hash i 64 sirova bajta.
- **Funkcije:** SHA-512, SHA-256, SHA-1, MD5, SHA3-512, BLAKE2b. *Whirlpool nije dostupan u ovom okruženju.*
- **Načini:** CTR = H(sjemenka ‖ i), CHAIN = H(H(…)).
- **Preslikavanje bajtova:** b mod 29; odbacivanje b ≥ 232 (nepristrano); heksa-znamenke 0–15.
- **Smjer:** P = C ∓ K.

**Kontrola:** riješeni tekst šifriran ključem DIVINITY/SHA-512/CTR/odbacivanje, s interrupterima → dekodirano **100 %**, LM −4,66 ✔. Takva šifra ima ravan Δ (χ² 21,5), dakle hash ključevi prolaze E23 filtar i moraju se dekodirati.

**Rezultat.** **6.552 konfiguracije.** Raspodjela rezultata identična je nullu: prime 0,131 ± 0,025 (null 0,132 ± 0,025), LM −8,872 ± 0,027 (null −8,873 ± 0,027). Najbolji prime 0,234 (z = +4,0, Bonferroni p ≈ 0,18); najbolji LM −8,781 (z = +3,4, Bonferroni p ≈ 1). Nijedna sjemenka ni funkcija nije ključ.
**Ograničenja.** Prostor mogućih sjemenki je neograničen; testiran je samo popis tematskih riječi. Nisu testirani HMAC, KDF-ovi ni Whirlpool (algoritam „deep web" hasha u Cicadinim materijalima nije potvrđen). Pretpostavlja se aditivna šifra i trošenje ključa rune po runu.

## 30. Usporedba s open-liber-primus class testovima (lokalno, bez objave)

Pregledana su njihova **162 class testa** (v2.0, 2026-12-01). Statistike koje koriste: **doublets** (62), **periodic_ioc** (60), **ioc** (32), **lag_z** (8). Ishod: 110 isključeno, 52 neisključeno. Testirane klase: ponavljajući ključ (Vigenère, Quagmire, sa i bez F-pravila), autokey (otvoreni tekst / ciphertext, lag 1–20), difference/chain šifre, linearne rekurencije, tokovi prostih brojeva i φ (sa i bez collision-retry pravila), Gronsfeld/Gromark.

| naš rezultat | imaju li ga? | odnos |
|---|---|---|
| E23/E23b Δ-filtar (prosti, φ, Fibonacci, Lucas, 3301ⁿ, π(n)… isključeni po raspodjeli Δ) | **ne** (nema Δ statistike) | njihova klasa „tokovi + collision retry" je kod njih *neisključena* (doublets p = 0,32; IoC prolazi); **naš Δ-test je isključuje** za početak ispod p ≈ 2·10⁶ |
| E9/E11/E13b prosti zbrojevi rečenica kao validator | ne | nov, o LM-u neovisan kriterij |
| E17 dvojke preko prijeloma retka/stranice | otvoren zadatak (prijedlog #303) | mi imamo rezultat: 4/539 (0,74 %), p = 4·10⁻⁵ |
| E18c fallback mijenja ≈ 3 % pozicija → screenovi robusni | ne | dopuna njihovoj collision hipotezi |
| E19 T7 osjetljiv na outliere (Pearson 0,38 → 0,09) | ne (T7 je Dukotahov) | — |
| E15 manjak dvorunskih riječi | Pastebin 12. 11. (nije njihov) | neovisna reprodukcija |
| E8/E14a per-word ključ i bijekcija | djelomično (periodic_ioc s resetom) | naši testovi oblika D_k pokrivaju i neperiodične per-word bijekcije |
| E25 hash ključevi | ne vidim class test | nov negativan rezultat |

## 31. Stanje nakon 12 ciklusa (djelomično zastarjelo — vidi §36)

**Isključeno (aditivni ključ, engleski otvoreni tekst):** sve testirane matematičke obitelji (E11, E13, E17, E23b, E24), LP1 tekst u svim poravnanjima (E21, E22), brojevi iz LP1/LP2 (E21), gematrijski pokazivači (E17c), izbor operacije po prethodnoj runi (E18b), tematski hash ključevi (E25), čista transpozicija i navigacija nad ciphertextom (E17).
**Što podaci dopuštaju:** šifrant je radio u vidljivom redoslijedu, s pravilom koje ≈ 81 % potencijalnih dvojki zamjenjuje znakom nalik svježem ključu, i s ključem koji izgleda slučajno (ravan Δ, ravan IoC). Ili je operacija neaditivna, ili je ključ iz izvora koji nije među testiranima (nepoznat tekst, sjemenka, PRNG).

**Mogući sljedeći smjerovi:**
1. **E26 — neaditivne operacije:** množenje mod 29 (afino s promjenjivim a, jer je 29 prost), potenciranje, permutacija abecede ovisna o ključu — prvo izvesti Δ-otiske tih obitelji (analogno E23b).
2. **E27 — PRNG-ovi:** Mersenne Twister, LCG-ovi, `rand()` iz glibc i PHP-a sa sjemenkama 3301/1033 i tematskim brojevima (Dukotah je testirao 32-bitne sjemenke za neke PRNG-ove — prvo provjeriti njihov ledger).
3. **E28 — Whirlpool i HMAC varijante E25**, ako se Whirlpool može instalirati (pip).

# CIKLUS 13 — svi smjerovi (E26–E29) i usporedba

## 32. E26 — učestalost ᚠ: pravilo „F otvorenog teksta = nešifrirani ᚠ" ne vrijedi za LP2 — POTVRĐENO

- U riješenim šifriranim stranicama svaki F otvorenog teksta napisan je kao nešifrirani ᚠ (WELCOME 11 F, KOAN 2: 2, AN END: 1 — beam je pronašao upravo toliko interruptera). Taj F u riješenom tekstu čini **1,57 %** runa.
- Uz to pravilo LP2 bi imao ≈ 1,57 % + 98,4 %/29 = **4,97 % ᚠ (≈ 643)**. Opaženo: **458 (3,54 %)**, gotovo točno 1/29 (447). **p = 2·10⁻¹⁵.**
- Isti argument isključuje **množenje mod 29** kao glavnu operaciju (0 je fiksna točka: F → ᚠ uvijek), kao i svaku operaciju u kojoj F otvorenog teksta ostaje ᚠ.
- **Posljedica:** LP2 (u cjelini) ne koristi konvenciju F-interruptera iz LP1, ili njegov otvoreni tekst gotovo nema slova F. U oba slučaja ispravno dekodiranje ne treba F-interruptere — to opravdava retry-dekoder bez njih (§33).

**Novi trag (POTENCIJALNO ZANIMLJIVO).** Udio ᚠ po `$`-sekcijama: 4,66 / 2,27 / 3,86 / 3,75 / 3,62 / 3,63 / 2,38 / 3,95 %. ᚠ je **najheterogenija runa od svih 29** (χ² = 16,6, df 7, p = 0,02; ostale rune medijan 5,0, max 12,3). Sekcija 0 (str. 0–2, 729 = 27² runa) ima višak (34 naspram 25; p = 0,05) — spojivo s F-interrupterima samo u toj sekciji; sekcije 1 i 6 imaju manjak (≈ 2,3 %).

## 33. Retry-dekoder — kritična rupa u svim ranijim screenovima

**Problem.** Ako šifrant kod dvojke pomakne ključ na sljedeći element (collision-retry koje troši ključ; open-liber-primus #25), svaki raniji dekoder — i naš E13b — s **pravim** ključem čita samo **3,5–4,4 %** runa, jer se nakon prvog ponavljanja trajno desinkronizira. To znači da su E11, E13, E17c, E21, E22, E24 i E25 bili slijepi za tu klasu šifri.
**Rješenje.** Beam dekoder bez F-interruptera s opcijama r = 0–3 ponavljanja na svakoj poziciji (opcija r je dopuštena samo ako je konzistentna: enc(p, K[j+t]) = C_{i−1} za sve t < r). Prva verzija (samo r ≤ 1) davala je 3,7–89 % jer dvostruka ponavljanja (~0,1 % pozicija) trajno desinkroniziraju.
**Kontrola:** 18 neovisnih šifriranja (q = 0,8075, oba smjera, slučajni ključevi): točno **98,8–100 %**, LM −4,66. Tako šifriran tekst ima 0,54–0,70 % dvojki — gotovo točno kao LP2 (0,67 %).

## 34. E27–E29 kroz retry-dekoder — ODBAČENO U TESTIRANOM MODELU

Null (300 slučajnih ključeva kroz retry-dekoder): prime 0,129 ± 0,025 (max 0,211), LM −8,862 ± 0,028 (max −8,785). Ispravan ključ: ≈ 0,44 / ≈ −4,7.

| smjer | što | konf. | max prime | max LM |
|---|---|---|---|---|
| **E27 PRNG** | MT19937 (numpy randint, numpy raw32, Python randrange, Python bits32), glibc `rand()` (TYPE_3), MSVC `rand()`, minstd, Java `nextInt(29)`; 330 sjemenki (0–299 i 30 tematskih: 3301, 1033, datumi i Unix vremena objava 2012–2014, prvih 4 bajta AN END hasha…) | 5.280 | 0,223 | −8,770 |
| **E28 Whirlpool** | 31 sjemenka × kodiranja × CTR/chain × 3 preslikavanja × ± | 1.092 | 0,251* | −8,741* |
| **E28 HMAC** | HMAC-SHA512/256, ključ × poruka iz 10 tematskih riječi | 720 | 0,223 | −8,768 |
| **E29 hash (ponovljeni E25)** | 6 funkcija kao u E25 | 6.552 | 0,246* | −8,766 |
| **E29 matematičke obitelji (ponovljeni E24)** | 12 obitelji, pomaci 0–498 | 5.556 | 0,206 | −8,772 |
| **E29 LP1 running key (ponovljeni E21)** | otvoreni tekst i ciphertext, pomaci korakom 2 | 5.414 | 0,217 | −8,763 |
| **ukupno ciklus 13** | | **24.614** | | |

Implementacije su provjerene: glibc `srand(1)` → 1804289383, 846930886, …; MSVC `srand(1)` → 41, 18467, 6334; Java `Random(42).nextInt(10)` → 0, 3, 8, 4, 0; Whirlpool("abc") počinje s 4E2448A4C6F486BB ✔.

\* **Provjera izdvojenih rezultata.** Whirlpool (sjemenka PARABLE, runski UTF-8, chain, heksa) 0,251 i SHA-1 (DEEP WEB, mala slova, chain) 0,246 provjereni su dekodiranjem sa širinom 32: pali su na **0,103** odnosno 0,229 uz LM −8,887 (ispod nulla); tekst je besmislen. Empirijski null (200.000 slučajnih tekstova): P(≥ 0,251) = 1·10⁻⁵ → u ≈ 25.000 testova očekuje se ≈ 0,25 takvih ishoda (P ≈ 0,22 da se pojavi barem jedan). Najbolji LM po Whirlpoolu (−8,741) ima prime 0,137. Pravi ključ bio bi visok po **oba** kriterija. → **slučajnost / fluktuacija beama**.

## 35. Usporedba svih smjerova (stanje nakon ciklusa 13)

| smjer | metoda isključenja | dekoder | ishod |
|---|---|---|---|
| uzastopni prosti, φ prostih, Fibonacci, Lucas, 3301ⁿ, π(n), n | Δ-otisak (E23/E23b), neovisan o dekoderu | — | **ODBAČENO** |
| φ(n), σ(n), d(n), n², trokutni, pₙ², svaki 3./5./7. prosti, 2ⁿ, znamenke π i e | dekodiranje | stari (E24) + **retry (E29)** | ODBAČENO |
| LP1 tekst kao ključ (kontinuirano, reset po stranici/sekciji, poravnanje) | dekodiranje | stari (E21, E22) + retry (E29, kontinuirano) | ODBAČENO (reset varijante samo starim dekoderom) |
| hash ključevi SHA-2/SHA-3/SHA-1/MD5/BLAKE2b | dekodiranje | stari (E25) + retry (E29) | ODBAČENO |
| Whirlpool, HMAC | dekodiranje | retry (E28) | ODBAČENO |
| PRNG-ovi (MT, glibc, MSVC, minstd, Java) | dekodiranje | retry (E27) | ODBAČENO (330 sjemenki) |
| množenje mod 29; „F = nešifrirani ᚠ" | učestalost ᚠ (E26) | — | **ODBAČENO** (p = 2·10⁻¹⁵) |
| afine/permutacijske šifre sa slučajnim parametrima | — | — | **NIJE TESTIRANO** (statistički neodvojive od OTP-a) |

## 36. Stanje i sljedeći koraci (nakon ciklusa 13)

**Najvažnije novo u ciklusu 13:** (1) ᚠ-test pokazuje da LP2 ne koristi F-interruptere kao LP1 (osim možda sekcije 0); (2) nijedan raniji dekoder nije mogao pročitati šifru s collision-retry pravilom koje troši ključ — sada postoji provjereni dekoder (≥ 98,8 %) i glavne obitelji su ponovno testirane njime. Ni s njim nema signala.
**Sljedeći koraci:**
1. **E30 — sekcija 0 (str. 0–2) zasebno:** jedina sekcija s viškom ᚠ; dekodirati je sa F-interrupterima i retry modelom zajedno, za sve dosadašnje obitelji ključeva (malo runa → brzo).
2. **E31 — ponoviti E22 (reset po stranici/sekciji, poravnanje) i E13c (φ/prosti s velikim pomacima) retry-dekoderom.**
3. Proširiti PRNG sjemenke (npr. 0–10⁵ za brze generatore) uz brzi IoC-prefiltar: s retry-dekoderom, ali širine 4.

# CIKLUS 14 — sekcija 0 zasebno (E30) i reset varijante retry-dekoderom (E31)

## 37. E30 — sekcija 0 (LP2 str. 0–2) s F-interrupterima i collision-retry zajedno — ODBAČENO U TESTIRANOM MODELU

**Zašto:** jedina sekcija s viškom ᚠ (34/729; E26) — ako ijedna sekcija koristi LP1 konvenciju F-interruptera, to je ona.
**Dekoder:** beam širine 16 s opcijama: obično / ᚠ kao interrupter (izlaz F, ključ stoji) / collision-retry r = 1–3 (ključ se troši).
**Kontrola:** 6 isječaka riješenog teksta duljine 729 (12–14 F), šifrirani s nešifriranim F i retry pravilom (φ i slučajni ključevi, oba smjera) → točno **99,0–100 %**, LM −4,3 do −4,8 ✔.
**Kriterij:** LM po runi (samo 9 rečenica, pa je prime-kriterij slab). Null: 600 slučajnih ključeva: −8,561 ± 0,102 (max −8,275).

| obitelj | konf. | max LM (z) |
|---|---|---|
| φ prostih, pomaci 0–2999 (ovdje *nisu* isključeni Δ-filtrom, jer je sekcija kratka) | 6.000 | −8,179 (+3,8) |
| pₙ mod 29, pomaci 0–2999 | 6.000 | −8,230 (+3,2) |
| 22 matematičke obitelji (uključujući Fibonacci, Lucas, n, π(n)…), pomaci 0–499 | 22.000 | −8,212 (+3,4) |
| LP1 otvoreni / prosta vrijednost / ciphertext, svi pomaci | 16.424 | −8,189 (+3,6) |
| 29 tematskih riječi kao Vigenère (uključujući VASUDEVA, ATMAN, BRAHMAN) | 460 | −8,212 (+3,4) |
| hash ključevi (7 funkcija uključujući Whirlpool) | 7.644 | −8,171 (+3,8) |
| PRNG (8 generatora × 330 sjemenki) | 5.280 | −8,209 (+3,5) |
| **ukupno** | **63.808** | **−8,171** (Bonferroni p ≈ 1) |

(U glavnoj datoteci `e30` hash obitelji nisu uključene radi brzine; puni run, uključujući hash, napravljen je zasebnom skriptom.) Ispravan ključ: LM ≈ −4,5. → Nijedna obitelj ne otvara sekciju 0, ni uz LP1 konvenciju F-interruptera ni uz collision-retry.

## 38. E31 — reset po stranici/sekciji i poravnanje retry-dekoderom — ODBAČENO U TESTIRANOM MODELU

Isto kao E22 (§22), ali retry-dekoderom (bez F-interruptera, jer E26 isključuje konvenciju na razini knjige). LP1 otvoreni tekst i ciphertext, pomaci korakom 3; poravnanje sekcija svi pomaci 0–149; ±. **8.420 konfiguracija.**
Null: 100 + 100 slučajnih ključeva s istom strukturom: prime 0,129 ± 0,024, LM −7,329 ± 0,031 (max −7,249).

| varijanta | max prime (z) | max LM (z) |
|---|---|---|
| reset po stranici, LP1 ciphertext | 0,234 (+4,4)* | −7,223 (+3,5) |
| reset po stranici, LP1 otvoreni | 0,223 (+4,0) | −7,218 (+3,6) |
| reset po sekciji, LP1 ciphertext | 0,217 (+3,5) | −7,217 (+3,4) |
| reset po sekciji, LP1 otvoreni | 0,206 (+3,1) | −7,209 (+3,7) |
| poravnanje sekcija (otvoreni / prosta vrijednost) | 0,200 / 0,183 | −7,246 / −7,244 |

\* Provjera: P(≥ 41/175) pod nullom = 1,2·10⁻⁴ (100.000 simulacija) → u 8.420 testova očekuje se ≈ 1,0 takav ishod; LM te konfiguracije (−7,322) jednak je srednjoj vrijednosti nulla. → slučajnost. Ispravan ključ: ≈ 0,44 / −4,4.

## 39. Ažurirana usporedba svih smjerova (nakon ciklusa 14)

| smjer | stari dekoder (F-interrupteri) | retry-dekoder (bez F) | F + retry (samo sekcija 0) | ishod |
|---|---|---|---|---|
| φ/prosti tokovi, Fibonacci, Lucas, n, π(n), 3301ⁿ | E13c | — | E30 | ODBAČENO (+ Δ-filtar za cijelu knjigu) |
| ostale matematičke obitelji | E24 | E29 | E30 | ODBAČENO |
| LP1 tekst kontinuirano | E21 | E29 | E30 | ODBAČENO |
| LP1 tekst reset po stranici/sekciji, poravnanje | E22 | **E31** | — | ODBAČENO |
| hash (SHA-2/3, SHA-1, MD5, BLAKE2b) | E25 | E29 | E30 | ODBAČENO |
| Whirlpool, HMAC | — | E28 | E30 (Whirlpool) | ODBAČENO |
| PRNG (MT, glibc, MSVC, minstd, Java) | — | E27 | E30 | ODBAČENO |
| tematske riječi kao Vigenère | E11 | — | E30 | ODBAČENO |
| množenje mod 29, „F = nešifrirani ᚠ" | učestalost ᚠ (E26) | | | ODBAČENO |

Sve obitelji koje smo definirali sad su testirane u oba modela trošenja ključa. Ukupno u ciklusima 9–14: ≈ 165.000 dekodiranja s kontrolama.

## 40. Stanje i sljedeći koraci (nakon ciklusa 14)

Ostale su samo hipoteze koje ovaj pristup ne može dohvatiti: ključ iz izvora koji nije na našim popisima (nepoznat tekst ili sjemenka) ili neaditivna / višeslojna operacija sa slučajnim parametrima. Daljnje „pogađanje izvora ključa" ima sve manju očekivanu vrijednost.
**Prijedlozi:**
1. **E32 — teorija sekcije 0:** 729 = 27² runa, višak ᚠ, i jedina sekcija na kojoj je postojao javni kandidat (27 × 27, §8B). Provjeriti kandidat 27 × 27 našim validatorima (Δ, ᚠ, LM, prosti zbrojevi), ako se dobije točan tekst i putanja.
2. **E33 — model „knjiga kao jednokratni ključ":** procijeniti, uz pretpostavku nepoznatog ključnog teksta, može li se iz same statistike LP2 (dvojke preko granica, lag-5, T7) zaključiti išta o *vrsti* ključnog teksta (npr. engleski running key je isključen u E14c; ostaje slučajni/strojno generiran ključ).
3. Zaključni sažetak projekta (jedna stranica), ako želiš zaustaviti ovaj smjer.

# CIKLUS 15 — kandidat 27 × 27 (E32), vrsta ključa (E33), pregled originalnih uputa

## 41. E32 — metoda 27 × 27 (2retooz, str. 0–2) nema dokaznu snagu — ODBAČENO kao dokaz dešifriranja

**Napomena o izvođenju:** njihov preuzeti C++ dekoder nije pokrenut (izvršavanje preuzetog koda nije dopušteno u ovoj sesiji). Umjesto toga metoda je implementirana neovisno prema njihovom Reportu 00 i **provjerena na njihovom primjeru**: red 14, čvor X–OE–X (st. 4–6) → ključ X–I–X → rotacija 2 → X–X–I; ciphertext st. 14–18 → **WEATHER** ✔. Matrica je identična našoj transkripciji (seg 0–2).
**Test slobode.** Ključ = bilo koji čvor od 3 susjedne ćelije (8 smjerova, središte sa ili bez φ, ključ bez 0): **6.552 različita ključa**. Ciphertext = bilo koji ravni niz duljine L (8 smjerova). Broji se koliko parova (ključ, niz) daje englesku riječ (5.000 najčešćih riječi runskog W&P):

| L | str. 0–2 | 16 drugih isječaka LP2 (729 runa) | 20 permutacija | analitički |
|---|---|---|---|---|
| 3 | 352.746 | — | 355.329 ± 3.241 | 354.827 |
| 4 | 30.783 | 31.519 ± 1.099 (4 isječka) | 30.643 ± 440 | 30.841 |
| 5 | 1.303 (rang 6/17) | 1.274 ± 56 | 1.284 ± 44 | 1.271 |
| 6 | 51 (rang 5/17) | 43 ± 7 | 40 ± 5 | 41 |

**Zaključak.** U *bilo kojoj* matrici od 729 runa — pa i u ispremiješanoj ili u drugom dijelu LP2 — ovom metodom postoji ≈ 350.000 engleskih riječi od 3 rune, ≈ 31.000 od 4, ≈ 1.300 od 5 i ≈ 45 od 6 runa. Objavljeno čitanje ima 39 blokova, većinom od 2–5 runa, pa se može sastaviti u bilo kojoj matrici. Stranice 0–2 nisu ni po čemu posebne (rang 5–6 od 17). Njihova pravila prijelaza sužavaju izbor, ali sami autori navode da je „izbor točne sljedeće lokacije otvoren problem". → Čitanje „As I go, the weather turns cold…" **nije dokaz dešifriranja** (u skladu s upozorenjem iz prompta §8B).

## 42. E33 — kakav mora biti ključ? (test neovisan o dekoderu) — POTVRĐENO

Simulacija: engleski otvoreni tekst + ključ tipa X + collision-retry koji troši ključ (q = 0,8075). Statistike: χ² učestalosti runa, χ² Δ₁, χ² Δ₂, udio dvojki. **LP2: 26,4 / 41,4 / 20,0 / 0,66 %.** (20 simulacija po tipu u punom runu.)

| tip ključa | unigram χ² | Δ₁ | Δ₂ | ocjena |
|---|---|---|---|---|
| slučajni uniformni, bajt mod 29, ključ 1–28 | 24–34 | 23–27 | 27–30 | spojivo (Δ₁ LP2 malo viši, z ≈ 2–3) |
| φ(n), σ(n), svaki 3./5./7. prosti, 2ⁿ | 26–48 | 25–48 | 26–56 | spojivo / granično |
| heksa-znamenke 0–15 | 92–103 | 28–32 | 30–33 | granično/odbačeno (unigram z ≈ 4–6) |
| **engleski running key** | **643–683** | 33–35 | 32–37 | **ODBAČENO** (z 11–14) |
| **LP1 running key** | **705–710** | 39–51 | 36–44 | **ODBAČENO** (z 15–22) |
| decimalne znamenke, znamenke π i e | 410–475 | 51–64 | 28–35 | ODBAČENO |
| d(n), n², trokutni, pₙ² | 320–985 | 25–52 | 27–67 | ODBAČENO |

**Zaključak.** Ključ LP2 (aditivna šifra, engleski otvoreni tekst) mora imati **gotovo uniformnu raspodjelu simbola i razlika**. **Bilo koji tekst na prirodnom jeziku kao running key isključen je samom učestalošću runa** (z > 10), neovisno o dekoderu, F-interrupterima, retry pravilu i poravnanju. To isključuje cijelu klasu „book cipher / ključni tekst iz neke knjige" (uključujući LP1, Blakea, Upanišade… ako su napisani Runeglishom). Spojivi ostaju strojno generirani ili visokoentropijski ključevi (OTP, hash, PRNG) i nekoliko matematičkih nizova koji su već dekodirani u E24/E29/E30 bez rezultata.
**Usputno:** Δ₁ raspodjela LP2 (χ² 41,4) malo je manje ravna nego što daje slučajni ključ s retry pravilom (≈ 25 ± 6; z ≈ 2–3). Najveća odstupanja: Δ = 9 (510) i Δ = 2 (503) iznad, Δ = 17 (401) ispod prosjeka 458. **POTENCIJALNO ZANIMLJIVO**, slabo.

## 43. Što su originalne upute (master prompt) predvidjele — i što se pokazalo

| uputa (master prompt) | što smo našli |
|---|---|
| §19 P17: „je li moguće da svi dosadašnji dekoderi imaju istu pogrešnu pretpostavku?" | **Da, dvije:** (1) F-interrupteri iz LP1 — LP2 ih nema (E26, p = 2·10⁻¹⁵); (2) ključ koji se ne troši kod ponavljanja — uz collision-retry stari dekoderi s pravim ključem čitaju 3,5–4,4 % (E33/retry). Oboje ispravljeno. |
| §8D (Round 48): „raniji dekoderi pod nekim modelima nisu uspijevali ni s pravim ključem; prvo poboljšati instrument" | Potvrđeno i popravljeno (retry-dekoder ≥ 98,8 %). |
| §4 (Faza 4): moguća objašnjenja manjka dvojki — „ograničenje ponavljanja izlaza; brisanje, preskakanje ili ponovno generiranje znakova" | Podaci podupiru **ponovno generiranje** znaka nalik svježem ključu u ≈ 81 % slučajeva (E18, E19); +1 korekcija (prompt) i svaki konstantni pomak odbačeni (E18a). |
| §19 P16: „čitamo li rune ispravnim redoslijedom?" | **Da** — potiskivanje dvojki vrijedi preko prijeloma retka (E17). |
| §19 P18: „više šifri s istim otiskom, a različitim mehanizmima" | Da za broj dvojki; Δ-raspodjela i učestalost runa ih razlikuju (E18a, E23, E33). |
| §19 P10: „jesu li svi dijelovi šifrirani istim algoritmom?" | Gotovo sve statistike homogene (E19, E20); iznimka je ᚠ po sekcijama (E26, p = 0,02). |
| §19 P14 i §13: „matematički odnos gematrije riješenih stranica i teksta" | Rečenice riješenog teksta imaju prost zbroj u 44 % slučajeva (8,7σ; E9) → validator (E11/E13b). |
| §8B: kandidat 27 × 27 — „može li se putanja definirati unaprijed?" | Ne: ista metoda daje jednako mnogo engleskih riječi u bilo kojoj matrici (E32). |
| §4 (Faza 4) signal na razmaku 5 | Postoji (p ≈ 0,001 vs M0), bez engleskog otiska; nije periodički ključ (E8, E12, E14). |
| §19 P6: T7 | Uglavnom dva duga područja bez dvojki; Pearson osjetljiv na outliere (E19). |

**Nije još napravljeno iz uputa:** §9 2048-bitni podaci (str. 49–51), §11 postupak iz poruke 2016. (464, kumulativno oduzimanje Fibonaccijevih vrijednosti), §10 prediktivna vrijednost magičnih kvadrata, §14F originalne slike (JPEG/DCT/OutGuess), §15 kalibracija lažnih pozitiva AI čitanja, §13 test „DIVINITY → 376 mod 29 = 28" na unaprijed odabranim riječima.

## 44. Sljedeći koraci (prijedlog nakon ciklusa 15)

1. **E34 — postupak iz 2016. (§11)** kao generator ključa: pronaći izvornu poruku u arhivi, rekonstruirati niz (464 → kumulativno oduzimanje Fibonaccijevih vrijednosti → prosti brojevi) i provući ga kroz E23b/E33 filtre te retry-dekoder.
2. **E35 — 2048-bitni podaci (§9):** učitati Dukotah `payload_resolved.bin`, provjeriti entropiju s korekcijom za malu veličinu uzorka, testirati kao ključ (256 bajtova → 0–28) za LP2 i kao RSA objekt.
3. **E36 — §13 test „DIVINITY → ᛠ":** unaprijed definirani popis naslova/ključnih riječi, raspodjela zbroj mod 29 i usporedba s nullom.
4. **E37 — slabo odstupanje Δ₁ (Δ = 2, 9, 17):** je li u nekoj sekciji jače i ponavlja li se u drugoj transkripciji.

# CIKLUS 16 — preostale točke iz originalnih uputa (E34–E37)

## 45. E34 — postupak iz 2016. i svi periodički ključevi uz collision-retry — ODBAČENO (bez dekodiranja)

**Što je „postupak 2016." iz uputa (§11).** U arhivi zajednice (Dukotah korpus, wiki) on odgovara konstrukciji Fibonaccijeve tablice sa str. 15: 3301 je **464.** prosti broj, a aₙ = |3301 − p(Fₙ + 1)| (provjereno u ciklusu 5). Tablica i njezine varijante daju **kratke periodičke ključeve** (16–25 elemenata). Dukotah je potpisanu poruku iz 2016. već testirao kao sjemenke/ključeve (R37-C1: 83 niza, 17.392 dekodiranja) i sve tri njezine rečenice („words are the map / meaning is the road / numbers are the direction", R9/R10) — negativno. Taj dio nismo ponavljali.
**Rupa koju smo zatvorili.** Periodički ključ uz collision-retry koje troši ključ pomiče fazu na ≈ 2,8 % pozicija, pa ga klasični periodic-IoC testovi (naši i tuđi) **ne vide**. Parovi (i, i + p) bez ponavljanja između njih (≈ 0,972ᵖ parova) i dalje nose engleski oblik razlika. **Test oblika** globalnih razlika na lagu p (kao E8, ali na cijelom toku), null: Markov s opaženom Δ₁:
- **Kontrole** (engleski + slučajni periodički ključ + retry): p = 8 → Z ≈ 18–19; 16 → 12; 25 → 10; 40 → 6; 60 → 0,5–2,6.
- **LP2:** najveći Z = **2,2** (p = 10); 95. percentil maksimuma nulla ≈ 2,9–3,2.
→ **Periodički ključ bilo kojeg sadržaja s periodom ≤ 40 isključen je i uz collision-retry** (uključujući tablicu sa str. 15, kvadrat SOME WISDOM, tematske riječi, „464"-nizove). Periodi > 50 nisu pokriveni ovim testom.
**Usputno (POTENCIJALNO ZANIMLJIVO, slabo):** na lagu 3 oblik je *suprotan* engleskom (Z = −3,3; family-wise dvostrano p = 0,06). Isti predznak bio je i unutar riječi u E8 (k = 3: −2,46). Najveći manjkovi su upravo na D₃ = 15 i 14, koje su u engleskom među najčešćima.

## 46. E35 — 2048-bitni podaci (str. 49–51) — ODBAČENO kao ključ i kao RSA potpis; statistički slučajni

Izvor: Dukotah `payload_resolved.bin` (256 B, SHA-256 `3b9b07d9…`; tri ispravljene ćelije prema A-04).
- **Statistika naspram 20.000 slučajnih 256-bajtnih uzoraka:** 161 različita vrijednost (slučajni 162,0 ± 5,0), empirijska entropija 7,170 bit/bajt (7,175 ± 0,053 — **ispravna usporedba**, ne s 8 bita), serijska korelacija −0,041 (−0,004 ± 0,062), udio jedinica 0,497. Sve p > 0,5 → **neodvojivo od slučajnih bajtova** (u skladu s šifratom, ključem ili hashom).
- **Kao cijeli broj:** big-endian je paran (2048 bita; mali faktori 2, 3, 7, 13, 29, 179), dakle **nije RSA modul**; little-endian neparan, složen. Nije prost.
- **Kao RSA potpis Cicadinim javnim ključem** (4096-bitni glavni ključ i podključ, e = 65537, iz `cicada-3301-pubkey`): s^e mod n nema PKCS#1 v1.5 strukturu (00 01 FF…) ni u BE ni u LE → **nije sirovi RSA potpis tim ključem**. gcd s n = 1.
- **Kao ključ za LP2** (retry-dekoder): b mod 29, odbacivanje b ≥ 232, heksa-znamenke; izravno i obrnuto; svi pomaci; ± — **3.996 konfiguracija**, prime 0,130 ± 0,025 (max 0,223), LM −8,860 ± 0,027 (max −8,786) — identično nullu.
**Ograničenja:** ne isključuje RSA šifrat za nepoznati ključ ni hibridnu enkripciju; ne isključuje drugu interpretaciju baze-60 ćelija.

## 47. E36 — „DIVINITY → 376 mod 29 = 28 (ᛠ)" — ODBAČENO kao obrazac

Unaprijed popisanih 18 naslova/ključeva (A WARNING, WELCOME, SOME WISDOM, A KOAN, THE LOSS OF DIVINITY, AN INSTRUCTION, AN END, PARABLE, INTUS, DIVINITY, CIRCUMFERENCE, FIRFUMFERENFE, LIBER PRIMUS, WELCOME PILGRIM, INSTAR, EMERGENCE, TOTIENT, PRIMES). Ostatak 28 javlja se **1/18** (null 0,40 ± 0,63; p = 0,34). Prostih zbrojeva 6/18 (null 3,75; p = 0,15), emirpova 2 (p = 0,09). → DIVINITY → ᛠ je pojedinačna podudarnost.
*Zanimljivost (post hoc, nije testirana):* **AN END = TOTIENT = 311** (prost i emirp) — naslov stranice dešifrirane totient metodom ima isti gematrijski zbroj kao riječ TOTIENT.

## 48. E37 — slabo odstupanje Δ₁ — NEPOTVRĐENO (vjerojatno slučaj)

- χ²(Δ = 1..28) = 41,4, p = 0,038; Δ = 2: 504, Δ = 9: 510, Δ = 17: 404 (očekivano 460).
- Raspodjela Δ **homogena po sekcijama** (χ² = 207, df 189, p = 0,18); odstupanja su raspršena (Δ = 9 jače u sekcijama 0 i 7, Δ = 17 niže u 1, 6 i 7).
- relikd i krisyotam transkripcija **identične su u svih 12.956 runa**, pa to nije neovisna provjera transkripcije (obje potječu iz iste master-transkripcije). Za neovisnu provjeru trebalo bi čitanje originalnih slika.

## 49. Stanje nakon 16 ciklusa (djelomično zastarjelo — vidi §55)

Sve točke iz originalnih uputa koje se mogu provesti bez obrade slika sada su obrađene (vidi §43). Iz uputa ostaju:
- **§14F originalne slike** (JPEG/DCT/OutGuess, crvena tinta, geometrija) — zahtijeva preuzimanje slika iz arhive; Dukotah je OutGuess i dio slikovnih analiza već pokrio.
- **§15 kalibracija lažnih pozitiva AI čitanja** — metodološki, bez izgleda za dešifriranje.
- **§12 Advaita/Vedānta** — upute same daju nizak prioritet; E33 isključuje svaki tekst na prirodnom jeziku kao running key.

**Mogući daljnji smjerovi (moj prijedlog):**
1. **E38 — lag-3 anomalija:** provjeriti je li stvarna (podjela na polovice, po sekcijama) i koji mehanizam daje anti-engleski oblik na lagu 3.
2. **E39 — neovisna transkripcija iz slika** za nekoliko stranica (OCR/ručna provjera spornih runa), jer su sve korištene transkripcije iste.
3. **Zaključni sažetak projekta** — jedna stranica s najjačim rezultatima, isključenjima i otvorenim pitanjima.

# CIKLUS 17 — lag-3 (E38), originalne slike, nove analize (E40–E42)

## 50. E38 — anomalija na lagu 3 — POTENCIJALNO ZANIMLJIVO (ponovljena u polovicama, mehanizam nepoznat)

- Z₃ (oblik razlika na lagu 3 naspram engleskog): cijela knjiga **−3,1 do −3,3**; str. 0–26: −1,9 / −2,0; str. 27–54: −2,7 / −2,8; parne stranice −2,6 / −3,0; neparne −1,5 / −1,7. **Isti predznak u svim neovisnim polovicama.**
- Jače unutar riječi (T₃ = −3,2·10⁻⁴) nego preko granica (−1,4·10⁻⁴).
- **Mehanizmi koji je NE objašnjavaju:** engleski + slučajni ključ bez retry (Z₃ ≈ 0,0 ± 0,9), s collision-retry (−0,0 do −0,5 ± 0,8–1,3), s redraw (−0,5 do −0,8 ± 0,7–1,0). Ciphertext autokey s lagom 3 (C_i = C_{i−3} ± P_i): korelacija s otiskom +0,19 / +0,11 (z ≈ +1,0 / +0,6) — ne objašnjava.
- Korelacija odstupanja D₃ s engleskim profilom razlika: **r = −0,61** (null +0,01 ± 0,20; z = −3,2). Najveći manjkovi su na D₃ = 15 i 14 — upravo vrijednostima koje su u engleskom česte na lagu 3.
- Family-wise (lagovi 2–60, dvostrano): p ≈ 0,06. → Nije potvrđeno, ali je postojano; vrijedi ga modelirati (vidi §55).

## 51. Originalne slike — autentičnost i struktura datoteka (I1–I3)

**Izvor:** cijhho123/cicada3301 „liber primus images full" (75 slika, kombinirana numeracija 00–74; LP2 str. n = 17 + n). **74/75 SHA-256 podudara se s Dukotah manifestom** (iznimka: LP1 str. 04). **Svih 56 relikd LP2 slika bajt-identično je originalima.**
- **Dimenzije:** svih 75 slika 2400 × 3600; DPI 400 (66) ili bez oznake (9). Bez komentara, nijedna progresivna.
- **Dvije skupine kodiranja (novo, iz metapodataka):**
  - **boja** (2 kvantizacijske tablice, 4:2:2, IJG kvaliteta ≈ 92): LP2 str. 0–15, 22, 23, 26, 27, 32–40, 49, 53–57;
  - **sivo** (1 tablica, kvaliteta ≈ 92): LP2 str. **16–21, 24, 25, 28–31, 41–48, 50–52** (23 stranice; uključuje str. 50 s brojevima).
  - LP2 str. 0–15 su **sve** u boji (i bez crvenog), a od str. 16 nadalje u boji su samo stranice s crvenim → upućuje na **dvije serije obrade** pri izradi knjige.
  - LP1 stranice imaju miješane kvalitete (99 / 75 / 92).
- **Podaci nakon EOI:** samo LP1 05.jpg (72.700 B) — već dokumentirano kod Dukotaha (TRAILING-DATA).
- **Crvena tinta** (LP2): str. 0, 3, 6, 7, 8, 15, 23, 27, 33, 39, 40, 53, 54, 56, 57 — **točno se podudara** s Dukotahovim popisom stranica s crvenim inicijalom (R22-D) → neovisna potvrda. Na str. 33 crveni su inicijal i prve rune odlomka (naslovi), uz crvene točkaste separatore. Klinasti znakovi na dnu str. 33 već su dokumentirani i testirani (Dukotah B2) — negativno.

## 52. E40 — razlikuju li se skupine stranica iz metapodataka slika? — NEPOTVRĐENO (slabo)

Grupe definirane **samo iz slika** (neovisno o tekstu). Null: slučajni skup stranica iste veličine.
| usporedba | dvojke | udio ᚠ | dvorunske riječi | učestalost runa (χ²) |
|---|---|---|---|---|
| sive (22) naspram boje (33) | p = 0,56 | **+0,66 pp, p = 0,045** | p = 0,56 | **p = 0,03** |
| LP2 0–15 naspram 16–55 | p = 0,16 | p = 0,95 | p = 0,21–0,28 | **p = 0,006–0,02** |
U seriji 0–15 najviše odstupa runa **X** (4,36 % naspram 3,20 %, z = 3,25). Uz ≈ 12 testova ništa ne preživljava strogu korekciju. Ukupno su učestalosti runa homogene po stranicama i sekcijama (vidi E41).

## 53. E41 — „preuniformnost" raspodjele runa po stranicama — NEPOTVRĐENO

χ²(55 stranica × 29 runa) = **1.351** uz df 1.512 — manje varijacije nego slučaj (iid: 1.509–1.514 ± 50–58, p = 0,005–0,02). Ali mehanizam protiv dvojki sam smanjuje varijaciju: M0 1.425 ± 53 (p = 0,09); engleski + slučajni ključ + retry 1.419–1.436 ± 44–50 (p = 0,045–0,07). → Uglavnom objašnjeno mehanizmom; ostatak je slab.

## 54. E42 — linearne rekurencije 2. reda (lagged Fibonacci) kao ključ — ODBAČENO za male lagove

k_i = a·k_{i−j} + b·k_{i−k} (mod 29), a, b = ±1, j < k ≤ 40 (3.120 kombinacija; uključuje Fibonacci i Lucas). Test bez ključa: IoC kombinacije C_i − a·C_{i−j} − b·C_{i−k} unutar stranica; null Markov, max-stat.
- **Kontrole** (engleski + LFG ključ + retry): (1, 2) → z ≈ 110–117; (3, 7) → 10–16; (5, 17) → 5,5–7,4; (13, 31) → 5,5.
- **LP2:** najveći z = 4,01 (24, 30, +, +) uz 300 null uzoraka (max-stat 4,53 ± 0,50) → **family-wise p = 0,86**. S 60 uzoraka isprva je izgledalo kao 5,12 — pouka o kalibraciji. Polovice za (24, 30): +1,5 / +3,3.
→ Isključeni su LFG ključevi s k ≲ 15 (snaga z ≥ 10); za veće lagove snaga je umjerena (z ≈ 5–7), pa ostaje mogućnost.

## 55. Prijedlozi (nakon ciklusa 17) — izvršeni u ciklusu 18

**Slike (najveća vrijednost):**
1. **E43 — neovisna transkripcija iz slika (template matching):** obje korištene LP2 transkripcije (krisyotam i relikd) identične su (E37). Segmentirati rune na nekoliko stranica, naučiti 29 predložaka iz stranica bez dvojbe, usporediti s transkripcijom i procijeniti stopu pogrešaka. Posebno provjeriti **86 dvojki**: ako su neke pogrešno transkribirane, mijenjaju se i dvojke i T7.
2. **E44 — crveni naslovi:** izdvojiti crvene rune svake sekcije (naslov i inicijal) i testirati ih kao zasebne kratke tekstove (u LP1 naslovi su šifrirani istim ključem kao tijelo).
3. **E45 — serije izrade:** LP2 0–15 i 16–55 obrađene su različito; usporediti font i položaj runa (širina retka, razmaci) između serija.

**Statistika:**
4. **E46 — model lag-3:** pretražiti obitelji generatora (filtar s memorijom 3, LFG s retry, dvije rune po koraku) koje istovremeno daju Z₃ ≈ −3, 0,67 % dvojki i lag-5 unutar riječi.
5. **E47 — LFG s velikim lagovima** (k > 15) dekodiranjem: za LFG je ključ određen s k početnih vrijednosti — prevelik prostor za grubu silu, ali se može tražiti *linearnom algebrom* nad pretpostavljenim isječcima otvorenog teksta (cribovi iz riječi poput THE, AND).

# CIKLUS 18 — svi prijedlozi iz §55 (E43–E47) i ukupna analiza

## 56. E43 — neovisna provjera transkripcije iz originalnih slika — POTVRĐENO (transkripcija je točna)

**Metoda (vlastiti kod):** uklanjanje velikih komponenti (ilustracije, ukrasni križevi, veliki inicijali) → retci iz vodoravne projekcije → glifovi (spojene komponente, visina > 0,5 retka) → prihvaćeni samo retci u kojima je broj glifova jednak broju runa u transkripciji → glif 24 × 32 → klasifikacija najbližim centroidom naučenim **na drugim stranicama** (leave-one-page-out).
- **Pokrivenost:** 36/55 stranica, 333/594 redaka, **7.409 runa (57 % LP2)**. Na ostalima segmentacija ne uspijeva zbog ilustracija.
- **Slaganje: 99,42 %**; nakon isključenja 2 retka s pomakom segmentacije (str. 13 i 46, redak 5) **99,973 %**. Preostala 2 neslaganja (str. 11, redak 5, položaji 22–23) pregledana su vizualno: na slici je **ᛟ·ᛞ, točno kao u transkripciji** — artefakt (ostaci grančice ilustracije na kraju retka).
- **Stvarnih grešaka transkripcije: 0 od ≈ 7.360 provjerenih runa** (95 % gornja granica stope grešaka ≈ 0,04 %).
- **Sve 47 dvojke** u provjerenim retcima potvrđene su slikom (obje rune). → **86 dvojki i T7 nisu artefakt transkripcije.**

## 57. E44 — crveni naslovi — POTVRĐENO (struktura), ODBAČENO (kao kratki tekstovi s jednostavnim ključem)

- Crvene rune pročitane **izravno iz slike** klasifikatorom iz E43 i locirane u transkripciji: **13 od 17 skupina točno (razlika 0)**, ukupno 14 pouzdano (s razlikom ≤ 1). To je druga neovisna potvrda transkripcije (crvene rune nisu bile u skupu za učenje).
- Naslovi uvijek počinju **odmah iza crvenog inicijala** (runa 1 stranice): str. 0 (12 runa), 3 (15), 8 (11), 15 (9), 23 (15), 27 (18), 33 (9 i drugi naslov na runi 92), 40 (7), 54 (8); str. 6 naslov na runi 72. **Str. 53 ima cijeli crveni odlomak od 50 runa (rune 129–178).**
- **Naslovi kao zasebni tekstovi** (ključ kreće od naslova): Cezar/Atbash, 24 tematske riječi, φ/p tok s pomacima 0–299, ± — svih 14 skupina na razini nulla iste duljine. Najbolji str. 40 („PLYTHEARTHEO", −3,44 naspram −4,11 ± 0,21) je besmislen; uz 14 naslova očekivano.

## 58. E45 — tipografija dviju serija izrade — ODBAČENO (nema razlike)

Visina runa 114 / 112 px, širina 43,8 / 43,1, razmak redaka 188 / 189 px — **isti font i raspored** u seriji LP2 0–15 i 16–55 (p = 0,05–0,6). Sive stranice imaju više runa po retku (22,5 naspram 21,2; p = 0,0002), ali to je posljedica ilustracija koje na stranicama u boji sužavaju tekst. Dvije serije razlikuju se samo u načinu spremanja JPEG-a, ne u slaganju teksta.

## 59. E46 — mehanizam za lag-3 anomaliju — NIJE PRONAĐEN

Engleski + slučajni ključ + retry, uz mehanizam primijenjen s vjerojatnošću ε = 0,05 / 0,15:
| mehanizam | Z₃ |
|---|---|
| ciphertext autokey (C_i += C_{i−3}) | −0,2 … +0,5 |
| plaintext autokey (± P_{i−3}) | −0,5 … +1,3 |
| ključ ponovljen s laga 3 (K_i = K_{i−3}) | +0,5 … +3,0 (pogrešan predznak) |
| ključ negiran s laga 3 (K_i = −K_{i−3}) | −1,9 … −0,1 |
| kompenzacija razlike | +0,4 … +1,8 |
LP2: Z₃ = −3,3. Nijedan jednostavan mehanizam ne daje −3 bez narušavanja drugih statistika. Uz family-wise p ≈ 0,06 **najvjerojatnije je slučajno odstupanje**.

## 60. E47 — lagged Fibonacci s velikim lagovima (k ≤ 100) — NEODLUČENO (test nema snage)

Test omjera vjerodostojnosti s engleskom raspodjelom kombinacije P_i − a·P_{i−j} − b·P_{i−k}: 19.800 kombinacija; LP2 max z = 3,86 (6, 78, −, −), null max-stat 3,95 ± 0,28 → **p = 0,61**. **Ali kontrole s retry pravilom:** (1, 2) → 13,8; (3, 7) → 3,8; (5, 17) → 2,8; (13, 31) → 2,6; (24, 55) → 0,9; (40, 97) → 0,8. Collision-retry pomiče fazu na ≈ 2,8 % pozicija, pa linearne veze preko > 30 pozicija gotovo nestaju. IoC test iz E42 jači je za male lagove. **Zaključak:** LFG s k ≲ 15 isključen (E42); s većim lagovima uz retry **ne može se isključiti testom bez ključa**.

## 61. UKUPNA ANALIZA nakon 18 ciklusa

### 61.1 Što sada pouzdano znamo o LP2 (neovisno o ključu)
1. **Transkripcija je točna** (0 grešaka u ≈ 7.360 runa; dvojke potvrđene; crvene rune neovisno pročitane) — E43, E44.
2. **Šifrant je radio u vidljivom redoslijedu**, redak po redak, stranicu po stranicu — E17.
3. **Pravilo protiv dvojki:** ≈ 81 % potencijalnih dvojki zamijenjeno je znakom nalik svježem ključu; preživljavanje je bez strukture — E18, E19.
4. **Nema LP1 konvencije F-interruptera** — E26.
5. **Ključ je visokoentropijski:** učestalost i razlike runa ravne su kao kod slučajnog ključa (E23b, E33). Isključeni su: svaki prirodni jezik kao running key, uzastopni prosti brojevi i φ, Fibonacci i Lucas, periodički ključevi s periodom ≤ 40 (i uz retry), LFG s malim lagovima.
6. **Testirane konkretne obitelji ključeva** (≈ 170.000 dekodiranja s kontrolama, oba modela trošenja ključa): matematički nizovi, LP1 u svim poravnanjima, brojevi iz knjige, hash funkcije (uključujući Whirlpool i HMAC), PRNG-ovi (MT, glibc, MSVC, minstd, Java), 2048-bitni podaci, tematske riječi, naslovi — **ništa**.
7. **Otvoreni tekst** (ako je LP2 pisan kao LP1) trebao bi imati proste zbrojeve rečenica (E9) i manje dvorunskih riječi od LP1 (E15).

### 61.2 Slabi tragovi (nijedan ne preživljava strogu korekciju)
lag-5 unutar riječi (E12; p ≈ 0,001 naspram M0, ali bez engleskog otiska) · lag-3 anti-oblik (E38/E46; p ≈ 0,06) · T7 (E19; Pearson ovisan o outlierima, Spearman p ≈ 0,006) · heterogenost ᚠ po sekcijama (E26; p = 0,02) · višak X u seriji 0–15 (E40) · preuniformnost (E41; p ≈ 0,05–0,09).

### 61.3 Što to znači
Statistički otisak LP2 **odgovara jednokratnom ključu (ili kvalitetnom kriptografskom toku) s pravilom protiv dvojki**. Za takvu šifru vrijedi Shannonov rezultat: **bez ključa ili njegova izvora otvoreni tekst se ne može dobiti statističkom kriptoanalizom**, ma koliko dobar bio dekoder. Svi naši negativni rezultati dosljedni su toj slici. Mogućnost rješenja ovisi samo o tome je li ključ **izveden iz nečega dostupnog** (artefakt iz Cicadinih materijala, sjemenka, tekst ili postupak koji još nije pogođen) ili je doista slučajan.

### 61.4 Preporuke
1. **Najveća preostala vrijednost:** sustavno provući **sve binarne i tekstualne artefakte iz Cicadinih materijala 2012–2017** (OutGuess izlazi, potpisane poruke, MP3, onion stranice, brojevi iz LP2) kroz E33 filtar (je li tok dovoljno ravan) i retry-dekoder. To je jedini razred izvora ključa koji je i uvjerljiv i još nije sustavno testiran ovim instrumentima.
2. Prestati s „pogađanjem" matematičkih nizova i tekstova — ti razredi su statistički isključeni (E23b, E33, E34).
3. Zaključni sažetak projekta (jedna stranica) za arhivu.

# CIKLUS 19 — E48: Cicadini artefakti 2012–2017 kao izvor ključa (preporuka §61.4/1)

## 62. E48 — artefakti kao ključni tok — ODBAČENO U TESTIRANOM MODELU

**Hipoteza:** ključ LP2 je niz bajtova iz nekog Cicadinog artefakta („the key is all around you”), preslikan u 0–28.
**Izvori (lokalni Dukotah korpus A, 224 datoteke + 75 originalnih LP slika):** MP3 *Interconnectedness* (6,65 MB; isti sadržaj kao heks u `_data-blob_.asc`), 3 potpisana LP hash-block payloada (991 B: izvorni + OutGuess 01/02), 2 GIF-a 2016–2017, svi PGP potpisi poruka 2012–2015 spojeni kronološki (28.672 B), 2048-bitni podaci (E35), entropijski dio (nakon SOS zaglavlja) svih 75 JPEG-ova LP-a.
**Preslikavanja bajta:** `mod` (b mod 29), `rej` (odbaci b ≥ 232), `b5` (bitovi u skupinama po 5, odbaci ≥ 29). Heks-znamenke već su isključene (E33).
**Kodna naredba:** `python3 cicada_istrazivanje.py e48 --ext ext` (≈ 8 min); `--full` dodaje sve slike u sken (3) i beam-dekoder (6) (≈ 35 min).

| korak | što | rezultat |
|---|---|---|
| (1) analitički filtar (E23b/E33 konvolucija) | prolaze MP3, payloadi, PGP potpisi, GIF-ovi (mod/rej); 16/225 slikovnih tokova; 2048-bitni podaci ne prolaze (prekratki, neravni) | samo „ravni” tokovi idu dalje |
| (2) **pozitivna kontrola** | LP1 engleski šifriran PGP tokom od pomaka 9000 s retry pravilom | sken pronalazi pomak (kraj puta 9014/9017), **margina +298 / +328** |
| (3) **iscrpni sken SVIH pomaka** (jedan ključ preko LP2 od str. 0; 600 runa; DP dopušta 0–3 retry pomaka po 30 runa) | 66 testova (zadano) / 328 (`--full`, sve slike) | max margina nad nul-maksimumom **+20,5 / +25,1**; nul-margine se kreću −55 … +25 → **ništa** |
| (4) stranica n ↔ vlastita slika (17+n) kao ključ, bilo koji pomak | 220 testova | max **+19,2** → ništa |
| (5) svaka stranica neovisno, payloadi 991 B, bilo koji pomak | 55 str. × 3 payloada × 4 konfiguracije, kalibracija na podijeljenom nultom uzorku | max z 4,1–4,7, family-wise **p ≈ 0,17–0,33** → ništa (dekodirani tekst najboljeg kandidata: šum) |
| (6) retry beam-dekoder, prosti zbrojevi + LM | 8.952 dekodiranja (radni skript: 200 pomaka/tok, model G i model „ključ ispočetka na svakoj stranici”) + 500 (`--full`) | max prosti 0,234 (z 4,2; očekivani max za 8.952 testova ≈ 3,8), max LM z 2,5 prema null-u P-modela (n = 120); ispravno bi bilo ≈ 0,44 / −4,7 |

**Napomena o metodi:** beam-dekoder (0,35 s/dekodiranje) može pokriti samo mrežu pomaka — za MP3 to je 1 od 33.000 mogućih početaka. Zato je uveden **iscrpni sken** (S_w(o) = Σ log p_eng(C − K[o+…]) za sve pomake odjednom + DP preko retry pomaka): MP3 se pretraži u ≈ 10 s, a kontrola pokazuje razdvajanje ≈ 300 nat naspram raspona nula ≈ 25 nat. Prva verzija testa (5) uspoređivala je maksimum 4 konfiguracije s nulom jedne konfiguracije i dala lažni p < 0,005 — ispravljeno (isti broj konfiguracija u nuli, podijeljena kalibracija, skupni sd).

**Zaključak:** nijedan lokalno dostupan Cicadin binarni artefakt, u tri prirodna preslikavanja, bilo kojim početnim pomakom, nije ključ LP2 u modelu „ključ se troši runa po runa + retry pravilo, engleski Runeglish bez F-interruptera”.
**Granice (NIJE TESTIRANO):** artefakti koji nisu u lokalnom korpusu (MANIFEST navodi 531 stavku, lokalno 224: onion stranice, slike i OutGuess izlazi 2012–2013, mp4 2016–2017 kao video-tok); druga preslikavanja (veliki cijeli broj → baza 29, XOR dvaju tokova, dekomprimirani MP3 audio-uzorci); ključ koji se troši unatrag ili s preskakanjem (DP dopušta samo 0–3 pomaka naprijed); otvoreni tekst koji nije engleski.

## 63. Stanje nakon 19 ciklusa — prijedlozi

1. E48 zatvara preporuku §61.4/1 za **sve što je lokalno dostupno**. Iscrpni sken (E48 korak 3) sada je brz alat: bilo koji novi kandidat-tok (datoteka bilo koje veličine) testira se za sekunde do minute — **preporuka: ako se pronađe arhiva 2012–2013 artefakata (slike, OutGuess izlazi, onion HTML), provući ih istom naredbom**.
2. Proširenje skena na negativne pomake (ključ koji „stoji” kod F-interruptera) i na preskakanje ključa — jeftino (D_w preko d ∈ {−1 … 3}).
3. Inače vrijedi §61.3: bez izvora ključa LP2 se ne može riješiti statistički; zaključni sažetak (jedna stranica) i dalje je otvorena ponuda.

# CIKLUS 20 — E49: arhiva artefakata 2012–2017 i prošireni sken (prijedlozi §63/1 i §63/2)

## 64. E49 — svi dostupni artefakti 2012–2017 + ključ koji smije „stati” — ODBAČENO U TESTIRANOM MODELU

**Podaci:** repozitorij `cijhho123/cicada3301` (preslika Uncovering Cicada wikija, razvrstano po godinama). Dohvat bez cijelog repozitorija:
`git clone --filter=blob:none --sparse https://github.com/cijhho123/cicada3301 ext3/cij` pa `git sparse-checkout add "2012/additional media" "2012/MIDI puzzle" "2013/additional files" "2013/additional images" "2014/additional images" "2015/images" "2016/2016" "2017/additional images" "EXTRA WIKI PAGES/Instar emergence (mp3 and hidden poem)"` (≈ 215 MB). Samo čitano, ništa objavljeno.
**Izvori (163, 58 MB):** **Cicada OS 2013** (`761.MP3`, `DATA/_560.00`, `560.17`, ~~`560.13`~~ (*ispravak §83: lokalno samo LFS pokazivač, nije skeniran*), `tmp/folly`, `wisdom`, `prime_echo`, `.rev` inačice; `message.txt` glasi „The key is all around you”), MIDI 2012 (`song.mid`), slike i plakati 2012–2013, slike iz 2014 (Onion, LP stranice s wikija, OutGuess iz str. 6), 2015–2017, *Instar emergence*, Twitter feed 2013 i ostali `.txt` iz 2012–2013, plus svi tokovi iz E48. **Izostavljeno:** 12 re-enkodiranih mp4 videa (1080p YouTube kopije, nisu izvorni bajtovi).
**Kodna naredba:** `python3 cicada_istrazivanje.py e49 --ext ext` (≈ 7,5 min); `--full` dodaje test po stranicama (≈ 45 min).

**Prošireni DP:** dopušta i pomak ključa d = −1 po prozoru od 30 runa (ključ „stoji”, npr. LP1-stil F-interrupter). Kontrola: ključ stoji na 3 % runa → stari DP margina +31, prošireni +135 do +235; na 0 % gubitak je malen (+280 → +255); na 8 % oba zakazuju (granica metode).

| korak | rezultat |
|---|---|
| analitički filtar | 207 tokova odbijeno (npr. `song.mid`, `prime_echo`, Twitter feed, LP stranice s wikija Pg1–4, `761 extra metadata.png`); prošli: Cicada OS DATA, `761.MP3`, `folly`/`wisdom`, većina slika |
| iscrpni sken, jedan ključ od str. 0 (478 skenova) | z: sredina −0,14, sd 1,01, **max 4,65** (`vjuNp.jpg`, repost iz 2012). Izravna provjera s 400 nula iste duljine: p = 0,0025 → × 478 = **1,00**; isto za `Poster2012Seul.jpg` i `Necrome.jpg`. Pozitivna kontrola ≈ z 35 |
| svaka stranica neovisno (5 velikih izvora × 3 preslikavanja × ±, 1.650 testova) | max z 4,69 (Interconnectedness MP3, str. 44); izravno: +17,7 nat iznad nule (ključ bi dao ≈ +145), p ≤ 0,016 (60 nula) → **nije značajno**; `folly` str. 30 p = 0,005 → × 1.650 = 1,00 |

**Zaključak:** nijedan dostupan artefakt iz 2012–2017 (uključujući datoteke iz Cicada OS-a 2013, gdje stoji „the key is all around you”) nije ključni tok za LP2. To vrijedi za tri preslikavanja bajta, oba predznaka, bilo koji početni pomak, ključ preko cijelog LP2 ili posebno za svaku stranicu, uz retry pravilo i uz ključ koji povremeno stoji (≤ 3 %).
**NIJE TESTIRANO:** izvorne (ne re-enkodirane) video datoteke; OutGuess izlazi iz slika 2012–2013 (to su uglavnom potpisani tekstovi, a prirodni jezik je isključen u E33); onion HTML; transformirani izvori (dekodirani audio-uzorci, XOR dviju datoteka, `.rev`⊕original, slike kao pikseli, a ne bajtovi datoteke).

## 65. Stanje nakon 20 ciklusa
1. Razred „ključ = bajtovi nekog objavljenog Cicadinog artefakta” sada je **iscrpno testiran za sve što je javno arhivirano** (E48 + E49), s jakom pozitivnom kontrolom i ispravnom korekcijom za višestruko testiranje. Rezultat je negativan.
2. Preostaju samo **transformirani izvori** (pikseli slika, PCM audio, XOR/kombinacije datoteka) i **tajni izvori** (nepoznata sjemenka ili jednokratni ključ). Prvi razred je beskonačan i nema prirodnog kandidata koji bi se mogao opravdati unaprijed. Drugi se, po §61.3, ne može riješiti statistikom.
3. Preporuka: zatvoriti fazu „traženja izvora ključa” i napisati **zaključni sažetak** (jedna stranica: što je dokazano, što je isključeno, što je nemoguće bez ključa). Ako se ipak nastavlja, jedini razumno ograničen sljedeći korak je skup **piksela originalnih LP slika** (75 stranica, npr. LSB ravnine ili kanali boja) kao ključni tok, pod istim skenom.

# CIKLUS 21 — E50: pikseli LP slika, lokalni filtar, krivulja snage, sve stranice neovisno + usporedba E48–E50

## 66. E50 — rezultati — ODBAČENO U TESTIRANOM MODELU (uz jednu ispravku metode)

**Kodna naredba:** `python3 cicada_istrazivanje.py e50 --ext ext` (≈ 30 min; traži Pillow); `--full` dodaje korak (6) (≈ 2 h).

| korak | što | rezultat |
|---|---|---|
| (1) pikseli 75 originalnih LP slika (2400×3600) | 7 preslikavanja: RGB/siva mod 29, RGB s odbacivanjem, LSB ravnine (siva, R, RGB) i bit 1 u skupinama po 5 | **0/525 prolazi** globalni filtar; najravniji tok (siva LSB, slika 72) ima unigram 105 (LP2: 26,4; prag 45). Bijela pozadina čini piksele jako neravnima |
| (2) kontrola filtra | LP1 šifriran najravnijim pikselnim tokom | unigram χ² šifrata 157–190 ± 100–180 (LP2: 26,4) → filtar je ispravan, ali **tok nije stacionaran** (veliki raspon) |
| (3) **ispravka metode: lokalni filtar** | najravniji prozor od 13.000 runa (korak 1.000) umjesto cijelog toka | **328 tokova** ima LP2-ravan prozor, a u E48/E49 nisu bili skenirani: 216 tokova bajtova LP JPEG-ova (E48 je zadano skenirao samo 16; `b5` nikad za sve), 7 pikselnih LSB tokova i 105 datoteka iz E49 (npr. LP stranice 107/167/229 i Onion slike s wikija, `download.png`, 2013 slike) |
| (4) iscrpni sken tih 328 tokova (prošireni DP) | 656 skenova | max z 3,4–4,3 (ovisno o kalibraciji); najbolji (bajtovi slike 52, `b5`, +1) izravno: 200 nula iste duljine, **nul max −2139 > opaženo −2146**, p ≈ 0,01 → × 1.134 = 1,00; dekodiranje LM −8,71 = šum |
| (5) **krivulja snage** (LP1 engleski umetnut u stranicu) | 3/4/6/10/20 prozora po 30 runa | z kontrole: 10 / 6 / 14 / **33** / **44**; najslabija kontrola: −0,7 / 1,5 / 0,1 / **29** / **38** → test je pouzdan tek od ≈ 300 runa |
| (6) svaka stranica neovisno, **svi** globalno ravni tokovi iz E49 (478 × 55 = 26.290 testova, 6 prozora) | radni skript `e50_pages.py` + `--full` | max z 7,40 (`cAuUz.jpg`, plakat 2012, str. 27); rep je teži od normalnog (z > 4 u 0,23 % testova, normalno 0,003 %). Izravno za 6 najboljih: 300 nula iste duljine, Gumbelova prilagodba p = 6·10⁻⁵ … 7·10⁻⁴ → × 26.290 = **1,00**; dekodirano LM −8,7 … −9,0 (engleski ≈ −4,7). Dodavanje prozora z ne povećava. **Šum** |

**Što se promijenilo u ocjeni E48/E49:** globalni filtar iz E48/E49 bio je **preoštar za nestacionarne datoteke** (zaglavlja, bijele površine, tekstualni dijelovi). Lokalni filtar to ispravlja i sad su skenirani svi tokovi s ravnim dijelom. Rezultat je i dalje negativan, ali pokrivenost je sada potpuna za sve tri vrste izvora (bajtovi datoteka, bajtovi LP JPEG-ova, pikseli LP slika).

**Ograničenje (važno):** LP2 stranice imaju 66–277 runa (medijan 263), dakle **nijedna nema 300+ runa**. Model „svaka stranica ima vlastiti početak ključa” zato se testira samo sa 180 runa (6 prozora), gdje kontrola u najgorem slučaju pada na z ≈ 0. Negativan rezultat za taj model je **slabiji** (≈ 80–90 % snage). Model „jedan ključ kroz LP2” (600 runa) ima punu snagu.

## 67. Usporedba svih testova izvora ključa (E48–E50)

| test | izvori | modeli ključa | broj testova | snaga (kontrola) | najbolji rezultat | zaključak |
|---|---|---|---|---|---|---|
| E48 beam (mreža pomaka) | 27 ravnih tokova (Dukotah) | G, P | 8.952 | potpuna, ali samo na mreži (1 od 33.000 pomaka) | prosti 0,234, z 4,2 (očekivani max 3,8) | slabo, zamijenjeno skenom |
| E48 sken G | Dukotah + 16/75 LP JPEG | G, svi pomaci | 66 (328 `--full`) | +298 … +328 nat (z ≈ 35) | +25 nat | ništa |
| E48 sken S | stranica ↔ vlastita slika | S | 220 | z ≈ 14–20 (7–8 prozora, jer stranice imaju ≤ 277 runa) | +19 nat | ništa |
| E48 sken P | 3 payloada (991 B) | P, svi pomaci | 660 | z ≈ 14–20 (7–8 prozora) | p ≈ 0,17–0,33 | ništa |
| E49 sken G | 163 izvora 2012–2017 + Cicada OS | G, prošireni DP | 478 | z ≈ 35 (≤ 3 % zastoja) | z 4,65, Bonferroni 1,00 | ništa |
| E49 po stranicama | 5 velikih (Cicada OS, MP3) | P, prošireni DP | 1.650 | z ≈ 14–20 (7–8 prozora; 10 nije dosegnuto) | z 4,69, +17,7 nat | ništa |
| E50 (1)–(2) | pikseli 75 LP slika | svi | 525 analitički | filtar provjeren simulacijom | najravniji unigram 105 | isključeno bez skena |
| E50 (3)–(4) | 328 lokalno ravnih tokova | G, prošireni DP | 656 | z ≈ 35–44 | z 4,3, nul max je veći | ništa |
| E50 (6) | svi 478 ravni tokovi E49 | P, 180 runa | 26.290 | z ≈ 14, najgore ≈ 0 | z 7,4, Gumbel·Bonferroni 1,00, dekodirano šum | ništa (snaga ograničena) |

**Usporedba s očekivanjima iz izvornih uputa:** uputa je tražila „lažno pozitivne rezultate odbaciti kontrolama i korekcijom za višestruko testiranje”. To se dogodilo četiri puta u ovom bloku: E48(5) p < 0,005 → 0,2; E49 z 4,65 → 1,00; E50(4) z 5,19 (60 nula) → nul max veći (200 nula); E50(6) z 7,40 → 1,00. **Pouka:** z izračunat iz male nule (≤ 60 replika) ili iz normalne aproksimacije za maksimum skena sustavno precjenjuje značajnost. Uvijek treba izravna nula iste duljine (≥ 200) i Gumbelov rep.

## 68. Stanje nakon 21 ciklusa
1. Razred „ključ = bajtovi ili pikseli bilo kojeg javno arhiviranog Cicadinog artefakta” **iscrpno je testiran** za model jednog ključa kroz LP2 (puna snaga), a za model „ključ ispočetka na svakoj stranici” s ≈ 80–90 % snage. Rezultat je negativan.
2. Jedino što bi znatno povećalo snagu modela po stranici jest jezični model jači od unigrama (bigrami ili kvadrigrami u DP-u). To je izvedivo, ali ~29× sporije. Ako se nastavlja, to je sljedeći tehnički korak (E51).
3. Inače preporuka iz §65 ostaje: zaključni sažetak.

# CIKLUS 22 — prijenos u Claude Code, provjera reproducibilnosti i E51: Viterbi po runi + runski kvadrigram u skenu po stranicama (prijedlog §68/2)

Datum: 2026-12-09 · Okruženje: Linux, Python 3.13, numpy 2.5.3, 4 jezgre · podaci preuzeti s `priprema_podataka.py` (fiksni commiti; `ext3/cij` ≈ 500 MB).

## 69. Provjera nakon prijenosa — REPRODUCIRANO

| naredba | rezultat | zapis |
|---|---|---|
| `data` | 12.956 runa, SHA-256 `023312066df4…1585` | §1 ✔ identično |
| `known` | DIVINITY preskoci 48, 74, 84, 132, 159, 160, 250 (−4,33); FIRFUMFERENFE 49, 58 (−4,23); AN END 56 (−4,46); PARABLE izravno | §2 ✔ identično |
| `stats --reps 600` | 86/12.901 = 0,667 %; χ²(Δ) = 42,056; lag-5 102/2.073; T7 r₁ = +0,3800, p = 0,00033; Δ = 9: 510, Δ = 2: 503, Δ = 17: 401 | §3, §42 ✔ identično |
| `e33` (10 sim.) / `e33 --full` (20 sim.) | LP2 26,4 / 41,4 / 20,0 / 0,66 %; sve ocjene (spojivo / granično / ODBAČENO) iste kao u §42 | §42 ✔ kvalitativno |

**Napomena:** Monte Carlo srednje vrijednosti u E33 malo izlaze iz raspona u §42 (npr. engleski running key unigram 635 naspram 643–683, Δ₁ 45,6 naspram 33–35; LP1 z 13,6 naspram 15–22; heksa z 3,6–4,9 naspram 4–6). Uzrok je mali broj simulacija (10–20 po tipu) i druga verzija numpyja; nijedna ocjena se ne mijenja. Deterministički dijelovi (data, known, stats) identični su do zadnje znamenke.

## 70. E51, faza 1 — novi sken: Viterbi po runi s točnim retry pravilom + runski n-gram — POTVRĐENO (snaga)

**Problem (§66/§68):** sken iz E48–E50 (`_e48_scan`) zbraja unigramske log-vjerojatnosti u prozorima od 30 runa i dopušta retry pomak ključa samo između prozora. Retry se događa na ≈ 2,8 % runa (≈ 0,8 puta po prozoru), pa poravnanje unutar prozora često puca, a unigram nosi samo 0,40 nat/runa informacije. Zato je model „ključ ispočetka na svakoj stranici” (≤ 277 runa) imao ograničenu snagu.

**Novi sken `_e51_scan` (kod: `cicada_istrazivanje.py e51`):**
- stanje s = j − i (pokazivač ključa minus položaj runa), vektorizirano preko **svih** početnih pomaka odjednom (kao E48);
- prijelaz po **svakoj runi**: r = 0 (normalno) ili r = 1..3 retry pokušaja, dopušten **samo ako vrijedi točan uvjet** collision-retry pravila enc(P_i, K[j−v]) = C_{i−1} za v = 1..r, što je ekvivalentno P_i(s) = P_{i−1}(s−v+1); u slučajnom poravnanju to vrijedi na ≈ 1/29^r položaja pa se obrađuje rijetko i ne daje šumu slobodu; kazna r·log q (q = 0,8075);
- ocjena: runski n-gram (Witten-Bell, relikd `baseline-rune-words`) uz povijest najboljeg puta (Viterbi); memorija O(duljina ključa), bez (n × 29) matrica;
- `_e51_path` rekonstruira najbolji put (početni pomak, otvoreni tekst) na isječku ključa — na kontroli: početak točno 50.000, 6 retry koraka, **100 % runa točno**, beam LM −4,44.

**(0) Informacija jezičnog modela** (log p po runi na riješenom LP1, koji nije u korpusu; šum = −3,367): red 1 −2,973 (dobitak 0,40 nat/runa) · red 2 −2,625 (0,74) · red 3 −2,342 (1,03) · **red 4 −2,048 (1,32)**.

**(1) Krivulja snage** (LP1 engleski šifriran slučajnim tokom od 100.000 uz retry, umetnut na početak str. 3/20/40; po duljini 12 kontrola i 36 nula; z = (kontrola − sredina nula)/sd nula; ćelija = z sred. / najslabiji / nul max):

| runa | E50 sken (prozori 30, unigram, prošireni DP) | E51 Viterbi, unigram | E51 Viterbi, bigram | **E51 Viterbi, kvadrigram** |
|---|---|---|---|---|
| 30 | 0,5 / −1,1 / 2,0 | 1,2 / −0,7 / 3,1 | 6,7 / 4,3 / 2,0 | **14,2 / 11,5** / 3,0 |
| 60 | 4,3 / −0,9 / 2,9 | 9,3 / 2,3 / 2,1 | 13,0 / 6,0 / 2,9 | **26,4 / 17,2** / 2,1 |
| 90 | 7,1 / −0,1 / 3,2 | 13,1 / 5,8 / 2,5 | 17,3 / 9,8 / 2,4 | **41,6 / 30,5** / 2,2 |
| 120 | 11,4 / 2,7 / 2,4 | 18,2 / 12,5 / 2,9 | 22,4 / 15,6 / 2,9 | **46,4 / 34,1** / 2,4 |
| 180 | 15,4 / 9,7 / 3,5 | 21,5 / 17,7 / 2,1 | 35,1 / 29,4 / 3,1 | **58,8 / 48,8** / 3,6 |
| 270 | 24,0 / 10,1 / 2,1 | 33,0 / 30,5 / 3,3 | 65,9 / 62,4 / 2,1 | **80,1 / 76,9** / 4,3 |

Oba poboljšanja doprinose: Viterbi po runi (stupac 2 naspram 1) i jači LM (stupci 3–4). Kvadrigram na **30 runa** jači je od starog skena na 180 runa; najkraća LP2 stranica (66 runa) ima najslabiju kontrolu z ≈ 17.
*Usporedba sa §66:* stari sken na 180 runa ovdje daje 15,4 / 9,7 (§66: 14 / 0,1). Srednja vrijednost se slaže; najslabija kontrola starog skena jako varira među izvlačenjima (6 naspram 12 kontrola), što i jest bio problem. Kod E51 (kvadrigram) najslabija kontrola je uvijek ≥ 0,65 × srednje (najniže na 60 runa: 17,2 / 26,4).

**(2) Robusnost** (kvadrigram, 180 runa, str. 20; 6 kontrola, 12 nula): predznak +1 (P = C + K) z 64,1 (najslabiji 55,4) · ključ „stoji” na 1 % runa (F-interrupter, prijelaz nije modeliran) 40,2 (28,9) · na 3 % 20,5 (**6,9**). Zastoji ključa > 3 % nisu pokriveni.

**(3) Kriterij (postavljen prije mjerenja):** na 180 runa najslabija kontrola z ≥ 5 i medijan ≥ 10 → kvadrigram **48,8 / 59,1 — PROLAZI** (stari sken 9,7 / 15,6). Brzina: 1.000.000 pomaka × 263 runa = 2,8 s po jezgri; na istom ulazu (240 runa) E51 je **4,7–5,6× sporiji** od E50 skena (izmjereno; procjena „~29×” iz §68 bila je pesimistična). Za ključeve od više milijuna simbola uvedena je blokovna obrada (blokovi od 2¹⁸ stanja s preklopom 3n; egzaktno isti rezultat, provjereno na 4 slučaja uključujući kontrolu preko granice bloka; 2,4× brže za L = 6 M).

## 71. E51 (4) — 3 LP hash-block payloada, svaka stranica neovisno, puna snaga — ODBAČENO U TESTIRANOM MODELU

Ponovljen E48(5) novim skenom: 3 payloada (991 B) × 3 preslikavanja (mod/rej/b5) × ± × 55 stranica = **990 testova**, kvadrigramski Viterbi na **cijeloj** stranici (E48 je koristio ≤ 10 prozora unigrama). Nula: **200 slučajnih ključeva iste duljine po stranici i po duljini** (pravilo 4).
- z svih testova: sredina +0,04, sd 1,03 (dobro kalibrirano), max **5,36**.
- Najbolja tri, izravno (200 nula iste duljine, Gumbelov rep, Bonferroni × 990):

| stranica | izvor | opaženo | nula (sred. ± sd, max) | Gumbel p → × 990 | dekodirano LM |
|---|---|---|---|---|---|
| 16 | payload hash-block, mod, −1 | −1730,5 | −1840,1 ± 20,6, max −1767,5 | 0,0013 → **1** | −8,15 (šum) |
| 46 | payload hash-block, rej, −1 | −1750,7 | −1859,9 ± 23,8, max −1785,6 | 0,0023 → **1** | −8,30 |
| 54 (76 runa) | payload hash-block, rej, −1 | −414,7 | −474,9 ± 11,4, max −430,3 | 0,00092 → **0,91** | −6,99 |

Pravi ključ bi na stranici od 263 runa dao ≈ sredina nule + 50 sd (≈ +1.000 nat), ne +110. Dekodirani tekstovi su šum (`BMSNGPREOCNGSNG…`). → Nijedan payload nije ključ nijedne stranice u ovom modelu, sada s punom snagom (najslabija kontrola z ≥ 17 i za najkraću stranicu).


## 72. E51 (6) `--full` — svaka stranica neovisno, svi 478 globalno ravni tokovi iz E49 (= E50(6)), puna snaga — ODBAČENO U TESTIRANOM MODELU

**Što:** 478 (izvor × preslikavanje × predznak) × 55 stranica = **26.290 testova**, isti skup kao E50(6), ali kvadrigramski Viterbi po runi na **cijeloj** stranici (E50: 6 prozora unigrama = 180 runa, najslabija kontrola z ≈ 0). Snaga sada: najslabija kontrola z ≥ 17 i za najkraću stranicu (66 runa), ≈ 49 na 180 runa (§70).
**Nula:** mreža duljina ključa 2·10³ / 2·10⁴ / 2·10⁵ / 2·10⁶ (40 / 24 / 16 / 8 ponavljanja svih 55 stranica), sredina po stranici, skupni sd po duljini (ddof-ispravak): sd 19,6 / 17,0 / 15,2 / 13,8; log-linearna interpolacija. Kandidati zatim izravno: 200 nula iste duljine i iste stranice, Gumbelov rep, Bonferroni × 26.290, dekodiranje.
**Trajanje:** 15.205 s (4,2 h) na 4 jezgre (stara inačica skena; blokovna inačica, uvedena tijekom izvoda, daje iste rezultate 2,4× brže za L = 6 M).

- Raspodjela z: sredina **+0,01**, sd **1,02**, max **7,41**; z > 4 u 0,228 % testova.
- **„Teški rep” nije anomalija:** z je standardizirani *maksimum* preko pomaka, dakle približno Gumbelov. Za standardiziranu Gumbelovu varijablu P(z > 4) = 1 − exp(−e^(−5,707)) ≈ **0,33 %**, a maksimum 26.290 takvih testova ima mod (ln N − γ)/1,2825 ≈ **7,49** i očekivanje ln N/1,2825 ≈ 7,94. Opaženo (0,23 %, max 7,41) je **točno ono što daje čisti šum**. Isto objašnjava „teži rep od normalnog” u E50(6) (§66, 0,23 %).

| z | str. | izvor | preslik. | ± | opaženo | nula (200, ista L) | Gumbel p → × 26.290 | dekodirano LM |
|---|---|---|---|---|---|---|---|---|
| 7,41 | 19 | 2016 `Saproling.png` | b5 | −1 | −1699,6 | −1833,9 ± 19,5, max −1764,7 | 1,5·10⁻⁴ → **1** | −7,72 |
| 6,53 | 17 | 2012 `Poster2012Seul.jpg` | mod | −1 | −1722,1 | −1835,4 ± 17,7, max −1775,4 | 2,5·10⁻⁴ → **1** | −7,76 |
| 6,24 | 16 | 2017 `download.png` | rej | +1 | −1671,4 | −1764,8 ± 18,2, max −1676,0 | 5,9·10⁻⁴ → **1** | −7,70 |

Sljedeći (bez izravne provjere): `Onion_4_adress_runes.jpg` str. 43 (6,09), `EB1911_-_Volume_06.djvu.jpg` str. 19 (5,67), `Poster_2012 us.` str. 43 (5,66), wiki LP stranica str. 52 (5,65), `cAuUz.jpg` str. 36 (5,63).
Pravi ključ dao bi z ≈ 50 (≈ +900 nat iznad nule), a najbolji kandidat je +134 nat. Dekodirani tekst (`RCSYGTHJOEXLPLOTIRONE…`) je šum. Najbolji kandidati E51 nisu isti kao u E50(6) (tamo `cAuUz.jpg` str. 27, z 7,40), što je također znak šuma: pravi ključ bio bi na vrhu u oba skena.

**Unakrsna provjera:** najbolji kandidat E50(6) (`cAuUz.jpg`, str. 27, z 7,40 u starom skenu) pod E51 sa 200 izravnih nula iste duljine: z od −1,49 do +0,54 za sva 3 preslikavanja i oba predznaka (Gumbel p 0,25–0,97) → potvrđeno da je bio šum. Ni jedan kandidat nije visoko u oba skena.

## 73. E51 (7) `--full` — stranica n ↔ bajtovi vlastite slike, puna snaga — ODBAČENO U TESTIRANOM MODELU (uz ispravku koda)

Ponovljen E48(4) novim skenom: 55 stranica × 3 preslikavanja (JPEG entropijski dio, mod/rej/b5) × ± = **330 testova**.
**Ispravka:** u prvom izvodu `--full` z za test s jednom stranicom računao se prema sredini nule **stranice 0** (niz duljine 1 broadcastan na 55 sredina, uzet element [0]). Zato su kratke stranice dobile lažni z ≈ 95 (str. 49, 66 runa); izravna provjera s 200 nula odmah je pokazala p = 0,18 / 0,033 (× 330 = 1). Ispravljeno (`_e51_own`, indeks stranice), mreža nula izdvojena u `_e51_grid`, korak (7) ponovljen (radni skript `arhiva/radni_skripti/e51_run7.py`, isti kod kao `e51 --full`). (6) nije bio pogođen: ondje je svaki test vektor od 55 stranica poravnat s vektorom sredina.
**Rezultat (ispravljeno):** z sredina −0,18, sd 0,98, **max 3,98** (str. 27 ↔ slika 44, rej, −1).

| z | str. ↔ slika | preslik. | ± | opaženo | nula (200, ista L) | Gumbel p → × 330 | dekodirano LM |
|---|---|---|---|---|---|---|---|
| 3,98 | 27 ↔ 44.jpg | rej | −1 | −1448,0 | −1507,8 ± 15,6, max −1426,3 | 0,0035 → **1** | −7,80 |
| 3,71 | 30 ↔ 47.jpg | rej | −1 | −1660,8 | −1710,3 ± 16,5, max −1650,6 | 0,014 → **1** | −7,84 |
| 2,76 | 46 ↔ 63.jpg | rej | −1 | −1712,9 | −1758,0 ± 13,6, max −1715,3 | 0,012 → **1** | −8,07 |

→ Nijedna LP2 stranica nije šifrirana bajtovima vlastite slike, ni u jednom preslikavanju ili pomaku.

## 74. Usporedba (E48–E51) i stanje nakon 22 ciklusa

| test | model ključa | broj testova | snaga (najslabija kontrola) | najbolji rezultat | zaključak |
|---|---|---|---|---|---|
| E48–E50 sken G (jedan ključ kroz LP2) | G | 66 + 478 + 656 | z ≈ 35–44 | nul max veći / Bonferroni 1,00 | ništa (puna snaga; nije ponavljano) |
| E50 (6) po stranicama | P, 180 runa, unigram | 26.290 | **z ≈ 0** (§66) | z 7,40 → šum | snaga ograničena |
| **E51 (4)** payloadi po stranicama | P, cijela stranica, kvadrigram | 990 | **z ≥ 17** (66 runa), ≈ 49 (180) | z 5,36, Gumbel·Bonf. 1 | ništa |
| **E51 (6)** svi ravni tokovi po stranicama | P, cijela stranica, kvadrigram | 26.290 | z ≥ 17 | z 7,41 (= Gumbelov mod 7,49 za šum), Bonf. 1 | ništa |
| **E51 (7)** stranica ↔ vlastita slika | P | 330 | z ≥ 17 | z 3,98, Bonf. 1 | ništa |

**Što se promijenilo:** rupa u snazi iz §66/§68/2 je zatvorena. Model „ključ ispočetka na svakoj stranici, bilo koji pomak” najopćenitiji je model *neprekinutog* ključa: pokriva i „jedan ključ kroz LP2” i „ključ ispočetka po sekciji”, jer i tada svaka stranica troši neprekinut dio toka. Sada je testiran s punom snagom za sve javno arhivirane artefakte (bajtovi), za payloade i za bajtove vlastitih slika. Rezultat je negativan.
**Granice (NIJE TESTIRANO u E51):** ključ koji „stoji” na > 3 % runa (kontrola na 3 %: najslabiji z 6,9); 328 lokalno ravnih tokova iz E50(3) i pikselni tokovi u modelu po stranicama (testirani samo u modelu G); preskakanje ključa > 3 položaja; otvoreni tekst koji nije Runeglish/engleski; transformirani izvori (PCM, XOR, video).
**Metodološka pouka (nova):** z standardiziranog *maksimuma* ima Gumbelov rep; P(z > 4) ≈ 0,33 % i maksimum ≈ 7,5 za 26.290 testova očekuju se od čistog šuma. Prag za „kandidata” u skenu mora se zato izražavati Gumbelovim p iz izravne nule, a ne normalnim z.
**Ispravka iz ovog ciklusa:** greška u indeksu stranice u (7), opisana u §73; otkrivena izravnom provjerom s 200 nula (pravilo 4 iz CLAUDE.md se isplatilo).

**Stanje nakon 22 ciklusa:**
1. Razred „ključ = bajtovi nekog javno arhiviranog Cicadinog artefakta” zatvoren je za oba modela neprekinutog ključa s punom snagom (G: E48–E50; po stranici: E51).
2. Preostali razredi su transformirani izvori (beskonačni, bez prirodnog kandidata) i tajni izvori (po §61.3 nerješivo statistikom).
3. Zaključni sažetak napisan je u `ZAKLJUCNI_SAZETAK.md`.
4. Ako se nastavlja: (a) E51 sken za 328 lokalno ravnih tokova i pikselne LSB tokove u modelu po stranicama (≈ 1–2 h); (b) proširiti Viterbi prijelazom „ključ stoji” s kaznom (F-interrupteri, posebno sekcija 0, §32/§37); (c) lag-3 anomalija (§50/§59) i dalje je jedini otvoreni statistički trag.


# CIKLUS 23 — (a) lokalno ravni tokovi po stranicama (E52), (b) LP1 F-interrupteri (E53), pet pomoćnih agenata, V-DELETE (E54), afina pravila (E55), kombinirani model (E56)

Datum: 2026-12-09 · Okruženje kao u ciklusu 22 · kontejner je dvaput ponovno pokrenut (prekinuti `e53` i agent 4) → dugi izvodi sada imaju kontrolne točke (`_ck_imap`, `podaci/ckpt/*.jsonl`, izvan gita).

## 75. Organizacija: pet agenata

Na zahtjev korisnika pokrenuto je pet neovisnih agenata (samo čitanje projekta, rad u vlastitim radnim mapama, bez objave i bez pokretanja tuđih programa). Izvještaji su u `arhiva/agenti_c23/`. Brojke iz izvještaja agenata potječu iz koda koji su agenti stvarno pokrenuli u ovoj sesiji; one koje su ugrađene u glavni kod i ponovno izmjerene označene su s „ponovljeno (E5x)”.
| agent | zadatak | glavni nalaz |
|---|---|---|
| 1 | revizija koda E51 | jezgra ispravna; 2 stvarne greške (B1, B2) i 1 aproksimacija (B3) → §76 |
| 2 | kriptografija: realni generatori naspram otiska LP2 | svi uniformni izvori daju isti otisak; nijedan realni postupak ne daje lag-5, lag-3 i T7 → §78 |
| 3 | filozofija i sadržaj LP | teme i izvori; testabilne hipoteze (član za granice riječi, prosti zbrojevi kratkih rečenica, konstante u bazi 29); cribovi → §79 |
| 4 | već dešifrirano: obrasci izbora ključa | obrasci A–H; DH, BASE29 brojevi, φ/σ s proizvoljnim početkom ODBAČENO; `560.13` nikad skeniran (LFS pokazivač) → §83 |
| 5 | javno stanje 1.–9. 12. 2026. | nema novog dešifriranja; Dukotah C11: postoje konstrukcije (V-DELETE, V-SILENT) s istom statistikom dvojki; lag-6 afino pravilo (gahitchi) → §77 |

## 76. Revizija koda E51 (agent 1) i ispravci

**Potvrđeno ispravno** (testovi agenta u `arhiva/agenti_c23/agent1_izvjestaj.md`): retry uvjet je točan inverz `_encrypt_retry`/`_e49_enc` (oba predznaka, r = 1–3, rubovi; 12/12); Witten-Bell retci se zbrajaju na 1 (razlika od neovisne implementacije ≤ 9,5·10⁻⁷); blokovna obrada egzaktna (41/41); `_e51_path` točan; nula sa sg = −1 egzaktno jednaka nuli za sg = +1 (10/10); ddof ispravan.
**Greške i ispravci (ciklus 23):**
- **B1** — `L = len(k) − n − 8`: zadnjih 9 simbola toka nikad nije moglo biti kraj puta (gubitak ≤ 9 pomaka po toku; 1,2 % za payload od 991 B; ključ duljine točno n bacao je grešku). **Ispravljeno** (`L = len(k) − n + 1`, i u `_e51_path`); provjereno: ključ koji završava 0/4/9 simbola prije kraja toka nalazi se (start točan, 100 % runa).
- **B2** — `_e51_grid` je koristio skupni sd za sve stranice, a sd po stranici je 10,8–30,1 (raste s duljinom stranice) → z po stranici ima sd 0,55–1,54, rangiranje kandidata u E51(6)/(7) bilo je pristrano prema dugim stranicama, a slaganje „max 7,41 ≈ Gumbelov mod 7,49” (§72) dijelom je posljedica miješanja skala. **Ispravljeno**: sd = skupni sd po duljini × faktor stranice (procijenjen iz svih ponavljanja).
- **B3** — Viterbi čuva jednu povijest po stanju (nije egzaktan max): u 60 prirodnih kontrola gubitak > 0,01 nat u 2 slučaja, najviše 2,7 nat, argmax pravi u 59/60 → zanemarivo prema ≈ +1.000 nat pravog ključa. Nije mijenjano.
- B4/B5 (ekstrapolacija nule do 9,7 M; nula „bajt mod 29” naspram uniformne): bez sustavnog pomaka.
**Posljedica za §72–§73:** zaključci ostaju. Agent je izmjerio da pravi ključ i na najkraćoj stranici (66 runa) dobiva skupni z ≥ 12,2 (srednje 13,2), a opaženi maksimumi bili su 7,41 (6) i 3,98 (7) → pravi ključ bio bi na vrhu i ušao bi u izravnu provjeru bez obzira na pristranost rangiranja. Tvrdnju „najslabija kontrola z ≥ 17” iz §70/§74 treba čitati za E51(4) (izravne nule po stranici); za (6)/(7) u skupnoj skali vrijedi ≥ 12,2. **Granica modela (nova):** ako se ključ resetira usred kratke stranice, dio od ≲ 30 runa nije prepoznatljiv (str. 49: 33 rune z ≈ 2,2, 22 rune z ≈ −0,8).

## 77. Javno stanje 1.–9. 12. 2026. (agent 5; dopuna §0)

- **Nema novog dešifriranja ni djelomičnog čitanja LP2**, ni novog izvora ključa. „5 novih stranica / RSA blok” i dalje nije pronađeno.
- **Dukotah/cicada3301** (11 commitova): C16 (2.470 tokova, V-DELETE/V-SILENT, 21/22 ćelija negativno), C11 key families (958 tokova na pomaku 0, 8 početaka sekcija, 11 registara; negativno 22/22), C5b riješen (detektor „sesija” za T7, na LP2 nije primijenjen), novi izazovi C17–C18.
- **Važno za nas:** Dukotah C11 pokazuje da najmanje četiri konstrukcije daju istu statistiku dvojki (KEYSKIP = naš collision-retry, V-DELETE, V-SILENT, V-TWOLAYER), a dekoder izgrađen za KEYSKIP s pravim ključem ne čita ostale. **Naši negativi E48–E53 vrijede samo za KEYSKIP** — vidi §81.
- **gahitchi/cicada_3301** (objavljen 12-08): afino pravilo unutar riječi na lagu 6 (c[i+6] ≡ 24 − 2·c[i]), T7 po polovicama, „redoslijed riječi nije engleski”, XOR odnos u Cicada OS-u (560.13 = b64.txt ⊕ gematria.jpg). Agent je reproducirao 77/1.267 i polovice 42/35, i T7 po polovicama (+0,518 / +0,236). Tvrdnja iz issuea #33 („SUMMOSTUR” iz WELCOME) na stvarnom ciphertextu ne stoji.
- 2retooz (27 × 27) je oslabio tvrdnju („not complete”); open-liber-primus bez promjena.

## 78. Realni generatori i postupci naspram otiska LP2 (agent 2) — sažetak

32 modela × 500 replika (engleske runske riječi istih duljina kao LP2, C = P + K uz retry); statistike kao `stats`/`e33`/`e38`; vrijednosti LP2 reproducirane.
- **Svi uniformni izvori ključa** (urandom s odbacivanjem, AES/gpg/openssl, MT `randrange`, Py2.7 `choice`, bajt mod 29, RC4 i reset po stranici/riječi, LFSR 5 bita, 2d10 mod 29, base64 mod 29) daju **isti otisak** i međusobno su nerazlučivi: dvojke z ≈ −0,3, unigram ≈ 0, Δ₁ ≈ +2,0, a ostaju **w5 ≈ +3,7, S3 ≈ −3,2, T7 ≈ +3,7** neobjašnjeni. → Izvor ključa ne može se odrediti iz ovih statistika.
- ODBAČENO U TESTIRANOM MODELU: retry q = 1 (0 dvojki), retry koji gleda 2–3 rune unatrag (Δ₂ z = −17), retry samo unutar riječi (0 dvojki unutar riječi naspram 60), 2d6 → (6a+b) mod 29 i naivni LFSR (unigram z ≈ −2,2), ključ ispočetka na svakoj riječi / transpozicija + Vigenère / plaintext autokey (unigram), dvostanjske „sesije” q (heterogenost po stranicama −2,0).
- **Pravilo protiv dvojki s q ≈ 0,81 upućuje na ručni postupak** (softver bi imao q = 1).
- Lag-5: ključ neovisan o tekstu trebao bi ≈ 70 % razlika na lagu 5 u pet vrijednosti — nije realni generator. Lag-3: ključ koji izbjegava ponavljanje na lagu 3 daje najviše S3 = −5,4·10⁻⁵ (LP2 ≈ 4× jače) → takvi mehanizmi otpadaju. U nultom modelu lag-5, S3 i T7 su nekorelirani (|r| < 0,03).
- Prijedlozi: katalog generatora kao naredba; lokalna kovarijacija anomalija u prozorima od ≈ 500 runa; nestacionarni q.

## 79. Filozofija i sadržaj (agent 3) — sažetak i hipoteze

- Teme LP1: autonomija spoznaje, hodočašće „prema unutra”, circumference kao ego/unutarnji glas, tri prianjanja (potrošnja, čuvanje, dogma), svetost prostih brojeva i šifriranja. Doslovna podudaranja: Blake („For every thing that lives is Holy”), Rim 2,14 („a law unto themselves”), popularna parafraza Kalama sutte (A WARNING), Crowley (zagonetka 2013); tumačenje: Emerson *Circles*. Preklapanje LP1 fraza s 85 korpusa nije veće od generičke proze.
- U LP1 ključ je uvijek pojam koji tekst proglašava svetim (DIVINITY, CIRCUMFERENCE → FIRFUMFERENFE, φ(p)); takve riječi kao Vigenère/sjemenke već su testirane (§8, §29, §34, §37).
- Nalazi neovisni o ključu (agent; pretpostavka da su granice riječi stvarne): LP2 je prozni tekst (medijan 12 riječi po rečenici, LP1 6); **prosti zbrojevi rečenica u LP1 koncentrirani su u kratkim rečenicama** (≤ 8 riječi 0,57, n = 70; ≥ 9 riječi 0,16, n = 32; post hoc); nijedan engleski registar ne objašnjava manjak dvorunskih riječi (latinski isključen); LP2 ne ponavlja rečenice LP1; nema refrena.
- Hipoteze za testiranje: **H1** član za granice riječi u `_e51_scan` (jednorunske riječi ∈ {A, I}; 99 takvih položaja u LP2); **H5** validator prostih zbrojeva samo na rečenicama ≤ 8 riječi; **H3** konstante i veliki brojevi u bazi 29 (π, e, φ, hash AN END, payload kao cijeli broj). Cribovi (A/I, THE, DIVINITY, CIRCUMFERENCE u 7 dugih „utora”…) u izvještaju agenta. Status: **NIJE TESTIRANO**.

## 80. E53 — LP1 F-interrupteri u Viterbiju, sekcija 0 — ODBAČENO U TESTIRANOM MODELU

**Model:** F otvorenog teksta → nešifrirani ᚠ, ključ ne napreduje (LP1 konvencija, §2). U Viterbiju: na C_i = ᚠ dodatni prijelaz s+1 → s uz P_i = F; retry uvjet za sljedeću runu ostaje točan; blokovna obrada s preklopom i prema gore (egzaktno, provjereno); `_e51_path` rekonstruira i interruptere. Sekcija 0 (str. 0–2) ima 34/729 ᚠ (§32: višak); F u LP1 tekstu 1,57 %.
**(1) Krivulja snage** (z sred. / najslabiji; LP1 tekst umetnut na str. 0/1/2, 12 kontrola, 36 nula):

| runa | E51 na kontroli s F-int. | **E53 na kontroli s F-int.** | E53 na kontroli bez F-int. |
|---|---|---|---|
| 66 | 18,6 / 2,8 | **20,0 / 18,5** | 20,0 / 18,5 |
| 120 | 29,9 / 9,2 | **34,6 / 30,6** | 34,6 / 30,7 |
| 180 | 57,1 / 32,2 | **57,2 / 54,2** | 57,1 / 54,1 |
| 262 | 51,5 / 27,0 | **54,7 / 48,4** | 54,7 / 48,4 |

E53 ne gubi snagu na kontrolama bez interruptera (dekodirani otvoreni tekst je isti: F se dobiva ili interrupterom ili dešifriranjem). Rekonstrukcija puta na kontroli s interrupterima: start točan, 3–5 interruptera, 99,2–100 % runa.
**(2) Payloadi × 55 stranica** (990 testova, 200 nula po stranici i duljini): z sredina +0,05, sd 1,06, max 5,24 (str. 16, hash-block mod −1: Gumbel p 0,0011 × 990 = 1; beam LM −8,15). Drugi 3,86 → 1.
**(3) Sekcija 0 (str. 0–2) × 478 globalno ravnih tokova** = 1.434 testa: z sredina +0,00, sd 1,07, **max 6,04** (Gumbelov mod šuma 5,22): `Necrome.jpg` b5 +1, str. 1: opaženo −1611,3, nula (200, L = 112.456) −1686,5 ± 15,9, max −1630,3 → Gumbel p 0,0016 × 1.434 = **1**; beam LM −8,83 (šum), put sa 5 interruptera je šum.
**Napomene:** ovaj izvod je pokrenut prije ispravaka B1/B2 (skupni sd; zadnjih 9 pomaka) i prekinut restartom nakon prve od tri izravne provjere; zaključak ne ovisi o tome (sve konačne odluke iz izravnih nula). E53 za svih 55 stranica obuhvaćen je kombiniranim modelom E56 (§85).
**Ponovljeno s ispravljenim kodom** (`e53` zadano nakon B1/B2 i preuređenja u `_e5x_run`, log `arhiva/radni_skripti/e53_zadano_c23.log`, 947 s):
- (2) payloadi: isti vrh (str. 16, z 5,24, Gumbel p 0,0011 × 990 = 1).
- (3) sekcija 0 × 478: z sredina −0,00, sd 1,13, max **6,84**. Isti kandidati kao prije: `Necrome.jpg` b5 str. 1/2, z 6,84 / 6,40 (B2 skala po stranici podigla je z). Izravne nule daju Gumbel p 0,0016 / 0,0014 / 0,0029 × 1.434 = **1**. Putovi su šum.
- Skupni sd mreže samo za str. 0–2 nije monoton (19,7 / 17,1 / 11,2 / 17,0) jer ima malo ponavljanja po duljini. To utječe samo na rangiranje; odluke se temelje na izravnim nulama.
- Zaključak nepromijenjen: **ODBAČENO U TESTIRANOM MODELU**.

## 81. E54 — snaga skena pod Dukotahovom konstrukcijom V-DELETE — POTVRĐENO (granica): E51 je slijep, prijelaz „brisanje” vraća snagu

**V-DELETE** (reimplementirano prema opisu u Dukotah `CHALLENGES.md`/C11; njihov kod nije pokretan): strogi filtar (dvojka uvijek preskače simbol ključa), zatim se svaka šifrirana runa briše s vjerojatnošću 0,187 zajedno sa svojim otvorenim tekstom i simbolom ključa. Statistika dvojki ista kao LP2 (Dukotah M1).
**Prijelaz „brisanje” (dl):** iz stanja s−d u s (d = 1..dl), bez uvjeta, kazna d·log 0,187; blokovi s preklopom (3 + dl)·n (egzaktno).

| runa | E51 na V-DELETE | dl = 1 na V-DELETE | dl = 2 na V-DELETE | dl = 2 na KEYSKIP |
|---|---|---|---|---|
| 120 | **0,9 / −1,1** | 23,4 / 16,1 | 19,4 / 10,4 | 47,2 / 41,6 |
| 180 | **1,7 / −1,3** | 19,5 / 11,0 | 30,3 / 13,9 | 67,2 / 57,4 |
| 262 | **0,7 / −1,7** | 32,4 / 24,0 | 44,8 / 30,9 | 90,8 / 78,6 |

**Zaključak:** **E51 (i stoga E48–E53) s pravim ključem ne prepoznaje V-DELETE** — svi naši dosadašnji negativi vrijede samo za KEYSKIP. S prijelazom dl = 2 snaga je dobra (najslabija kontrola ≥ 10 od 120 runa), a na KEYSKIP se ništa ne gubi. Rekonstrukcija puta pod V-DELETE: start točan, 73–85 % vidljivih runa točno, tekst čitljiv. **V-SILENT** (mod 36, 7 nijemih simbola) i **V-TWOLAYER** (drugi skriveni pomak) nisu aditivne šifre mod 29 nad istim tokom → **NIJE TESTIRANO**.

## 82. E55 — afino pravilo unutar riječi na lagu 6 (gahitchi) — POTENCIJALNO ZANIMLJIVO

**Test (definiran prije pokretanja):** lagovi 1–12, sva 812 pravila c[i+k] ≡ a·c[i] + b (a = 1..28), parovi unutar riječi; nula = uniformne rune s pravilom protiv dvojki (q = 0,8075) i istim duljinama riječi; family-wise max z preko lagova i pravila; replikacija u polovicama (str. 0–27 / 28–54); pozitivna kontrola; usporedba preko granica riječi.
- **LP2, lag 6:** 27x+24 (c[i+6] ≡ 24 − 2·c[i]) **77/1.267**, z 5,13 — **jedino pravilo koje je najbolje u obje polovice** (A z 3,92, B 3,32); preko granica riječi 405/11.683 (očekivano 402,9) — nema efekta. Brojke agenta 5 i gahitchija **REPRODUCIRANE**.
- Nula, 10.000 replika (`e55 --reps 10000`): unaprijed zadani family-wise max z: LP2 6,33 (dominira lag 12 s 10 parova) → **p = 0,195**. Lokalni p na lagu 6: **0,0022**; Gumbel lokalni 0,0037 × 12 lagova = **0,044**. Replikacija istog najboljeg pravila u obje polovice na bilo kojem od 12 lagova: u nuli **0,019**.
- **Naknadna (post hoc) ispravka statistike:** max z je loš izbor (lagovi s malo parova imaju teški rep; pozitivna kontrola s 3 % umetnutih parova otkrivena je samo 10/50 puta). Min lokalnog p preko lagova (leave-one-out kalibracija iste nule) daje family-wise **p = 0,0165**, a kontrola se tada otkriva 42/50 puta. Jer je statistika promijenjena nakon pogleda, ne vrijedi kao preregistrirana.
- **Ocjena:** dosljedno u polovicama i ograničeno na unutar riječi, ali family-wise p ≈ 0,02–0,04 (post hoc) / 0,2 (preregistrirano) → **POTENCIJALNO ZANIMLJIVO**, na istoj razini kao lag-3 (§50) i lag-5 (§9). Za aditivnu šifru s ključem neovisnim o tekstu takav odnos ne bi trebao postojati; mehanizam nije poznat. Agent 2 (§78) je pokazao da realni generatori ključa ne daju ni lag-5 ni lag-3; lag-6 afino pravilo nije uključeno u njegov katalog.

## 83. Već dešifrirano: kako Cicada bira ključ (agent 4) — tri testa ODBAČENO U TESTIRANOM MODELU; ispravak §64

Agent 4 je nakon restarta nastavljen. Izvještaj je u `arhiva/agenti_c23/agent4_izvjestaj.md` i sadrži tablicu poznatih rješenja 2012–2014 i LP1 s izvorom ključa za svako; dio stavki provjeren je računom (3301·509·503, 761 = THE INSTAR EMERGENCE, XOR triju payloada 2014, p·q RSA 2014, Vigenère ključ male OutGuess slike = otvoreni tekst prethodne stranice).
**Obrasci izbora ključa:**
- (A) riječ iz ranijeg Cicadinog teksta (DIVINITY, CIRCUMFERENCE, „WELCOME PILGRIM TO THE”);
- (B) funkcija imenovana u riješenom tekstu (φ);
- (C) svojstvo slike;
- (D) **ranija Cicadina datoteka kao XOR-pad s eksplicitnim pomakom** (2013. triput: 761.mp3, `_560.00`, `560.13` + „Offset:12821”);
- (E) book code;
- (F) transformacije bez parametara (Atbash, Atbash+3, NOT, obrnuti bajtovi, XOR);
- (G) faktorizacija;
- (H) gematrija kao validator.

A, B, C i E daju niskoentropijski ključ, što je za LP2 već isključeno (§42, §45, §23/§26). S otiskom LP2 spojivi su samo D, programski slučajni tok (`RAND`/`BASE29` iz specifikacije 2013.) i hash.

**Testovi agenta** (svaki s pozitivnom kontrolom, nulom iste duljine i modela, Gumbelom, Bonferronijem; model ± i Atbash-kompozicija, retry q = 0,8075):

| test | model | testova | kontrola z | max z | Gumbel p × testovi | status |
|---|---|---|---|---|---|---|
| A: k_i = g^i mod p, p ∈ {3301, 1033, 761, 509, 503, 167}, svi primitivni korijeni | G (`_e48_scan`) | 16.064 | 26,6–42,6 | 5,12 | 1 | ODBAČENO U TESTIRANOM MODELU (samo G) |
| B1: 15 velikih Cicadinih brojeva u bazi 29 (payload 49–51, AN END hash, P.S. 2012, RSA 2014, PGP 7A35090F moduli, hash-block payloadi), MSD/LSD | po stranici (E51) | 6.600 | 22,4–60,5 | 4,77 | 1 | ODBAČENO U TESTIRANOM MODELU |
| B2: isto | G | 120 | — | 2,80 | 1 | ODBAČENO U TESTIRANOM MODELU |
| C1: φ(n), σ(n), φ(n)−1 mod 29, n₀ ≤ 2·10⁶ | G | 12 | 40,7 | 1,67 | 0,72 | ODBAČENO U TESTIRANOM MODELU |
| C2: isto, ispočetka na svakoj stranici, n₀ ≤ 5.000 | po stranici (E51) | 660 | 70,0 | 4,24 | 1 | ODBAČENO U TESTIRANOM MODELU |

**Ispravak §64:** `DATA/560.13` (118.818.811 B prema LFS pokazivaču, sha256 `db79072ce580efa54acf5f31f3ef0eb00aef867871a051d04e27ee5e7fbc112f`) i `560.13.rev` lokalno su samo **Git LFS pokazivači od 134 B**. E49 ih je filtrom „≥ 1.500 B” preskočio, a §64 ih pogrešno navodi među izvorima. Provjereno u ovom ciklusu: u `podaci/ext` i `podaci/ext3` nema drugih LFS pokazivača. **`560.13` nikad nije skeniran → NIJE TESTIRANO.** To je jedina poznata datoteka koju je Cicada koristila kao pad s eksplicitnim pomakom (obrazac D). Dukotah ju je testirao na 0,782 % pomaka (prema agentu 4, DLED R12-A1, R40-B3).
Dohvat iz ove sesije nije uspio:
- `git lfs pull` odbija git proxy, jer repozitorij nije dodan sesiji;
- dodavanje repozitorija `cijhho123/cicada3301` odbio je sustav dopuštenja;
- archive.org blokira mrežna politika.

Potrebna je korisnikova odluka (dodati repozitorij samo za čitanje ili datoteku ručno staviti u `podaci/`).
**Netestirani kandidati** (rangirano, iz izvještaja):
- K1: `560.13` iscrpno, G i po stranici;
- K2: Atbash/Beaufort/Atbash+3 kompozicija za sve tokove E48–E52 (dosad samo P = C ∓ K);
- K3: invertirani bitovi i obrnuti redoslijed bajtova (za mod-preslikavanje NOT = drugi predznak + Caesar 23, dakle nepokriveno);
- K4: XOR parova Cicadinih datoteka;
- K5: XOR na 5-bitnom indeksu (neaditivno, treba novi Viterbi);
- K6: DH po stranici;
- K7: hash identifikatora stranice;
- K8: onion blobovi (nisu lokalno).

Svi su NIJE TESTIRANO.

## 84. E52 — 328 lokalno ravnih tokova (E50(3)) po stranicama, E51 kvadrigram — ODBAČENO U TESTIRANOM MODELU

**Pitanje (§74/4a):** E50(3) je lokalnim filtrom (prozori 13.000 runa) izdvojio tokove koji su ravni samo lokalno, a skenirani su samo jednim ključem kroz LP2 (model G, slabiji od 300 runa). Daje li neki od njih ključ za pojedinu stranicu?
**Izvedba:** `e52 --full` (log `arhiva/radni_skripti/e52_full.log`; 4 jezgre; ≈ 3,9 h; kontrolne točke):
- tokovi i stranice:
  - (1) odabir je reproduciran: **328 tokova** (pikseli 21 / 7,2 M simbola, E48 tokovi 216 / 166,0 M, datoteke 91 / 38,8 M);
  - (3) svaki tok × ± × 55 stranica = **36.080 testova** (cijela stranica, svi pomaci, retry pravilo, runski kvadrigram);
- kontrola i kalibracija:
  - (2) pozitivna kontrola na **stvarnom nestacionarnom toku**: LP1 tekst (269 runa) šifriran tokom „slika 06 R LSB b5” od pomaka 447.287, unutar lokalno ravnog prozora → početak puta **točan**, 100 % runa, z **70,9**;
  - nula po duljini ključa (2.000–2.000.000) i po stranici, ispravljena kalibracija B2: skupni sd 19,5 → 13,8, faktor stranice 0,60–1,34.

**Rezultat:** z sredina −0,08, sd 1,08, **max 8,03**; z > 4 u 0,338 % (Gumbelov rep, §72: 0,33 %); Gumbelov mod maksimuma šuma za 36.080 testova ≈ **7,73**.

| z | stranica | tok | opaženo | nula (200, ista duljina) | Gumbel p × 36.080 | beam LM |
|---|---|---|---|---|---|---|
| 8,03 | 22 (131 runa) | LP slika 04.jpg b5, −1 | −715,2 | −781,6 ± 10,7 (max −736,5) | 0,00026 → **1** | −6,80 |
| 7,96 | 52 (179) | LP slika 03.jpg rej, −1 | −1042,7 | −1119,3 ± 13,1 (max −1076,2) | 0,00044 → **1** | −7,54 |
| 7,58 | 26 (265) | LP slika 53.jpg mod, +1 | −1636,2 | −1726,4 ± 14,8 (max −1680,1) | 0,00036 → **1** | −7,63 |

**Provjera dekodiranjem i nova napomena o beam LM.** Beam LM kandidata (−6,8 do −7,6) viši je od „šuma ≈ −8,9”. Usporedba „−8,9” ipak nije ispravna: u `_e51_check` se beam pokreće od početka **najboljeg** puta, izabranog između ~10⁶ pomaka pomoću runskog kvadrigrama, a to podiže i engleski LM. Nula istog postupka (radni skripti `beam_nul.py`, `beam_reg.py`): najbolji put slučajnog toka iste duljine daje beam LM:
- str. 22: −7,76 ± 0,19 (30 nula);
- str. 52: −7,95 ± 0,14;
- str. 26: −8,15 ± 0,19.

Opaženi su iznad svih 30 nula, ali i ocjene skena kandidata su ekstremne (maksimumi od 36.080). Regresija u nuli (str. 22, 80 nula): r = 0,24 između ocjene skena i beam LM-a. Na opaženoj ocjeni (6 sd iznad sredine, ekstrapolacija) predviđeno je −7,38 ± 0,24, a opaženo je −6,80 (rezidual z +2,4; najbolji od 3 kandidata). Pravi ključ daje ≈ −4,4 (§70). **Tekst je nečitljiv** (str. 22: „MNLSOMNYMUPYAMOTIARSCMYLIOAAGETEAUEOROWSBAGE…”; str. 52: „DEBEEABXOECURWOTECJAEAPTTHETWHEDGNG…”; str. 26: „OEULPEOEICBECURXLCPREPFDEAODSROEF…”).
**Posljedica za buduće provjere:** „šum ≈ −8,9” vrijedi za slučajan početak; za kandidate iz skena referentna vrijednost je ≈ −7,4 do −8,2 (ovisno o duljini stranice i toka).
**Zaključak:** nijedan od 328 lokalno ravnih tokova (uključujući 21 pikselni tok LP slika) nije ključ nijedne stranice LP2 **u modelu KEYSKIP** (P = C ∓ K, retry q ≈ 0,81, bez F-interruptera, ključ kontinuiran unutar stranice, početak bilo gdje u toku) → **ODBAČENO U TESTIRANOM MODELU**. Snaga: najslabija kontrola z ≥ 12 i na stranici od 66 runa (§76), a pravi ključ bio bi daleko iznad 8. Nije pokriveno:
- V-DELETE i F-interrupteri za ove tokove (E56 pokriva 478 globalno ravnih tokova, ne ovih 328);
- Atbash/Beaufort kompozicije (K2);
- reset ključa usred stranice za dijelove ≲ 30 runa.

## 85. E56 — kombinirani model (KEYSKIP + F-interrupteri + V-DELETE brisanje, dl = 2), 478 globalno ravnih tokova × 55 stranica — ODBAČENO U TESTIRANOM MODELU

**Pitanje:** §81 je pokazao da su svi dosadašnji negativi (E48–E53) vrijedili samo za KEYSKIP. Je li neki od 478 globalno ravnih tokova ključ neke stranice ako je šifra V-DELETE ili ima LP1 F-interruptere?
**Model:** Viterbi po runi (`_e51_core`) s tri dodatne vrste prijelaza:
- točan retry uvjet;
- na C_i = ᚠ dodatni prijelaz „ključ stoji” (P = F);
- brisanje 1–2 simbola ključa bez uvjeta, uz kaznu d·log 0,187.

Ostalo kao E51: runski kvadrigram, cijela stranica, svi pomaci. Izvedba: `e56 --full` (log `arhiva/radni_skripti/e56_full.log`; 4 jezgre; 5,6 h; kontrolne točke).
**(1) Krivulja snage** (LP1 tekst umetnut na početak str. 0/1/2; 9 kontrola po vrsti, 24 nule po duljini i modelu; z sred. / najslabiji):

| runa | E51 / KEYSKIP | E51 / KEYSKIP+F-int. | E51 / V-DELETE | **E56 / KEYSKIP** | **E56 / KEYSKIP+F-int.** | **E56 / V-DELETE** |
|---|---|---|---|---|---|---|
| 66 | 26,9 / 18,2 | 23,3 / 6,2 | −0,2 / −1,5 | 20,8 / 5,1 | 20,5 / 3,5 | 6,6 / 0,5 |
| 120 | 41,3 / 34,2 | 30,9 / 8,0 | −0,3 / −1,7 | 58,4 / 35,2 | 58,4 / 35,2 | 19,8 / 6,7 |
| 180 | 62,2 / 56,7 | 43,7 / 13,4 | 2,1 / −0,6 | 65,1 / 51,4 | 64,7 / 52,6 | 30,7 / 25,1 |
| 262 | 121,0 / 110,5 | 79,2 / 17,5 | 2,1 / −1,4 | 73,3 / 60,4 | 73,1 / 59,1 | 36,1 / 26,3 |

E56 pokriva sve tri konstrukcije od ≈ 120 runa naviše; najslabija kontrola je V-DELETE na 120 runa (z 6,7). Na stranicama od ≈ 66 runa snaga za V-DELETE je slaba (najslabija kontrola 0,5), a za KEYSKIP slabija od E51 (5,1 naspram 18,2): veća sloboda puta podiže maksimum nule. **Za KEYSKIP i dalje vrijedi E51 (§72, §84); E56 dopunjuje, ne zamjenjuje.**
**(2) Payloadi × 55 stranica** (990 testova, 200 nula po stranici i duljini): z sredina +0,07, sd 1,04, max 4,42 (str. 45, hash-block b5 +1: Gumbel p 0,0037 × 990 = **1**); drugi 4,04 (str. 1) → 1.
**Kalibracija:** skupni sd nule 9,6 / 7,9 / 6,9 / 6,1 (L = 2·10³ … 2·10⁶; manji od E51 jer slobodniji put smanjuje raspršenje maksimuma), faktor stranice 0,57–1,29.
**(4) 478 tokova × 55 stranica = 26.290 testova:** z sredina −0,08, sd 1,07, **max 6,61** (Gumbelov mod maksimuma šuma ≈ 7,49). Izravne provjere (200 nula iste duljine i modela):

| z | str. | tok | opaženo | nula | Gumbel p × 26.290 |
|---|---|---|---|---|---|
| 6,61 | 9 | Cicada OS `DATA/_560.00.rev` mod −1 | −1027,6 | −1055,1 ± 6,8 (max −1034,2) | 0,0037 → **1** |
| 6,07 | 0 | 2015 `Plannedp.jpg` mod −1 | −1013,7 | −1050,2 ± 7,7 (max −1017,6) | 0,0015 → **1** |
| 5,97 | 11 | 2012 `vjuNp.jpg` b5 +1 | −1051,9 | −1099,7 ± 8,2 (max −1064,0) | 0,00042 → **1** |

**Dekodiranje:** putovi su nečitljivi:
- str. 9: „UISEDIFLYENADDOCCSOPERODUTTOOBECOSSOUNFRENAD…”;
- str. 0: „HATUGOTTEWHATNGWOOFCITLEMISHYPIDMWALLALEXFOR…”;
- str. 11: „IANREURTHTEAFOOLMASFUNSCSTEAMAREACLEWIRECLUC…”.

Engleski quadgram puta je −5,0 do −5,4, ali taj put je optimiran uz slobodu brisanja, pa vrijednost nije usporediva s −4,7 za fiksni ključ. Beam LM −8,65 do −9,17 računa `_beam_retry` bez brisanja, pa za ovaj model nije mjerodavan; odluka se temelji na z i izravnoj nuli.
**Zaključak:** **ODBAČENO U TESTIRANOM MODELU.** Model: 478 globalno ravnih tokova (E49/E50(6)) × 55 stranica; ključ kontinuiran unutar stranice, početak bilo gdje; KEYSKIP, LP1 F-interrupteri i V-DELETE (vjerojatnost brisanja 0,187, do 2 uzastopna brisanja). Time je zatvorena granica iz §81 za te tokove. **Nije pokriveno:**
- V-DELETE na kratkim stranicama (≲ 80 runa);
- 328 lokalno ravnih tokova iz E52 u ovom modelu;
- V-SILENT i V-TWOLAYER;
- Atbash/Beaufort kompozicije;
- `560.13`.

## 86. Stanje nakon ciklusa 23 i prijedlozi

**Ispunjeno iz §74/4:**
- (a) 328 lokalno ravnih i pikselnih tokova po stranicama → ODBAČENO (§84);
- (b) F-interrupteri u Viterbiju → ODBAČENO za sekciju 0 (§80) i za svih 55 stranica u kombiniranom modelu (§85).

**Novo u ciklusu 23:**
- revizija koda E51: B1/B2 ispravljeni, zaključci §72–§73 ostaju (§76);
- **granica KEYSKIP**: E51 je slijep za V-DELETE (§81), a ta je granica zatvorena za 478 tokova (§85);
- lag-6 afino pravilo REPRODUCIRANO, POTENCIJALNO ZANIMLJIVO (§82);
- realni generatori ne objašnjavaju lag-5/lag-3/T7 (§78);
- obrasci Cicadinog izbora ključa i tri nova negativna testa (§83);
- **ispravak §64:** `560.13` nikad nije skeniran (§83);
- metodološka napomena: referenca beam LM-a za kandidate iz skena nije −8,9 nego ≈ −7,4 do −8,2 (§84).

**Kontrolne točke:** dugi izvodi (`e52`, `e53`, `e56` i nule E51-mreže) pišu u `podaci/ckpt/*.jsonl` i nastavljaju se nakon prekida. Ključ posla je `repr(job)`, pa promjena definicije posla zahtijeva brisanje datoteke.

**Prijedlozi za ciklus 24** (redom po omjeru vrijednosti i troška):
1. **`560.13`** (118,8 MB, jedini Cicadin pad s eksplicitnim pomakom) — G i po stranici (E51, E56). Preduvjet: korisnik dopušta repozitorij `cijhho123/cicada3301` (samo čitanje, LFS) ili datoteku stavlja u `podaci/ext3/cij/2013/additional files/Cicada OS/cicados/DATA/560.13` (sha256 `db79072c…`). Trošak ≈ 118,8 M simbola × 3 preslikavanja × ±: E51 ≈ 6 h, E56 ≈ 15 h na 4 jezgre (procjena iz brzina §84/§85).
2. **K2/K3:** Atbash, Beaufort i Atbash+3 kompozicije te NOT i obrnuti bajtovi za 478 + 328 tokova u E51. Jeftinije je proširiti `_e51_job` na C′ = f(C) nego graditi nove tokove.
3. **E56 za 328 lokalno ravnih tokova** (≈ 4 h × 2,6 ≈ 10 h).
4. **Lag-6 / lag-5 / lag-3:** lokalna kovarijacija anomalija u prozorima ≈ 500 runa (agent 2) i zajednički model. Pita se jesu li to isti položaji i iste riječi, što bi upućivalo na jedan mehanizam (npr. ručno ponavljanje ključa unutar riječi).
5. Hipoteze agenta 3: H1 (A/I za jednorunske riječi u LM-u skena), H5 (validator prostih zbrojeva na rečenicama ≤ 8 riječi).
6. Instrumenti za V-SILENT i V-TWOLAYER (Dukotah C11) — prvo krivulja snage, pa sken.


---

# CIKLUS 24 — `560.13` (Cicada OS) kao izvor ključa (E58) i kompozicije tokova (E57) (prijedlozi §86/1 i §86/2)

Datum: 2026-12-10 · Claude Code (oblak, 4 jezgre).

## 87. Dohvat `560.13` i E58: max-stabilna nula za tok od 118,8 M — ODBAČENO U TESTIRANOM MODELU

**Dohvat** (korisnik je dopustio dohvat iz `cijhho123/cicada3301` samo za čitanje, a zatim i preuzimanje DATA/560.13):
- Neuspjeli putovi:
  - anonimni git kanal za čitanje ne poslužuje LFS;
  - `media.githubusercontent.com` vraća 404;
  - LFS batch API odbija git proxy;
  - `add_repo` s pravom pisanja odbijen je i nije ponavljan.
- Uspjeli put: `https://archive.org/download/3301.iso/3301.iso/DATA%2F560.13`, datoteka iz arhiviranog ISO-a Cicada OS-a (2013.).
  - Mreža: osobno okruženje `cicada_lp2` s dopuštenim hostovima `archive.org` i `ia800905.us.archive.org`, oba odobrena od korisnika.
  - Datoteka: 118.818.811 B, sha256 `db79072ce580efa54acf5f31f3ef0eb00aef867871a051d04e27ee5e7fbc112f`. **POTVRĐENO:** sha256 i veličina odgovaraju LFS pokazivaču iz `podaci/ext3/cij`.
  - Datoteka je spremljena u `podaci/dl560/560.13`, izvan gita.
- Program iz ISO-a nije pokretan; čitaju se samo bajtovi.

**Zašto baš ta datoteka:** 2013. je Cicada dala „Dataset:13 Offset:12821 Data:…”, što se rješava XOR-om s `560.13` od tog pomaka (agent 4, §83, obrazac D). To je jedini poznati Cicadin pad s eksplicitnim pomakom koji nikad nije skeniran (§83, ispravak §64).

**Metoda (nova):** ravna nula za 118,8 M simbola izravno bi bila preskupa: 200 nula × 118,8 M × 55 stranica.
- Viterbi-maksimum preko L početaka približno je maksimum m = L/L0 neovisnih blokova duljine L0. Gumbelova raspodjela je max-stabilna: ako je max za L0 Gumbel(loc, β), onda je za L ≈ Gumbel(loc + β·ln(L/L0), β).
- Nula se mjeri na L0 = 2·10⁶ (48 replika po segmentu) i ekstrapolira na 118,8 M (faktor ≈ 59), odnosno 107,7 M (rej) i 172,3 M (b5).
- Funkcije: `_e58_gumbel_null`, `_e58_p`.

**Rezultati (`e58`, zadano, koraci 0–2):**

| korak | rezultat |
|---|---|
| (0) bajtovi | sredina 127,50, χ² 268 (df 255) → uniformno slučajni |
| (0) filtar | mod 118.818.811 simbola, unigram 28,6, Δ 27,0; rej 107.677.654, 28,0 / 27,0; b5 172.281.572, 28,0 / 27,0 → **sva tri prolaze** (LP2 26,4 / 41,4; prag 45 / 60) |
| (1) kontrola, pomak 12821 | LP1 tekst 263 runa, KEYSKIP s `560.13` mod −1: sken −458,5, početak puta točno 12821, 100 % točnih runa; ekstrapolirana nula loc −1655,6, β 11,1 → z 83,5, p 1,7·10⁻⁴⁷ |
| (1) kontrola, slučajni pomak 60.588.784 | −566,7, početak točan, 99,6 % runa; z 82,2, p 9,3·10⁻⁴⁷ |
| (2) validacija max-stabilnosti | 5 segmenata (str. 0–2 kao jedan tok, str. 5, 20, 33, 49); Gumbel iz 48 nula duljine 2·10⁵ predviđa loc za 2·10⁶. Predviđeni − izmjereni loc: +3,5, −3,0, −2,5, +6,3, +1,3, uz β 7,5–18,4, dakle pogreška ≤ 0,5 β. p-vrijednosti 48 × 5 izravnih nula od 2·10⁶ pod predviđanjem: sredina 0,52, udio < 0,05 je 0,042, udio < 0,01 je 0,008 → **kalibrirano** |

**Zaključak metode:** REPRODUCIRANO / POTVRĐENO na kontrolama.
- Max-stabilna ekstrapolacija za faktor 10 kalibrirana je u repu (0,042 i 0,008 prema nominalnim 0,05 i 0,01). Kontrola na punoj duljini toka pronalazi točan pomak sa z > 80.
- Snaga je dakle velika (snaga po stranici, §70). Faktor 59 je iza izravno provjerenog raspona, ali Gumbelova stabilnost ne ovisi o faktoru ako su blokovi neovisni; za Viterbi preko pomaka to vrijedi osim na rubovima blokova.

**(3) Model G** (`e58`, drugi izvod nakon ispravka OOM-a; koraci 0–2 ponovljeni s istim brojkama): str. 0–2 = 729 runa kao jedan tok (27²), jedan ključ iz `560.13` od bilo kojeg pomaka, KEYSKIP, E51 kvadrigram; nula iz 48 × 2·10⁶ (segment (0,3) iz koraka 2) + max-stabilnost.

| preslikavanje, predznak | z | p |
|---|---|---|
| rej −1 | +1,11 | 0,126 |
| mod +1 | −0,58 | 0,693 |
| mod −1 | −0,62 | 0,712 |
| b5 +1 | −0,85 | 0,812 |
| rej +1 | −1,00 | 0,867 |
| b5 −1 | −1,61 | 0,988 |

Najmanji p × 6 = 0,754 → **ODBAČENO U TESTIRANOM MODELU.** Model: `560.13` mod/rej/b5 ± kao jedan kontinuirani ključ kroz str. 0–2, početak bilo gdje u 118,8 M, KEYSKIP, bez F-int., V-DELETE i kompozicija. Snaga: kontrola od 263 runa ima z ≈ 83, a 729 runa daje još jači signal.

**Tehnička napomena (OOM):** stari `_e48_map` za b5 gradio je int64 matricu bitova (≈ 64 B po ulaznom bajtu). Za 560.13 to je ≈ 11 GB po radniku, pa je jedan radnik ubijen, a `multiprocessing.Pool` je zastao bez greške (prvi zadani izvod prekinut je zbog toga).
- Ispravak: b5 se računa u dijelovima od 5 MiB; vrijednosti su identične staroj funkciji (provjereno).
- Ključ se sprema jednom kao uint8 u `podaci/ckpt/kljucevi/` i radnici ga dijele s mmap (`_e58_key`; najveći RSS 782 MB).
- Pouka: za tokove od 10⁸ i više simbola gradi ključ jednom i dijeli ga; zastoj Poola znači ubijenog radnika → provjeri `dmesg`.

**(4) Svaka stranica neovisno** (`e58 --full`): 55 str. × 3 preslikavanja × ± = 330 testova; ključ `560.13` počinje bilo gdje i kontinuiran je unutar stranice; KEYSKIP; E51 kvadrigram; nula po stranici iz 48 × 2·10⁶ (β 6,2–14,4) uz max-stabilnu ekstrapolaciju.
- Ukupno: z sredina −0,21, sd 0,91, max 3,85; p < 0,05 ima 0,033, p < 0,01 ima 0,009 (nominalno 0,05 / 0,01); najmanji p 0,00403 × 330 = **1** (zadnji nastavak 16.327 s; izvod je zbog restarta kontejnera rađen u više nastavaka s kontrolnim točkama).

| kandidat | z | p × 330 | početak | beam LM | put |
|---|---|---|---|---|---|
| str. 40 b5 +1 | +3,85 | 1 | 136.139.825 | −7,89 | FDNOTWLEAWGFLIURCIIAPXTHBEAMXUNG… |
| str. 37 b5 +1 | +3,46 | 1 | 171.642.952 | −7,76 | AMTHBSBMLNGHTHNGNGFWPEFUASUXXBEU… |
| str. 37 rej −1 | +3,21 | 1 | 66.301.657 | −7,86 | OECSUFNNNPGFTURHAEEAEICENAHIIPHX… |
| str. 45 rej +1 | +2,55 | 1 | 52.967.357 | −8,02 | CFNGUNRBJESRTHWEADTHEGARPFTHEWMM… |
| str. 45 b5 −1 | +2,26 | 1 | 123.534.724 | −8,60 | CNGUREARATPONHIORNEAEWDSTHRYMUAY… |

Svi beam LM-ovi (−7,76 do −8,60) su unutar reference za najbolji put slučajnog toka (−7,4 do −8,2, §84) ili ispod nje, a tekst je nečitljiv. Raspodjela p je blizu uniformne (0,033 / 0,009), dakle nula je kalibrirana i na stvarnim podacima.

**Zaključak E58:** `560.13` kao izvor ključa za LP2 → **ODBAČENO U TESTIRANOM MODELU**.
- Model: bajtovi → mod/rej/b5, P = C ∓ K, KEYSKIP (collision-retry, q 0,8075), bez F-interruptera, bez V-DELETE i bez kompozicija.
- Testirane varijante: (G) jedan kontinuirani ključ kroz str. 0–2; (S) ključ ispočetka na svakoj stranici, bilo koji pomak.
- Snaga: kontrola od 263 runa ima z ≈ 83.
- Nije pokriveno:
  - ključ kontinuiran preko više stranica osim str. 0–2 (npr. kroz cijeli LP2 od jednog pomaka; model G je samo za str. 0–2);
  - XOR `560.13` s drugom datotekom;
  - kompozicije (E57) i V-DELETE/F-int. (E56) s `560.13`;
  - druga preslikavanja bajtova (npr. 16-bitne riječi).
- Logovi: `arhiva/radni_skripti/c24_e58_full.log`.

## 88. E57: kompozicije tokova (Atbash, Beaufort, Atbash+3, ključ unatrag, NOT) u E51 — ODBAČENO U TESTIRANOM MODELU (payloadi i 478 tokova)

**Plan (§86/2):** ako je Cicada tok ključa ili rezultat dodatno transformirala, E51 traži krivi odnos C–K. Sve testirane kompozicije mogu se napisati kao P = (εC + c) + s·K (mod 29). Zato se sken izvodi na transformiranom ciphertextu C′ = εC + c, što je bijekcija C, pa je pravilo collision-retry očuvano. Ključ unatrag znači obrnuti tok.

| transformacija | (ε, c, obrnuto) |
|---|---|
| Atbash | (−1, 28) |
| Beaufort | (−1, 0) |
| Atbash+3 | (−1, 2) |
| ključ unatrag | (1, 0, da) |
| NOT bajtova (samo za preslikavanje mod) | (255 − b) mod 29 = 23 − K → C′ = C + 6 uz +, C + 23 uz − |

- Funkcije: `_e57_tc` i `_E57_TR`, te proširenje `_e51_job`, `_e51_grid` i `_e51_check` parametrom `tr`.

**(1) Kontrole** (120 runa LP1, KEYSKIP od pomaka 50.000 pa kompozicija; 9 kontrola i 24 nule po transformaciji; z sredina / najslabiji):

| transformacija | E51 bez transformacije | E57 | početak točan, točne rune |
|---|---|---|---|
| Atbash | 0,6 / −1,0 | 36,0 / 27,9 | 100,0 % |
| Beaufort | 0,0 / −1,9 | 36,7 / 28,5 | 99,7 % |
| Atbash+3 | 0,1 / −1,3 | 42,8 / 34,0 | 99,9 % |
| ključ unatrag | 0,8 / −1,2 | 42,9 / 32,8 | 99,8 % |
| NOT | −0,2 / −1,4 | 46,2 / 42,2 | 99,7 % |

→ **Običan E51 je potpuno slijep za kompozicije** (z ≈ 0). To je nova granica svih dosadašnjih negativa E48–E56: oni ne pokrivaju kompozicije. E57 ih čita s punom snagom.

**(2) Payloadi** × 3 preslikavanja × ± × kompozicije × 55 str. = 4290 testova, 200 nula po duljini i transformaciji (1202 s):
- z sredina −0,01, sd 1,01, max 5,62;
- po transformaciji max: Atbash+3 5,62, ključ unatrag 4,95, Atbash 4,91, Beaufort 4,26, NOT 3,36.

| kandidat | z | Gumbel p | × 4290 | beam LM | put |
|---|---|---|---|---|---|
| Atbash+3, str. 27, `2014-01-liber-primus-hash-block` rej −1 | +5,62 | 0,0011 | 1 | −8,24 | HYATHEATACEBUDTICDOEBUEOHYTNGUEG… |
| ključ unatrag, str. 49, isti hash-block b5 −1 | +4,95 | 0,0022 | 1 | −6,82 | AOLOFPULMPALIAREOPEEAESIACAEAEUR… |

Beam LM −6,82 je bolji od reference za najbolji put iz skena (−7,4 do −8,2, §84), ali tekst je nečitljiv i p je nakon korekcije 1.
**Zaključak (2):** **ODBAČENO U TESTIRANOM MODELU** — payloadi × kompozicije, ključ kontinuiran unutar stranice, KEYSKIP, bez F-int. i V-DELETE.

**`--full` (3):** 478 globalno ravnih tokova (s predznakom) × kompozicije × 55 stranica.
- Skenova je 2068: 478 × 4 transformacije plus 78 tokova s preslikavanjem mod × 2 varijante NOT (C + 6 uz +, C + 23 uz −). To daje **113.740 testova**.
- Nula: 200 po duljini ključa i transformaciji (mreža L = 2000 … 2·10⁶), s faktorom sd po stranici.
- Prvi pokušaj je namjerno prekinut (oslobađanje jezgri za E58). Ponovni izvod išao je kroz kontrolne točke po transformaciji (`e57_t{ε}_{c}_{rev}`, `…_nula`) i preživio je jedan restart kontejnera; ukupno ≈ 10,5 h na 4 jezgre.
- Koraci (1) i (2) su ponovljeni s istim brojkama.

| transformacija | testova | z sredina | sd | max |
|---|---|---|---|---|
| Atbash (−1, 28) | 26.290 | +0,01 | 1,06 | 10,44 |
| Beaufort (−1, 0) | 26.290 | +0,02 | 1,04 | 7,17 |
| Atbash+3 (−1, 2) | 26.290 | −0,01 | 1,09 | 8,53 |
| ključ unatrag (1, 0, rev) | 26.290 | +0,01 | 1,05 | 6,76 |
| NOT, C + 23 (1, 23) | 4.290 | +0,02 | 1,06 | 5,66 |
| NOT, C + 6 (1, 6) | 4.290 | −0,00 | 1,02 | 6,51 |
| **ukupno** | **113.740** | +0,00 | 1,06 | 10,44 |

- Udio z > 4 je 0,320 % (Gumbelov rep standardiziranog maksimuma, §72: ≈ 0,33 %).
- Gumbelov mod maksimuma šuma za 113.740 testova je ≈ 8,63 ((ln n − 0,5772)/1,2825, kao u §72). Uz istu prilagodbu je P(max ≥ 10,44) ≈ 0,093 (izračunato u ovoj sesiji iz iste formule).

Pet najboljih: z 10,44 Atbash str. 1 `Winners leak/inVmnbQ.jpg` b5 +1; 8,53 Atbash+3 str. 43 `Winners leak/KaGgU2j.jpg` mod −1; 8,35 Atbash+3 str. 27 `2014/additional images/spectogram.jpg` b5 −1; 8,00 Atbash str. 1 `Cicada OS/DATA/_560.00.rev` b5 −1; 7,77 Atbash+3 str. 43 `inVmnbQ.jpg` rej +1.

Provjera tri najbolja (`_e51_check`, 200 nula iste duljine ključa i iste transformacije, Gumbel, × 113.740, dekodiranje):

| kandidat | z | opaženo / nula (sred. ± sd, max) | Gumbel p | × 113.740 | beam LM | put |
|---|---|---|---|---|---|---|
| Atbash, str. 1, `inVmnbQ.jpg` b5 +1 (L = 1.209.775) | +10,44 | −1619,0 / −1722,3 ± 13,0, max −1677,1 | 0,0001 | 1 | −8,15 | CTHYYOEJSFOMPDSEEATBALLBIANEDDAL… |
| Atbash+3, str. 43, `KaGgU2j.jpg` mod −1 (L = 109.569) | +8,53 | −1719,5 / −1811,0 ± 14,7, max −1757,4 | 0,00018 | 1 | −7,92 | NGHIAERIANGEAABTHFSFANBONGESWHOM… |
| Atbash+3, str. 27, `spectogram.jpg` b5 −1 (L = 605.058) | +8,35 | −1406,8 / −1506,2 ± 14,3, max −1458,3 | 0,00011 | 1 | −7,85 | IASCEMIALEMNCCEDOEMGIMBECCHGANGH… |

- Opažene vrijednosti premašuju maksimum 200 nula, ali Gumbelov p od 10⁻⁴ nakon korekcije za 113.740 testova je 1.
- Beam LM-ovi (−7,85 do −8,15) su u referenci za najbolji put slučajnog toka (−7,4 do −8,2, §84), a tekst je nečitljiv.
- Tri kandidata dolaze iz različitih datoteka, stranica i transformacija; nema ponavljanja istog para (tok, transformacija) na više stranica.

**Zaključak (3):** **ODBAČENO U TESTIRANOM MODELU** — 478 globalno ravnih javnih Cicadinih tokova × kompozicije Atbash, Beaufort, Atbash+3, ključ unatrag i NOT (samo mod).
- Model: P = (εC + c) ∓ K, ključ kontinuiran unutar stranice od bilo kojeg pomaka, KEYSKIP, E51 kvadrigram, bez F-int. i V-DELETE.
- Snaga: kontrole od 120 runa imaju z ≥ 27,9 (najslabija kontrola).
- Nije pokriveno:
  - kompozicije za 328 lokalno ravnih tokova (E52) i za `560.13`;
  - kompozicije zajedno s F-int./V-DELETE (E56 × E57);
  - druge transformacije (npr. afine s ε ∉ {±1}, permutacije abecede, Vigenère na ključu).
- Log: `arhiva/radni_skripti/c24_e57_full.log`.

## 89. Stanje nakon ciklusa 24 i prijedlozi

**Rezultat ciklusa 24:**
- `560.13` (Cicada OS, jedini Cicadin izvor s eksplicitnim pomakom koji prije nije skeniran) dohvaćen je, provjeren (sha256) i skeniran (E58). Model G (str. 0–2 kao jedan tok, 6 testova) i model S (svaka stranica, 330 testova) → **ODBAČENO U TESTIRANOM MODELU** (§87).
- Nova metoda za tokove od 10⁸+ simbola: max-stabilna Gumbelova nula, validirana 2·10⁵ → 2·10⁶ (p < 0,05 u 4,2 %, p < 0,01 u 0,8 %) i na stvarnim podacima (330 testova: 0,033 / 0,009) → **REPRODUCIRANO** kao instrument (§87).
- **POTVRĐENO (granica):** običan E51 je slijep za kompozicije (z ≈ 0, §88). Dakle negativi E48–E56 ne pokrivaju Atbash/Beaufort/Atbash+3/ključ unatrag/NOT.
- E57 tu granicu zatvara za payloade (4290 testova) i 478 globalno ravnih tokova (113.740 testova) → **ODBAČENO U TESTIRANOM MODELU** (§88).
- Tehnika: OOM kod b5 za velike datoteke ispravljen (`_e48_map` po dijelovima, `_e58_key` uint8 + mmap); kontrolne točke po stranici; kontejner u oblaku se gasi kad sesija miruje (nohup + pozadinski čekač, nastavak kroz kontrolne točke).

**Granice koje ostaju:** svi negativi vrijede za modelirani mehanizam (pravilo 9). Neisprobano ostaje:
1. E57 (kompozicije) za 328 lokalno ravnih tokova (E52) i za `560.13` (s max-stabilnom nulom).
2. E56 (F-int. + V-DELETE) za `560.13` i za 328 lokalnih tokova.
3. Ključ kontinuiran preko cijelog LP2 (ili preko sekcija) iz `560.13` od jednog pomaka — model G proširen na sve stranice, uz pomak-po-sekciji kao alternativu.
4. Kovarijacija lag-3/5/6 (§82, E55 POTENCIJALNO ZANIMLJIVO): zajednički model s pravilom protiv dvojki.
5. V-SILENT i V-TWOLAYER: još nema instrumenta.

**Prijedlog za ciklus 25 (redom isplativosti):**
1. **E57 × `560.13`** (≈ 4–5 h): 5 kompozicija × 3 preslikavanja × ± × 55 str., nula max-stabilnošću (`_e58_gumbel_null` s `tr`). Kontrola: pomak 12821 kroz kompoziciju.
2. **G-LP2** (≈ 2–3 h): jedan pomak u `560.13` za cijeli LP2 ili po sekcijama; nula max-stabilnošću. Ovo je najprirodniji „Dataset:13 Offset:…” model.
3. **E57 za 328 lokalnih tokova** (≈ 6–8 h, kontrolne točke).
4. Ako sve to bude negativno: dovršiti zaključni sažetak kao konačan i, po želji korisnika, prijeći na kovarijaciju lag-3/5/6 ili instrument za V-SILENT.

# CIKLUS 25 — E57 × `560.13` (prijedlog §89/1)

Datum: 2026-12-14 – 15 · Claude Code (oblak, 4 jezgre; dio skenova na korisnikovu laptopu).

## 90. E59: kompozicije s ključem iz `560.13` (model S na prefiksima stranica)

**Plan.** Spojiti E57 (kompozicije, §88) i E58 (`560.13`, §87).
- Model: P = (εC + c) ∓ K, gdje je K iz `560.13` (mod/rej/b5) od bilo kojeg pomaka. Ključ počinje ispočetka na svakoj stranici (model S), uz KEYSKIP.
- Kompozicije: Atbash, Beaufort, Atbash+3, ključ unatrag te NOT (samo mod). To daje 26 kombinacija × 55 stranica = 1430 testova.
- Nula: max-stabilna (48 × 2·10⁶ po stranici i kompoziciji, ekstrapolacija na 107–172 M).
- Pozitivno bi bilo: p × 1430 < 0,05 i čitljiv otvoreni tekst. Negativno: raspodjela p blizu uniformne i nečitljivi kandidati.

**Zašto prefiks od 64 rune.** Puna stranica bi trajala ≈ 40 h (E58 (4): ≈ 100 s po poslu na 4 jezgre).
- Izmjereno u ovoj sesiji: sken 64 runa × 118,8 M traje 92 s na jednoj jezgri. Kontrola Atbash, pomak 12821 daje z 13,4 na 48 runa i z 30,2 na 64 rune; bez kompozicije z −0,2.
- Najkraća stranica LP2 ima 66 runa (medijan 263), pa prefiks od 64 rune pokriva svaku stranicu.
- Model je isti kao S; manja duljina samo smanjuje snagu, koja ostaje velika (vidi kontrole).
- Kod: `cmd_e59`, `_e59_ctl`, `E59_N = 64`; `_e51_job` sada prima segment (a, b, n) = prvih n runa stranica a..b−1.

**Zašto se G-LP2 (§89/2) ne skenira zasebno.** Jedan ključ iz `560.13` kroz cijeli LP2 od jednog pomaka je poseban slučaj modela S (E58 (4)): svaka stranica tada ima svoj pomak u istom toku. Pod tim modelom svaka stranica bi u E58 (4) dala z reda 80 (kontrola od 263 runa: z 83,5, §87). Najveći z u E58 (4) bio je 3,85.
→ G-LP2 (bez kompozicija, bez F-int./V-DELETE) je **ODBAČENO U TESTIRANOM MODELU** kao posljedica modela S (§87); nije zaseban izvod.

**(0) Kontrole** (`e59`): 64 rune LP1, KEYSKIP s `560.13` mod od pomaka 12821 (za ključ unatrag: od pomaka 12821 u obrnutom toku), pa kompozicija. Nula 16 × 2·10⁶ + max-stabilnost.

| kompozicija | E58 bez kompozicije: z | E59: z | p | početak, točne rune |
|---|---|---|---|---|
| Atbash | 0,1 | 24,6 | 1,2·10⁻¹⁴ | točan, 100 % |
| Beaufort | 1,0 | 11,0 | 4,2·10⁻⁷ | točan, 100 % |
| Atbash+3 | −0,1 | 13,4 | 1,8·10⁻⁸ | točan, 100 % |
| ključ unatrag | 1,1 | 20,6 | 1,8·10⁻¹² | točan, 100 % |
| NOT (C + 6, +) | 0,3 | 25,9 | 2,1·10⁻¹⁵ | točan, 100 % |

→ E58 je slijep za kompozicije (z ≈ 0), a E59 ih nalazi. Najslabija kontrola (Beaufort, p 4,2·10⁻⁷ × 1430 ≈ 6·10⁻⁴) i dalje prolazi Bonferroni.

**(1) Max-stabilnost na prefiksima** (Atbash, 55 prefiksa, 48 nula s 2·10⁵ i 48 s 2·10⁶):
- (predviđeni − izmjereni loc)/β: sredina +0,06, sd 0,40; β 4,7–7,8;
- p izravne nule pod predviđanjem: sredina 0,51, < 0,05: 0,037, < 0,01: 0,006 → **kalibrirano** (kao §87).

**`--full` (2)–(4)** (log `arhiva/radni_skripti/c25_e59_full.log`; izvod je zbog gašenja kontejnera tekao u više dijelova, dio skenova je napravljen na korisnikovu laptopu, a kontrolne točke su spojene: 637 + 657 skenova, presjek 549, unija 745; zadnji dio 685 skenova za 17.664 s na 4 jezgre, ≈ 26 s po skenu):

**(2) Nula po kompoziciji** (48 × 2·10⁶ po prefiksu, Gumbel): β po prefiksu (−1, 28) 4,7–7,8; (−1, 0) 4,7–8,4; (−1, 2) 4,8–7,9; (1, 0) 4,5–8,1; (1, 6) 4,1–7,8; (1, 23) 5,0–7,7 — isti red veličine kao (1), pa je ekstrapolacija na 10⁸ ista kao u kalibraciji.

**(3) 1430 testova** (26 kombinacija = mod/rej/b5 × ± × kompozicije, NOT samo za mod; × 55 prefiksa od 64 rune):
- z: sredina −0,12, sd 1,00, max 4,52; p < 0,05: 3,7 %, p < 0,01: 0,8 % → raspodjela p blizu uniformne;
- najmanji p 0,0017 × 1430 = 1;
- max z po kompoziciji: NOT 4,52 · Beaufort 3,62 · Atbash 3,47 · ključ unatrag 3,34 · Atbash+3 3,18 (kontrole istog postupka: z 11,0–25,9).

**(4) Tri najbolja** (200 nula iste kompozicije na istom prefiksu, Gumbel + max-stabilnost; beam LM uz **nulu istog postupka**: 8 slučajnih ključeva iste duljine, isti prefiks i kompozicija → sken, najbolji put, beam; dodano u ovom ciklusu, `_e59_bnul`):

| kandidat | z (48 nula) | 200 nula: z, p × 1430 | početak | beam LM | nula beam LM (8): sredina, raspon | tekst (prvih 60) |
|---|---|---|---|---|---|---|
| NOT, str. 9, mod −1 | 4,52 | 2,49, 1 | 57.873.236 | −6,58 | −6,85, −7,20 … −6,57 | FCYSWNGTIMMLTPEPDUAUIALEATEWEGBARILUMNEXTHENIAYADLYDIEREOGRD |
| Beaufort, str. 10, mod −1 | 3,62 | 4,31, 1 | 30.358.731 | −6,36 | −6,80, −7,55 … −6,46 | DTLGERFRSEABLYNGSWAHASOOIDOFPITGSUOCLRECWETINFLUCRYTHESSTACN |
| Atbash, str. 20, b5 −1 | 3,47 | 2,12, 1 | 144.384.614 | −6,34 | −6,80, −7,18 … −6,47 | XPSONHCOSREDONEWSUHLLDIMHSIAMUGHTESCSYEAIESUDITINTHATHUDLYRI |

- Prvi izvod koraka (4) beam LM je uspoređivao s rasponom iz §84 (−7,4 do −8,2). **Taj raspon ovdje ne vrijedi:** §84 je mjeren na cijelim stranicama i kraćim tokovima, a ovdje se bira najbolji od ≈ 10⁸ pomaka na samo 64 rune, pa je najbolji put šuma znatno „engleskiji” (≈ −6,8). Zato je dodana nula istog postupka i korak (4) ponovljen (skenovi iz kontrolnih točaka, brojke (0)–(3) identične).
- Dva kandidata su malo iznad najboljeg od 8 nula (−6,36 i −6,34 prema −6,46 i −6,47). To nije značajno: (a) s 8 replika empirijski p ≥ 1/9; (b) kandidati su 3 najbolja od 1430 po ocjeni skena, a ocjena skena i LM najboljeg puta su pozitivno povezani, dok nula od 8 replika ne uključuje taj izbor; (c) engleski tekst daje ≈ −4,7, a sva tri teksta su nečitljiva (pojedine riječi kao THAT, DONE, NEWS su posljedica optimizacije po jezičnom modelu).

**Zaključak §90 — ODBAČENO U TESTIRANOM MODELU.** Model: P = (εC + c) ∓ K, K = `560.13` preslikan s mod/rej/b5, od bilo kojeg pomaka, ključ ispočetka na svakoj stranici (S), KEYSKIP/retry, bez F-interruptera i bez brisanja, kompozicije Atbash, Beaufort, Atbash+3, ključ unatrag i NOT (mod), prvih 64 rune svake stranice, engleski/Runeglish otvoreni tekst. Snaga: kontrole z 11,0–25,9 (najslabija Beaufort, p 4,2·10⁻⁷ × 1430 ≈ 6·10⁻⁴), opaženi max z 4,52 i p × 1430 = 1.
- Budući da je pomak slobodan na svakoj stranici, isto pokriva i ključ iz `560.13` kontinuiran kroz cijeli LP2 (G-LP2) **s kompozicijama** (KEYSKIP).
- Granice: druge kompozicije ili preslikavanja bajtova; kompozicije uz F-int./V-DELETE (E56 × E57); otvoreni tekst koji nije engleski.
- Metodološka lekcija (dopuna pravila 10): referenca beam LM-a ovisi o duljini ključa i duljini segmenta; za 64 rune i 10⁸ pomaka nula je ≈ −6,8 (raspon −7,55 … −6,46), ne −7,4 … −8,2. Za kandidate izabrane iz N testova referenca je još viša (efekt izbora).

## 91. Stanje nakon ciklusa 25 i prijedlozi za ciklus 26

**Stanje.** `560.13` je sada odbačen u testiranim modelima i s kompozicijama (§90), uključujući kontinuirani ključ kroz LP2 (G-LP2). Od Cicadinih artefakata koje znamo nijedan nije ključ u modelima KEYSKIP ± kompozicije; za F-int./V-DELETE (E56) testirani su 478 globalnih tokova (§85), ali ne `560.13` ni 328 lokalnih tokova.

**Ostaje otvoreno** (redom po omjeru cijene i vrijednosti):
1. **Kovarijacija lag-3/5/6** (§50, §59, §82): analitički, minute; jedini preostali „signali” u samom šifratu. Pozitivno: zajednički uzrok (npr. jedan mehanizam koji objašnjava sva tri) s family-wise p < 0,05 na preregistriranom testu; negativno: neovisni ili objašnjivi generatorom.
2. **E57 za 328 lokalnih tokova** (kompozicije × lokalno ravni/pikselni tokovi × 55 str.): trajanje izmjeriti na malom uzorku prije izvoda.
3. **E56 × `560.13`** (F-int./V-DELETE s ključem od 10⁸): na 64 rune E56 ima slabiju snagu (§85: dobra od ≈ 120 runa), pa treba dulji prefiks, što je skuplje od E59. Prije izvoda: kontrola snage na 64 i 120 runa i mjerenje trajanja jednog skena.
4. **Kalibracija beam LM-a za izabrane kandidate** (efekt izbora iz N testova): jeftina simulacija s kratkim ključevima; pomaže čitati sve buduće kandidate.
5. V-SILENT / V-TWOLAYER: nema instrumenta; treba prvo definirati model koji je provjerljiv.

**Prijedlog za ciklus 26:** 1 (brzo) pa 2; 3 samo ako korisnik želi dug izvod (laptop i5-1335U je za ove poslove ≈ 4× sporiji od 4 jezgre u oblaku, §90).

# CIKLUS 26 — kovarijacija lag-3/5/6 (prijedlog §91/1)

Datum: 2026-12-15 · Claude Code (oblak, 4 jezgre).

## 92. E60: imaju li lag-3, lag-5 i lag-6 zajednički izvor?

**Plan (zapisan i kodiran prije pokretanja na LP2).** Tri slaba signala unutar riječi, svaki na razini POTENCIJALNO ZANIMLJIVO:
- **lag-5:** višak ponavljanja c[i+5] = c[i] (§9);
- **lag-6:** višak pravila c[i+6] ≡ 24 − 2·c[i] (§82);
- **lag-3:** manjak razlika koje su česte u engleskom (§50).

Ako ih stvara jedan mehanizam (npr. postupak koji djeluje samo na dijelu stranica ili riječi), signali bi se trebali pojavljivati zajedno. Ako su to tri neovisne slučajnosti, ne bi.
- **Mjere po riječi:** a5 = broj lag-5 ponavljanja, a6 = broj lag-6 pogodaka, a3 = Σ w3(c[i+3] − c[i]), gdje je w3 engleski profil razlika na lagu 3 umanjen za 1/29.
- **(P) stranice:** standardizirani višak (a − n·p)/√(n·var) po stranici, Pearson r preko 55 stranica.
- **(W) riječi:** riječi duljine ≥ 7, r unutar slojeva iste duljine (da duljina riječi ne stvori lažnu vezu).
- **Statistika zajedničkog mehanizma:** S = r56 − r53 − r63 (očekivani predznaci: lag-5 i lag-6 zajedno, lag-3 manjak uz njih). Jednostrano.
- **Nule:** N1 = slučajni tekst (uniformno + pravilo protiv dvojki, ista struktura riječi; hvata ovisnost preklopljenih parova); N2 = neovisna permutacija signala (stranice; unutar sloja duljine). p = veći od dva; Bonferroni × 2 (P i W).
- **Kontrole:** u slučajni tekst umetnuto 30 lag-5 ponavljanja i 33 lag-6 pogotka (≈ višak LP2) — (a) na istih 16 stranica, (b) u istih 30 riječi (zajednički mehanizam), (c) na dva neovisna skupa stranica (neovisni mehanizmi, lažno pozitivni).
- **Pozitivno:** p × 2 < 0,05 uz kontrolu koja pokazuje da test ima snagu za taj tip mehanizma. **Negativno:** p velik, a kontrola (a)/(b) otkrivena → zajednički mehanizam te jačine ODBAČEN; ako kontrola nema snage → NEPOTVRĐENO (test preslab).

**Rezultat** (`e60 --full`, 37 s; log `arhiva/radni_skripti/c26_e60_full.log`):
- Signali su reproducirani: lag-5 ponavljanja 102 (očekivano 71,5), lag-6 27x+24 77 (očekivano 43,7), lag-3 Σw3 = −1,237 (manjak engleskih razlika). Riječi: 2.928, od toga 554 duljine ≥ 7.

| razina | r56 | r53 | r63 | S = r56 − r53 − r63 | nula N1 (5000) | N2 (10.000) | p (veći) × 2 |
|---|---|---|---|---|---|---|---|
| stranice (55) | +0,153 | +0,311 | +0,085 | **−0,243** | +0,004 ± 0,237 | −0,001 ± 0,233 | 0,856 × 2 = 1 |
| riječi (sloj duljine) | +0,075 | +0,017 | +0,075 | **−0,017** | +0,000 ± 0,079 | +0,000 ± 0,082 | 0,584 × 2 = 1 |

**Kontrole** (200 replika, umetnuto 30 lag-5 + 33 lag-6 ≈ višak LP2; prag α = 0,05/2):

| kontrola | S_P (otkriveno) | S_W (otkriveno) | r56 str. / rij. |
|---|---|---|---|
| zajednički mehanizam na 16 stranica | +0,355 (**0,35**) | +0,033 (0,06) | +0,319 / +0,050 |
| zajednički mehanizam u 30 riječi | +0,219 (0,16) | +0,233 (**0,84**) | +0,266 / +0,260 |
| neovisni mehanizmi (lažno pozitivni) | +0,037 (0,03) | −0,007 (0,03) | −0,028 / −0,026 |

- **Eksplorativno** (6 pojedinačnih korelacija, dvostrani p iz N1): jedina ispod 0,05 je r53 po stranicama = +0,311, p 0,018 → × 6 = 0,106. Predznak je **suprotan** hipotezi zajedničkog mehanizma (stranice s više lag-5 ponavljanja imaju *više*, a ne manje, engleskih razlika na lagu 3). → NEPOTVRĐENO.
- Na razini riječi LP2 r56 = +0,075 (kontrola zajedničkog mehanizma u riječima: +0,260); S_W = −0,017 je u sredini nule.

**Zaključak §92.**
- Zajednički mehanizam **na razini riječi** (iste riječi nose lag-5 i lag-6 višak, uz lag-3 manjak), jačine koja objašnjava višak LP2 — **ODBAČENO U TESTIRANOM MODELU** (snaga 0,84; S_W LP2 −0,017, p × 2 = 1). Granica: mehanizam koji djeluje na različitim riječima za različite lagove ili čiji je lag-3 dio drugog predznaka ovim testom nije isključen; lag-3 manjak nije umetnut u kontrolu.
- Zajednički mehanizam **na razini stranica** (dio stranica „aktivan”) — **NEPOTVRĐENO** (test preslab): test ima snagu samo 0,35 na 55 stranica (podataka je premalo), a LP2 daje S_P −0,243 (p × 2 = 1), dakle nema ni nagovještaja.
- Posljedica za tumačenje: tri signala (svaki family-wise p ≈ 0,02–0,2, §9, §50, §82) ne pokazuju zajedničko pojavljivanje. To je u skladu s time da su neovisna slučajna odstupanja; mehanizam koji bi ih sve objasnio nije podržan. Status pojedinačnih signala ostaje POTENCIJALNO ZANIMLJIVO / NEPOTVRĐENO.

## 93. Stanje nakon ciklusa 26 i prijedlozi za ciklus 27

**Stanje.** Uz §91: tri slaba signala u šifratu (lag-3/5/6) nemaju zajednički izvor na razini riječi (§92). Ni jedan otvoreni smjer ne proizlazi iz samog šifrata; preostali su testovi izvora ključa.

**Prijedlozi** (redom po omjeru cijene i vrijednosti):
1. **E57 za 328 lokalnih tokova** (§91/2): kompozicije × lokalno ravni/pikselni tokovi × 55 str.; trajanje izmjeriti na malom uzorku.
2. **Kalibracija beam LM-a za izabrane kandidate** (§91/4): koliko je najbolji put „engleskiji” kad se bira najbolji od N testova; jeftino (kratki ključevi), korisno za čitanje svih budućih kandidata.
3. **E56 × `560.13`** (§91/3): skupo; prvo kontrola snage na 64/120 runa i mjerenje trajanja.
4. V-SILENT / V-TWOLAYER: prvo definirati provjerljiv model.

# CIKLUS 27 — kompozicije × lokalno ravni tokovi (prijedlog §93/1)

Datum: 2026-12-16 · Claude Code (oblak, 4 jezgre).

## 94. E61: kompozicije (E57) za 328 lokalno ravnih tokova (E50(3))

**Plan (prije pokretanja).** E52 (§84) je 328 lokalno ravnih tokova (21 pikselni tok LP slika, 216 E48 tokova, 91 datoteka) skenirao po stranicama samo bez kompozicije. E57 (§88) je pokazao da je običan sken za kompozicije slijep (z ≈ 0). Ostala je rupa „K2” iz §84.
- **Model:** P = (εC + c) ∓ K, K = lokalni tok od bilo kojeg pomaka, ključ ispočetka na svakoj stranici, KEYSKIP/retry; kompozicije Atbash, Beaufort, Atbash+3, ključ unatrag, NOT (samo bajtno mod).
- **Kontrola:** stvarni nestacionarni tok (najveći pikselni tok), LP1 tekst iz lokalno ravnog prozora, svaka kompozicija; očekivano: E52 bez kompozicije z ≈ 0, E61 z visok i točan početak.
- **Nula:** mreža E57 po kompoziciji (duljine 2·10³–2·10⁶, po stranici; kontrolne točke iz ciklusa 24 ponovno korištene, isti seedovi).
- **Pozitivno:** Gumbel p × N < 0,05 (≥ 200 nula iste duljine) i čitljiv tekst (beam LM iznad nule istog postupka, §90). **Negativno:** raspodjela z kao u §84/§88, max blizu Gumbelova moda šuma.
- Zadano: 21 pikselni tok (najzanimljiviji: pikseli samih LP slika); `--full`: svih 328.

**Rezultat zadane varijante** (`e61`, 21 pikselni tok LP slika; ≈ 42 min na 4 jezgre, od toga 621 s lokalni filtar; log `arhiva/radni_skripti/c27_e61.log`):
- (0) lokalni filtar reproduciran: 328 tokova (pikseli 21 / 7,2 M, E48 216 / 166,0 M, datoteke 91 / 38,8 M) — isto kao §84.
- (1) kontrole (stvarni nestacionarni tok „slika 06 R LSB b5”, L = 499.581; 269 runa LP1; z iz 6 nula, pa napuhan, ali razlika je nedvosmislena):

| kompozicija | E52 bez kompozicije: z | E61: z | početak, točne rune |
|---|---|---|---|
| Atbash | −0,3 | 156,6 | točan, 100 % |
| Beaufort | 1,3 | 78,1 | točan, 100 % |
| Atbash+3 | −1,5 | 73,1 | točan, 100 % |
| ključ unatrag | −1,0 | 106,1 | točan, 100 % |
| NOT | −0,2 | 103,0 | točan, 100 % |

- (2)–(3) 21 tok × ± × 4 kompozicije (NOT otpada: nijedan pikselni tok nema bajtno mod preslikavanje) × 55 str. = **9.240 testova**: z sredina −0,23, sd 1,11, **max 6,87**; z > 4: 0,16 %; Gumbelov mod maksimuma šuma ≈ 6,67. Max po kompoziciji: Atbash 6,87 · Atbash+3 6,68 · Beaufort 5,45 · ključ unatrag 4,60.
- (4) kandidati (200 nula iste duljine, Gumbel, Bonferroni, dekodiranje); prva dva su isti pogodak (kod sivih slika „siva LSB” i „R LSB” daju gotovo isti tok):

| kandidat | opaženo | nula (200) | Gumbel p × 9.240 | beam LM | tekst |
|---|---|---|---|---|---|
| Atbash, str. 5, slika 14 siva LSB b5 +1 | −1640,0 | −1719,1 ± 16,4 (max −1646,5) | 0,0012 → 1 | −7,92 | AOFLEONDIADNHLEAPYDCITHD… |
| Atbash, str. 5, slika 14 R LSB b5 +1 | −1640,0 | −1718,9 ± 16,2 | 0,0012 → 1 | −7,92 | (isto) |
| Atbash+3, str. 18, slika 09 siva LSB b5 +1 | −1593,1 | −1691,9 ± 15,9 (max −1636,1) | 0,00031 → 1 | −7,74 | EOCRIATHPPRDIDXEAMYNGELD… |

Beam LM −7,74 i −7,92 su unutar nule istog postupka za cijele stranice (−7,4 do −8,2, §84); tekst je nečitljiv.

**Zaključak (zadano) — ODBAČENO U TESTIRANOM MODELU** za 21 pikselni tok LP slika: P = (εC + c) ∓ K, K = pikselni tok (LSB/bitovi kanala, kako ih definira E50) od bilo kojeg pomaka, ključ ispočetka na svakoj stranici, KEYSKIP/retry, kompozicije Atbash, Beaufort, Atbash+3, ključ unatrag; snaga: kontrole z ≥ 73 na stvarnom nestacionarnom toku.
- Nije pokriveno: 307 ostalih lokalnih tokova (E48 i datoteke; `e61 --full`), F-int./V-DELETE s kompozicijama, druga preslikavanja piksela.
- Procjena za `--full`: pikselni dio (7,2 M simbola) trajao je ≈ 7,5 min po kompoziciji; ostalih ≈ 205 M simbola je ≈ 28× više → ≈ 3,5 h po kompoziciji, ukupno ≈ 15–16 h na 4 jezgre (4 kompozicije + NOT za mod tokove). Procjena iz razmjera, nije mjerena.

**Rezultat `--full`** (svih 328 lokalnih tokova; ≈ 17 h na 4 jezgre, jedan restart kontejnera nastavljen iz kontrolnih točaka; log `arhiva/radni_skripti/c27_e61_full.log`):
- (2) 328 tokova × ± × kompozicije (NOT samo za 104 toka s bajtnim mod preslikavanjem) = 2.832 skena × 55 str. = **155.760 testova**:

| kompozicija | testova | z sredina | sd | max z |
|---|---|---|---|---|
| Atbash | 36.080 | −0,09 | 1,12 | 9,70 |
| Beaufort | 36.080 | −0,08 | 1,06 | 7,04 |
| Atbash+3 | 36.080 | −0,15 | 1,09 | 7,99 |
| ključ unatrag | 36.080 | −0,08 | 1,08 | 7,43 |
| NOT (C + 23, sg −1) | 5.720 | −0,09 | 1,05 | 5,56 |
| NOT (C + 6, sg +1) | 5.720 | −0,07 | 1,09 | 6,01 |

- (3) ukupno: z sredina −0,10, sd 1,09, max 9,70; z > 4: 0,337 % (Gumbelov rep šuma 0,33 %, §72); Gumbelov mod maksimuma šuma ≈ 8,87.
- (4) tri najbolja (200 nula iste duljine, Gumbel, Bonferroni, dekodiranje):

| kandidat | opaženo | nula (200) | Gumbel p × 155.760 | beam LM | tekst |
|---|---|---|---|---|---|
| Atbash, str. 5, LP slika 68.jpg mod +1 | −1602,3 | −1708,1 ± 16,1 (max −1638,2) | 8,9·10⁻⁵ → 1 | −7,91 | WWXTMFWDTHSDLNGBWNGF… |
| Atbash, str. 8, LP slika 67.jpg mod +1 | −1539,1 | −1653,8 ± 14,0 (max −1601,7) | 3,8·10⁻⁵ → 1 | −8,31 | ITDCCDDEAFYDMORRYUPT… |
| Atbash, str. 5, LP slika 33.jpg mod −1 | −1620,7 | −1709,5 ± 16,9 (max −1645,2) | 7,1·10⁻⁴ → 1 | −7,96 | AEJADOESBYLRDTHODAII… |

Beam LM −7,91 … −8,31 je unutar nule istog postupka za cijele stranice (−7,4 … −8,2, §84); tekst je nečitljiv.

**Zaključak §94 — ODBAČENO U TESTIRANOM MODELU** za svih 328 lokalno ravnih tokova (21 pikselni, 216 E48, 91 datoteka): P = (εC + c) ∓ K, K = lokalni tok od bilo kojeg pomaka, ključ ispočetka na svakoj stranici, KEYSKIP/retry, kompozicije Atbash, Beaufort, Atbash+3, ključ unatrag, NOT (mod); cijela stranica. Snaga: kontrole z ≥ 73 na stvarnom nestacionarnom toku. Time je zatvorena rupa „K2” iz §84.
- Nije pokriveno: kompozicije uz F-int./V-DELETE (E56 × E57) i V-SILENT/V-TWOLAYER/V-NULL/V-BACK za ove tokove.

## 95. Stanje nakon ciklusa 27: javna objava, javno stanje, V-SILENT instrument, prijedlozi

**Javna objava (korisnikova odluka, 16. 12.).** Rezultati su objavljeni u novom javnom repozitoriju `zoran-kirsic-IR/liber-primus-lp2-research` kao čisti snimak bez povijesti (README na engleskom, kod pod MIT, tekst pod CC BY 4.0; bez e-pošte i poveznica na sesije; podaci trećih strana nisu uključeni). Radni repozitorij ostaje privatan. Korisnik je u Dukotah/cicada3301 otvorio issue **#62** („[result] 560.13 at full length … all negative under KEYSKIP”) s tablicom naših rezultata koje njihov popis nema; do 16. 12. bez odgovora.

**Javno stanje 9.–16. 12.** (`arhiva/agenti_c27/javno_stanje_i_konstrukcije.md`): nitko nije dešifrirao LP2.
- Dukotah: obitelji ključeva pod V-NULL/V-BACK/V-DELETE/V-SILENT 22/22 negativno; PHP `mt_rand` 2³²; 84/99 knjiga; reset ključa od pomaka 0 na svakoj stranici isključen (naš model S nije dotaknut); C18 0/28 statistika izdvaja LP2; issue #51: lag-6 pravilo nije šesta potencija permutacije.
- gahitchi: lag-6 manjak i afino pravilo iz različitih parova (T410).
- Naša runa 9877 = ᛞ, kao u njihovoj odluci (#40).

**V-SILENT instrument (prototip, `_e62_*`; još bez naredbe).** Vlastita implementacija po Dukotahovoj definiciji (ključ mod 36; 7 tihih simbola šifrata 29–35 se ne ispisuju, troše ključ i vrijede kao „prethodni” za strogo pravilo; razmak je simbol otvorenog teksta). Viterbi po svim pomacima: stanje s = j − i, prije ispisane rune 0..G tihih simbola (otvoreni simbol tihog bira se najbolji od ≤ 7 uz kvadrigram s razmakom), strogi preskoci (≈ 1/36) apsorbiraju se kao tihi simbol.
- Kontrole (LP1 s razmacima, ključ 2·10⁵, umetnut na pomak 50.000): 64 rune z 29,7, 120 runa z 46,9, točan završni položaj (6 nula); 10 kontrola × 64 rune: G = 3 min z 18,5, G = 2 min z 9,0, točan kraj 10/10 u oba → **G = 3**.
- Brzina: nova jezgra `_e62_core2` daje isti rezultat ≈ 1,9× brže (5,2 s za 2·10⁵ pomaka × 64 rune na jednoj jezgri uz zauzete ostale); G = 2 još ≈ 1,5×.
- Usporedba: Dukotahov referentni beam čita V-SILENT 0/40 (s pravim ključem), Carcey 80/80 s „hidden-step” beamom.

**Prijedlozi za ciklus 28:**
1. **E62 = V-SILENT × naši izvori** (najveća preostala rupa; nitko nije križao široke izvore s V-SILENT): naredba s kontrolama, nulom po duljini ključa i stranici (max-stabilnost za 10⁸), preslikavanja bajtova u 0..35 (mod 36 i odbacivanje ≥ 252), ±. Redom: payloadi → 478 globalnih tokova na prefiksima od 64 rune → `560.13` ako trajanje dopušta. Procjene trajanja izmjeriti na slobodnom procesoru prije odluke.
2. E56 × `560.13` (V-DELETE/F-int.).
3. Pratiti issue #62 i odgovoriti samo uz korisnikovu potvrdu.
4. Lag-3/5/6 smjer zatvoriti (§92 + C18 + #51).

# CIKLUS 28 — V-SILENT × naši izvori (prijedlog §95/1)

Datum: 2026-12-17 · Claude Code (oblak, 4 jezgre).

## 96. E62: V-SILENT instrument i sken izvora

**Plan (prije pokretanja).** V-SILENT (Dukotah C11) daje isti otisak dvojki kao LP2, a naši dekoderi (E51, E56, E57) za nju su slijepi. Njihovi negativi pokrivaju samo uske obitelji ključeva na početcima sekcija; širok skup izvora nitko nije provjerio.
- **Model:** ključ K ∈ 0..35 iz bajtova izvora (m36 = b mod 36; r36 = odbaci b ≥ 252, pa mod 36), ± (c = p ± K); otvoreni tekst = engleske rune + razmak (29); strogo pravilo mod 36; ispisuju se samo c < 29. Ključ ispočetka na svakoj stranici od bilo kojeg pomaka (model S), prvih 64 rune stranice.
- **Dekoder** `_e62_scan` (G = 3 tiha simbola prije ispisane rune, kvadrigram s razmakom), `_e62_path` (povratni pokazivači, otvoreni tekst).
- **Kontrole:** LP1 s razmacima, ključ = stvarni izvor, slučajan pomak; očekivano z ≫ 5, točan kraj i čitljiv tekst. Probni test: 64 rune → 94 % točnih ispisanih runa, tekst „…WITHIN·AND·YOU·WILL·ARRIUE·HUTSIDE·LICE·THE·INSTAR…”.
- **Nula:** po stranici i duljini ključa (2·10³–2·10⁵, `--full` + 2·10⁶), provjera max-stabilnosti 2·10⁴ → 2·10⁵; kandidati: 200 nula na L0 = min(L, 2·10⁵) + max-stabilnost, Bonferroni, dekodiranje uz nulu istog postupka.
- **Pozitivno:** p × N < 0,05 i čitljiv tekst; **negativno:** raspodjela z kao šum, max ≈ Gumbelov mod.
- Zadano: payloadi; `--full`: 87 globalno ravnih izvora (≈ 36 MB) × 2 preslikavanja × ± × 55 str. (procjena ≈ 14 h).

**Rezultat zadane varijante** (`e62`, ≈ 35 min; log `arhiva/radni_skripti/c28_e62.log`):
- (1) kontrole (LP1 s razmacima, ključ = stvarni izvor `abcy97qTL.jpeg` 280 KB, slučajan pomak; z iz 8 nula):

| preslikavanje | z | kraj / početak | točnih ispisanih runa | log p po simbolu |
|---|---|---|---|---|
| m36 +1 | 37,5 | točan / točan | 94 % | −2,31 |
| m36 −1 | 29,8 | točan / točan | 95 % | −2,39 |
| r36 +1 | 16,6 | malo promašen | 88 % | −1,98 |
| r36 −1 | 16,9 | točan / točan | 91 % | −2,83 |

- (2) max-stabilnost (2·10⁴ → 2·10⁵, str. 0–9, 48 + 48 nula): (predviđeni − izmjereni loc)/β sredina +0,09, sd 0,58; β 4,7–6,6; p nule pod predviđanjem sredina 0,52, < 0,05: 2,7 % → kalibrirano (konzervativno).
- (3) nula po duljini (skupni sd): 2.000: 9,9 · 20.000: 7,9 · 200.000: 7,5; `--full` 2.000.000: 6,6; faktor stranice 0,73–1,32.
- (4) payloadi: 660 testova, z sredina −0,73 (kratki ključevi ≈ 970 < 2.000 najmanje nule → konzervativno), max 2,96; tri najbolja p × 660 = 1, log p −2,93 … −3,20 prema nuli istog postupka ≈ −3,44.
- Napomena za čitanje: V-SILENT dekoder sam bira razmake i tihe simbole, pa i šum daje „napola engleske” riječi; mjerodavna je samo nula istog postupka.
- Usput ispravljena greška: u `_ck_imap` je novi parametar `fn` bio zasjenjen putanjom kontrolne točke (prvi izvod pao, ispravljeno i ponovljeno; stari pozivi nisu bili pogođeni).

**Rezultat `--full`** (87 globalno ravnih izvora, 36,0 MB; ≈ 15 h na 4 jezgre ≈ 27 s po 10⁶ pomaka × 64 rune po jezgri; jedan restart kontejnera nastavljen iz kontrolnih točaka; log `arhiva/radni_skripti/c28_e62_full.log`):
- (4–5) **19.800 testova** (payloadi + 87 izvora × m36/r36 × ± × 55 str.): z sredina +0,11, sd 1,09, **max 7,81**; z > 4: 0,394 %; Gumbelov mod maksimuma šuma ≈ 7,26.
- (6) tri najbolja, s poboljšanjima iz ovog ciklusa (nula teksta s efektom izbora: 30 ključeva, regresija log p ~ ocjena skena; potvrda na cijeloj stranici: 40 nula + max-stabilnost, isti početak?):

| kandidat | z | 200 nula: p × 19.800 | log p (64 rune) | nula teksta: predviđeno, rezidual z | cijela stranica: p, početak |
|---|---|---|---|---|---|
| str. 4, „Liber primus pages” (2014), r36 −1, L = 1.204.931 | 7,81 | 0,00171 → 1 | −2,90 | −2,81 ± 0,25 → −0,39 | 0,966 (z −1,40), isti |
| str. 52, „MIDI and seconde chance/mhh” (2012), r36 +1, L = 32.534 | 6,90 | 1,9·10⁻⁴ → 1 | −3,06 | −2,77 ± 0,24 → −1,22 | 0,02 (z +2,59), **različit** |
| str. 40, poster 2012, m36 +1, L = 35.778 | 6,69 | 0,00132 → 1 | −3,12 | −2,87 ± 0,23 → −1,06 | 0,723 (z −0,65), isti |

Tekstovi su nečitljivi (npr. „ID·REPLATERER·XTERMEDIA·FOURNES…”, „·DOWNEL·THERE·ANNEURCELE…”). Pravi ključ bi u kontroli dao ≈ −2,3 po simbolu, čitljiv tekst i na cijeloj stranici još jači signal s istim početkom; ovdje nijedan od triju uvjeta nije ispunjen.

**Zaključak §96 — ODBAČENO U TESTIRANOM MODELU** za payloade i 87 globalno ravnih izvora pod **V-SILENT**: ključ = bajtovi izvora (m36 ili r36) ±, ključ ispočetka na svakoj stranici od bilo kojeg pomaka (pokriva i kontinuirani ključ kroz LP2), strogo pravilo mod 36, 7 tihih simbola, razmak kao simbol otvorenog teksta, prvih 64 rune stranice, engleski otvoreni tekst. Snaga: kontrole z 16,6–37,5 na stvarnom izvoru.
- Nije pokriveno: bajtovi LP slika (52 MB), 328 lokalnih tokova i `560.13` pod V-SILENT; druga preslikavanja u 0..35; drukčiji skup tihih simbola (npr. ako tihi simboli nisu 29–35 nego drugi raspored); V-TWOLAYER, V-NULL, V-BACK.

## 97. Stanje nakon ciklusa 28 i prijedlozi za ciklus 29

**Stanje.** Prvi put su naši izvori testirani pod V-SILENT, konstrukcijom za koju su svi dosadašnji dekoderi bili slijepi (pravilo 9). Instrument E62 radi (kontrole z ≥ 16, čitljiv tekst), nula je kalibrirana i proširiva na duge ključeve, a nijedan od 87 izvora ni payloada nije ključ ni pod V-SILENT. Issue #62 do 17. 12. bez odgovora (zadnja provjera 16. 12.).

**Prijedlozi** (redom):
1. **V-SILENT × bajtovi LP slika** (52 MB, ≈ 18–20 h) i/ili stranica ↔ vlastita slika (jeftino, minute): LP slike su prirodan kandidat za ključ vlastite stranice.
2. **V-SILENT × `560.13`** (≈ 50 h na 4 jezgre) — samo ako korisnik želi dug izvod; alternativa je G = 2 (≈ 33 h, slabija snaga).
3. **V-NULL / V-BACK** instrumenti: jednostavniji od V-SILENT (mod 29), vjerojatno izvedivi kao proširenje E51 (prijelazi „nula-runa” i „ključ natrag”).
4. Ažurirati javni repozitorij i, uz korisnikovu potvrdu, dopuniti issue #62 V-SILENT rezultatom.

# CIKLUS 29 — V-SILENT × `560.13` i LP slike (redoslijed po korisnikovoj odluci: §97/2, pa §97/1, pa §97/3)

Datum: 2026-12-18 · Claude Code (oblak, 4 jezgre).

## 98. E63: V-SILENT × stranica ↔ vlastita LP slika i × `560.13`

**Plan (prije pokretanja).**
- (A) jeftini dio (zadano): stranica n ↔ bajtovi vlastite LP slike (kao E51 (7)), V-SILENT, m36/r36 ±, 220 testova; nula = mreža E62.
- (B) `--full`: `560.13` (Cicadin XOR-pad s eksplicitnim pomakom 12821) pod V-SILENT: m36/r36 ±, bilo koji pomak u 1,19·10⁸, prvih 64 rune svake stranice = 220 skenova (≈ 50 h na 4 jezgre). Ključevi jednom kao uint8 mmap. Kontrole: LP1 s razmacima, ključ `560.13` od pomaka 12821. Nula: 48 × 2·10⁵ po stranici + max-stabilnost do L (validirano za V-SILENT 2·10⁴ → 2·10⁵, §96 (2), i za E51 2·10⁵ → 1,19·10⁸, §87). Kandidati: dekodiranje + nula teksta s efektom izbora (30 ključeva 2·10⁶, regresija).
- Pozitivno: p × 220 < 0,05 i čitljiv tekst; negativno: raspodjela p uniformna, max z ≈ mod šuma.
- Nakon toga: V-SILENT × bajtovi svih LP slika (§97/1), pa instrumenti V-NULL / V-BACK (§97/3).

**Rezultat (A)** (`e63`, ≈ 35 min; log `arhiva/radni_skripti/c29_e63.log`): stranica ↔ bajtovi vlastite LP slike pod V-SILENT, 220 testova: z sredina −0,01, sd 1,01, max 2,59 (Gumbelov mod šuma ≈ 3,76); najbolji (str. 34 ↔ LP slika 51.jpg r36 −1): 200 nula iste duljine → Gumbel p 0,0133 × 220 = 1, log p −2,94, tekst nečitljiv („TIRRANGNG·DERS·DISPOTONTI…”).

**Rezultat (B)** (`e63 --full`; ≈ 31 h za 220 skenova na 4 jezgre ≈ 55 min po skenu od 1,19·10⁸ pomaka; dva restarta kontejnera nastavljena iz kontrolnih točaka; usput: kontrole dobile kontrolnu točku; log `arhiva/radni_skripti/c29_e63_full.log`):
- ključevi: m36 L = 118.818.811, r36 L = 116.961.487;
- kontrole (LP1 s razmacima, ključ `560.13` od pomaka 12821, sken cijelog ključa; 24 nule na 2·10⁵ + max-stabilnost): m36 +1 p 5·10⁻⁶ (z 9,1), kraj točan, 80 % runa, log p −2,78; r36 −1 p 5,7·10⁻¹² (z 19,7), kraj točan, 100 % runa, log p −1,50. Najslabija kontrola p × 220 = 0,0011 → prolazi Bonferroni;
- nula 48 × 2·10⁵ po stranici: β 4,1–8,0;
- **220 testova**: z sredina −0,40, sd 1,07, max 4,42; p < 0,05: 3,6 %; **najmanji p 0,00194 × 220 = 0,427**;
- tri najbolja (dekodiranje + nula teksta s efektom izbora, 30 ključeva 2·10⁶, ocjena svedena na 2·10⁶ max-stabilnošću):

| kandidat | p × 220 | log p | nula teksta: predviđeno → rezidual z | tekst |
|---|---|---|---|---|
| str. 35, r36 −1 (početak 21.703.283) | 0,427 | −2,65 | −3,13 ± 0,24 → +1,96 | EX·HADE·YEAR·FLANDERFSCLI·NATE·PFUED… |
| str. 29, m36 +1 | 1 | −2,68 | −2,99 ± 0,23 → +1,37 | TUPONDONCOUNST·THE·DUCENDIA·MUDIAUS… |
| str. 35, m36 +1 | 1 | −2,87 | −3,11 ± 0,24 → +0,99 | FOR·WHEERFS·IND·SPIC·EUTUSHOED… |

- **potvrda prvog na cijeloj stranici** (271 runa; sken ključa u 4 dijela; 40 nula cijele stranice na 2·10⁵ + max-stabilnost): p 0,859 (z −0,97); najbolji put počinje na 43.582.401 umjesto 21.703.283 (različit), log p −3,38, nečitljivo. Pravi ključ bi na cijeloj stranici dao jači signal i isti početak → rezidual +1,96 na 64 rune bio je šum (najbolji od 220, nula teksta ekstrapolirana s 2·10⁶ na 1,2·10⁸).

**Zaključak §98 — ODBAČENO U TESTIRANOM MODELU:**
- (A) bajtovi vlastite LP slike kao ključ svoje stranice pod V-SILENT (m36/r36 ±, bilo koji pomak);
- (B) `560.13` pod V-SILENT: m36/r36 ±, ključ ispočetka na svakoj stranici od bilo kojeg pomaka u 1,19·10⁸ (pokriva i kontinuirani ključ kroz LP2), prvih 64 rune, engleski s razmakom. Snaga: kontrole od Cicadinog pomaka 12821 p 5·10⁻⁶ i 5,7·10⁻¹² u punom ključu.
- `560.13` je sada odbačen pod KEYSKIP (§87), kompozicijama (§90) i V-SILENT (§98). Nije pokriveno: V-DELETE/F-int. (E56), V-TWOLAYER/V-NULL/V-BACK, druga preslikavanja u 0..35.

## 99. Stanje nakon ciklusa 29 i prijedlozi za ciklus 30

**Stanje.** Najvjerojatniji pojedinačni kandidat (Cicadin XOR-pad `560.13` s eksplicitnim pomakom) odbačen je pod tri konstrukcije; LP slike nisu ključ vlastite stranice ni pod V-SILENT. Issue #62 (Dukotah) bez odgovora do 18. 12. (zadnja provjera).

**Prijedlozi** (dogovoreni redoslijed, §97):
1. **V-SILENT × bajtovi svih 75 LP slika** (52 MB, ≈ 18–20 h; svaka slika × 55 str.).
2. **V-NULL i V-BACK instrumenti** (mod 29, proširenje E51: prijelaz „nula-runa bez ključa” i „ključ natrag”), s kontrolama po Dukotahovim definicijama, pa sken naših izvora.
3. Javni repozitorij ažurirati; uz korisnikovu potvrdu dopuniti issue #62 (V-SILENT rezultati za naše izvore i `560.13`).

# CIKLUS 30 — V-SILENT × bajtovi svih LP slika (prijedlog §99/1)

Datum: 2026-12-20 · Claude Code (oblak, 4 jezgre).

## 100. E64: V-SILENT × bajtovi 75 LP slika

**Plan (prije pokretanja).** §98 (A) je ispitao samo stranicu ↔ vlastitu sliku. Ovdje svaka od 75 LP slika (JPEG bajtovi, 52 MB) × m36/r36 × ± × svih 55 stranica (prvih 64 rune, bilo koji pomak) = 300 skenova × 55 = **16.500 testova**. Instrument, nula (mreža E62 iz kontrolnih točaka), kontrole i provjera kandidata (200 nula, nula teksta s efektom izbora, potvrda na cijeloj stranici) isti su kao E62 (§96). Pozitivno: p × N < 0,05 i čitljiv tekst; negativno: raspodjela z kao šum. Procjena ≈ 20 h na 4 jezgre.

**Rezultat** (`e64`, ≈ 15,4 h skena + ≈ 1,5 h provjere na 4 jezgre; log `arhiva/radni_skripti/c30_e64.log`):
- kontrole na stvarnoj LP slici (`LP slika 74.jpg`, 315 KB): m36 +1 z 32,3 (97 % runa), m36 −1 z 21,3 (92 %), r36 +1 z 23,9 (97 %), r36 −1 z 14,9 (80 %);
- **16.500 testova** (75 LP slika × m36/r36 × ± × 55 str.): z sredina −0,02, sd 1,08, **max 7,81**; z > 4: 0,376 %; Gumbelov mod maksimuma šuma ≈ 7,12;
- tri najbolja:

| kandidat | z | 200 nula: p × 16.500 | log p | nula teksta: predviđeno → rezidual z | cijela stranica |
|---|---|---|---|---|---|
| str. 4 ↔ LP slika 04.jpg, r36 −1 | 7,81 | 0,00171 → 1 | −2,90 | −2,81 ± 0,25 → −0,39 | p 0,966 (z −1,40), isti početak |
| str. 2 ↔ LP slika 73.jpg, r36 +1 | 6,14 | 0,00161 → 1 | −2,79 | −3,34 ± 0,26 → +2,12 (r = −0,14; regresija nepouzdana, log p unutar raspona 30 nula, max −2,71) | p 0,32 (z +0,29), **različit** početak |
| str. 50 ↔ LP slika 57.jpg, m36 +1 | 5,83 | 9,4·10⁻⁴ → 1 | −2,84 | −2,55 ± 0,18 → −1,65 | p 0,0125 (z +2,96; str. 50 ima samo 92 rune, pa je cijela stranica gotovo isti segment), isti početak |

- Najbolji (str. 4 ↔ LP slika 04.jpg) je ista datoteka kao najbolji kandidat E62 (§96: „2014/…/Liber primus pages/…”, 1.204.931 B, z 7,81, isti tekst i isti ishod na cijeloj stranici) — dva izvora istog sadržaja, ne novi nalaz.
- Tekstovi nečitljivi; pravi ključ bi u kontroli dao ≈ −2,0 … −2,4 po simbolu i čitljiv tekst.

**Zaključak §100 — ODBAČENO U TESTIRANOM MODELU:** bajtovi nijedne od 75 LP slika (m36/r36 ±, bilo koji pomak, ključ ispočetka na svakoj stranici) nisu ključ nijedne stranice LP2 pod V-SILENT (prvih 64 rune). Snaga: kontrole z 14,9–32,3 na stvarnoj LP slici. Granice: pikseli LP slika pod V-SILENT (ovdje bajtovi JPEG datoteka), druga preslikavanja u 0..35, V-TWOLAYER/V-NULL/V-BACK.
- **Ograda dodana u ciklusu 32 (nalaz G3 revizije koda):** nula je i ovdje računata s **uniformnim** ključevima, a 100 od 150 ključeva LP slika ima IoC₃₆ > 1,2 (raspon 1,039–3,696, medijan 1,247). Izmjerena pristranost (10 uniformnih naspram 10 promiješanih stvarnih ključeva) iznosi ≈ +0,6 sd u smjeru **napuhavanja** z-a — ista pouka kao u §104. Za negativan zaključak to je konzervativno (napuhan z ne stvara lažni negativ), a empirijska raspodjela (sredina −0,02, sd 1,08) bila je uredna, pa zaključak stoji; ogradu ipak treba čitati uz §104.

## 101. Stanje nakon ciklusa 30 i prijedlozi za ciklus 31

**Stanje.** Pod V-SILENT su sada odbačeni payloadi, 87 globalno ravnih izvora (§96), `560.13` i vlastite slike (§98) te bajtovi svih LP slika (§100). V-SILENT ostaje otvoren samo za 328 lokalnih tokova (uklj. piksele) i druga preslikavanja.

**Prijedlozi:**
1. **V-NULL i V-BACK instrumenti** (dogovoreno, §97/3): mod 29 → proširenje E51 Viterbija (V-NULL: na koliziju s vjerojatnošću supp ispisana „nula-runa” bez ključa, ključ napreduje po ispisanoj runi; V-BACK: na koliziju pokazivač ključa ide natrag). Kontrole po Dukotahovim definicijama (`arhiva/agenti_c27/`), zatim sken payloada + 478 tokova (procjena nakon mjerenja).
2. V-SILENT × pikseli LP slika (21 pikselni tok, 7,2 M simbola, ≈ 3 h) — jeftino, zatvara zadnju rupu za slike.
3. Javni repozitorij ažurirati; uz korisnikovu potvrdu dopuniti issue #62.

# CIKLUS 31 — V-NULL i V-BACK (prijedlog §101/1)

Datum: 2026-12-21 · Claude Code (oblak, 4 jezgre).

## 102. E65: instrumenti za V-NULL i V-BACK

**Plan (prije pokretanja).** Dukotahove konstrukcije (C9, `arhiva/agenti_c27/javno_stanje_i_konstrukcije.md`) koje daju isti otisak dvojki: **V-NULL** (na koliziju s vjerojatnošću q ispisuje se nula-runa bez ključa, ključ napreduje, ponovni pokušaj) i **V-BACK** (na koliziju pokazivač ključa ide natrag). Njihov referentni beam čita obje 0/40.
- **Instrument** `_e65_core` (vlastiti, po definiciji): Viterbi po svim početnim pomacima, runski kvadrigram.
  - V-NULL: pomak s = j − i se ne mijenja; ispisana runa smije biti nula samo ako je C_{i+1} + sg·K[s+i+1] ≡ C_{i−1} + sg·K[s+i] i C_i ≠ C_{i−1} (egzaktni algebarski uvjet), kazna log q.
  - V-BACK: prijelaz s+b → s (b = 1..2) uz uvjet da su odbijeni pokušaji bili kolizije, kazna b·log q.
- **Probne kontrole** (prije pisanja naredbe, ključ 10⁵, 8 nula): V-NULL 66/120 runa: E65 z 36,7 / 46,6, običan E51 z 30,3 / 49,2; V-BACK 66/120: E65 z 28,2 / 43,4, E51 z 30,8 / 14,5; početak točan u svima. → E51 već vidi V-NULL (nule su rijetke, ≈ 2,8 % pozicija, a pomak ključa se ne mijenja), dok kod V-BACK snaga E51 pada s duljinom stranice (svaki korak natrag pomiče poravnanje). Krivulja snage (1) to mjeri sustavno.
- **Sken:** payloadi (zadano) i 478 globalno ravnih tokova (`--full`) × ± × 55 str. za oba moda; nula po stranici i duljini (grid kao E51/E62); kandidati: 200 nula iste duljine, Gumbel, Bonferroni, tekst.
- Pozitivno: p × N < 0,05 i čitljiv tekst; negativno: raspodjela z kao šum.

**Rezultat E65** (`e65` ≈ 25 min, `e65 --full` ≈ 15 h; logovi `arhiva/radni_skripti/c31_e65.log`, `c31_e65_full.log`):
- (1) **krivulja snage** (LP1 tekst šifriran modom, ključ 10⁵, pomak 50.000; 3 kontrole po točki, 8 nula; E65 naspram običnog E51):

| konstrukcija | 66 runa | 120 | 180 | 262 |
|---|---|---|---|---|
| V-NULL, E65 (min) | 42,9 (18,9) | 50,3 (44,6) | 67,8 (58,6) | 71,1 (52,2) |
| V-NULL, **E51** (min) | 32,3 (20,5) | 47,4 (42,3) | 64,6 (52,5) | 105,6 (74,1) |
| V-BACK, E65 (min) | 22,7 (20,0) | 49,5 (29,1) | 71,6 (40,9) | 93,7 (62,3) |
| V-BACK, **E51** (min) | 18,0 (**4,7**) | 27,4 (14,4) | 19,3 (**0,9**) | 21,0 (12,3) |

→ **Nalaz:** običan KEYSKIP sken (E51) ima **punu snagu i za V-NULL** (nule su rijetke, ≈ 2,8 % pozicija, i ne pomiču ključ; početak točan 12/12) — dakle **svi raniji E51 negativi (§70–§74, §84, §94) pokrivaju i V-NULL za iste izvore**. Za V-BACK E51 gubi snagu (najslabija kontrola z 0,9), pa je tamo E65 nužan. Zbog toga `--full` skenira tokove samo pod V-BACK.
- (2) nula po stranici i duljini: V-NULL skupni sd 21,8 → 17,7; V-BACK 19,5 → 13,8.
- (3) payloadi: V-NULL 990 testova, max z 5,17 (Gumbelov mod šuma 4,93); V-BACK 990, max z 4,76. Svi kandidati p × 990 = 1, tekst nečitljiv.
- (4) **V-BACK, 27.280 testova** (payloadi + 239 tokova × ± × 55 str.): z sredina +0,02, sd 1,10, **max 7,09 < Gumbelov mod šuma 7,51**; tri najbolja (`Magicsquare.jpg mod +1` str. 51; `Plannedp.jpg b5 −1` str. 18; `Liber primus pages/1033.j b5 −1` str. 7): Gumbel p 1,5·10⁻⁴–5,1·10⁻⁴ → × 27.280 = 1, tekstovi nečitljivi.
- Napomena o ispisu: za V-BACK `_e65_scan` vraća kraj puta, ne početak (koraci natrag pomiču poravnanje), pa stupac „početak točan” u (1) nije mjerodavan za taj mod (ispravljeno u kodu).
- **Ograda iz revizije koda (ciklus 32, nalaz G4):** `_e65_*` nema funkciju puta, pa se tekst V-BACK kandidata ispisuje preko `_e51_path` (KEYSKIP put), dakle **krivim modelom**. Treći kriterij odbacivanja („tekst nečitljiv”) za V-BACK zato nije stvarno proveden; odluka počiva na z i Gumbelovom p (max z 7,09 < mod šuma 7,51), što je dovoljno, ali je ograda zapisana. Za V-NULL to ne smeta (stanje se ne mijenja, E51 ima punu snagu).

**Zaključak §102 — ODBAČENO U TESTIRANOM MODELU:**
- **V-BACK**: payloadi i 478 globalno ravnih tokova (239 s preslikavanjem) × ± × 55 str., ključ ispočetka na svakoj stranici, bilo koji pomak, cijela stranica. Snaga: kontrole z ≥ 20 na 66–262 runa.
- **V-NULL**: isto za payloade (E65) **i, kao posljedica krivulje snage, za sve izvore ranije skenirane E51-om** (478 tokova, 328 lokalnih, payloadi, vlastite slike): E51 ima punu snagu pod V-NULL, pa ti negativi vrijede i za tu konstrukciju.
- Granice: engleski otvoreni tekst; V-BACK s pomacima natrag > 2 nije modeliran (B = 2).

## 103. E66: tekući ključ pod KEYSKIP — granica neovisna o dekoderu (Dukotah R49-C23)

**Povod.** Dukotah je 20. 12. (R49-C23) „ponovno otvorio” pet svojih negativa za tekući ključ iz tekstova (R12-C2, R26-B-KEYTEXT-RUNNINGKEY-SKIPAWARE, R40-C1-INCONCLUSIVE-R35, R42-C1-R35-KEYTEXTS-RUN, R42-C3-B1-43-AUTO-KEYS-RUN), jer njihovi stari skenovi nisu modelirali KEYSKIP, a C23 tier B pokazuje da se tekući ključ pod KEYSKIP može čitati.

**Test** (`e66`, < 1 min; log `arhiva/radni_skripti/c31_e66.log`): proširenje E33/§42 — simulacija s **eksplicitnim KEYSKIP-om** (q = 0,8075, troši ključ), 12.956 runa, χ² učestalosti runa:

| ključ | χ² (10 replika) |
|---|---|
| **LP2 stvarno** | **26,4** |
| engleski tekst kao tekući ključ | 624 ± 28 (min 570) |
| LP1 tekst kao tekući ključ | 637 ± 51 (min 557) |

**Analitički** (očekivani χ² = 28 + n·29·Σ(q − 1/29)², q = konvolucija engleskog s raspodjelom ključa): ključ = slova engleskog teksta → 673; uniformni ključ → 28. Za mješavinu (1 − a)·uniformno + a·slova, uz prag E33 χ² ≤ 45, najveći a = 0,162 → **IoC ključa ≤ 1,0204** (uniformno 1,0000; engleske rune 1,773).

**Zaključak §103 — POTVRĐENO (proširenje §42 na KEYSKIP):** **engleski** tekst (i LP1) korišten **slovo po slovo** kao tekući ključ daje χ² šifrata ≈ 600 naspram 26,4 kod LP2, pa je isključen **samom učestalošću runa**, neovisno o dekoderu i uz KEYSKIP. To pokriva Dukotahove ponovno otvorene retke u dijelu u kojem je ključ engleski tekst; numerički tokovi iz R42-C3 **nisu** pokriveni.
- **Ključ na drugim jezicima** u ovom ciklusu nije testiran (ispravak u ciklusu 32; **naknadno testirano u §106**). Simulirani su samo engleski i LP1 kao ključ i engleski kao otvoreni tekst. Ranija formulacija „neovisno o jeziku teksta” (i „bilo koji tekst na prirodnom jeziku” u §42) oslanjala se na opću granicu IoC-a, koja ne vrijedi (G2 niže). Za druge jezike treba ponoviti isti izračun s njihovom raspodjelom slova.
- Granice: vrijedi za tekst pretvoren u rune slovo po slovo. Ne vrijedi ako je tekst prije uporabe hashiran, XOR-an ili na drugi način kriptografski obrađen (tada ključ nije „tekstni”).
- **Ispravak iz revizije koda (ciklus 32, nalaz G2):** brojka „IoC ključa ≤ 1,02” vrijedi **samo za obitelj mješavina uniformno + raspodjela engleskih slova**, a ne kao opća granica. χ² šifrata ovisi o Σ_{m≠0} |p̂_eng(m)|²·|p̂_ključ(m)|² (spektar), a IoC o Σ_{m≠0} |p̂_ključ(m)|² — ključ čije je odstupanje u „tihom” Fourierovom modu engleskog može imati visok IoC uz ravan šifrat. Protuprimjeri iz revizije: mod 29, ključ uniformno + ε·cos(2π·9·k/29) → IoC 1,500 uz očekivani χ² 28,3; mod 36, ključ s IoC₃₆ 1,37 → očekivani χ² ispisanih runa 36,8. Oba su **ispod praga 45**, dakle nisu isključena. Jezgra zaključka (tekst slovo po slovo) ostaje valjana jer počiva na izravnoj simulaciji, ne na granici IoC-a.

## 104. E67: V-SILENT × pikselni tokovi LP slika — i pouka o nuli za neravnomjerne tokove

**Izvedba** (`e67` ≈ 1,5 h; log `arhiva/radni_skripti/c31_e67.log`): 21 pikselni tok iz E50(3) × 2 preslikavanja u 0..35 × ± × 55 str. = **4.620 testova**, prvih 64 rune.
- **Preslikavanje** (prva verzija (v + 29·v′) mod 36 odbačena prije izvoda jer je dala IoC 1,37 — **to opravdanje nije valjano**, vidi ispravak G2 uz §103: ključ s IoC₃₆ 1,37 može dati očekivani χ² 36,8, ispod praga 45; to je preslikavanje dakle NIJE TESTIRANO, a ne isključeno): bitni tokovi → skupine po 6 bitova, odbaci ≥ 36 (`p36` od bita 0, `pr36` od bita 3). Lokalni min IoC (prozori 13.000): 26 od 42 kombinacija ≤ 1,05 (najbolje slike 72/70/39: 1,009–1,016; najgore slika 05: 1,23).
- **Kontrole** na stvarnom pikselnom toku (`slika 06 R LSB b5`): z 24,1 / 27,4 / 30,6 / 16,4; točnih ispisanih runa 94 % / 100 % / 100 % / 86 %.
- **Rezultat:** z sredina **+0,61**, sd **1,23**, max 6,28; z > 4: 1,06 %.

**Pouka o nuli (važno za buduće izvode).** Nula E62 koristi **uniformne** slučajne ključeve, a pikselni tokovi u 36 simbola su globalno neravnomjerni (IoC 2,3–19; lokalno ravni samo u prozorima) → z je sustavno napuhan (sredina +0,61 umjesto 0, sd 1,23 umjesto 1). Provjera alternativne nule (40 ključeva dobivenih **miješanjem stvarnog toka**, koja čuva raspodjelu simbola, ali uništava lokalno ravne prozore) daje mješovit ishod: str. 45 z +6,28 → **+3,52**, str. 32 z +5,85 → **+6,33** (Gumbelov p za z 6,33: 1,7·10⁻⁴ × 4.620 = 0,77, dakle ni uz tu nulu nije značajno). Iz dva kandidata i 40 replika smjer pristranosti te nule ne može se utvrditi. Nijedna nula nije potvrđeno kalibrirana, pa se **pojedinačni z iz E67 ne smije čitati doslovno**; mjerodavna je empirijska raspodjela svih 4.620 testova (max je 4,6 empirijskih sd iznad empirijske sredine) i provjera na cijeloj stranici.
- Raniji pikselni skenovi **nisu** pogođeni: E52 (§84) z sredina −0,08, sd 1,08; E61 pikselni dio (§94) −0,23, sd 1,11 — ondje je preslikavanje (5 bitova, odbaci ≥ 29) bliže uniformnom.

**Provjera tri najbolja** (200 nula, nula teksta, cijela stranica):

| kandidat | p × 4.620 | nula teksta: rezidual z | cijela stranica |
|---|---|---|---|
| str. 45, slika 08 R/siva LSB b5, p36 +1 (isti tok, siva slika) | 1 | −1,26 | p 0,111, **drugi početak** (73.589 naspram 52.572) |
| str. 32, slika 70 R LSB b5, p36 −1 | 1 | +0,92 | p 0,316, **drugi početak** (98.696 naspram 116.085) |

**Zaključak §104 — ODBAČENO U TESTIRANOM MODELU:** nijedan od 21 pikselnog toka LP slika (lokalni filtar E50(3)) nije ključ nijedne stranice LP2 pod V-SILENT (oba preslikavanja u 0..35, ±, bilo koji pomak, prvih 64 rune). Snaga: kontrole z 16,4–30,6 na stvarnom pikselnom toku. Odluka se **ne oslanja na pojedinačni z** (nula nije kalibrirana za neravnomjerne tokove), nego na raspadanje oba kandidata na cijeloj stranici uz drugi početak ključa. Granice: druga preslikavanja piksela u 0..35; kalibrirana nula za neravnomjerne tokove (otvoreno).

## 105. Stanje nakon ciklusa 31 i prijedlozi za ciklus 32

**Stanje.** V-NULL i V-BACK dobili su instrument; V-NULL je kao nusprodukt pokriven svim ranijim E51 negativima. Tekući ključ iz engleskog teksta zatvoren je simulacijom (χ² ≈ 600 naspram 26,4; granice i ispravak G2 u §103). V-SILENT je iscrpljen za sve naše izvore osim 328 lokalnih tokova. Korisnik je 21. 12. objavio odgovor u issueu #62 (vremena commitova planova, potvrda „samo engleski”, sažetak V-SILENT rezultata); Dukotah je 20. 12. povezao repozitorij u `docs/CROSS-LEDGER.md` uz ograde „English-only”, „preregistration date not yet stated” (na to odgovara naš komentar) i „Not imported as ledger rows”.

**Prijedlozi** (dogovoreni redoslijed):
1. **Revizija koda** novih instrumenata E62–E67 (pomoćni agent; u ciklusu 23 ista revizija našla je dvije stvarne greške).
2. **Ocjena neovisna o jeziku** (uklanja glavnu ogradu): test izvedivosti i snage na kontroli, pa odluka o skenu.
3. Po potrebi: V-DELETE i V-BACK × `560.13` (≈ 2 dana) — jedina preostala rupa za najvjerojatniji izvor.
4. Završni izvještaj na engleskom za javni repozitorij.

# CIKLUS 32

## 106. E68: tekući ključ na drugim jezicima (zatvara rupu iz ispravka G2)

**Povod.** Revizija (G2) je pokazala da opća granica IoC-a ne vrijedi, pa je tvrdnja „tekst na bilo kojem jeziku” ostala bez podloge: simulirani su bili samo engleski i LP1.

**Test** (`e68`, 5 s; log `arhiva/radni_skripti/c32_e68.log`): Opća deklaracija o ljudskim pravima (NLTK `udhr2`, SHA-256 `0796c314…`), 307 jezika/inačica u latinici, pretvoreno u rune s digrafima i bez njih. Očekivani χ² = 28 + n·Σ_{m≠0} |P̂_tekst(m)|²·|P̂_ključ(m)|², n = 12.956 (puni spektar, ne IoC; isto za oba predznaka, svaki Cezarov pomak i Atbash ključa). LP2: **26,4**, prag 45.

| | s digrafima | bez digrafa |
|---|---|---|
| engleski tekst × ključ na jeziku X: min / medijan | 431 (`ccx`) / 970 | 577 (`ccx`) / 1039 |
| engleski tekst × latinski ključ | 849 | 1036 |
| svih 94.249 parova (tekst × ključ): min | **314** (`ccx` × `cym`) | 542 (`ccx` × `cym`) |
| parova s χ² ≤ 100 | 0 | 0 |
| KEYSKIP simulacija najslabijeg para (10 replika) | 275 ± 31 (min 234) | 529 ± 52 (min 442) |

Kontrola transliteracije: engleski UDHR naspram korpusa runa, ukupna razlika raspodjela 0,077 / 0,110.

**Zaključak §106 — ODBAČENO U TESTIRANOM MODELU:** ključ koji je tekst slovo po slovo na bilo kojem od 307 jezika/inačica, uz otvoreni tekst na bilo kojem od njih, dao bi χ² ≥ 314 (KEYSKIP simulacija ≥ 234) naspram 26,4. Rezultat ne ovisi o dekoderu, poravnanju ni jeziku otvorenog teksta.
- Granice: jezici u latinici i naš način pretvorbe u rune; slova ključa kao indeksi runa 0–28 (druga numeracija, npr. prosti brojevi Gematrije mod 29, mijenja spektar i **NIJE TESTIRANA**); ključ nije hashiran, zbrojen iz više tekstova ni razrijeđen slučajnim simbolima. Kratki tekstovi (≈ 10⁴ slova) daju približne raspodjele.

## 107. Revizija koda E62–E67, ispravak G1 i ponovni izvodi

**Revizija** (neovisni pomoćni agent + vlastita provjera): kodiranje i Viterbi jezgre E62/E65 odgovaraju definicijama konstrukcija; broj testova i kontrolne točke ispravni. Nalazi:
- **G1 — stvarna greška (mogući lažni negativ):** `_e62_scan` je pregledavao pomake samo do len(ključ) − 4n, pa zadnjih ≈ 256 pomaka svakog ključa nije bilo pregledano (payloadi ≈ 26 % pomaka; E62 `--full` medijan 0,33 %, najviše 7,8 %; E67 ≤ 0,51 %; E64 ≤ 0,15 %; `560.13` zanemarivo). Vlastita potvrda: ključ na pomaku 3000 od 3200 → ocjena −200, sken našao −366. **Ispravak:** svi pomaci do len − n, položaji iza kraja ključa nevaljani. Ključ na kraju sada nađen 3/3 (77–92 % točnih runa).
- **G2** (granica IoC-a) → §103, §106; **G3** (nula E64) → §100; **G4** (tekst V-BACK kandidata krivim modelom) → §102.
- V-NULL: nula-runi nedostajala je emisija log(1/28) → dodana; najslabija kontrola na 66 runa z 18,9 → 32,7.

**C jezgre** (`e69`; log `c32_e69.log`): E62, E51/E56 i E65 prepisani u C, numpy ostaje kao rezerva (`BEZ_C=1`). Ocjena i položaj **identični** u 400 (E62), 400 (E51/E56) i 800 (E65) slučajnih ulaza; ubrzanje E62 16–19×, V-BACK 7×, E56 3,4×, V-NULL 3,3×, E51 2,4×. U punom izvodu E62: 88/88 nula i 28/28 poslova identično numpy inačici.

**Ponovni izvodi s ispravljenim kodom** (logovi `c32_v2.log`, `c32_e62_full_c.log`, `c32_e64_c.log`):

| izvod | testova | max z (mod šuma) | prije ispravka | ishod |
|---|---|---|---|---|
| E62 payloadi | 660 | 3,73 (4,61) | 2,96 | tri najbolja p × 660 = 1 |
| E62 `--full` (payloadi + 87 izvora) | 19.800 | 7,75 (7,26) | 7,81 | tri najbolja p × 19.800 = 1; cijela stranica p 0,966 / 0,02 (drugi početak) / 0,724 |
| E64 (75 LP slika) | 16.500 | 7,75 (7,12) | 7,81 | tri najbolja p × 16.500 = 1; cijela stranica p 0,966 / 0,32 (drugi početak) / 0,0125 (str. 50, samo 92 rune; rezidual teksta −1,65) |
| E65 V-NULL payloadi | 990 | 4,31 (4,93) | 5,17 | p × 990 ≥ 0,98 |
| E65 V-BACK payloadi | 990 | 4,76 (4,93) | 4,76 | p × 990 = 1 |
| E67 pikseli | 4.620 | 6,38 (6,13; nula nije kalibrirana, §104) | 6,28 | p × 4.620 = 1; cijela stranica p 0,111 / 0,316, drugi početak |

Ispravak je u E62 `--full` promijenio 223 od 19.800 ocjena, sve naviše (najviše +40,1 nata, u repu payloada).

**Zaključak §107:** zaključci §96, §100, §102 i §104 (**ODBAČENO U TESTIRANOM MODELU**) stoje, sada s potpunom pokrivenošću pomaka. E63 (`560.13`) nije ponavljan (rupa ≈ 2·10⁻⁶ pomaka).

## 108. Stanje nakon ciklusa 32 i prijedlozi za ciklus 33

**Stanje.** Revizija je našla jednu grešku s mogućim lažnim negativom (G1); ispravljena je, svi pogođeni skenovi osim `560.13` ponovljeni su i ostali negativni. Tekst slovo po slovo kao ključ odbačen je za 307 jezika/inačica u latinici (§106). C jezgre skratile su E62 `--full` s ≈ 15 h na 1 h 40 min (uz drugi izvod na istom procesoru), a E64 s ≈ 17 h na 57 min.

**Prijedlozi:**
1. **Ocjena neovisna o jeziku** (test izvedivosti i snage na kontroli, pa odluka o skenu).
2. **V-DELETE i V-BACK × `560.13`** — najprije probno mjerenje brzine C jezgri na tom ključu.
3. Funkcija puta za V-BACK (G4) i preslikavanje (v + 29·v′) mod 36 za piksele (NIJE TESTIRANO, §104).
4. Završni izvještaj na engleskom.

# CIKLUS 33 — ocjena neovisna o jeziku (prijedlog §108/1)

## 109. Plan (zapisan i commitan prije mjerenja)

**Pitanje.** Svi dosadašnji skenovi ocjenjuju dekodirani tekst engleskim runskim kvadrigramom, pa njihovi negativi formalno vrijede samo za engleski otvoreni tekst. Dvije podvrste pitanja:
- (A) Koliku snagu **postojeći** E51 (engleski kvadrigram) ima kad je otvoreni tekst na drugom jeziku? Ako je velika, raniji negativi već pokrivaju te jezike.
- (B) Daje li **višejezični** kvadrigram (naučen na svim jezicima osim testiranog) dovoljnu snagu za jezike za koje je (A) slaba?

**Kontrole.** Otvoreni tekst = Opća deklaracija (`udhr2`, isti izvor kao E68), pretvorena u rune kao u E68, za ≈ 20 jezika iz različitih skupina (germanski, romanski, keltski, slavenski, ugro-finski, turkijski, latinski, esperanto) uz engleski kao usporedbu. Šifriranje KEYSKIP-om (collision-retry, q = 0,8075, troši ključ) slučajnim ključem duljine 10⁵; ključ posađen **i u sredini i pri kraju** (pouka §107). Duljine stranice 66 / 120 / 262 rune. z = (ocjena − sredina) / sd iz 8 nula (isti šifrat, slučajni ključevi iste duljine), kao u krivuljama snage §70 i §102.

**Višejezični LM (B):** isti Witten-Bell kvadrigram kao `_e51_lm`, naučen na spojenim tekstovima svih jezika u latinici **osim testiranog** (leave-one-out), da kontrola ne bude u podacima za učenje.

**Kriteriji (postavljeni sada):**
- Jezik je **pokriven** instrumentom ako je na 120 runa najslabija od kontrola z ≥ 8, a sredina z ≥ 12 (isti red veličine kao kriteriji §70).
- (A) Za jezike koje E51 pokriva, raniji E51 negativi proširuju se na njih **u istom modelu** (KEYSKIP, ista obitelj izvora); zapisuje se kao proširenje s tablicom snage.
- (B) Višejezični LM je prikladan za sken ako pokriva ≥ 90 % testiranih jezika i na engleskom zadržava ≥ 50 % snage E51. Tek tada slijedi odluka o ponovnom skenu (zaseban korak, uz korisnikovu potvrdu za duge izvode).
- Ako ni (A) ni (B) ne pokrivaju neki jezik, to se zapisuje kao NIJE TESTIRANO za taj jezik.

**Granice unaprijed:** samo jezici u latinici i naš način pretvorbe u rune; samo KEYSKIP (ne V-SILENT/V-DELETE); tekst Deklaracije je pravni stil, ne proza.

## 110. E70: snaga E51 i višejezičnog kvadrigrama za otvoreni tekst na 29 jezika

**Izvedba** (`e70`, 101 s na 4 jezgre; log `arhiva/radni_skripti/c33_e70.log`), točno prema planu §109: 29 jezika (UDHR, pretvorba E68), KEYSKIP, ključ 10⁵, po 3 kontrole (2 u sredini ključa, 1 na samom kraju), z iz 8 nula. Provjere prije izvoda: prerada `_e51_lm` → `_lm_from` daje identičan engleski LM; `_e70_enc` = `_e49_enc` u 400/400 determinističkih slučajeva (q = 0 i q = 1); `e68` daje isti ispis. Dvije greške u prvoj inačici testa (kontrola na kraju ključa računala je potrošnju na drugom dijelu ključa; provjera položaja uspoređivala je završno stanje s početkom) ispravljene su prije punog izvoda.

**Pokrivenost po kriteriju §109** (najslabija od 3 kontrole z ≥ 8 i sredina ≥ 12):

| LM | 66 runa | 120 runa | 262 rune |
|---|---|---|---|
| **E51 (engleski kvadrigram)** | 20/29 (bez isl, est, pol, hrv, cym, gle, eus, swh, vie) | **28/29** (bez tgl: min 6,8, sredina 17,8) | **29/29** (najslabija kontrola z 19,4, hrv) |
| višejezični, bez testiranog jezika | 25/29 (bez pol, cym, gle, mlt) | 28/29 (bez cym: min 6,9, sredina 11,1) | 29/29 |

Na engleskom: E51 sredina z 32,0 / 55,0 / 92,8, višejezični 22,5 / 27,9 / 103,5 (na 120 runa 51 % snage E51 po sredini, 44 % po najslabijoj kontroli). Završno stanje ključa točno u 513 od 522 kontrole E51.

**Duljine stranica LP2:** najkraća 66, medijan 263, najdulja 277 runa; samo 3 stranice imaju < 120 runa (234 od 12.956 runa).

**Zaključak §110 — POTVRĐENO (snaga) i proširenje negativa:**
- (A) Engleski kvadrigram u E51 prepoznaje otvoreni tekst na drugim jezicima gotovo jednako dobro: na 120 runa pokriva 28 od 29 jezika, na 262 rune svih 29. Prema pravilu §109, negativi skenova **E51-tipa na cijelim stranicama** (KEYSKIP: E51 §70–§74, E52 §84, kompozicije E57 §88 i E61 §94) vrijede i za tih 28 jezika na stranicama od ≥ 120 runa (52 od 55 stranica; tagaloški samo na stranicama ≥ 262 rune) i za 20 jezika na 3 kratke stranice. E59 (prefiks od 64 rune) pokriva 20 od 29 jezika.
- (B) Višejezični kvadrigram ispunjava kriterij pokrivenosti (28/29) i, po sredini, snage na engleskom (51 %), ali ne dodaje gotovo ništa: jedini jezik koji pokriva, a E51 ne, jest tagaloški (na 120 runa), a sam ne pokriva velški. **Ponovni sken s višejezičnim LM-om zato nije potreban.**
- Ograničenja: jezici u latinici i naš način pretvorbe u rune; tekst Deklaracije (pravni stil); 3 kontrole po ćeliji i 8 nula (najslabija kontrola je šumovita procjena); **samo KEYSKIP**: instrumenti E56 (V-DELETE/F-int.), E62–E64/E67 (V-SILENT, vlastiti LM s razmakom) i E65 (V-BACK) ovim **nisu** provjereni za druge jezike (NIJE TESTIRANO). V-NULL je pokriven preko E51 (§102).

## 111. Stanje nakon ciklusa 33 i prijedlozi za ciklus 34

**Stanje.** Ograda „samo engleski” za skenove KEYSKIP po cijelim stranicama uglavnom otpada: E51 ima punu snagu za 28–29 od 29 testiranih jezika u latinici. Ostaje za ostale konstrukcije.

**Prijedlozi:**
1. Isti test snage (E70) za instrumente E56, E62 i E65 (kratko, ≈ 10–30 min uz C jezgre) — zatvorio bi ogradu i za V-DELETE, V-SILENT i V-BACK.
2. V-DELETE i V-BACK × `560.13`: probno mjerenje brzine C jezgri, pa procjena trajanja.
3. Završni izvještaj na engleskom.

# CIKLUS 34 — snaga ostalih instrumenata za druge jezike (prijedlog §111/1)

## 112. Plan (zapisan i commitan prije mjerenja)

**Pitanje.** E70 je pokazao da E51 (KEYSKIP) prepoznaje otvoreni tekst na 28–29 od 29 jezika. Vrijedi li isto za instrumente ostalih konstrukcija, koji koriste isti (E56, E65) ili srodan (E62: kvadrigram s razmakom) engleski LM, ali drukčije poravnanje?

**Instrumenti i kontrole** (isti tekstovi i pretvorba kao E70; ključ 10⁵, 3 kontrole po ćeliji: 2 u sredini ključa i 1 na samom kraju; z iz 8 nula na istom šifratu):
- **E56** (`_e51_scan(..., fint=True, dl=2)`) na tekstu šifriranom **V-DELETE** (`_e54_delete`: strogi filtar + brisanje δ = 0,187); n = 66 / 120 / 262.
- **E65 V-BACK** (`_e65_scan(..., "back")`) na tekstu šifriranom `_e65_enc(..., "back")`; n = 66 / 120 / 262.
- **E62 V-SILENT** (`_e62_scan`, ključ mod 36, G = 3) na tekstu s razmacima kao simbolom 29, šifriranom `_e62_enc`; n = **64** (duljina koju su koristili svi skenovi E62–E64, E67) / 120 / 262.

**Kriterij (isti kao §109):** jezik je pokriven ako je najslabija od 3 kontrole z ≥ 8, a sredina z ≥ 12 — za E56 i E65 na 120 runa (skenovi po cijelim stranicama), za E62 na **64 rune**. Za pokrivene jezike raniji negativi tog instrumenta proširuju se na njih u istom modelu.
**Višejezični LM** radi se samo za instrument koji pokriva < 90 % jezika (zaseban korak).
**Granice unaprijed:** kao §109 (latinica, naša pretvorba, pravni stil, 3 kontrole po ćeliji).

## 113. E71: snaga E56, E65 (V-BACK) i E62 (V-SILENT) za druge jezike — i nalaz G5

**Izvedba** (`e71`, 316 s; logovi `arhiva/radni_skripti/c34_e71.log` i, za V-BACK, `c34_e71_vback.log`), prema planu §112. Provjere prije izvoda: `_e71_delete` = `_e54_delete` i `_e71_back` = `_e65_enc(..., "back")` u 200/200 slučajeva; razmak kao simbol 29 dodan u pretvorbu (`_e68_runes(..., space=True)`, zadano kao prije).

**Nalaz G5 (rub ključa u V-BACK skenu).** Kontrola posađena na sam kraj ključa nije nađena (z ≈ 0). Mjereno: `_e65_scan(..., "back")` ne vidi ključ čiji početak leži u posljednjih ≈ (broj koraka natrag + 4) pomaka: ≈ 5 na 120 runa, ≈ 15 na 262 rune (s 500 dodanih simbola ključa uvijek nađen). Uzrok: raspon L = len(ključ) − n − B − 2 pretpostavlja da tekst troši ≥ n simbola ključa, a koraci natrag troše manje. Nepregledani udio: payloadi (≈ 900–1.430 simbola) ≈ 0,5–1,7 %, tokovi od ≥ 10⁴ simbola ≤ 0,15 %. V-NULL nije pogođen. **Odstupanje od plana:** za V-BACK je kontrola „na kraju” posađena 40 mjesta od kraja (prvi izvod s 8 mjesta je na 262 rune pao upravo zbog G5: sedam jezika s jednom kontrolom z ≈ 0 uz ostale z 30–70), da test mjeri jezik, a ne rub.

**Pokrivenost po kriteriju §112** (najslabija od 3 kontrole z ≥ 8 i sredina ≥ 12):

| instrument (konstrukcija) | kratko | 120 runa | 262 rune |
|---|---|---|---|
| **E56** (V-DELETE) | 66: 0/29 (ni engleski: min 7,8) | **2/29** (eng, fra) | 7/29 |
| **E65 V-BACK** | 66: 17/29 | **27/29** (bez cym, gle) | **29/29** |
| **E62 V-SILENT** | **64: 2/29** (eng, fra) | 11/29 | 25/29 (bez isl, hrv, cym, swh) |

Na engleskom: E56 sredina z 16,1 / 14,8 / 39,2; V-BACK 23,3 / 68,6 / 86,9; V-SILENT 14,6 / 50,0 / 84,6.

**Zaključak §113 — POTVRĐENO (snaga) za V-BACK; za V-DELETE i V-SILENT ograničenje:**
- **V-BACK** (E65, cijele stranice): pokriva 27 od 29 jezika na 120 runa i svih 29 na 262 rune → negativi §102/§107 vrijede i za te jezike (uz rupu G5).
- **V-DELETE** (E56): instrument ima snagu praktički samo za engleski i francuski. Negativi E56 (§80–§85) zato vrijede **samo za engleski (i francuski) otvoreni tekst**; za ostale jezike NIJE TESTIRANO. Vjerojatan uzrok: prijelazi „brisanje” dekoderu daju slobodu da iz šuma složi bolji engleski, pa samo tekst vrlo blizak engleskom modelu izlazi iznad nule.
- **V-SILENT** (E62): na 64 rune, duljini koju su koristili **svi** V-SILENT skenovi (E62, E63, E64, E67), pokriva samo engleski i francuski → ti negativi vrijede samo za engleski (i francuski) otvoreni tekst. Na cijeloj stranici (262 rune) pokrivao bi 25 od 29 jezika.
- Granice: kao §110; za V-BACK kontrola na kraju odmaknuta zbog G5.

## 114. Stanje nakon ciklusa 34 i prijedlozi za ciklus 35

**Stanje.** Ograda „samo engleski” otpada za KEYSKIP (E51-tip, §110) i V-BACK (§113), ali **ostaje** za V-DELETE i V-SILENT. Nova rupa G5 (rub ključa u V-BACK) je mala.

**Prijedlozi:**
1. **Ispravak G5** (raspon pomaka u V-BACK s označavanjem položaja izvan ključa, numpy i C; provjera `e69`) i ponovni sken V-BACK payloada (minute), po potrebi i 478 tokova (≈ 2–3 h u C-u).
2. **Višejezični LM za E56 i E62** (korak (B) iz §112, jer pokrivaju < 90 % jezika): za E62 kvadrigram s razmakom, leave-one-out. Ako pomogne, ponovni sken; ako ne, **V-SILENT na cijelim stranicama** (pokriva 25/29 jezika već s engleskim LM-om), uz procjenu trajanja.
3. V-DELETE i V-BACK × `560.13`; završni izvještaj.

# CIKLUS 35 — ispravak G5 i višejezični LM za E56/E62 (prijedlozi §114/1–2)

## 115. Plan (zapisan i commitan prije mjerenja)

**(1) Ispravak G5.** `_e65_scan` pregledava sve početne pomake (V-BACK: do kraja ključa, jer koraci natrag troše manje od n simbola; V-NULL: do len − n), a jezgra (numpy i C) označava nevaljanima položaje izvan stvarnog ključa, i na kraju i u dopuni sprijeda (umjesto dopune nulama, koja stvara lažni „konstantni ključ”).
- Kriteriji ispravka: (a) kontrola posađena d = 0…40 mjesta od kraja nađena na 66 / 120 / 262 rune, s istom ocjenom kao uz produljen ključ; (b) `e69`: numpy i C daju iste ocjene; (c) regresija: za pomake unutar starog raspona i izvan dopune sprijeda ocjene se ne mijenjaju.
- Zatim ponovni `e65` (krivulja snage, nule, payloadi pod oba moda) i, ako probno mjerenje pokaže ≤ ≈ 4 h, `e65 --full` (V-BACK × 478 tokova, 27.280 testova) s novim kontrolnim točkama.

**(2) Višejezični LM za E56 i E62** (korak (B) iz §112, jer pokrivaju < 90 % jezika): isti test kao E71, ali LM naučen na svim jezicima UDHR osim testiranog (leave-one-out); za E62 kvadrigram s razmakom (30 simbola, kontekst u bazi 31), izračun istovjetan `_e62_lm`.
- Kriterij (isti kao §109 (B)): pokriva ≥ 90 % jezika (E56 na 120 runa, E62 na 64 rune) i na engleskom zadržava ≥ 50 % snage engleskog LM-a (po sredini z). Ako da → ponovni sken tog instrumenta s višejezičnim LM-om (zaseban korak s procjenom trajanja); ako ne → za V-SILENT prijedlog skena na cijelim stranicama, za V-DELETE zapis NIJE TESTIRANO za ostale jezike.

## 116. Ispravak G5, E72 (višejezični LM) i odluka o ponovnom V-SILENT skenu

**(1) Ispravak G5** (commit `2f67cba`): `_e65_scan` pregledava sve početne pomake (V-BACK do kraja ključa, V-NULL do len − n); jezgra (numpy i C) označava nevaljanima položaje izvan stvarnog ključa, i na kraju i u dopuni sprijeda. Kriteriji §115:
- (a) kontrola posađena d = 0, 1, 4, 8, 16, 24, 40 mjesta od kraja (n = 66 / 120 / 262, V-BACK; d = 0, 1, 4 za V-NULL): ocjena **ista** kao uz ključ produljen za 500 simbola u svih 30 slučajeva — PROŠLO;
- (b) `e69`: V-NULL 0/400 i V-BACK 0/400 razlika između numpy i C — PROŠLO;
- (c) regresija (12 ključeva, oba moda, pravi ključ u sredini): 24/24 ocjena i položaja identično starom kodu — PROŠLO.
- Ponovni `e65` (log `c35.log`): krivulja snage identična §107 (kontrole u sredini ključa ispravak ne dira); V-NULL payloadi 990 testova, max z 4,30 (mod šuma 4,93), tri najbolja p × 990 = 1; V-BACK payloadi 990, max z 4,76 (4,93). `e65 --full` (V-BACK × 478 tokova) u tijeku.

**(2) E72** (`e72`, 561 s; log `c35_e72.log`): isti test kao E71, LM naučen na svim jezicima UDHR osim testiranog (leave-one-out); provjere: `_lm62_from` daje LM istovjetan `_e62_lm`, a E71 s engleskim LM-om nakon izmjene daje isti rezultat.

| instrument, višejezični LM | kratko | 120 runa | 262 rune | kriterij §115 |
|---|---|---|---|---|
| E56 (V-DELETE) | 66: 2/29 | 15/29 (52 %) | 26/29 | **NE PROLAZI** (engleski 72 % snage) |
| E62 (V-SILENT) | 64: 16/29 (55 %) | **28/29** (bez cym) | 28/29 | **NE PROLAZI** na 64 rune (engleski 114 %) |

→ **V-DELETE:** prema pravilu §115 negativi E56 za jezike osim engleskog i francuskog ostaju **NIJE TESTIRANO**.

**(3) Odluka za V-SILENT — odstupanje od plana, s razlogom.** Pravilo §115 za neuspjeh predviđa ponovni sken na **cijelim stranicama s engleskim LM-om** (E71: 25/29 jezika na 262 rune; ≈ 4× trajanje skena od 64 rune). E72 pokazuje da **višejezični LM na prefiksu od 120 runa** pokriva 28/29 jezika (≈ 2× trajanje). Biram tu varijantu jer pokriva više jezika uz manji trošak; to je izbor instrumenta za novi sken, ne tvrdnja o rezultatu, ali je odluka donesena nakon pogleda u podatke E72, pa je ovdje izrijekom zapisana.
- Provjere instrumenta prije skena (višejezični LM iz svih jezika UDHR, n = 120): kontrole s engleskim tekstom LP1 u sredini ključa z 22,5 i 22,2, točan početak, 90 % točnih runa; kontrola na kraju ključa (d = 1 / 5) z 8,8 / 55,4; isti tekst na d = 0…500 od kraja daje istu ocjenu (rub nije problem).
- Red izvoda (u noćnom lancu nakon `e65 --full`, kontrolne točke `_m120`): `e62 --full` (payloadi + 87 izvora), `e64` (75 LP slika), `e63` (`560.13`), `e67` (21 pikselni tok). Rezultati u §117.

## 118. Plan za noć 22./23. 12. (zapisan i commitan prije mjerenja; objavljen i u javnom repozitoriju prije izvoda)

**(1) V-DELETE s višejezičnim LM-om na cijelim stranicama** (`E51_LM=multi`, `e56 --full`, kontrolne točke `_m`): isti skup kao §85 (payloadi + 478 globalno ravnih tokova × ± × 55 str.), LM = kvadrigram iz svih jezika UDHR u latinici. Razlog: E72 (§116) pokazuje da E56 s višejezičnim LM-om na 262 rune pokriva 26/29 jezika, uključujući latinski (najslabija kontrola 16,4, sredina 23,5), a na 120 runa samo 15/29 — dakle pokrivenost vrijedi za stranice od ≈ 262 rune (medijan LP2 263).
- Kriterij negativa: max z ispod ili oko Gumbelova moda šuma, tri najbolja s 200 nula iste duljine i modela → p × N, dekodiranje. Kontrole: krivulja snage E56 (engleski LP1) u samom izvodu.

**(2) V-BACK × `560.13`** (nova naredba `e74 --full`, engleski LM, koji za V-BACK pokriva 27–29/29 jezika, §113): mod/rej/b5 × ± × 55 cijelih stranica, bilo koji pomak u 1,19·10⁸ = 330 testova.
- Kontrole: LP1 tekst šifriran V-BACK-om ključem 560.13 od pomaka 12821, od slučajnog pomaka i **na samom kraju ključa**. Kriterij instrumenta: kontrole p < 10⁻³.
- Max-stabilnost za V-BACK nije bila provjerena → korak (2): 5 stranica, 48 nula na 2·10⁵ i 48 na 2·10⁶; kriterij: p nule pod predviđanjem ≈ uniformno (sredina ≈ 0,5, udio < 0,05 ≈ 0,05). Ako ne prođe, rezultat skena se ne tumači dok se nula ne popravi.
- Nula: 48 × 2·10⁶ po stranici + max-stabilnost do L; tri najbolja: p × 330; tekst samo približno (E51 put; za V-BACK nema funkcije puta, G4).

**Redoslijed:** nakon `e63 --full` (§117): (1), pa (2). Procjena ≈ 1,5–2 h + ≈ 6 h.

## 117. V-SILENT s višejezičnim LM-om na prefiksu od 120 runa (odluka §116) — rezultati

Log `arhiva/radni_skripti/c35_m120.log`; kontrolne točke `_m120`; LM = kvadrigram s razmakom iz svih jezika UDHR u latinici (pokriva 28/29 jezika na 120 runa u leave-one-out testu E72; ne pokriva velški); max-stabilnost nule 2·10⁴ → 2·10⁵: (predviđeni − izmjereni loc)/β sredina +0,23, sd 0,45, p nule pod predviđanjem sredina 0,56.

| sken | kontrole (z; točnih runa) | testova | z sredina / sd | max z (mod šuma) | tri najbolja |
|---|---|---|---|---|---|
| payloadi + 87 izvora (`e62 --full`) | 22,9–34,9; 83–93 % | 19.800 | +0,21 / 1,08 | 6,80 (7,26) | p × N = 1; cijela stranica p 0,20 / 0,50 / 0,32, drugi početak; reziduali teksta +1,41 / +1,41 / −1,25 |
| bajtovi 75 LP slika (`e64`) | 10,4–29,5; 78–96 % | 16.500 | +0,11 / 1,11 | 6,24 (7,12) | p × N = 1; cijela stranica p 0,615 (drugi početak) / 0,0142 (isti početak, z +2,86 — pravi ključ na ≈ 262 rune daje z ≈ 30–60, §113) / 0,213 (drugi početak) |
| stranica ↔ vlastita LP slika (`e63` (A)) | — | 220 | −0,01 / 1,03 | 3,17 (3,76) | p 0,0135 × 220 = 1 |
| 21 pikselni tok (`e67`) | 11,2–65,9; 85–94 % | 4.620 | **+1,53 / 1,42** (nula nije kalibrirana) | 8,57 | nominalno p × N 0,044 / 0,049 (isti tok) / 0,059 → **E73** (nula istog ključa, 200 slučajnih šifrata): slika 14, str. 2: 120 runa z +5,35, p 1,6·10⁻³ (× 4.620 ≫ 1), cijela stranica z +3,09, p 0,017, isti ključ jednako dobar na 3 druge stranice (rang 4/46); slika 07, str. 6: z +4,48, p 3,5·10⁻³; cijela stranica z +1,18, p 0,15, rang 9/47 |
| `560.13` (`e63 --full` (B)) | od pomaka 12821: m36 p 10⁻⁷ (z 12,1, 77 %), r36 p 4,4·10⁻¹² (z 19,9, 82 %) | 220 | −0,49 / 0,93 | 2,84; p < 0,05: 2,7 % | najmanji p 0,0146 × 220 = 1; cijela stranica p 0,285, drugi početak; reziduali teksta +0,96 / −1,06 |

**Zaključak §117 — ODBAČENO U TESTIRANOM MODELU:** pod V-SILENT (ključ mod 36, 7 tihih simbola, razmak šifriran; prvih 120 runa svake stranice, ključ ispočetka na svakoj stranici, bilo koji pomak) nijedan od testiranih izvora — payloadi, 87 globalno ravnih izvora, bajtovi 75 LP slika, vlastita LP slika, 21 pikselni tok, `560.13` — nije ključ nijedne stranice, **za otvoreni tekst na bilo kojem od 28 testiranih jezika u latinici** (svi osim velškog; E72). Time V-SILENT negativi više nisu samo engleski/francuski (§113).
- Pouka (nova metoda E73): za ključ koji nije ravnomjeran kandidat se ocjenjuje nulom **istog ključa** (200 slučajnih šifrata s pravilom protiv dvojki + isti ključ na drugim stranicama), ne uniformnom nulom; nominalni p × N 0,04 pao je na nezanimljivo.
- Granice: 120 runa (stranica 50 ima 92 rune: tamo cijela stranica); druga preslikavanja piksela (2 od 6 faza po 6 bitova); kalibracija max-stabilnosti od 2·10⁵ do 1,19·10⁸ za V-SILENT je pretpostavka (§98).

## 119. Noćni izvodi §118 — (1) V-DELETE s višejezičnim LM-om na cijelim stranicama

Log `arhiva/radni_skripti/c35_noc.log`; `E51_LM=multi`, `e56 --full`, kontrolne točke `_m`.
- **Krivulja snage u izvodu** (engleski LP1 tekst, umetnut na početak str. 0/1/2; 9 kontrola, 24 nule po duljini): V-DELETE kontrole pod E56 sredina / najslabija z: 120 runa 5,7 / 1,1; 180 runa 12,5 / 4,0; 262 rune 11,3 / 3,4. Za usporedbu, E51 na KEYSKIP kontrolama 262 rune 58,3 / 51,1. → Višejezični LM u E56 ima **slabu snagu za engleski LP1 tekst** (za engleski vrijedi raniji sken s engleskim LM-om, §85). E72 (UDHR, leave-one-out, nula na istom šifratu) dao je za engleski na 262 rune 25,0 / 43,7: razlika je u tekstu (LP1 naspram UDHR) i u nuli (stvarne stranice LP2 naspram istog šifrata). Pokrivenost ostalih jezika (26/29 na 262 rune) zato je procjena iz E72, ne iz ovog izvoda.
- **Payloadi** (990 testova): z sredina +0,04, sd 1,02, max 4,63; dva najbolja p 0,0057 / 0,02 → × 990 = 1; beam LM −8,58 / −8,71 (šum ≈ −8,9).
- **478 tokova × 55 str.** (26.290 testova): z sredina −0,05, sd 1,06, **max 7,03** (Gumbelov mod šuma 7,49); tri najbolja (`Magicsquare.jpg mod +1` str. 12; `Liber primus pages/1033.jpg mod +1` str. 45; PGP potpisi b5 +1 str. 7): Gumbel p 2,2·10⁻⁴ / 1,1·10⁻³ / 2,1·10⁻³ → × 26.290 = 1; beam LM −8,96 / −8,76 / −8,43 (šum).

**Zaključak §119 (1) — ODBAČENO U TESTIRANOM MODELU** (V-DELETE + F-interrupteri, payloadi i 478 globalno ravnih tokova, ključ ispočetka na svakoj stranici, cijele stranice, višejezični kvadrigram). Za jezike koje E72 pokazuje pokrivenima na 262 rune (26/29, uključujući latinski) ovo proširuje V-DELETE negativ, ali uz **ogradu o snazi**: ista instrumentacija na engleskom LP1 tekstu ima najslabiju kontrolu z 3,4 na 262 rune, pa pokrivenost nije jednako čvrsta kao za KEYSKIP i V-BACK (§110, §113). Kategorija za druge jezike: negativ uz smanjenu snagu, ne puna pokrivenost.

## 120. Noćni izvodi §118 — (2) V-BACK × `560.13` (E74) i put za V-BACK (G4)

Logovi `c35_noc.log` (izvod) i `c35_e74_put.log` (isti izvod iz kontrolnih točaka, s tekstom kandidata pravim V-BACK putom).
- **Kontrole** (LP1 tekst 263 rune, V-BACK s ključem 560.13 mod): pomak 12821 z 80,4, p 9,4·10⁻⁴⁶; slučajni pomak 20.623.359 z 92,4, p 1,9·10⁻⁵²; **na samom kraju ključa** (pomak 118.818.552, tekst završava 1 simbol prije kraja) z 89,6, p 6,5·10⁻⁵¹ → kriterij §118 (p < 10⁻³) PROŠAO; ispravak G5 radi i na punom ključu. (Prvi pokušaj kontrole na kraju srušio se zbog greške u postavljanju kontrole, ne u skenu; ispravljeno prije izvoda.)
- **Max-stabilnost za V-BACK** (5 stranica, 48 nula na 2·10⁵ i 48 na 2·10⁶): predviđeni − izmjereni loc −11,2 / +10,6 / −4,3 / −2,3 / +7,5 (β 5,1–14,4); p nule pod predviđanjem sredina 0,48, udio < 0,05 0,071 (240 vrijednosti; +1,5 sd od 0,05) → kriterij PROŠAO, uz rezervu: pogreška lokacije do ≈ ±1 β po dekadi znači da p za L = 1,19·10⁸ može biti netočan za faktor nekoliko puta (važno samo uz kandidata blizu praga).
- Nula po stranici 48 × 2·10⁶: β 6,2–14,2.
- **330 testova** (mod/rej/b5 × ± × 55 cijelih stranica): z sredina −0,15, sd 1,03, **max 3,49**; najmanji p 0,0064 × 330 = 1. Tri najbolja (V-BACK put, `_e65_path`): str. 20 mod +1 (početak 40.026.568, 13 koraka natrag) `AEAYDFBYEHIDONGSEASEASCTHHDABOEE…`; str. 43 rej −1 (35.508.394, 10) `NGRCWINEJUSSIAOLDMRBINOWEWBTUERT…`; str. 2 b5 +1 (100.120.668, 3) `NOASOSDEAPOEPOOEEXAEEAGODAUIAJUN…` — nečitljivo.
- **G4 riješen:** `_e65_path` (Viterbi s povratnim pokazivačima oko poznatog kraja); na 5 kontrola (66–262 rune, i na kraju ključa) ocjena puta = ocjena skena, točan početak, 100 % točnih runa.

**Zaključak §120 — ODBAČENO U TESTIRANOM MODELU:** `560.13` (mod/rej/b5, ±, bilo koji pomak u 1,19·10⁸, ključ ispočetka na svakoj stranici, cijele stranice) nije ključ nijedne stranice LP2 pod V-BACK (B = 2). Engleski LM, koji za V-BACK pokriva 27/29 jezika na 120 runa i 29/29 na 262 (§113). Snaga: kontrole z 80–92, uključujući kraj ključa. Granice: B > 2 koraka natrag nije modeliran; max-stabilnost ekstrapolirana 1,8 dekade (rezerva gore).

## 121. Stanje nakon ciklusa 35 i prijedlozi za ciklus 36

**Stanje.** Ispravljena rupa G5 i riješen G4. V-SILENT s višejezičnim LM-om (§117) i V-BACK × `560.13` (§120) negativni; V-DELETE s višejezičnim LM-om negativan uz smanjenu snagu (§119). Planovi se od §118 objavljuju u javnom repozitoriju prije izvoda (`PREREGISTRATION.md`, s popisom ranijih plan-commitova i SHA-256 tekstova). Završni izvještaj na engleskom: `REPORT.md`. Nacrt odgovora Dukotahu: `arhiva/agenti_c35/nacrt_odgovor_issue62.md` (objavljuje korisnik).

**Prijedlozi:**
1. **V-DELETE × `560.13`** (E56 s ključem od 1,19·10⁸; procjena ≈ 8 h u C-u) — zadnja velika rupa za `560.13`.
2. Jača instrumentacija za V-DELETE na drugim jezicima (snaga višejezičnog E56 slaba, §119).
3. V-TWOLAYER: nema instrumenta; prvo definicija i kontrola.
4. Odgovor u issueu #62 (korisnik).

# CIKLUS 36 — V-DELETE × `560.13` (prijedlog §121/1)

## 122. Plan (zapisan i commitan prije mjerenja; objavljen u javnom repozitoriju prije izvoda)

**Pitanje.** Je li `560.13` ključ neke stranice LP2 pod V-DELETE (strogi filtar + brisanje δ = 0,187; uz LP1 F-interruptere), uz ključ ispočetka na svakoj stranici i bilo koji pomak? To je zadnja od Dukotahovih konstrukcija s instrumentom koja na `560.13` još nije skenirana.

**Instrument:** E56 (`_e51_scan(..., fint=True, dl=2)`, C jezgra), **engleski kvadrigram**, jer višejezični ima smanjenu snagu (§119). Pokrivenost jezika (§113): engleski i francuski na 120 runa; 7/29 jezika (eng, deu, fra, spa, ita, ron, swe) na 262 rune. Cijele stranice; mod/rej/b5 × ± × 55 = **330 testova** (nova naredba `e75 --full`).

**Kontrole:** LP1 tekst (263 rune nakon brisanja) šifriran V-DELETE-om ključem 560.13 mod od pomaka 12821, od slučajnog pomaka i **na samom kraju ključa**. Kriterij instrumenta: kontrole p < 10⁻³.

**Nula:**
- max-stabilnost za E56 dosad nije provjerena, pa najprije korak provjere: 5 stranica, 48 nula na 2·10⁵ i 48 na 2·10⁶. Kriterij: p nule pod predviđanjem ≈ uniformno (sredina ≈ 0,5, udio < 0,05 ≈ 0,05); ako ne prođe, sken se ne tumači.
- zatim 48 × 2·10⁶ po stranici + max-stabilnost do L.

**Odluka:** negativ ako je najmanji p × 330 ≳ 0,05 i ako tri najbolja kandidata (tekst E56 putom, `_e51_path` s fint/dl) nisu čitljiva. Svaki kandidat s p × 330 < 0,05 dobiva dodatnu provjeru: 200 nula iste duljine i modela, dekodiranje, cijela stranica s drugim izvorom nule.

**Procjena:** ≈ 7–8 h u C-u (4 jezgre).

## 123. Plan za noć 23./24. 12. (zapisan i commitan prije mjerenja; objavljen u javnom repozitoriju prije izvoda)

Redoslijed nakon `e75 --full` (§122); sve u C jezgrama, kontrolne točke:

**(1) V-BACK × 328 lokalno ravnih tokova** (E50(3): pikseli 21, E48 tokovi 216, datoteke 91; ukupno ≈ 212 M simbola), ključ ispočetka na svakoj stranici, bilo koji pomak, cijele stranice, ± (nova naredba `e76 --full`). Nula: mreža E65 V-BACK (`_g5`, kao §116). Kontrole: LP1 tekst šifriran V-BACK-om stvarnim nestacionarnim tokom (u lokalno ravnom prozoru) i jedan na samom kraju toka; kriterij: z ≥ 10. Odluka: max z prema Gumbelovu modu šuma; tri najbolja: 200 nula iste duljine, p × N, tekst V-BACK putom; ako je raspodjela z pomaknuta (sredina > +0,3, kao u §104), kandidati dobivaju i nulu istog ključa (E73-način).

**(2) V-SILENT × lokalno ravni tokovi** (bez piksela, koji su već u §117): izvorni bajtovi E48 tokova i datoteka iz (1), preslikani m36/r36, ±, prvih 120 runa, višejezični LM (28/29 jezika), nula `_m120` (nova naredba `e77 --full`). Kontrola na stvarnom toku, i na kraju toka. Odluka kao (1); za neravnomjerne ključeve kandidati se ocjenjuju nulom istog ključa (E73).

**(3) V-TWOLAYER — test snage prije skena** (nova naredba `e78`): A = strict(P, K, 29), C = A + s, pomak s skače na novu uniformnu vrijednost s vjerojatnošću 0,186 po runi (definicija `arhiva/agenti_c27/`). Dekoder: Viterbi nad (poravnanje ključa × pomak 0..28), strogo pravilo, kvadrigram. Kontrole: LP1 tekst, ključ 10⁴ i 10⁵, posađen u sredini i na kraju, n = 120 / 262; z iz 8 nula na istom šifratu.
- Kriterij snage (za sken): na 262 rune najslabija od 3 kontrole z ≥ 8, sredina ≥ 12, uz ključ 10⁵.
- Ako prolazi: plan skena (payloadi + 87 izvora) u zasebnom §. Ako ne prolazi: V-TWOLAYER se zapisuje kao **NIJE TESTIRANO (instrument nema snagu)**, s izmjerenim brojevima, jer s ključem iste duljine i pravim pomakom dekoder ne može razlikovati pravi ključ od šuma.

## 124. E75: V-DELETE × `560.13` — rezultat (plan §122)

Log `arhiva/radni_skripti/c36_e75.log` (`e75 --full`, ≈ 6,2 h u C-u).
- **Kontrole** (LP1 tekst, 263 rune nakon brisanja, V-DELETE s ključem 560.13 mod): pomak 12821 z 22,4, p 1,9·10⁻¹³; slučajni pomak 66.722.841 z 37,5, p 7,8·10⁻²²; **na samom kraju ključa** (pomak 118.818.460, razmak do kraja 3) z 29,0, p 4·10⁻¹⁷ → kriterij §122 (p < 10⁻³) PROŠAO.
- **Max-stabilnost za E56** (5 stranica, 48 + 48 nula): predviđeni − izmjereni loc +2,6 / +6,2 / −1,0 / +1,6 / +1,5 (β 3,2–5,6); p nule pod predviđanjem sredina 0,60, udio < 0,05 0,021 → prolazi, s odstupanjem u konzervativnom smjeru (predviđena nula malo viša, p sustavno nešto veći; ne može stvoriti lažni pozitiv).
- Nula po stranici 48 × 2·10⁶: β 2,9–7,1.
- **330 testova** (mod/rej/b5 × ± × 55 cijelih stranica): z sredina −0,12, sd 1,07, **max 3,25**; najmanji p 0,0087 × 330 = 1. Tri najbolja (E56 put): str. 17 mod −1 (početak 25.290.031) `STILEDCHWPLAYHADSAWEDSCASMOAWHEAD…`; str. 38 mod +1 (84.216.988) `CHADANGETEFIRMSIDNGHEAHHEOBDATNG…`; str. 47 mod −1 (70.713.660) `UTMERCOMPETAHEAUYWITTHIRDIATERNG…` — nečitljivo (kratke engleske riječi nastaju iz slobode brisanja, kao u šumu).

**Zaključak §124 — ODBAČENO U TESTIRANOM MODELU:** `560.13` (mod/rej/b5, ±, bilo koji pomak u 1,19·10⁸, ključ ispočetka na svakoj stranici, cijele stranice) nije ključ nijedne stranice LP2 pod V-DELETE (+ LP1 F-interrupteri; E56, dl = 2). Jezici: engleski i francuski pouzdano, 7/29 na stranicama pune duljine (§113). Time je `560.13` skeniran pod svim Dukotahovim konstrukcijama koje imaju instrument (KEYSKIP §87, kompozicije §90, V-SILENT §98/§117, V-BACK §120, V-DELETE ovdje; V-NULL preko E51); ostaje samo V-TWOLAYER (§123/3).

## 125. Noć §123 — (1) V-BACK i (2) V-SILENT × lokalno ravni tokovi

Log `arhiva/radni_skripti/c36_noc.log` (probe kontrola: `c36_probe.log`).

**(1) V-BACK × 328 lokalno ravnih tokova** (`e76 --full`, `CK_SUFIKS=_g5`; 212,1 M simbola; ≈ 2,9 h):
- Kontrole na stvarnom nestacionarnom toku („slika 06 R LSB b5”, 499.581 simb.): u lokalno ravnom prozoru z 68,7; **na samom kraju toka** (razmak 3) z 45,7 → kriterij §123 (z ≥ 10) PROŠAO.
- Nula: mreža E65 V-BACK iz §116 (sd 19,5 → 13,8).
- **36.080 testova**: z sredina −0,09, sd 1,11 (raspodjela nije pomaknuta), **max 6,85** (Gumbelov mod šuma 7,73). Tri najbolja (`Onion_3_v3.jpg rej −1` str. 43; `LP slika 30.jpg rej +1` str. 33; `LP slika 63.jpg mod +1` str. 0): 200 nula iste duljine → Gumbel p 1,5·10⁻⁴ / 2,6·10⁻⁴ / 3,2·10⁻⁴ → × 36.080 = 1; tekst V-BACK putom (6–9 koraka natrag) nečitljiv.

**(2) V-SILENT × lokalno ravni tokovi** (`e77 --full`, višejezični LM, 120 runa, `_m120`): 41 izvor (E48 tokovi i datoteke iz 328 lokalnih tokova, bez piksela i bajtova LP slika — oni su u §117), 14,6 MB.
- Kontrole na stvarnom toku (`Pg4.jpg`, 2.070.134 simb.): sredina z 38,1, točan početak, 87 % runa; **kraj toka** z 64,2, točan početak, 84 % runa.
- **9.020 testova**: z sredina +0,34, sd 1,15 (blago pomaknuto, neravnomjerni ključevi), **max 6,19** (mod šuma 6,65). Tri najbolja, s nulom istog ključa (E73-način):
  - `4gq25.jpg r36 +1`, str. 37: 120 runa z +3,42, p 0,012 (× 9.020 = 1); cijela stranica z +0,71, p 0,24, isti ključ jednako dobar na 12 drugih stranica (rang 13/41);
  - isti izvor, `m36 +1`: 120 runa p 0,011; cijela stranica p 0,23, rang 11/41;
  - `Pg1.jpg r36 +1`, str. 9: 120 runa z +4,51, p 0,0033 (× N = 1); cijela stranica z +1,19, p 0,13, rang 2/21;
  - tekstovi nečitljivi.

**Zaključak §125 — ODBAČENO U TESTIRANOM MODELU:** nijedan od 328 lokalno ravnih tokova nije ključ nijedne stranice pod V-BACK (cijele stranice; jezici 27–29/29), i nijedan izvor tih tokova pod V-SILENT (120 runa, višejezični LM; 28/29 jezika). Time su lokalno ravni tokovi skenirani pod KEYSKIP (§84), kompozicijama (§94), V-BACK i V-SILENT; ostaje V-DELETE na kratkim stranicama i V-TWOLAYER.

## 126. E78 (V-TWOLAYER test snage) i plan skena (zapisan i commitan prije skena; objavljen u javnom repozitoriju)

**E78** (log `c36_noc.log`; isto pokrenuto i na korisnikovu laptopu, Windows, 8 radnika: prvih 6 kontrola **identično do znamenke** — neovisna reprodukcija na drugom računalu i sustavu): LP1 tekst, V-TWOLAYER (strict + pomak koji skače s vjerojatnošću 0,186), z iz 8 nula na istom šifratu; „ključ samo oko pravog mjesta” u svim slučajevima daje isti z kao sken cijelog ključa (maksimum je na pravom mjestu):

| n | ključ | kontrole (sredina, sredina, kraj) | najslabija / sredina |
|---|---|---|---|
| 120 | 10⁴ | 15,9 · 37,2 · 15,1 | 15,1 / 22,7 |
| 120 | 10⁵ | 30,7 · 37,1 · **1,7** | 1,7 / 23,2 |
| 262 | 10⁴ | 37,0 · 10,9 · 37,0 | 10,9 / 28,3 |
| 262 | 10⁵ | 35,4 · 26,9 · 53,1 | **26,9 / 38,5** |

→ Kriterij §123 (262 rune, ključ 10⁵: najslabija ≥ 8, sredina ≥ 12) **PROŠAO**. Na 120 runa jedna kontrola ima z 1,7 i na pravom mjestu (nije rub, nego slaba snaga za taj tekst) → sken samo na **cijelim stranicama**. Instrument: Viterbi nad (pomak × poravnanje), preskoci uz isti pomak (aproksimacija, ≈ 0,6 % runa).

**Plan skena V-TWOLAYER:**
1. **Noćas: payloadi** (3 payloada × mod/rej/b5 × ± × 55 cijelih stranica = 990 testova; nova naredba `e79`). Nula: 40 slučajnih ključeva duljine 1.100 po stranici (z po stranici); tri najbolja: 200 nula točne duljine na toj stranici, Gumbel, p × 990. Kontrola u izvodu: LP1 tekst (262 rune) posađen na samom kraju slučajnog ključa duljine 1.100. Odluka: negativ ako je max z ≈ ili ispod Gumbelova moda šuma i p × 990 ≳ 0,05. Ograničenje: za V-TWOLAYER nema funkcije puta (tekst kandidata se ne ispisuje).
2. **C jezgra za V-TWOLAYER** (ista ocjena kao numpy na slučajnim ulazima; provjera kao `e69`) i izmjereno trajanje skena 87 izvora (36 M simbola) i `560.13`. Sam sken tih izvora (procjena ≥ 1 dan i s C jezgrom) tek uz korisnikovu odluku.

## 127. Plan: V-TWOLAYER × vlastite LP slike i pikselni tokovi (zapisan i commitan prije izvoda; objavljen u javnom repozitoriju)

C jezgra za V-TWOLAYER (`_e78_scanc`, provjera `e80`): 120/120 slučajnih ulaza identično numpy inačici; ≈ 33 µs po pomaku i stranici uz zauzet procesor (≈ 7× brže od numpy). Procjena: 87 izvora ≈ 14 h, `560.13` ≈ 3 dana, bajtovi 75 LP slika ≈ 20 h — ti skenovi samo uz korisnikovu odluku (§126).

Manji skenovi za noć (nova naredba `e81 --full`, cijele stranice, C jezgra):
- (a) **stranica ↔ bajtovi vlastite LP slike** (kao E63 (A)): 55 str. × mod/rej/b5 × ± = **330 testova**.
- (b) **21 pikselni tok LP slika** (E50(3)) × ± × 55 str. = **2.310 testova**.
- Nula: mreža V-TWOLAYER po stranici i duljini (40 × 2·10³, 24 × 2·10⁴, 16 × 2·10⁵, 8 × 2·10⁶), log-linearna interpolacija. Tri najbolja u (a): 200 nula točne duljine; u (b): nula istog ključa (200 slučajnih šifrata s pravilom protiv dvojki + ostale stranice), jer su pikselni tokovi neravnomjerni (§104).
- Kontrola u izvodu: LP1 tekst (262 rune) posađen na samom kraju stvarnog pikselnog toka. Kriterij: z ≥ 10.
- Odluka: max z prema Gumbelovu modu šuma; p × N ≳ 0,05 → negativ.

## 128. Plan: veliki V-TWOLAYER skenovi (korisnik odobrio 23. 12.; zapisan i commitan prije izvoda; objavljen u javnom repozitoriju)

Nakon `e81` (§127), redom (nova naredba `e82 --full`, C jezgra, cijele stranice, ±, ključ ispočetka na svakoj stranici, bilo koji pomak):
1. **87 globalno ravnih izvora**, preslikavanja **mod i rej** (158 ključeva, ≈ 67 M simbola; b5, još ≈ 50 M, nije uključen: moguće proširenje) → ≈ 17.000 testova, procjena ≈ 15 h. Nula: mreža `e81_nula` (2·10³ … 2·10⁶, log-linearno).
2. **75 LP slika**, mod i rej (150 ključeva, ≈ 99 M simbola) → 16.500 testova, procjena ≈ 22 h. Ista nula.
3. **`560.13`**, mod i rej → 220 testova, procjena ≈ 2,5 dana. Najprije provjera max-stabilnosti za V-TWOLAYER (5 stranica, 24 nule na 2·10⁵ i 24 na 2·10⁶; kriterij p nule pod predviđanjem ≈ uniformno), zatim 24 nule na 2·10⁶ po stranici + max-stabilnost do L.
- Kontrole: LP1 tekst (262 rune) na samom kraju najvećeg ključa skupa (za `560.13` i od pomaka 12821); kriterij z ≥ 10 (za `560.13` p < 10⁻³).
- Kandidati: tri najbolja po skupu → 48 nula na min(L, 2·10⁵) na toj stranici + max-stabilnost do L, p × N. Tekst se ne ispisuje (nema funkcije puta za V-TWOLAYER).
- Odluka: negativ ako je max z ≈ ili ispod Gumbelova moda šuma i p × N ≳ 0,05. Svaki kandidat s p × N < 0,05 dobiva dodatnu provjeru prije bilo kakvog zaključka.

## 129. V-TWOLAYER × payloadi (E79), vlastite LP slike i pikseli (E81) — rezultati (planovi §126, §127)

Log `arhiva/radni_skripti/c36_noc.log`.
- **E79 — payloadi** (numpy dekoder): kontrola na samom kraju ključa od 1.100 z 24,0; nula 40 × L = 1.100 po stranici (sd 2,8–7,5). **990 testova**: z sredina −0,07, sd 1,07, **max 5,10** (Gumbelov mod šuma 4,93). Tri najbolja (200 nula točne duljine): p 0,0144 / 0,00227 / 0,011 → × 990 = 1.
- **C jezgra** (`_e78_scanc`, `e80`): 120/120 slučajnih ulaza identično numpy dekoderu; raspored po pomaku ključa ≈ 3× brži od prve C inačice, ≈ 7× od numpy (≈ 33 µs po pomaku i stranici uz zauzet procesor).
- **E81** (C jezgra): kontrola LP1 tekst na kraju stvarnog pikselnog toka (razmak 33) z 24,5; nula V-TWOLAYER po duljini (sd sredina 4,8 / 4,2 / 3,7 / 3,6 za 2·10³ … 2·10⁶).
  - **(a) stranica ↔ vlastita LP slika**, 330 testova: z sredina −0,11, sd 1,15, **max 4,31** (mod šuma 4,07); tri najbolja (200 nula točne duljine): str. 26 slika 43 p 0,0136 × 330 = 1; str. 50 slika 68 p 0,0026 × 330 = 0,84 (str. 50 ima samo 92 rune); str. 20 slika 37 p 0,029 × 330 = 1.
  - **(b) 21 pikselni tok**, 2.310 testova: z sredina +0,00, sd 1,17, **max 6,94** (mod šuma 5,59; vjerojatnost takvog maksimuma pod Gumbelovim repom ≈ 0,16). Tri najbolja su **sva sa str. 38** (slike 15, 16, 14, `R LSB b5`, −1); nula istog ključa: p 0,0027 / 0,0035 / 0,0073 → × 2.310 = 1; isti ključ na ostalim stranicama svaki put **rang 15/55** → str. 38 pod V-TWOLAYER općenito daje visoke ocjene za neravnomjerne pikselne ključeve, nije vezana uz određeni ključ.

**Zaključak §129 — ODBAČENO U TESTIRANOM MODELU:** pod V-TWOLAYER (strogo pravilo + pomak koji skače s vjerojatnošću 0,186; cijele stranice; ključ ispočetka na svakoj stranici; bilo koji pomak) payloadi, bajtovi vlastite LP slike i 21 pikselni tok LP slika nisu ključ nijedne stranice LP2. Snaga: kontrole z 24 na kraju ključa; E78: na 262 rune najslabija z 26,9. Jezici: engleski LM (pokrivenost drugih jezika za V-TWOLAYER nije mjerena — NIJE TESTIRANO). Granice: pomak modeliran kao skok na uniformnu vrijednost; preskok ključa uz isti pomak (aproksimacija); nema funkcije puta.

## 130. E78 na drugom računalu — REPRODUCIRANO

Korisnik je `e78` pokrenuo na svom laptopu (Windows, PowerShell, 8 radnika), neovisno o poslužitelju. Log je u `arhiva/radni_skripti/c36_e78_laptop.log` (pretvoren iz UTF-16 u UTF-8; „klju─ì” = „ključ” zbog kodne stranice konzole).
- Usporedba redak po redak s `c36_noc.log` (poslužitelj, Linux, 4 radnika): svih **12 kontrola** (n, ključ, položaj, z i z „samo oko pravog mjesta”) i sva 4 sažetka **identični do znamenke**; razlikuje se samo redoslijed ispisa (paralelni radnici) i trajanje (laptop 755 s ukupno).
- Kriterij §123 na oba stroja: PROLAZI.

**Zaključak §130 — REPRODUCIRANO:** test snage V-TWOLAYER (E78) daje iste brojke na dva računala i dva operacijska sustava (determinističke sjemenke, isti kod iz gita).

## 131. E82 — V-TWOLAYER × 87 globalno ravnih izvora (plan §128, točka 1) — rezultat

Logovi `arhiva/radni_skripti/c36_e82.log` (sken; zadnji dio nakon restarta kontejnera 24. 12. ≈ 08:52–21:19 UTC, 44.808 s na 4 radnika, nastavak iz kontrolnih točaka) i `c36_e82_src2.log` (kandidati). Prvi izvod pao je u koraku kandidata (`KeyError: 'C'`: `_e82_job` je zvan u glavnom procesu); ispravljeno u `e83078a` (`pool.apply`), ponovni izvod čitao je svih 3.476 poslova iz kontrolne točke `e82_src` — sken nije ponavljan, rezultati su isti.
- Skup: 158 ključeva (87 izvora × mod/rej uz filtar globalne ravnoće i L ≥ 1.500), 67,1 M simbola; × ± × 55 str. = **17.380 testova**.
- **Kontrola** (LP1 tekst, 262 rune, na samom kraju najvećeg ključa `[Dukotah] MP3 Interconnectedness` mod, L = 6.651.873, pomak 6.651.069): **z 10,1, p 1,3·10⁻⁶** — kriterij z ≥ 10 ispunjen **jedva**: za najdulje ključeve (nekoliko M simbola) snaga je na granici; za kraće ključeve (većina skupa) z je veći (E81 na ključu od ~10⁵: z 24,5).
- **Sken:** z sredina +0,03, sd 1,11, **max 7,15** (Gumbelov mod šuma za 17.380 testova ≈ 7,16); z > 4: 0,437 %.
- **Tri najbolja** (48 nula na min(L, 2·10⁵) = L na toj stranici + max-stabilnost):
  - str. 53, `2012/additional media/images/UMa-nedknxEIvArh.png` mod, −1 (L = 24.767): p 4,4·10⁻⁴ × 17.380 = 1;
  - str. 47, `2012/additional media/Unverified and Leaked information/x9…` i `2013/additional files/Winners leak/0iKcgK8.png` mod, +1 (oba L = 11.551, ista ocjena — dva imena istog sadržaja): p 5,4·10⁻⁵ × 17.380 = 0,93.

**Zaključak §131 — ODBAČENO U TESTIRANOM MODELU:** pod V-TWOLAYER (strogo pravilo + pomak koji skače s vjerojatnošću 0,186; cijele stranice; ključ ispočetka na svakoj stranici; bilo koji pomak; ±) nijedan od 87 globalno ravnih izvora (mod, rej) nije ključ nijedne stranice LP2: maksimum je točno na modu šuma, a nijedan kandidat nema p × N < 0,05. Granice: snaga za ključeve od nekoliko M simbola na granici kriterija (z 10,1); preslikavanje b5 nije uključeno; jezici: engleski LM (pokrivenost drugih jezika za V-TWOLAYER NIJE TESTIRANO); pomak kao skok na uniformnu vrijednost; nema funkcije puta (tekst se ne ispisuje). Napomena: izvod lp (u tijeku) pokrenut je prije ispravka — korak kandidata ponoviti nakon njegova skena.

## 132. E82 lp — dodatna provjera najboljeg kandidata (plan zapisan i commitan prije mjerenja)

Sken `E82_SET=lp` (16.500 testova) dao je max z **10,63** (str. 38, `LP slika 54.jpg` mod, −1; L = 500.790) uz Gumbelov mod šuma 7,12; 48 nula na 2·10⁵ + max-stabilnost: p 3,6·10⁻⁵ × 16.500 = 0,60. Po kriteriju §128 to nije signal (p × N ≳ 0,05), ali je maksimum 3,5 iznad moda, a str. 38 je u E81(b) već davala visoke ocjene za neravnomjerne ključeve (§129). Dodatna provjera (sve tri moraju biti negativne za zaključak „ODBAČENO”):
- **A** (iz kontrolne točke `e82_lp`): z na str. 38 za svih 300 ključeva skupa — je li str. 38 općenito pomaknuta; rang kandidata među njima.
- **B** (iz kontrolne točke): isti ključ (`LP slika 54.jpg` mod, −1) na ostalih 54 stranica — rang str. 38 i z drugdje.
- **C** (novi izvod): **nula istog ključa** (E73): 200 slučajnih šifrata duljine str. 38 s pravilom protiv dvojki (`_e73_rand_c`), isti ključ, isti dekoder → Gumbelov p; × 16.500.
- Signal bi tražio: C p × N < 0,05 **i** kandidat se ističe na str. 38 i među ključevima (A) i među stranicama (B).

### §132 — rezultat (logovi `c36_e82.log`, `c36_e83.log`, `c36_e83_full.log`)
Sken lp: kontrola LP1 tekst na samom kraju najvećeg ključa (`LP slika 10.jpg` mod, L = 4.240.332): **z 12,0, p 1,2·10⁻⁷** (kriterij z ≥ 10 ispunjen). 16.500 testova: z sredina −0,09, sd 1,13, **max 10,63**, z > 4: 0,485 %, mod šuma 7,12. Tri najbolja (48 nula na 2·10⁵ + max-stabilnost): str. 38 `LP slika 54.jpg` mod −1 p 3,6·10⁻⁵ × 16.500 = 0,60; str. 51 `LP slika 32.jpg` rej +1 p 2,2·10⁻⁴ × N = 1; str. 19 `LP slika 35.jpg` rej −1 p 4,8·10⁻³ × N = 1.
- **A:** str. 38 za svih 300 ključeva: z sredina +0,14, **sd 1,50** (ostale stranice −0,09 / 1,12), z > 4: 1,0 % (ostale 0,48 %); kandidat 1/300, drugi na str. 38 z 6,43.
- **B:** isti ključ na 55 stranica: sredina +0,24, sd 1,88; str. 38 rang 1/55 (sljedeće str. 20 z 4,42, str. 49 3,19).
- **C (odlučujući):** nula istog ključa, 200 šifrata od 228 runa s pravilom protiv dvojki: sredina −843,9, sd 3,7, max −829,6; kandidat −816,4 (z 7,34 u toj nuli); **Gumbel p 7,1·10⁻⁵ × 16.500 = 1** (vjerojatnost barem jednog takvog među 16.500 testova ≈ 0,69); empirijski 0/200.
- Tumačenje: rang 1 u A i B **sam po sebi ne svjedoči** — globalni maksimum skena je po konstrukciji najbolji na svojoj stranici i (gotovo uvijek) za svoj ključ (selekcijski efekt). Velik z (10,63) dolazi iz nule s uniformnim ključevima, koja za neravnomjerne JPEG bajtove i str. 38 (sd 1,50 umjesto 1,12; isti efekt str. 38 kao u §129) nije kalibrirana (pouka §103/E73); nula istog ključa daje p sukladan očekivanom maksimumu 16.500 testova.

**Zaključak §132 — ODBAČENO U TESTIRANOM MODELU:** pod V-TWOLAYER (model kao §131) nijedna od 75 LP slika (bajtovi, mod/rej) nije ključ nijedne stranice LP2; najbolji kandidat (str. 38, `LP slika 54.jpg`) ne prolazi nulu istog ključa (p × N = 1). Snaga: kontrola z 12,0 na kraju najdužeg ključa. Granice: b5 nije uključen; engleski LM (jezici NIJE TESTIRANO); pomak kao skok na uniformnu vrijednost; nema funkcije puta. Napomena: u planu §128 kriterij je trebao predvidjeti nulu istog ključa za neravnomjerne ključeve (LP slike) — za `560.13` (gotovo ravan) zadržava se izvorni plan. Dodatno: ponovni izvod src nakon restarta kontejnera (25. 12.) dao je sve brojke §131 identično.

## 133. E82 `560` — V-TWOLAYER × `560.13` (mod/rej; plan §128, točka 3) — rezultat skena i plan dodatne provjere

Log `c36_e82.log` (26.–29. 12., ≈ 48 h + restart kontejnera 27. 12.; kontrolne točke `e82_560`, `e82_val5/6`, `e82_nula560`).
- **Kontrole** (ključ mod, L = 118.818.811; LP1 262 rune; 12 nula na 2·10⁶ + max-stabilnost): na samom kraju ključa (pomak 118.818.541) **z 18,7, p 2,2·10⁻¹¹**; od pomaka 12821 **z 34,2, p 5·10⁻²⁰** (kriterij p < 10⁻³ ispunjen; nakon restarta kontrola 1 ponovljena do znamenke).
- **Max-stabilnost** (5 stranica, 24 nule na 2·10⁵ i 2·10⁶): predviđeni − izmjereni loc −0,9 / +0,2 / −0,5 / −1,0 / +0,0; p nula pod predviđanjem sredina 0,44, < 0,05: 8,3 % → ekstrapolacija **blago nekonzervativna**.
- **Sken:** 2 ključa × ± × 55 str. = 220 testova; z (nula 24 × 2·10⁶ po stranici + max-stabilnost do L): sredina +0,15, sd 1,22, **max 7,31**, z > 4: 0,91 %; Gumbelov mod šuma ≈ 3,76. Po ključu: mod −1 sredina 0,18 / max 3,62; mod +1 0,14 / 5,50; rej −1 0,11 / 7,31; rej +1 0,16 / 3,68.
- **Tri najbolja** (postupak plana §128: 48 nula na 2·10⁵ na toj stranici + max-stabilnost do L): str. 44 rej −1 (L = 107.677.654) **p 1,14·10⁻³ × 220 = 0,251**; str. 25 mod +1 p 0,121 × 220 = 1; str. 8 rej +1 p 0,0356 × 220 = 1. Po kriteriju §128 (signal tek uz p × N < 0,05) nijedan nije signal.
- **Naknadni opis iz postojećih kontrolnih točaka (izračunat prije pisanja ovog plana, nije novi izvod):** isti kandidat pod nulom 24 × 2·10⁶ (ona koja daje z skena) daje p 4,8·10⁻⁵ × 220 = **0,0105**; str. 25 mod +1 p × 220 = 0,107. Dvije procjene istog p razlikuju se 24× (0,251 naspram 0,0105) — Gumbelova prilagodba iz 24–48 nula ekstrapolirana za faktor 54–540 u L nesigurna je upravo u repu koji odlučuje. Str. 44 nije općenito pomaknuta (ostala tri ključa z 1,59 / 1,28 / 0,64); isti ključ na ostalim stranicama sredina 0,11, sd 1,33, sljedeći str. 25 z 2,13 (rang 1/55 sam po sebi nije dokaz — selekcijski efekt, §132). Ključ rej je za slučajne bajtove ravnomjeran, pa pouka §132 (neravnomjerni ključevi) ovdje ne objašnjava pomak.

### §133 — plan dodatne provjere kandidata str. 44 rej −1 (zapisan i commitan prije mjerenja; E86)
Zbog nesuglasja dviju procjena i blago nekonzervativne ekstrapolacije (isto pravilo kao §134/3: p × N < 0,5 → dodatna provjera):
- **D1:** 200 nula s uniformnim ključem duljine 2·10⁶ na str. 44 (sjemenke 8.330.000 + t) → Gumbel → max-stabilnost do L → p × 220.
- **D2 (odlučujuća):** 24 nule duljine 2·10⁷ na str. 44 (sjemenke 8.340.000 + t) → (a) provjera ekstrapolacije D1 2·10⁶ → 2·10⁷ (predviđeni − izmjereni loc); (b) p iz 2·10⁷ ekstrapoliran do L (faktor 5,4) × 220.
- **D3 (dekodiranje):** položaj maksimuma u ključu (blokovi C jezgre, sužavanje; ocjena mora biti jednaka ocjeni skena) i **put V-TWOLAYER** (nova funkcija `_e78_path`: Viterbi s povratnim pokazivačima, isti model i redoslijed operacija kao `_e78_scan`; validacija: ista ocjena kao sken na istom prozoru i kontrola LP1 na pomaku 12821 ključa mod — ≥ 80 % runa ispravno) → ispis otvorenog teksta kandidata.
- **Odluka:** ODBAČENO U TESTIRANOM MODELU ako D2 p × 220 ≥ 0,05 i tekst D3 nije čitljiv; NEPOTVRĐENO (daljnja provjera) ako D2 p × 220 < 0,05 a tekst nije čitljiv; POTENCIJALNO ZANIMLJIVO ako je tekst čitljiv (bez obzira na p). D1 se izvještava uz D2.
- Izvodi se usporedno s lancem ciklusa 37 (E84 → E85 → b5), koji se time produljuje za ≈ 2–3 h.

### §133 — rezultat dodatne provjere (E86, log `c36_e86.log`; kontrolne točke `e86_d1`, `e86_d2`, `e86_blk`)
- **(0) Put `_e78_path`:** 12 slučajnih ulaza — ocjena puta jednaka `_e78_scan` u svih 12; kontrola LP1 (262 rune, pomak 12821 ključa mod): ocjena puta −857,2 = sken prozora, početak u ključu **točno 12821**, ponovni izračun ocjene iz vraćenog puta −857,151 (= −857,151), ali **ispravnih runa 72,9 %** — ispod kriterija ≥ 80 % iz plana. Uzrok nije povratno praćenje nego dvoznačnost modela: pomak s pogođen na 73,3 % runa, a gdje je pogođen, runa je ispravna u 99,0 %; skokova pomaka pravih 49 / na putu 50, preskoka ključa 9 / 9. Tekst kontrole je čitljiv u dugim odsječcima („…THEMAGAINTHISISTHEDECEPTIANMOSTTHNGSAREN…”, s pogrešnim odsječcima ~5 runa gdje je pomak promašen). Odstupanje od kriterija bilježi se; za ocjenu čitljivosti put je upotrebljiv.
- **D1** (200 nula na 2·10⁶, str. 44): loc −1015,18, β 2,817; kandidat (−983,66) z 5,17, **p 7,4·10⁻⁴ × 220 = 0,163**; empirijski 0/200 nula ≥ kandidata (na 2·10⁶, bez ekstrapolacije; najbolja nula −998,30).
- **D2 (odlučujuća)** (24 nule na 2·10⁷): loc −1007,06, β 3,522; predviđeni iz D1 − izmjereni loc **−1,64** (ekstrapolacija opet nekonzervativna, kao validacija §133); p nula D2 pod predviđanjem D1 sredina 0,34; kandidat z 3,42, **p 6,98·10⁻³ × 220 = 1**.
- **D3:** najbolji blok (2¹⁶ pomaka) od 851.968 i podblok od 863.232 daju točno ocjenu skena (−983,66); put: početak u ključu 864.228, kraj 864.513, 12 preskoka, 69 skokova pomaka (očekivano ≈ 0,186 × 273 ≈ 51), ocjena/runa −3,60 (n = 273). Otvoreni tekst: `NDWORDEACHSTONEWCWISSHEALETIRWASTDIDICTOLEATTHEYSAWHYISSUREXCELEFELTTHATTEMADASATCHEMUSLYTOCCWHESGAMBITSWHOWFIGUREGIANTYFONLYFROMANARRANDTHEMSELFWINDIUINETHATRIGHTWASUDDENEMIGHTURBACCOFLOWTOCOLLOFROMSOMESLARSNOJOCURYWITCEROATHEUOTRINLIEURGOHESAMILNGLIGINWOULDCONTYTHESOFHEUNDARTICW` — niz kratkih engleskih fragmenata bez rečenice, bez smisla.
- **Usporedba (opisno, nije test):** isti postupak na dvije najbolje nule D1 daje istu vrstu teksta (ocjena/runa −3,66 i −3,67, 74 i 71 skok pomaka; npr. `…OFTHEMNECALLTHENCAMPDOLSOTREATERSNEARALANCSHECNEEDGEWITHITTHEBUSINE…`). Model V-TWOLAYER sa slobodnim pomakom (≈ 70 skokova na 273 rune) iz šuma slaže engleske fragmente; čitljivost kandidata nije bolja od nule.

**Zaključak §133 — ODBAČENO U TESTIRANOM MODELU:** pod V-TWOLAYER (A = strict(P, K, 29), pomak skače s p 0,186; ključ ispočetka na stranici, bilo koji pomak, ±; engleski LM) `560.13` (mod i rej, 1,19·10⁸ / 1,08·10⁸ simbola) nije ključ nijedne stranice LP2. Najbolji kandidat (str. 44, rej, −1) pod odlučujućom nulom 2·10⁷ ima p × 220 = 1, a tekst puta nije čitljiv (kao nula). Snaga: kontrole z 18,7 (kraj ključa) i 34,2. Granice: **samo engleski otvoreni tekst** (E84, §135: engleski LM V-TWOLAYER ne pokriva nijedan drugi od 28 jezika); b5 se skenira u ciklusu 37 (§134/3); pomak kao skok na uniformnu vrijednost; preskok uz isti pomak (aproksimacija). Pouka: max-stabilna ekstrapolacija za V-TWOLAYER s faktorom > 50 u L podcjenjuje rep (−0,9 … −1,6 u loc) — za kandidate iz ključeva od 10⁸ treba nula na ≥ 2·10⁷ (unijeto kao pravilo za §134/3: kandidat s p × N < 0,5 → nula 2·10⁷, a ne 2·10⁶).

# CIKLUS 37 — jezici za V-TWOLAYER, V-TWOLAYER × lokalno ravni tokovi i `560.13` b5 (korisnik 28. 12.: „pripremi da nešto izvrti 3 dana nakon ovog”)

## 134. Plan (zapisan i commitan prije mjerenja; objavljen u javnom repozitoriju prije izvoda)

Pokreće se automatski čim završi E82 `560` (§133), redom, C jezgra, 4 radnika, kontrolne točke (procjena ukupno ≈ 3–3,5 dana):
1. **E84 — snaga V-TWOLAYER za druge jezike** (≈ 1 h). Opća deklaracija na 29 jezika (kao E70/E71), V-TWOLAYER kao E78, ključ 10⁵, 3 kontrole (2 u sredini, 1 na kraju), n = 120 / 262, z iz 8 nula; LM engleski (onaj kojim su rađeni svi V-TWOLAYER skenovi E79–E82) i višejezični (leave-one-out). Kriterij pokrivenosti (kao §123): na 262 rune najslabija z ≥ 8 i sredina ≥ 12. Rezultat određuje za koje jezike vrijede negativi §129, §131–§133. **Napomena o redoslijedu:** prije pisanja plana pokrenut je probni posao za dva jezika (provjera koda): engleski, engleski LM, 262 rune z 72,2 / 18,9 / 33,9; latinski, engleski LM, 262 rune z 0,6 / 0,8 / −0,4; višejezični LM 21,4 / 4,7 / 8,5. Ako se to potvrdi, V-TWOLAYER negativi dosad vrijede praktički samo za engleski (i srodne jezike) — to je onda prijedlog za ponovne skenove s višejezičnim LM-om u ciklusu 38 (nova nula), ne dio ovog plana.
2. **E85 — V-TWOLAYER × lokalno ravni tokovi E50(3)** (≈ 30–34 h): 183 toka (pikseli 21, bajtovi artefakata b5 71, datoteke 91; ≈ 115,6 M simbola) — 328 tokova iz §84/§125 bez 145 tokova bajtova LP slika mod/rej, koji su već skenirani u E82 lp (§132). ± × 55 cijelih stranica = 20.130 testova; ključ ispočetka na svakoj stranici, bilo koji pomak; engleski LM. Nula za z: mreža `e81_nula`. Kontrole: LP1 tekst (262 rune) šifriran stvarnim nestacionarnim tokom (u lokalno ravnom prozoru i na samom kraju toka); kriterij z ≥ 10. Kandidati: pet najboljih → **nula istog ključa** (pouka §132: slučajni šifrati duljine stranice s pravilom protiv dvojki; 200 za L ≤ 2·10⁶, inače 48), Gumbelov p × N, rang istog ključa na 55 stranica. Odluka: negativ ako je max z ≈ ili ispod Gumbelova moda šuma ili, ako je raspodjela z pomaknuta (neravnomjerni ključevi), ako nijedan od pet kandidata nema p × N < 0,05 pod nulom istog ključa; kandidat ispod 0,05 dobiva dodatnu provjeru prije bilo kakvog zaključka.
3. **E82 × `560.13` b5** (`E82_SET=560 E82_MP=b5`, ≈ 45–48 h): ključ 172,3 M simbola (b5 je za slučajne bajtove ravnomjeran), ± × 55 = 110 testova. Kontrole kao §128 (kraj ključa i pomak 12821; kriterij p < 10⁻³); nula i provjera max-stabilnosti iz §133 (iste kontrolne točke `e82_val5/6`, `e82_nula560`); kandidati kao §128 (48 nula na 2·10⁵ + max-stabilnost do L, p × N). Odluka kao §128; zbog blago nekonzervativne ekstrapolacije (§133) kandidat s p × N < 0,5 dobiva dodatnu provjeru (nula na 2·10⁶ na toj stranici).
- Ograničenja zajednička svima: engleski LM u skenovima (jezici po E84); pomak kao skok na uniformnu vrijednost; preskok ključa uz isti pomak (aproksimacija); nema funkcije puta (tekst se ne ispisuje).

## 135. E84 — snaga V-TWOLAYER za 29 jezika (plan §134/1) — rezultat

Log `c37.log` (29. 12., 4979 s, 4 radnika). Opća deklaracija (UDHR) na 29 jezika, V-TWOLAYER kao E78, ključ 10⁵, 3 kontrole (2 u sredini, 1 na kraju ključa), n = 120 / 262, z iz 8 nula; kriterij „pokriven” (kao §123): na 262 rune najslabija z ≥ 8 i sredina ≥ 12.
- **LM engleski** (onaj kojim su rađeni svi V-TWOLAYER skenovi E79–E82): pokriven **samo engleski** (120 runa: najslabija 14,9 / sredina 27,9; 262: 18,9 / 41,7). Svih ostalih 28 jezika: na 262 rune najslabija z između −1,7 i 1,6, sredina između −1,4 i 6,5 (najviše francuski 6,5, nizozemski 4,2, švedski 3,9); latinski −0,2 / −0,0. Pokriveno 1/29 i na 120 i na 262 rune.
- **LM višejezični** (leave-one-out po obitelji): na 262 rune pokriveni španjolski (23,7 / 32,3), talijanski (26,7 / 27,9), portugalski (15,8 / 20,0), nizozemski (8,2 / 16,9), švedski (8,7 / 26,3), turski (8,5 / 15,5), hrvatski (8,8 / 13,0), svahili (10,3 / 20,9) i indonezijski (15,4 / 20,5) — **9/29 na 262 rune, 5/29 na 120**; **latinski nije** (3,7 / 5,0), engleski bez sebe u LM-u nije (2,5 / 14,6).
- Napomena: probni posao prije plana (§134/1) dao je za latinski s engleskim LM-om 1,6 / 1,6 / 0,6 (120) — drugačije sjemenke položaja nego u punom izvodu (−1,3 / −0,5 / −0,6); zaključak isti.

**Zaključak §135 — POTVRĐENO (snaga instrumenta):** V-TWOLAYER s engleskim LM-om je **slijep za sve testirane jezike osim engleskog** (z ≈ 0 na 262 rune). Za razliku od KEYSKIP/E51 (§110: 29/29 na 262 rune) i V-BACK (§113), gdje engleski kvadrigram pokriva i druge jezike, ovdje sloboda pomaka (≈ 50 skokova na 262 rune) dopušta dekoderu da iz bilo kojeg teksta složi engleske fragmente, pa pravi neengleski otvoreni tekst ne nadvisuje šum. **Posljedica:** negativi V-TWOLAYER (§129 E79/E81, §131, §132, §133, i E85/b5 iz §134) vrijede **samo za engleski otvoreni tekst**; za ostale jezike NIJE TESTIRANO. Višejezični LM pokriva dio jezika, ali ne latinski ni engleski → nije zamjena. Prijedlog (ciklus 38): instrument po jeziku/obitelji (LM tog jezika ili obitelji, vlastita nula) ili LM s modelom pomaka koji kažnjava preklapanje fragmenata; najprije snaga na UDHR, tek onda ponovni skenovi.

## 136. Plan: pokrivenost jezika u stvarnoj skali skena `560.13` (E87; Dukotahov prijedlog u issueu #62, 24. 12.; zapisan i commitan prije mjerenja; objavljen u javnom repozitoriju prije izvoda)

**Pitanje.** Mjere snage E70/E71/E72 (§110, §113, §116) rađene su s ključem od 10⁵ simbola i z iz 8 nula. Pravi skenovi `560.13` idu kroz 1,19·10⁸ pomaka i 220–330 testova, pa je prag za „vidljivo” viši (Dukotah: ≈ 12 za `560.13`). Pokrivaju li negativi §87 (KEYSKIP, model S), §120 (V-BACK) i §117 (V-SILENT, 120 runa, višejezični LM) otvoreni tekst na 29 jezika **u toj skali**, i za kraće stranice (26/55 stranica ima < 262 rune, 3 < 120; duljine 66–277, medijan 263)?

**Instrument (`e87 --full`).** UDHR tekst na 29 jezika (latinica, pretvorba E68), slučajan odsječak, šifriran **pravim ključem `560.13`** (mod; za V-SILENT m36) istim mehanizmom kao sken:
- KEYSKIP (E51, engleski LM; n = 120 / 160 / 200 / 262), V-BACK (E65, engleski LM; isti n), V-SILENT (E62, višejezični LM **bez testiranog jezika** (obitelj), kao E72; n = 120).
- 2 kontrole po ćeliji: slučajan pomak u [10⁶, L − 10⁶] i **na samom kraju ključa**.
- Ocjena: sken prozora ±3000 oko posađenog mjesta (≤ maksimum cijelog ključa → konzervativno). Nula: 24 slučajna ključa na istom šifratu (L0 = 2·10⁶ KEYSKIP/V-BACK, 2·10⁵ V-SILENT, kao u skenovima), Gumbel + max-stabilnost do **L × N** (N = 330 / 330 / 220 testova skena) → p kontrole uz family-wise korekciju.
- Ukupno 29 × (4 + 4) × 2 + 29 × 2 = 522 kontrole.

**Kriterij.** Jezik je pokriven na duljini n ako **obje** kontrole imaju p × N < 0,05 (pravi ključ bi u stvarnom skenu bio značajan). Rezultat je tablica pokrivenosti (POTVRĐENO za pokrivene ćelije); za nepokrivene ćelije negativ §87/§120/§117 se sužava (NIJE TESTIRANO za taj jezik i duljinu). Ovo nije novi sken LP2.

**Granice.** Samo `560.13` (najveći ključ; za obitelji tokova L × N je istog reda, 10¹⁰, ali nije posebno mjereno); 2 kontrole po ćeliji; max-stabilnost validirana za KEYSKIP (§87), V-BACK (§120) i V-SILENT od 2·10⁵ (§96/§117); V-DELETE i V-TWOLAYER nisu uključeni (njihov opseg je već sužen: engleski/francuski, odnosno samo engleski, §113/§135).

**Izvođenje.** Uz E85 (niži prioritet), kontrolna točka `e87`; mala zadana varijanta (`e87`: eng, lat, deu × n 120/262) kao provjera koda.

## 137. E85 — V-TWOLAYER × 183 lokalno ravna toka (plan §134/2) — rezultat

Log `c37.log` (29. 12. 02:51 → 30. 12. 20:35 UTC, 150.292 s, C jezgra, 4 radnika, kontrolna točka `e85`, 4026/4026 poslova). 183 toka (pikseli 21, bajtovi artefakata b5 71, datoteke 91; 115,6 M simbola) × ± × 55 cijelih stranica = **20.130 testova**, engleski LM.
- **Kontrole** (LP1, 262 rune, šifriran stvarnim tokom „slika 06 R LSB b5”, 499.581 simb.): lokalno ravni prozor (pomak 436.514) z **51,6**; kraj toka (pomak 499.310, razmak do kraja 5) z **37,5** — kriterij z ≥ 10 ispunjen.
- **Sken:** z sredina −0,07, sd 1,12, **max 6,94**; z > 4: 0,482 %; Gumbelov mod šuma ≈ **7,28** → max ispod moda.
- **Pet najboljih → nula istog ključa** (200 slučajnih šifrata duljine stranice s pravilom protiv dvojki; svi L ≤ 2·10⁶):

| kandidat | z skena | z pod nulom istog ključa | empirijski | Gumbel p × 20.130 | isti ključ na 55 str. (sredina / sd, rang) |
|---|---|---|---|---|---|
| str. 38 slika 15 R LSB b5 −1 | 6,94 | 3,58 | 1/200 | 1 | −0,04 / 1,44, 1/55 |
| str. 1 LP slika 16.jpg b5 +1 | 6,76 | 4,33 | 0/200 | 1 | −0,01 / 1,50, 1/55 |
| str. 46 Onion-0.jpg mod +1 | 6,75 | 5,87 | 0/200 | 1 | −0,16 / 1,38, 1/55 |
| str. 38 slika 16 R LSB b5 −1 | 6,72 | 3,96 | 0/200 | 1 | +0,09 / 1,42, 1/55 |
| str. 46 LP slika 54.jpg b5 −1 | 6,64 | 7,01 | 0/200 | 1 (p 1,1·10⁻⁴) | +0,10 / 1,42, 1/55 |

(Rang 1/55 je očekivan: kandidat je po definiciji najbolja stranica toga ključa; sd ≈ 1,4 ključa na 55 stranica pokazuje da je raspodjela za te neravnomjerne ključeve šira od uniformne nule — zato odluka po nuli istog ključa, pouka §132.)

**Zaključak §137 — ODBAČENO U TESTIRANOM MODELU:** V-TWOLAYER (A = strict(P, K, 29), C = A + s, skok pomaka p ≈ 0,186 na uniformnu vrijednost; ključ ispočetka na svakoj cijeloj stranici, bilo koji pomak u toku) s ključem iz bilo kojeg od 183 lokalno ravna toka (pikseli, bajtovi artefakata b5, datoteke) — **samo za engleski otvoreni tekst** (§135). Oba kriterija odluke (§134/2) daju negativ: max 6,94 < mod 7,28, i nijedan od pet kandidata nema p × N < 0,05. Granice: kao §134 (engleski LM, aproksimacija preskoka ključa, nema funkcije puta u skenu); kratke stranice (< 262 rune) nisu posebno kalibrirane za ovaj instrument (§126: na 120 runa jedna kontrola z 1,7).

## 138. E87 — pokrivenost jezika u stvarnoj skali skena `560.13` (plan §136) — rezultat

Log `c37_e87.log` (30. 12. 20:36 → 23:58 UTC, 12.091 s, 4 radnika, uz E82 b5; kontrolna točka `e87`, 522/522). **Napomena o redoslijedu:** mala zadana varijanta (`e87`, eng/lat/deu, 30 kontrola, kontrolna točka `e87_mali`) pokrenuta je ≈ 2 min prije commita plana (privatni a14464c 18:06:16, javni a93e71d 18:07:02); njezin izlaz nije viđen prije commita i služila je kao provjera koda — mjerenje je puni izvod (`e87 --full`), pokrenut automatski nakon E85.

Kriterij (§136): jezik pokriven na duljini n ako **obje** kontrole (slučajni pomak, kraj ključa) imaju p × N < 0,05 (N = 330 / 330 / 220; p iz 24 nule + max-stabilnost do L × N). z = (v − sredina Gumbela za L × N) / sd.

| instrument | n = 120 | n = 160 | n = 200 | n = 262 |
|---|---|---|---|---|
| KEYSKIP (E51, engleski LM) | **28/29** (nije: cym) | **29/29** | **29/29** | **29/29** |
| V-BACK (E65, engleski LM) | **28/29** (nije: cym) | **28/29** (nije: hun*) | **29/29** | **29/29** |
| V-SILENT (E62, višejezični LM bez obitelji) | **26/29** (nisu: hun, pol, cym) | — | — | — |

Najslabija kontrola (min z svih 58 po ćeliji; medijan): KEYSKIP 1,6 / 15,7 (120), 2,6 / 21,1 (160), 5,3 / 27,8 (200), **11,6 / 36,4 (262)**; V-BACK −5,5 / 14,6 (120), −0,8 / 22,4 (160), 3,4 / 30,8 (200), **17,1 / 36,8 (262)**; V-SILENT −6,6 / 12,9 (120). Najslabiji jezik posvuda je velški (cym; KEYSKIP 262: z 12,4 / 11,6, p × N 2·10⁻⁷). Latinski: KEYSKIP 120 z 17,7 / 20,3, 262 z 60,5 / 32,6; V-BACK 120 16,3 / 26,8, 262 31,9 / 37,4; V-SILENT 17,0 / 6,9 (p × N 8·10⁻⁵). Razmak kontrole na kraju do kraja ključa: ≤ 7 simbola (KEYSKIP, V-BACK), ≤ 19 (V-SILENT).

**Dodatna provjera (post hoc, nije dio plana; skripta `arhiva/radni_skripti/diag87.py` (+ `diag87_fn.py`; u privatnoj kopiji `arhiva/agenti_c37/`), ista sjemenka = isti odsječak teksta, kontrola pomaknuta D simbola od kraja ključa):**
- \* V-BACK hun 160, kraj ključa: D = 0 z −0,8 (izvod), D = 1, 3, 6, 12, 25, 50, 500: z 36,6 / 34,7 / 22,9 / 16,2 / 33,3 / 16,2 / 26,4 → **izoliran promašaj** točno na zadnjem mogućem pomaku (s D = 3 razmak do kraja je također 1, pa nije čisto rubno pravilo; uzrok nije utvrđen). Ostaje nepokriveno po planu.
- V-SILENT hun / pol 120, kraj ključa: D = 0 z 0,7 / −0,2; D = 1–50 z između −3,3 i 6,3; D = 500 z 8,6 / 7,8; kontrola na slučajnom pomaku 14,9 / 5,4 → snaga za ta dva jezika je **granična i jako ovisi o odsječku/šifratu**, nije rubni efekt.
- KEYSKIP pol 120, kraj ključa (prošao, p × N 0,015): D = 500 z 7,3 (izvod z 2,8).

**Zaključak §138 — POTVRĐENO (snaga instrumenata u stvarnoj skali skena):** negativi KEYSKIP × `560.13` (§87, model S po stranicama) i V-BACK × `560.13` (§120) vrijede za otvoreni tekst na **svih 29 testiranih jezika** (uključujući latinski) za stranice od ≥ 200 runa (46/55 stranica: 29 s ≥ 262, 17 s 200–261), a na 120–199 runa (6 stranica: 121, 131, 137, 159, 179, 196) za sve osim velškog (i za V-BACK na 160 runa mađarskog). V-SILENT × `560.13` (§117, 120 runa, višejezični LM) vrijedi za 26/29 jezika; za mađarski, poljski i velški **NIJE TESTIRANO** (snaga nedovoljna). Tri stranice kraće od 120 runa (66, 76, 92) nisu obuhvaćene ovim mjerenjem (za KEYSKIP vrijedi §70: kontrola z ≥ 17 na 66 runa, engleski, ključ 10⁵). Granice: kao §136 (samo `560.13`; 2 kontrole po ćeliji, pa pojedina ćelija ima nesigurnost — vidi raspon z u dodatnoj provjeri; UDHR kao uzorak jezika; pretvorba latinice u rune E68; V-DELETE i V-TWOLAYER nisu uključeni — njihov opseg ostaje engleski/francuski odnosno engleski, §113/§135).

**Napomena (31. 12.):** korisnik je objavio komentar u Dukotah/cicada3301#62 (nacrt `arhiva/agenti_c37/odgovor_issue62_c37.md`: neupisani redci V-DELETE/V-SILENT/V-BACK/V-TWOLAYER/KEYSKIP obitelji, E87, povijest planova, zahtjev za C26 i Armada rundu 55, naša pravila). Kontejner se 31. 12. ≈ 00:19 UTC ponovno pokrenuo; E82 `560` b5 ponovno pokrenut (kontrole nisu u kontrolnoj točki → ponavljaju se, ≈ +5 h).

## 139. Plan: Dukotahova Runda 55 (C31) — „19 % curenja” kao otisak postupka (E88) i provjera hasha s AN END (E89) (zapisan i commitan prije mjerenja; objavljen u javnom repozitoriju prije izvoda)

**Polazište (izmjereno sada, `PYTHONPATH=. python3`, segmenti 0–54):** LP2 ima D = 86 dvojki na 12.901 susjednih parova unutar stranica, od toga **23 preko granice riječi** (isto kao Dukotahov R48: 23/86); λ = D / (12.955/29) = **0,1925** (Dukotah: 0,193); profil razlika (c[i+1] − c[i]) mod 29, d = 1–28: χ² **42,06** / 27 st. sl. (naš Δ χ², §3; Dukotah 41,4 — drugačije brojanje parova), d = 9 najviše (510), d = 17 najmanje (401). Naš collision-retry (q ≈ 0,8075, §14/§33) je **jednoparametarski** opis istog curenja (1 − q ≈ 0,19); Runda 55 pita postoji li postupak koji ga daje **bez ijednog podešenog parametra**.

**E88 — pitanje.** Koji dvostupanjski postupci (provjera u jednom prikazu, izlaz u drugom) daju LP2 otisak (D, unigram χ², profil razlika) s nula podešenih parametara?

**Instrument (`e88`; reimplementacija opisa Runde 55, ne Dukotahov kod).** Ograničena mreža postupaka; ključ i.i.d. uniforman u prostoru prvog stupnja V:
- V ∈ {26, 29, 32, 36, 58, 64, 100, 128, 232, 256};
- redukcija u 29: {mod 29; odbacivanje (v ≥ 29·⌊V/29⌋ → novi v); „tihi” simboli (v ≥ 29 → bez izlaza, ključ napreduje, kao V-SILENT)};
- provjera sudara (s prethodnim korakom iste stranice): {izlazna runa c (strogo); zbroj prije redukcije (p + v) mod V; vrijednost ključa v (ključ bez ponavljanja); prost broj runa prime(c) mod 29; prvo latinično slovo transliteracije runa};
- radnja pri sudaru: {jedno novo izvlačenje (troši ključ, može ponovno sudariti); izvlačiti dok nema sudara};
- reset filtra na početku riječi: {ne; da (M3L, granice riječi iz LP2)}.
Ukupno ≤ 10 × 3 × 5 × 2 × 2 = 600 kombinacija (nedefinirane i duplikati se izbacuju i navode). Otvoreni tekst: engleski UDHR i LP1 otvoreni tekst (naša pretvorba u rune, E68), slučajni prozori; geometrija = stvarne duljine 55 stranica i granice riječi LP2. Po postupku 200 simulacija.

**Kriteriji (prije mjerenja).** Postupak „reproducira otisak” ako vrijedi sve troje: (K1) empirijski dvostrani p za D = 86 ≥ 0,05; (K2) P(sim unigram χ² ≥ 26,4) ≥ 0,05 i P(≤ 26,4) ≥ 0,05; (K3) profil: χ² LP2 profila prema očekivanom profilu postupka (iz simulacija) ima Monte-Carlo p ≥ 0,05. Izvještava se broj postupaka koji prolaze i λ svakog. Ako **nijedan** postupak bez parametra nije unutar faktora 2 od λ (0,097–0,385): negativ, s popisom mreže (Q5 Runde 55: ne dodajemo parametre). Prolaz = POTENCIJALNO ZANIMLJIVO (otisak je kompatibilan, ne dokaz postupka); ako prolazi mnogo postupaka, otisak ih ne razlikuje (navodi se).
**Pozitivna kontrola:** jedan postupak iz mreže generira lažni LP2 iste geometrije; enumerator ga mora propustiti po K1–K3 i rangirati među prvih 5 po zajedničkoj log-vjerodostojnosti (D Poisson + profil multinomni); jedan nekompatibilan postupak (strogo, λ = 0) mora pasti. **Crveni tim (R1):** D i profil i bez 23 dvojke preko granica riječi (63 dvojke).

**E89 — hash s AN END (istraživački, niska apriorna vjerojatnost).** Dukotah je hashirao svoj korpus (2.574 + 132 testa, nula) i zajednica pokušava hashcatom bez pogotka; mi provjeravamo **naš** korpus (`podaci/`: sve datoteke Cicadinih artefakata, LP slike, `560.13`) i tekstne prikaze (LP1/LP2 rune po stranicama i ukupno, riješeni otvoreni tekst u nekoliko normalizacija) algoritmima SHA-512, SHA3-512, BLAKE2b-512 (iz `hashlib`; BLAKE-512 i Whirlpool nisu dostupni → NIJE TESTIRANO). Pogodak = točna jednakost 512 bita (lažni pogodak praktično nemoguć). Uz to: 512 bita **nije** BTC ni ETH adresa (160 bita); kao dvije polovice od 256 bita mogli bi biti privatni ključevi — izvode se samo pripadne javne adrese (BTC P2PKH sažeta/nesažeta, ETH) i navode; provjera stanja na lancu traži mrežni pristup koji sesija nema (NIJE TESTIRANO u ovoj sesiji).

**Izvođenje.** Uz E82 `560` b5 (koji ostaje glavni posao), 1 radnik, `nice`; E88 procjena ≤ 1 h, E89 ≤ 30 min.

## 140. E88 (Runda 55) i E89 (hash s AN END) — rezultat (plan §139)

**E88** — log `arhiva/radni_skripti/c37_e88.log` (31. 12., 311 s, 1 proces, `nice`, uz E82 b5). Mreža 320 postupaka (izbačena 4: odbacivanje za V = 26, 29, 58, 232 nedefinirano ili jednako mod), R = 200 simulacija na stvarnoj geometriji LP2 (55 stranica, granice riječi), otvoreni tekst UDHR eng + LP1 (10.252 rune).
- LP2: D 86, **unutar riječi 63** (23 preko granice), unigram χ² 26,4, profil χ² 42,06.
- Unutar faktora 2 od λ = 0,1925: **106 postupaka** — 96 iz obitelji „reset filtra na početku riječi” (M3L; λ 0,218–0,268) i 10 bez reseta (provjera na zbroju prije redukcije; λ 0,274–0,377).
  - Bez reseta: **K1 (D) ne prolazi nijedan** (svi p = 0,005, najmanje moguće uz R = 200; D previsok).
  - S resetom: K1 prolazi 48/96, ali **K1w (dvojke unutar riječi) ne prolazi nijedan** (p = 0,005: postupak stavlja sve dvojke na tiskane početke riječi, LP2 ih ima 63 unutar riječi).
  - K1–K3 (kriterij plana) formalno prolaze 2 postupka (V 32 odb i V 100 mod, provjera izlazne rune, „dok”, reset) — oba iz M3L obitelji, oba s K3 p = 0,050 točno na pragu (profil LP2 naspram ravnog ima p ≈ 0,04 za sve postupke s ravnim profilom), i oba padaju na K1w.
- **Pozitivna kontrola (plan: vlastiti postupak prolazi K1–K3 i rang ≤ 5) — NIJE PROŠLA u zadanom obliku:** lažni LP2 iz (64, mod, izlaz, dok, reset), D 101: vlastiti postupak K1 0,740, K3 0,940, ali K2 „ne” (dvostrani interval 5–95 % odbacuje ≈ 10 % pravih postupaka) i rang po logL 17/320 (≈ 60 statistički istovrijednih postupaka M3L obitelji → rang nije identificirajući); prolazi ukupno 11 postupaka. Druga kontrola izvedena je drugačije od plana (lažni LP2 iz strogog postupka: vlastiti postupak prolazi, rang 6/320, prolazi 17); planirani uvjet „strogi postupak (λ = 0) pada na pravom LP2” ispunjen je u glavnom izvodu (D = 0 ≠ 86, K1 p minimalan). **Odstupanje i pouka:** K2 i rang nisu prikladni kriteriji (K2 prestrog, rang ne razlikuje istovrijedne postupke); zaključak se zato oslanja samo na K1 i K1w, koje kontrola potvrđuje (pravi postupak K1 p 0,74).

**Zaključak §140/E88 — ODBAČENO U TESTIRANOM MODELU:** u mreži od 320 dvostupanjskih postupaka bez podešenog parametra (i.i.d. uniforman ključ u V ∈ {26 … 256}; redukcija mod/odbacivanje; provjera na izlaznoj runi, zbroju prije redukcije, ključu, prostom broju mod 29 ili latiničnom slovu; jedno ili ponovljeno izvlačenje; reset na tiskanim početcima riječi da/ne) **nijedan ne reproducira LP2 curenje uz tiskane granice riječi**: bez reseta D je previsok, s resetom nema dvojki unutar riječi. Isto što je Dukotah našao za 17 kodera (R51-T1). Naš collision-retry (q ≈ 0,8075) ostaje jednoparametarski opis. Granice: mreža je konačna (npr. višestupanjske provjere, ključ s pamćenjem, provjera na otvorenom tekstu nisu uključeni); **M3L s tiskanim razmacima koji nisu pravi početci riječi** (Dukotahova hipoteza „shuffle”) — NIJE TESTIRANO; T7 nije mjeren.

**E89** — log `arhiva/radni_skripti/c37_e89.log` (14 s). SHA-512, SHA3-512 i BLAKE2b-512: 902 datoteke lokalnog korpusa (607 MB; `podaci/ext`, `ext3`, `dl560` s `560.13`; tekstne i u „strip” obliku) i 311 tekstnih prikaza (rune i transkripcija po segmentu, latinica, LP2 0–54 i sve, riješeni otvoreni tekst u 9 normalizacija; svaki sa i bez završnog novog retka) — **5.949 testova, 0 pogodaka**. Polovice hasha kao privatni ključevi secp256k1 (izvođenje provjereno na poznatom vektoru ključa 1: 1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH / 1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm / 0x7e5f…5bdf; keccak256('') c5d246…a470): prva polovica → BTC 1Bxk2gam8ZTumSnR9yc5c7aRoT7NyT5iyQ (sažeta), 1N4H7bs2EHW66D5g78HvtZiYbSAJvNvuDC (nesažeta), ETH 0x513e4afa9d44e58ee99aaed5037849618196a255; druga → BTC 16J68uJ6rqNaSzQmVyx2JMmnPjoNYGUxDw, 1PPZSSS7P2kCug7SSSkCZS5pRpdSuMA45E, ETH 0xa3d07de5f303170c590515771d51b905198fcfa9.

**Zaključak §140/E89 — ODBAČENO U TESTIRANOM MODELU:** nijedna datoteka našeg korpusa ni testirani tekstni prikaz LP-a nije predslika hasha pod SHA-512/SHA3-512/BLAKE2b-512 (BLAKE-512, Whirlpool i drugi algoritmi NIJE TESTIRANO; Dukotah 2.706 testova i hashcat zajednice također bez pogotka). Stanje izvedenih adresa na lancu — NIJE TESTIRANO (nema mrežnog pristupa); hipoteza „polovice su privatni ključevi” nema apriornu potporu.

## 141. Plan: Dukotahov C26 — ponovna upotreba ključa („depth”) pod KEYSKIP (E90–E92) (zapisan i commitan prije mjerenja; objavljen u javnom repozitoriju prije izvoda)

**Zadatak (Dukotah CHALLENGES.md §C26, issue #58; samo pročitano, ništa pokrenuto).** `find_depth(C)` za šifrat od 12.956 runa pod KEYSKIP (q = 0,8074) mora naći dijelove šifrirane istim dijelom ključa na proizvoljnom paru pomaka: polovica knjiga ima 1–3 „sadnje” (L = 150–1.000 pozicija ključa kopirano na drugo mjesto); nalaz = sva četiri kraja unutar ±10 runa; cilj: recall ≥ 0,80 za L ≥ 300 uz lažni nalaz ≤ 0,05 na knjigama bez ponavljanja (≤ 10 tvrdnji po knjizi, ≤ 4 h po knjizi). Zbog preskakanja ključa poravnanje nije dijagonala nego hod koji klizne ≈ svakih 18 runa. Njegova kalibracija: statistike samo razlike C[t] − C[s] nose 0,026–0,046 nat/runa (≈ 10× premalo); i uz poznat hod, pretraga 8,4·10⁷ parova daje recall 0,42; strop (poznat hod i mjesto) 1,00.

**Pravila.** Dukotahov ocjenjivač i kod ne pokrećemo; generator knjiga reimplementiramo po njegovu opisu (engleski tekst iz našeg korpusa — UDHR eng, LP1 otvoreni tekst i ostali engleski tekstovi koje imamo; ključ uniforman mod 29; KEYSKIP s q = 0,8074; geometrija sadnji, preslikavanje u koordinate šifrata i pravilo ±10 kao u opisu). Naše knjige nisu identične njegovima (drugi tekst i sjeme) → rezultat je usporediv, ne isti. Predaja: kod i rezultat u javnom repozitoriju (bez PR-a); Dukotah ga može sam ocijeniti.

**Faza 1 — E90: generator, reprodukcija kalibracije, informacija po runi (odluka prije gradnje tražila).**
- V1 (REPRODUCIRANO ili ne): na našim knjigama (≥ 100 knjiga, ≥ 100 sadnji) „strop” (pravi hod i mjesto, jedan test, LLR razlike unigrama) i „pravi hod uz pretragu 8,4·10⁷ parova” (nula maksimuma preko Gumbela/max-stabilnosti) moraju dati recall za L ≥ 300 unutar 95 % CI njegovih 1,00 i 0,42; ako ne — razlika se istražuje prije Faze 2.
- I1: LLR po runi hipoteze „isti ključ” naspram „neovisni ključevi” uz **pravi hod**, za modele: (a) razlika unigrama (kontrola: ≈ 0,03–0,05), (b) zajednički bigramski model dvaju tekstova (forward po p₁, 29 stanja; p₂ = p₁ − (C₁ − C₂)), (c) zajednički trigramski (841 stanje); te isto **uz nepoznat hod** (forward po pomaku hoda ±, kazna klizanja iz stope 0,056).
- Odluka: predviđeni recall na L = 300 iz izmjerene raspodjele LLR-a uz nepoznat hod i kaznu pretrage (Gumbel nule maksimuma preko 8,4·10⁷ parova, family-wise na 10 tvrdnji) ≥ 0,8 za neki model → Faza 2 s tim modelom. Inače: **izmjerena granica** (L potreban za recall 0,8 za svaki model) = rezultat C26, Faza 2 se ne gradi.

**Faza 2 — E91: tražilo (samo ako Faza 1 prođe).** Probir svih pomaka j − i dijagonalnim pojasom s lokalnim zajedničkim modelom (C jezgra; lokalno poravnanje sa zaboravljanjem, kao Smith–Waterman), pa precizni forward na kandidatima i procjena krajeva. Prag se zamrzava na zasebnim razvojnim knjigama bez ponavljanja; mjerenje na novih ≥ 40 knjiga s ponavljanjem (≥ 60 sadnji) i ≥ 40 bez: recall po pojasu (150–300, 300–600, 600–1.000) s Wilsonovim 95 % CI i lažni nalaz. Cilj kao Dukotahov (≥ 0,80 za L ≥ 300, lažni ≤ 0,05). Kontrola V-DELETE (izvještava se, ne boduje).

**Faza 3 — E92: LP2** (naprijed i unatrag; samo uz prolaz Faze 2 ili uz izmjerenu snagu): tvrdnja = „flagged-for-review” (dekodirati oba otvorena teksta zajedničkim putem; čitljivo?); bez tvrdnji = **granica ponovne upotrebe** „nema ponavljanja ključa duljine ≥ L ni na jednom paru pomaka, uz snagu Z”.

**Granice.** Samo KEYSKIP (V-DELETE samo izvještaj); engleski otvoreni tekst; ključ uniforman; naš tekstni korpus manji od njegova. Izvođenje uz E82 b5 (niži prioritet), Faza 1 procjena ≤ 1 dan.

## 142. E90 — C26 Faza 1 (plan §141) — rezultat

Log `arhiva/radni_skripti/c37_e90_full.log` (31. 12., 1.381 s, 2 radnika uz E82 b5; kontrolna točka `e90_full`); mala provjera koda prije toga `c37_e90_mali.log` (20 knjiga, 35 sadnji). **Ispravak tijekom izvođenja:** prvi pokušaj male varijante zapeo je u beskonačnoj petlji pri izboru mjesta nule (nemoguć uvjet razmaka); ispravljeno prije bilo kakvog rezultata, kontrolna točka obrisana. Provjere funkcija: forward zajedničkog n-grama = iscrpni zbroj na 5 parova s prekidima konteksta (bigram −0,664429 = −0,664429; trigram −0,725507 / −0,725508); HMM nepoznatog hoda s r → 0 = bigram na dijagonali (−0,89908 / −0,89908).
- 120 knjiga s ponavljanjem (naša reimplementacija C26: Gutenbergovi engleski tekstovi iz Dukotahove mape podataka, 3,82 M runa; ključ uniforman; KEYSKIP q = 0,8074; dvojki u probnoj knjizi 95), **238 sadnji** (86 / 76 / 76 po pojasu 150–300 / 300–600 / 600–1.000) i 238 nula iste geometrije u knjigama bez ponavljanja. LM: Witten-Bell n-gram iz relikd popisa runskih riječi (odvojen od teksta knjiga).
- **V1 (kalibracija):** strop (pravi hod i mjesto, jedan test, razlika unigrama): L ≥ 300 **151/152 = 0,99** (CI 0,96–1,00) naspram Dukotahovih 1,00 (CI 0,95–1,00) → **REPRODUCIRANO**; po pojasu 0,91 / 0,99 / 1,00 (on 0,93 / 1,00 / 1,00). Pravi hod + pretraga 8,4·10⁷ (prag normalnog repa, z 6,08): L ≥ 300 **45/152 = 0,30** (CI 0,23–0,37) naspram 0,42 (CI 0,32–0,53) → intervali se preklapaju, ali točke su izvan tuđeg CI → **nije reproducirano unutar CI** (vjerojatni uzroci: naš prag je normalni rep s procijenjenom sd nule — nula do z 2,44 nije pokazala teži rep od normalnog —, drugačiji tekst i LM). Razlika ide u smjeru strožeg praga; ne mijenja odluku niže.
- **I1 — informacija po runi (sadnja − nula, nat/runa):** razlika unigrama 0,0459 (Dukotah 0,026–0,046 ✓); zajednički bigram 0,0548; trigram 0,0636; kvadrigram 0,0898 — sve uz **pravi hod**; bigram uz **nepoznat hod** 0,0099 (≈ 5,5× manje od bigrama uz pravi hod: cijena nepoznatog poravnanja).
- **Predviđeni recall uz pretragu 8,4·10⁷ × 8 duljina (L ≥ 300) i potrebna duljina za 0,8:** unigram 0,24 (≈ 1.105 parova); bigram 0,30 (≈ 985); trigram 0,37 (≈ 924); **kvadrigram 0,62 (≈ 675)** — sve uz pravi hod; bigram uz nepoznat hod **0,04 (≈ 3.471 para)**.

**Zaključak §142 — odluka Faze 1: kriterij NIJE ispunjen → Faza 2 (tražilo) se ne gradi; rezultat C26 je izmjerena granica (POTVRĐENO u testiranom modelu):** nijedan zajednički n-gram (red 1–4) ne doseže recall 0,8 za L = 300 ni uz **pravi hod** (najbolji kvadrigram 0,62; potrebno ≈ 675 parova); uz nepoznat hod (bigram) potrebno ≈ 3.500 parova, tj. ponovljeni ključ kraći od ≈ 3.000 runa n-gramskim modelom nije otkriv uz lažni nalaz ≤ 0,05 na pretrazi svih parova. Budući da poznavanje hoda samo dodaje informaciju, pad uz nepoznat hod za kvadrigram nije mjeren (numpy preskup: 81 × 24.389 stanja), ali granica „pravi hod: 0,62 < 0,8” već je dovoljna za odluku. Granice: n-gram do reda 4 (bolji jezični model — riječi, veći kontekst — mogao bi pomaknuti granicu; NIJE TESTIRANO); prag preko normalnog repa (aproksimacija, vidi V1); recall je „detekcija na pravom mjestu i duljini” (krajevi ±10 nisu traženi — optimistično); samo KEYSKIP i engleski. Za LP2 (Faza 3) to znači: odsutnost tvrdnji ne bi bila informativna za L < ≈ 3.000; granica ponovne upotrebe koju možemo izmjeriti je reda „nema ponavljanja ≥ ≈ 3.500 pozicija” (nije pokretano).

## 143. Plan E93 — Dukotahova Runda 57 (C33): riječno indeksirani retci pod izmiješanim razmacima (b′) (napisano prije mjerenja, 31. 12. 2026)

**Pitanje** (Dukotah, `docs/ARMADA-ROADMAP.md` „Round 57”, issue #87; čitano, njegov kod se ne pokreće). Osam redaka njegove knjige s ključem koji se mijenja na **granicama riječi** proglašeno je uvjetnima (round51 `PAPER.md` §3): vrijede ako su tiskani razmaci u redu, a imaju **nultu snagu** ako su duljine riječi unutar rečenice izmiješane (režim b′, dio modela M3L). U R47-L2 njegov dekoder s tiskanim duljinama prepoznaje 0 sadnji pod b′ (G3 0/80 na str. 0, leksički retci 0/18). Runda 57 traži presudu pod b′ s dekoderom koji sam traži raspored riječi. Režime (a) i (b) on je već izmjerio (vrijede) i **ne ponavljaju se**.

**Retci i što ovisi o granicama** (iz `LEDGER.json`, PREREG datoteka round37/38/39/41/47):
| redak | ključ | ovisnost o granici riječi | faza |
|---|---|---|---|
| R37-C1-U2 (b) | pokazivač kroz LP1 tok runa skače za S[k] mod m na početku riječi k (16 rasporeda gematrijskih zbrojeva LP1) | indeks k | 1 |
| R37-C1-U2 (a) | aditivni tok po runama | **ne ovisi** (b′ ga ne dira) | — |
| R37-C1-U3 | unos W[(s + p_k) mod 726] LP1 rječnika, d_k = v mod M; ρ1 p_k = k, ρ2 = početna pozicija riječi, ρ3 = duljina riječi; A1 pomak po riječi, A2 kumulativni, A3 pokazivač u K0 kroz keyskip | k, početak, duljina | 1 |
| R38-C1 WORDNET / FREQRANK, R39-C1 SENSE | isto kao U3 (ρ1) s vrijednostima iz rječnika (WordNet pomak, Norvigov rang, dubina/sličnost) | k | 1 |
| R47-L2 (G3-RERUN, 3 × POWER) | isti prostori pod konvencijama CS/CE za stranice koje počinju usred riječi | k + početak stranice | 1 (i 2 za G3) |
| R38-C2-G3 | d_k iz gematrije **prethodne šifrirane** riječi (cw) ili dekodirane riječi (dw), A1/A2/A3 | sadržaj prethodne riječi | 2 (cw); dw vidi niže |
| R41-C1-R14 | W1–W5: pomak = gematrijski zbroj prethodne šifrirane / otvorene riječi, kumulativni, totient, autokey po runi | sadržaj prethodne riječi | 2 (W1, W3, W4) |
| R44 7-gram | ponovljeni 7-gram DJUBEIAE (str. 27 i 54) s istim uzorkom razmaka 001001 | — | 3 (preformulacija) |

**Instrument E93 (novo, naša reimplementacija): polu-Markovljev dekoder segmentacije („V-SEG”).** Unutar svake tiskane rečenice (granica '.', prijelaz stranice po konvenciji C0/CS/CE) zna se samo **broj riječi n_s**; granice među njima su nepoznate. Dinamičko programiranje po (pozicija kraja riječi r, indeks riječi k [, duljina prethodne riječi za fazu 2]): riječ k na [r − l, r), l = 1…16, dobiva pomak/pokazivač iz retka i boduje se runskim kvadrigramom (kontekst iz povratnog pokazivača, kao E51); A3 s keyskipom boduje se malim Viterbijem po broju ponovljenih izvlačenja unutar riječi (pokazivač se na početku svake riječi postavlja iznova, pa riječi ne dijele stanje). Za A2 i A3 s ρ2/ρ3 (kumulativ ovisi o putu) stanje se proširuje kumulativom mod 29 (A2) odnosno snopom (beam ≤ 400) za pokazivač A3; ako se pokaže preskupim, ta ćelija se prijavljuje kao NIJE TESTIRANO. Dvije varijante dužinskog ograničenja: (S) slobodne duljine 1–16, (M) samo duljine iz tiskanog multiskupa rečenice; varijanta se bira **na sadnjama prije LP2** (veći oporavak; jednako → S, jer S pokriva i režim „digrafni tekst s duljinama u slovima”). Sidra dvojki (pod M3L svaka dvojka je početak riječi) se **ne koriste** (retci nisu specifični za M3L). Ocjena = log-vjerojatnost najboljeg puta po runi; jezik: engleski, kvadrigram treniran **slovno** (M3L: K/Q→C, V→U, Z→S, bez digrafnih runa) i **runski**, uzima se veći.

**Podaci.** LP1 popis riječi (94 rečenice „LP1-0.*”, 726 riječi) i tablice `lp1_meaning_index.json` / `lp1_sense_index.json` iz Dukotahova repozitorija koriste se kao **podaci** (sha256 u logu). Provjera prije svega: 726 riječi; zbroj rečenice EXCEPT WHAT YOU KNOW TO BE TRUE = 1009; pokrivenost tablica 468 / 715 od 726; usporedba LP1 s našim `_pregled_lp1()` (razlike se prijavljuju).

**Faza 0 — vjernost.** Pod režimom (a) (granice poznate) naš dekoder mora pročitati sadnje svakog retka (oporavak ≥ 0,90) → potvrda da je raspored ključa ispravno reimplementiran. Bez toga se redak ne pokreće.

**Kontrole (Q1) pod b′.** Po ćeliji (redak × način × ρ/varijanta) ≥ 20 sadnji: engleski otvoreni tekst (slovni i digrafni) duljine prozora retka (120 / 240 runa ili cijeli tok za R14), šifriran rasporedom retka na **pravim** granicama, a dekoderu dan tiskani raspored s duljinama izmiješanim unutar svake rečenice (broj riječi po rečenici iz sadnje). Sadnja je prepoznata ako (i) oporavak runa ≥ 0,80 pri pravim parametrima i (ii) skor pri pravim parametrima prelazi prag p × N_retka < 0,01 iz nule. Odluka po ćeliji: udio prepoznatih ≥ 0,80 → pokreće se na LP2; < 0,60 → „nije presudivo pri izmjerenoj snazi” (Dukotahov Q5); 0,60–0,80 → ne pokreće se, prijavljuje se kao ispod Q1.

**Nula.** Po (redak, način, glava stranice): ≥ 200 slučajnih rasporeda (permutirana tablica vrijednosti / slučajni S iste razdiobe) na **stvarnom** LP2 prozoru, isti dekoder → Gumbelova prilagodba skora jednog dekodiranja → p po dekodiranju; korekcija Bonferroni po retku i po ukupnom broju dekodiranja u Rundi 57. Kandidat: p × N_uk < 0,01 **i** čitljiv put (LM po runi naspram nule istog postupka); inače ODBAČENO U TESTIRANOM MODELU za b′, s opsegom točno kao u retku.

**Faza 1:** retci koji ovise samo o k, početku i duljini riječi (U2b, U3, WORDNET, FREQRANK, SENSE, R47-L2 konvencije). **Faza 2:** retci po sadržaju prethodne šifrirane riječi (G3 cw, R14 W1/W3/W4). Varijante koje ovise o **otvorenom** tekstu prethodne riječi (G3 dw, R14 W2) pokušavaju se samo ako proširenje stanja (pomak prethodne riječi mod 29) stane u ≤ 2 h; inače NIJE TESTIRANO. R14 W5 (autokey po runi) i U2 (a) ne ovise o granicama → nepromijenjeni, uz obrazloženje. **Faza 3 (R44 7-gram, preformulacija):** simulacijom miješanja duljina unutar dviju rečenica izmjeriti P(isti uzorak razmaka 001001 na oba mjesta | b′) i prijaviti omjer vjerodostojnosti u odnosu na čitanje „isti otvoreni tekst, razmaci u redu” (jedno opažanje, slab dokaz, uvjetovano tim čitanjem).

**Granice (unaprijed).** Engleski (slovni i digrafni) kao jedini registar (Dukotahov panel-R51-14 ima 14 registara); prostor ključeva točno onaj iz redaka (ništa šire); kvadrigram s kontekstom iz povratnog pokazivača (aproksimacija Viterbija); sidra dvojki nekorištena. Izvođenje uz E82 b5 (2 radnika, nice). Naredba `e93` (zadano: Faza 0 + kontrole na malom broju sadnji; `--full`: sve).

**Dodatak §143 (31. 12., prije punog izvoda; nađeno u Fazi 0 i u maloj provjeri tijeka, `arhiva/radni_skripti/c37_e93_mali.log`).**
1. **Prijelazi keyskip DP-a uopćeni:** svaki ključ lanca ponavljanja ima svoj indeks riječi (neopadajuće, korak ≤ adv, jer neiskorišteni ključ kod keyskip2 može nositi cijelu kratku riječ; `_e93_combos`: 29 prijelaza za ks1, 49 za ks2). Prvotna inačica (granica samo na početku lanca) davala je u režimu (a) oporavak do 0,20 za ks2; nakon ispravka Faza 0 (a) 134 sadnje, min 0,988. C jezgra `_e93_ks` = numpy `_e93_dp` (isti skor i put, provjereno).
2. **Nula:** Gumbel prilagođen pojedinačnim dekodiranjima je neupotrebljiv (na sadnji WORDNET A1: prag p = 0,01 pri N = 6·10⁴ = −0,47 nat/runa, iznad svakog engleskog teksta; izmjereno na 20.000 nul-dekodiranja). Zato **Gumbel iz blok-maksimuma (m = 20) i max-stabilnost do N** (kao §87): 4.000 nul-dekodiranja = 200 blok-maksimuma po (skupina, jedinica); provjera na istoj sadnji: predviđena lokacija maksimuma od 1.000 −4,13 naspram izmjerenih −3,97 … −4,31 (konzervativno).
3. **Prag za kontrole = pravilo odluke na LP2:** sadnja je prepoznata ako bi bila proglašena kandidatom, tj. p iz nule LP2 iste skupine (najstroža jedinica) × 105 parova (15 skupina × 7 jedinica, fiksno) < 0,01, uz oporavak ≥ 0,80. (Prag iz nule na šifratima sadnji s permutiranim tablicama iste razdiobe napuhan je djelomično točnim rasporedima — nije prikladan.)
4. **Varijanta M (multiskup duljina) nije izgrađena:** Markovljev DP nema trajanje riječi; koristi se S (slobodne duljine, nadskup). Prvi blok jedinice koja počinje usred rečenice dobiva tiskani broj riječi (aproksimacija; mjerena sadnjama „od sredine rečenice”, 1/3 sadnji).
5. **Opseg:** U3 ρ2/ρ3 i A3 s ρ2/ρ3 nisu u ovom okviru → NIJE TESTIRANO; R14 i G3 (faza 2) i R44 (faza 3) poslije faze 1. Jedinice: str. 0 (C0), 1 i 2 (C0/CS/CE) = R47-L2 konvencije; prozor 240 runa ili do kraja stranice.
6. **Objava:** mala provjera tijeka (`e93` bez `--full`) već je dekodirala LP2 za 6 ćelija na jedinici 0 (nula 400, nema kandidata, p × 105 = 1) prije ovog dodatka; puni izvod (`--full`) pokrenut nakon njega.

## 144. E93 — Runda 57 Faza 1 (plan §143) — rezultat

Log `arhiva/radni_skripti/c37_e93_full.log` (puni izvod `e93 --full`, 31. 12. 15:43:16 – 17:43:28 UTC, 7.211 s, 2 radnika uz E82 b5; kontrolne točke `e93_full_a/_nul/_pl/_lp`). **Redoslijed prema objavi plana:** izvod je pokrenut 22 s prije privatnog commita dodatka §143 (`b6e1a46`, 15:43:38) i ≈ 100 s prije javnog (`3a8651c`, 15:44:55); u tom razmaku tekla je samo Faza 0 (11 s) i početak nule. Kontrole su gotove u 16:50, sken LP2 u 17:43. Ništa u planu ni u dodatku nije mijenjano nakon pokretanja.
- **Podaci** (sha256[:16] kao u maloj provjeri): 726 riječi LP1, rečenica EXCEPT WHAT YOU KNOW TO BE TRUE = 1009, pokrivenost tablica A 468 / B 715, K0 2.916 runa — sve kako je očekivano. Usporedba s `_pregled_lp1()` nije zasebno ispisana (NIJE TESTIRANO; Dukotahov popis korišten kao podatak).
- **Faza 0 (režim (a), granice poznate):** 134 sadnje, oporavak **min 0,988**, medijan 1,000; nijedna ćelija ispod 0,90 → retci su vjerno reimplementirani.
- **Nula na LP2:** 4.000 slučajnih rasporeda po (skupina, jedinica) = 420.000 nul-dekodiranja; Gumbel iz blok-maksimuma (m = 20), max-stabilnost do N skupine. Pragovi odluke (p × 105 = 0,01, najstroža jedinica): −3,60 … −4,26 nat/runa (A3 keyskip najniži, −3,60 … −3,75; A1/A2 −3,88 … −4,26).
- **Kontrole b′ (Q1)**, 20 sadnji po ćeliji (1/2 slovne, 1/3 od sredine rečenice; duljine riječi izmiješane unutar rečenice, dekoder zna samo broj riječi): **svih 67 ćelija prepoznaje 17–20/20 = 0,85–1,00** (medijan oporavka 0,92–0,98; medijan skora sadnji −2,08 … −2,44 nat/runa, ≈ 1,4–2,1 nat/runa iznad praga) → sve ćelije „pokreće se”. Najslabije (0,85): U2b-prime-sentence-m29-ks1, U2b-index-word-m29-ks1, U2b-index-line-m29-ks2, U2b-index-cumul-m29-ks2. Pojedinačne sadnje s niskim oporavkom (min 0,29–0,32 kod FREQRANK-R28-A3-ks1 i U3-r1-M28-A3-ks2) su sadnje od sredine rečenice (aproksimacija prvog bloka, dodatak §143/4). Za usporedbu: Dukotahov dekoder s tiskanim duljinama pod b′ prepoznaje 0 sadnji (R47-L2: G3 0/80, leksički retci 0/18) — **polu-Markovljev dekoder segmentacije vraća tim retcima punu snagu pod b′**.
- **LP2:** 198.716 dekodiranja ukupno (67 ćelija × postavke × 7 jedinica), svih 105 parova (skupina × jedinica). Najbolji po p (svi U3, najmanji N): U3 A3-ks1 na str. 2 CE max **−4,444** (N 232), U3 A1 str. 2 C0 −4,785 (N 116), U3 A3-ks2 str. 2 CE −4,513 … — **svi p × 105 = 1** (nekorigirani p najboljeg ≥ 1/105 ≈ 0,0095); nijedan skor ne doseže prag svoje skupine (najbliži −4,444 naspram −3,735). Put najboljeg (`NDPALGYONGENDEEDSHEMYYDANYAUGHTHEAPHAELMPEOOLEOGIRCASEATT…`) nečitljiv; sadnje su na ≈ −2,2.

**Zaključak §144 — ODBAČENO U TESTIRANOM MODELU (režim b′):** retci R37-C1-U2 (b) (U2b, 16 rasporeda × m 28/29 × ks1/ks2), R37-C1-U3 ρ1 (A1/A2/A3 ks1/ks2, M 28/29), R38-C1 WORDNET i FREQRANK (R29/R28/D29 × A1/A2/A3-ks1) i R39-C1 SENSE (D-R29, L-R29, L-R28 × A1/A2/A3-ks1) pod konvencijama R47-L2 (str. 0 C0, str. 1 i 2 C0/CS/CE; prozor 240 runa ili do kraja stranice) **nemaju kandidata ni kad su duljine riječi unutar rečenice nepoznate** (b′), uz izmjerenu snagu 0,85–1,00 po ćeliji. Time Dukotahova uvjetna presuda („vrijedi samo uz ispravne razmake”) za ove retke postaje bezuvjetna u testiranom opsegu. Granice: samo engleski otvoreni tekst (slovni i digrafni) — ostali registri NIJE TESTIRANO; U3 i retci s ρ2/ρ3 (početak / duljina riječi kao indeks) NIJE TESTIRANO; prvi blok jedinice koja počinje usred rečenice uzima tiskani broj riječi (aproksimacija, mjerena sadnjama); samo stranice 0–2 i prozor ≤ 240 runa (kao R47-L2); Faza 2 (G3 cw, R14 W1/W3/W4) i Faza 3 (R44) slijede.

## 145. Plan E94 — Runda 57 Faza 2: retci po sadržaju prethodne riječi (G3, R14) pod b′ (napisano prije mjerenja, 31. 12. 2026)

**Retci** (definicije pročitane iz `round38/C2-never-cells/gaps/run_gaps.py` i `round41/C1-r14-r15/camp7.py`; kod se ne pokreće):
- **R38-C2-G3** (lag 1): pomak riječi k iz vrijednosti prethodne riječi v_{k−1} (v_{−1} = 0): izvor **cw** (prethodna šifrirana riječ) ili **dw** (prethodna dešifrirana riječ); kanal prime/index (zbroj Gematria prostih brojeva ili indeksa); d_k = v mod M („self”) ili VAL_prime[v mod 726] mod M („cb”); M ∈ {29, 28}; A1 pomak d_k, A2 kumulativ D_k = Σ_{j≤k} d_j; P = C − σ·pomak, σ = ±1. 32 ćelije (cw i dw × 2 × 2 × 2 × A1/A2). Jedinice: str. 0–5 C0 i CS/CE na str. 1, 2, 4, 5 (R47-L2) = 14 jedinica, prozor 240 runa ili do kraja stranice; na početku jedinice v = 0, D = 0.
- **R41-C1-R14** (wordsum_selfkey): pomak riječi j = W1 primesum(prethodne šifrirane riječi) mod 29; W2 primesum(prethodne dešifrirane riječi) mod 29; W3 kumulativni primesum šifriranih riječi mod 29; W4 φ(primesum) mod 29; prva riječ stranice pomak 0; P = tf(C) + sign·pomak, tf = Atbash da/ne; zbroj W1/W3/W4 iz sirovog šifrata, W2 iz dešifrata. 4 × 2 × 2 = 16 tokova po stranici, **svih 55 stranica**, cijela stranica (razina P). W5 (autokey po runi) ne ovisi o granicama → nepromijenjen.
- **G3 A3 (cw, keyskip) — NIJE TESTIRANO:** ključ K′ se gradi po riječima u indeksu ključa iz šifriranih riječi u indeksu teksta; s preskakanjem je to nekauzalno (i Dukotahova sadnja je bez preskakanja), a inačica bez preskakanja traži stanje pokazivača od ≈ 1.300 vrijednosti.

**Instrument E94 (novo):** Markovljev DP po runi sa stanjem (indeks riječi k, položaj u tekućoj riječi b ≤ 15, pomak tekuće riječi s mod 29). Na kraju riječi novi pomak = g(v) (A1, W1, W2, W4) ili s + g(v) mod 29 (A2, W3), gdje je v zbroj kanala dovršene riječi iz šifrata (cw) ili iz otvorenog teksta pod s (dw/W2). Ograničenje rečenica kao E93 (`_e93_mask`: broj riječi po rečenici poznat, duljine nepoznate). Statistika = max dvaju LM-a po runi (kao E93); kontekst iz povratnog puta. C jezgra uz numpy referencu (provjera jednakosti).

**Faza 0:** režim (a) (prave granice) — oporavak ≥ 0,90 po ćeliji/toku, inače se ne pokreće.
**Nula:** slučajna funkcija g (T[v mod 726], T uniformno u 0…M − 1; isti izvor, kanal, način, σ, Atbash) na stvarnom LP2 prozoru. G3: 4.000 po (skupina = izvor × način, jedinica) → 56 parova. R14: po (W, stranica) 2.000 → 220 parova (ako trošak premaši ≈ 8 h, 1.000 uz m = 10, prijavljuje se). Gumbel iz blok-maksimuma, max-stabilnost do N skupine (kao E93). **Odluka: p × 276 < 0,01** (56 + 220 parova).
**Kontrole (Q1) pod b′:** G3 20 sadnji po ćeliji (240 runa, 1/2 slovne, 1/3 od sredine rečenice); R14 20 sadnji po toku, duljina i prag stvarne stranice (3i mod 55). Prepoznata = oporavak ≥ 0,80 i skor > prag skupine (G3: najstroža jedinica; R14: prag te stranice). Udio ≥ 0,80 → pokreće se; < 0,60 → nije presudivo; inače ispod Q1.
**Granice (unaprijed):** samo engleski; aproksimacija prvog bloka i konteksta kao E93; R14 na našoj podjeli stranica (55); najveća duljina riječi 16 runa (LP2 max 14).

**Dodatak §145 (31. 12., prije punog izvoda; `arhiva/radni_skripti/c37_e94_mali.log`).** (1) C jezgra `e94_dp` = numpy `_e94_dp` (isti skor i put na 14 provjera, režimi (a) i b′, cw i dw, A1 i A2, R14 s Atbashom); 7–22 ms po dekodiranju i LM-u na 240 runa. (2) Mala provjera tijeka (`e94` bez `--full`: 3 sadnje po ćeliji, nula 400/200 samo na jedinici 0) **već je dekodirala LP2 str. 0 za svih 36 ćelija** (nema kandidata, p × 276 = 1) — prije punog izvoda. (3) Sadnja s riječju dužom od 16 runa se ne boduje (NaN, broji se kao neprepoznata). (4) Procjena punog izvoda ≈ 6 h uz 2 radnika (R14 nula ≈ 4 h < 8 h → ostaje 2.000, m = 20).

## 146. E95 — Runda 57 Faza 3 (plan §143): R44 7-gram pod b′ — rezultat

Log `arhiva/radni_skripti/c37_e95.log` (31. 12., 3 s; Monte Carlo 10⁶ miješanja po mjestu, sjemenka 95). Naš tok (55 str., 12.956 runa) sadrži 7-gram ᛞᛄᚢᛒᛖᛁᚫ (DJUBEIAE) jednom (globalno 6555 = str. 27:28); drugo mjesto 12950 (str. 54:70) ima prvih 6 runa na str. 54, a 7. runa je str. 55 poz. 0 (izvan toka) — isto kao Dukotahov R44-R1 (6555 / 12950).
- **Mjesto A** (rečenica od 31 riječi, [6546, 6671)): opaženi tiskani uzorak početaka riječi `1001001` (dvije riječi od 3 rune + početak treće). Pod b′ (duljine izmiješane unutar rečenice): P = **0,0154**.
- **Mjesto B** (rečenica od 64 riječi, [12657, 12956), završava na kraju str. 54): uzorak `100100` + kraj rečenice (7. runa počinje novu rečenicu na str. 55, pa je ta granica fiksna). P = **0,0452** (zadnje dvije riječi rečenice obje duljine 3).
- P(oba mjesta pokazuju opaženi uzorak | b′) = 0,0154 × 0,0452 = **7,0·10⁻⁴**. Poštenija mjera za „isti uzorak na oba mjesta”: P(dva neovisno izmiješana uzorka su jednaka, bilo koji uzorak | b′) = **0,0222**. Uz čitanje „isti otvoreni tekst, razmaci u redu” jednakost je sigurna → **omjer vjerodostojnosti ≈ 45 : 1 u korist tiskanih razmaka** (1/7,0·10⁻⁴ ≈ 1.400 precjenjuje jer uzima i vjerojatnost samog uzorka).

**Zaključak §146 — POTENCIJALNO ZANIMLJIVO (slab, jedan podatak):** ako je 7-gram ponovljeni isti otvoreni tekst (čitanje R44-R1), podudarnost tiskanih razmaka na oba mjesta je ≈ 45 puta vjerojatnija uz ispravne razmake nego uz b′. To je jedno opažanje uvjetovano tim čitanjem (alternativa — slučajni 7-gram, očekivano 0,005 parova — ne daje informaciju o razmacima); kao dokaz protiv M3L-ova miješanja sam po sebi nije presudan. Za Dukotahov redak R44 (Dio 1: rječnik V3 od tri rune pretpostavlja uzorak 3 + 3 + glava): pod b′ ta pretpostavka vrijedi samo s vjerojatnošću 0,0154 (A) odnosno 0,0452 (B), pa njegov Dio 1 pod b′ nema opravdanu strukturu riječi — preformulacija bez pretpostavke o granicama (rječnik 7-runskih nizova) NIJE TESTIRANO; Dio 3 (crib str. 55) ne ovisi o razmacima.

## 147. E94 — Runda 57 Faza 2 (plan §145) — rezultat

Log `c37_e94_full.log` (puni izvod `e94 --full`, 2 radnika uz E82 b5). Pokrenut 31. 12. u 17:56:27 UTC, nakon privatnog commita dodatka §145 (`e28d15f`) i ≈ 53 s prije javnog (`f703315`, 17:57:20); u tom razmaku tekla je samo Faza 0 (13 s) i početak nule. **Ponovno pokretanje kontejnera** oko 20:15 prekinulo je izvod na 456/664 poslova nule; nastavljen u 20:17:48 iz kontrolnih točaka (`e94_full_a/_nul/_pl/_lp`; Faza 0 ponovljena i jednaka), završen u 20:59:43 (EXIT 0). Ništa u planu ni u dodatku nije mijenjano nakon pokretanja.
- **Faza 0 (režim (a), prave granice):** 143 sadnje, oporavak **min 1,000**, medijan 1,000 → retci G3 i R14 vjerno reimplementirani.
- **Nula na LP2:** G3 4.000 slučajnih funkcija g po (skupina = izvor × način, jedinica) na 14 jedinica, R14 2.000 po (W, stranica) na 55 stranica; Gumbel iz blok-maksimuma (m = 20), max-stabilnost do N skupine (G3 16, R14 4). Pragovi (p × 276 = 0,01; G3 najstroža jedinica): G3 cw −3,708 (A1) / −3,648 (A2), dw −3,685 / −3,686; R14 po stranici.
- **Kontrole b′ (Q1)**, 20 sadnji po ćeliji/toku: **svih 36 ćelija prepoznaje 19–20/20 = 0,95–1,00** (medijan oporavka 0,960–1,000; medijan skora sadnji −2,01 … −2,29 nat/runa, ≈ 1,4–1,7 nat/runa iznad praga) → sve „pokreće se”. 19/20: G3 cw-prime-M28-self-A1, cw-prime-M28-cb-A2, dw-prime-M29-cb-A1, dw-prime-M28-self-A2, dw-prime-M28-cb-A2, dw-index-M29-self-A2 i R14-W2 (najniži pojedinačni oporavak 0,667 kod W2 i 0,722 kod cw-prime-M28-self-A1). Za usporedbu: Dukotahov dekoder s tiskanim duljinama pod b′ prepoznaje 0 sadnji G3 (R47-L2: 0/80).
- **LP2:** 668 poslova, svih 276 parova (56 G3 + 220 R14). Najbolji po p: R14 W2 str. 30 max **−4,084** (postavka sign +1, Atbash), W1 str. 33 −4,121, W2 str. 44 −4,239, W1 str. 52 −4,169, W2 str. 52 −4,093, G3 cw-A1 jedinica (0, C0) −4,125 (G3-cw-index-M29-cb-A1, σ +1) … — **svi p × 276 = 1**. Put najboljeg (`CRSINGANTAITHALPERTELEADIFERTHACITYMCHJOPNGROUPEACOWYHORYLOBMDIDNOAFLNGMESBRGPOBBNOSWCWEPLYOFOBSTARIPOMOWILYOUNGWHITETET`) nečitljiv (pojedine kratke riječi kao kod nule; sadnje su na ≈ −2,1).

**Zaključak §147 — ODBAČENO U TESTIRANOM MODELU (režim b′):** retci R38-C2-G3 (cw i dw × prime/index × self/cb × M 29/28 × A1/A2, σ = ±1; str. 0–5 C0 i CS/CE na str. 1, 2, 4, 5, prozor 240 runa) i R41-C1-R14 W1–W4 (sign ±1 × Atbash da/ne, svih 55 stranica) **nemaju kandidata ni kad su duljine riječi unutar rečenice nepoznate**, uz izmjerenu snagu 0,95–1,00 po ćeliji. Dukotahova uvjetna presuda za G3 i R14 time postaje bezuvjetna u testiranom opsegu. Granice: samo engleski otvoreni tekst; G3 A3 (cw, keyskip) NIJE TESTIRANO (§145); prvi blok jedinice usred rečenice i kontekst LM-a kao E93 (aproksimacija, mjerena sadnjama); najveća duljina riječi 16 runa; R14 na našoj podjeli na 55 stranica; W5 nepromijenjen (ne ovisi o granicama). **Runda 57 (Faze 1–3, §144, §146, §147) time je odrađena**; otvoreno: U3 ρ2/ρ3, G3 A3, R44 Dio 1 bez pretpostavke o granicama (sve NIJE TESTIRANO).
