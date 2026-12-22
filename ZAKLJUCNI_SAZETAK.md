# Liber Primus, LP2 — zaključni sažetak istraživanja (ciklusi 1–27, 4.–16. 12. 2026.)

Detalji, brojke i kod: `research_ledger.md` (§0–§111) i `cicada_istrazivanje.py` (svaka tvrdnja ima naredbu: `python -X utf8 cicada_istrazivanje.py --ext podaci/ext <naredba>`).
Kategorije: POTVRĐENO · REPRODUCIRANO · ODBAČENO U TESTIRANOM MODELU · NEPOTVRĐENO · POTENCIJALNO ZANIMLJIVO · NIJE TESTIRANO.

## 1. Ishod u jednoj rečenici
LP2 (str. 0–55, **12.956 runa**) **nije dešifriran**. Statistički otisak odgovara aditivnoj šifri (P = C ∓ K mod 29) s **visokoentropijskim ključem** (jednokratni ključ ili kriptografski tok) i **pravilom protiv dvojki**. Za takvu šifru otvoreni tekst se bez ključa ili njegova izvora ne može dobiti statističkom kriptoanalizom (Shannon), pa je rješenje moguće samo ako je ključ izveden iz nečega dostupnog. Sve dostupne kandidate koje smo mogli definirati testirali smo; nijedan nije ključ. To sada uključuje i Cicadinu datoteku `560.13` (118,8 MB, Cicada OS), preuzetu i skeniranu u ciklusu 24 (§87), te njezine kompozicije u ciklusu 25 (§90).

## 2. Što je pouzdano utvrđeno
| nalaz | kategorija | § |
|---|---|---|
| Transkripcija je točna: 0 grešaka u ≈ 7.360 runa provjerenih iz originalnih slika; sve dvojke potvrđene; crvene rune neovisno pročitane | POTVRĐENO | §56–§57 |
| Poznata rješenja (WELCOME, KOAN 2, AN END, PARABLE, Atbash/izravne stranice) reproducirana neovisnim kodom, F-interrupteri nađeni slijepo | POTVRĐENO | §2, §69 |
| 86 dvojki (0,667 % naspram 3,45 %), Δ χ² 42,06, lag-5 unutar riječi 4,92 %, T7 r₁ = +0,38 | REPRODUCIRANO (i nakon prijenosa) | §3, §69 |
| Pravilo protiv dvojki: ≈ 81 % kolizija zamijenjeno znakom nalik svježem ključu (collision-retry, q ≈ 0,8075, troši ključ); djeluje i preko prijeloma retka → šifrant je radio u vidljivom redoslijedu | POTVRĐENO | §14, §15, §33 |
| LP2 **nema** LP1 konvenciju F-interruptera (ᚠ = 3,54 % ≈ 1/29; očekivano 4,97 %; p = 2·10⁻¹⁵) | POTVRĐENO | §32 |
| Ključ mora biti gotovo uniforman: **engleski tekst (i LP1) kao running key isključen je samom učestalošću runa** (z > 10), neovisno o dekoderu, **i uz KEYSKIP**: χ² šifrata 624/637 naspram LP2 26,4; **isto za 307 jezika u latinici** (E68: svi parovi tekst × ključ χ² ≥ 314) | POTVRĐENO | §42, §69, §103, §106 |
| **Otvoreni tekst ne mora biti engleski:** engleski kvadrigram u skenu E51 prepoznaje otvoreni tekst na 28 od 29 testiranih jezika (UDHR, latinica) na 120 runa i na svih 29 na 262 rune → negativi KEYSKIP skenova po cijelim stranicama (E51, E52, E57, E61) vrijede i za te jezike; višejezični LM ne dodaje gotovo ništa. Za V-DELETE, V-SILENT, V-BACK nije provjereno | POTVRĐENO (snaga; plan commitan prije mjerenja) | §109, §110 |
| Čista transpozicija (bilo koji redoslijed čitanja, i uz monoalfabetsku supstituciju) isključena: IoC 0,0345 = 1/29 | POTVRĐENO | §14 |
| Riješeni tekst ima prost gematrijski zbroj rečenice u 44 % slučajeva (null 15 %, ≈ 8,7σ) → validator neovisan o jezičnom modelu | POTVRĐENO | §5, §8 |
| LP2 ima manje dvorunskih riječi od svih engleskih registara (15,9 % naspram 22–26 %) | POTVRĐENO (neovisna reprodukcija javnog nalaza) | §13 |
| Ista metoda „27 × 27” daje jednako mnogo engleskih riječi u bilo kojoj matrici → nema dokaznu snagu | ODBAČENO kao dokaz | §41 |

## 3. Što je isključeno (uvijek u opisanom modelu)
| razred izvora ključa | kako | § |
|---|---|---|
| prosti brojevi, φ(p), Fibonacci, Lucas, π(n), 3301ⁿ i dr. matematički nizovi | Δ-otisak (bez dekodera) + dekodiranje oba modela trošenja ključa | §23, §26–§27, §34, §37 |
| LP1 tekst i bilo koji tekst na prirodnom jeziku (book cipher) | učestalost runa (E33) + dekodiranje | §20, §22, §38, §42 |
| periodički ključevi (p ≤ 60, i uz retry), per-word ključevi, autokey (lag 1–60), LFG s malim lagovima | testovi bez ključa | §4, §9, §45, §54 |
| hashevi (SHA-1/2/3, MD5, BLAKE2b, Whirlpool, HMAC), PRNG-ovi (MT, glibc, MSVC, minstd, Java; 330 sjemenki) | retry-dekoder, ≈ 170.000 dekodiranja | §29, §34 |
| 2048-bitni podaci, tematske riječi, crveni naslovi, „DIVINITY → ᛠ” | dekodiranje / testovi | §46, §47, §57 |
| **bajtovi i pikseli svih javno arhiviranih Cicadinih artefakata 2012–2017** (MP3, Cicada OS, potpisi, payloadi, GIF-ovi, slike, LP JPEG-ovi) | iscrpni sken svih pomaka; jedan ključ kroz LP2 (puna snaga) | §62, §64, §66 |
| isto, **ključ ispočetka na svakoj stranici, bilo koji pomak** (najopćenitiji model neprekinutog ključa: pokriva i reset po sekciji) — 478 ravnih tokova × 55 str. = 26.290 testova, payloadi (990), stranica ↔ vlastita slika (330) | E51: Viterbi po runi s točnim retry pravilom + runski kvadrigram; najslabija kontrola z ≥ 12 i za stranicu od 66 runa (prije z ≈ 0); max z 7,41 ≈ Gumbelov mod šuma, Bonferroni 1, dekodirano šum (nakon ispravaka B1/B2 zaključak ostaje) | §70–§76 |
| **328 lokalno ravnih tokova** (uklj. 21 pikselni tok LP slika), po stranicama — 36.080 testova | E51; kontrola na stvarnom nestacionarnom toku z 70,9; max z 8,03 ≈ mod šuma 7,73, Bonferroni 1, tekst nečitljiv | §84 |
| **druge konstrukcije s istom statistikom dvojki:** LP1 F-interrupteri i Dukotahov V-DELETE (E51 je za V-DELETE slijep!) — 478 tokova × 55 str. = 26.290 testova, sekcija 0 posebno (1.434) | E53/E56: Viterbi s prijelazima „ključ stoji” i „brisanje” (dl = 2); kontrole z ≥ 6,7 od 120 runa za sve tri konstrukcije; max z 6,61 < mod šuma 7,49, Bonferroni 1 | §80, §81, §85 |
| **`560.13` (Cicada OS, 2013.: Cicadin XOR-pad s pomakom 12821)** — mod/rej/b5 ±, (G) jedan ključ kroz str. 0–2 (729 runa) i (S) ključ ispočetka na svakoj od 55 str., početak bilo gdje u 10⁸ simbola | E51 + nova max-stabilna nula (Gumbel iz 2·10⁶ ekstrapoliran na 118,8 M; validirano: p < 0,05 u 4,2 %); kontrola na pomaku 12821 z 83,5; G: najmanji p × 6 = 0,754; S: 330 testova, max z 3,85, p × 330 = 1, tekst nečitljiv | §87 |
| **kompozicije** Atbash, Beaufort, Atbash+3, ključ unatrag, NOT bajtova — payloadi × 55 str. (4.290 testova) | E57: sken na C′ = εC + c (bijekcija, retry očuvan); kontrole z ≥ 27,9 od 120 runa, dok običan E51 ima z ≈ 0; max z 5,62, Bonferroni 1 | §88 |
| **kompozicije** × 478 globalno ravnih tokova × 55 str. (113.740 testova) | E57 `--full`: max z 10,44 (Atbash, str. 1, `inVmnbQ.jpg` b5 +1), Gumbel p 10⁻⁴ × 113.740 = 1; tri najbolja dekodirana, beam LM −7,85 do −8,15 (nula istog postupka −7,4 do −8,2), nečitljivo | §88 |
| **kompozicije × `560.13`** (Atbash, Beaufort, Atbash+3, ključ unatrag, NOT) — mod/rej/b5 ±, ključ ispočetka na svakoj stranici od bilo kojeg pomaka (pokriva i ključ kontinuiran kroz LP2), prvih 64 rune × 55 str. (1.430 testova) | E59: E57 sken + max-stabilna nula po kompoziciji; kontrole z 11,0–25,9; max z 4,52, p × 1430 = 1; tri najbolja: beam LM −6,34 do −6,58 prema nuli istog postupka ≈ −6,8 (−7,55 … −6,46), tekst nečitljiv | §90 |
| **kompozicije × 328 lokalno ravnih tokova** (21 pikselni, 216 E48, 91 datoteka) × 55 str. (155.760 testova) | E61: E57 sken na lokalnim tokovima; kontrole na stvarnom nestacionarnom toku z ≥ 73 (bez kompozicije z ≈ 0); max z 9,70 ≈ Gumbelov mod šuma 8,87, Gumbel p × N = 1; tri najbolja: beam LM −7,91 … −8,31, nečitljivo | §94 |
| **V-SILENT** (Dukotah C11: ključ mod 36, 7 tihih simbola, razmak šifriran) — payloadi i 87 globalno ravnih izvora, m36/r36 ±, ključ ispočetka na svakoj stranici, prvih 64 rune (19.800 testova) | E62: vlastiti V-SILENT dekoder (Viterbi s tihim simbolima, kvadrigram s razmakom); kontrole z 16,6–37,5 i čitljiv tekst; nula kalibrirana (max-stabilnost); max z 7,75 ≈ mod šuma 7,26, p × N = 1 (ponovljeno s ispravljenim rasponom pomaka, §107); tri najbolja: nula teksta i cijela stranica negativni | §96 |
| **V-SILENT × `560.13`** (m36/r36 ±, bilo koji pomak u 1,19·10⁸, ključ ispočetka na svakoj stranici, prvih 64 rune; 220 testova) i **stranica ↔ vlastita LP slika** pod V-SILENT (220) | E63: kontrole od Cicadinog pomaka 12821 u punom ključu p 5·10⁻⁶ i 5,7·10⁻¹²; min p × 220 = 0,427; najbolji na cijeloj stranici p 0,86 s drugim početkom; vlastite slike max z 2,59 | §98 |
| **V-SILENT × bajtovi svih 75 LP slika** × 55 str. (m36/r36 ±, bilo koji pomak; 16.500 testova) | E64 (instrument E62); kontrole na stvarnoj LP slici z 14,9–32,3; max z 7,75 (ista datoteka kao najbolji E62), p × N = 1; cijela stranica i nula teksta negativni | §100, §107 |
| **V-BACK** (Dukotah C9: na koliziju ključ ide natrag) — payloadi + 478 globalno ravnih tokova × ± × 55 str. (27.280 testova) | E65 (vlastiti Viterbi); kontrole z ≥ 20 na 66–262 runa (E51 ondje pada na z 0,9); max z 7,09 < Gumbelov mod šuma 7,51, kandidati p × N = 1 | §102 |
| **V-NULL** (na koliziju ispisana nula-runa) — payloadi (E65) i, kao posljedica krivulje snage, **svi izvori ranije skenirani E51-om** | E65 + E51: E51 ima punu snagu pod V-NULL (kontrole z 32–106, min 20,5), pa raniji negativi vrijede i za tu konstrukciju | §102 |
| **V-SILENT × 21 pikselni tok LP slika** × ± × 55 str. (4.620 testova) | E67; kontrole z 16,4–30,6 na stvarnom pikselnom toku; nula nije kalibrirana za neravnomjerne tokove (z napuhan, sredina +0,61) → odluka po cijeloj stranici: oba kandidata p 0,11 / 0,32 uz drugi početak ključa | §104 |
| DH-tip (g^i mod p, svi primitivni korijeni Cicadinih prostih), 15 velikih Cicadinih brojeva u bazi 29, φ/σ s proizvoljnim početkom (i po stranici) | sken + kvadrigram po stranici (agent 4) | §83 |

## 4. Slabi tragovi (nijedan ne preživljava strogu korekciju)
lag-5 višak unutar riječi bez engleskog otiska (§9) · **lag-6 afino pravilo unutar riječi c[i+6] ≡ 24 − 2·c[i]** (77/1.267, jedino pravilo najbolje u obje polovice; preregistrirano family-wise p 0,195, post hoc 0,017; §82) · lag-3 anti-oblik (family-wise p ≈ 0,06; §50, §59) · T7 u rangovnom obliku (Spearman p ≈ 0,006; §16) · heterogenost ᚠ po sekcijama (p = 0,02; §32) · dvije serije JPEG obrade bez razlike u tekstu (§51, §58) · preuniformnost po stranicama (§53). Svi su **NEPOTVRĐENO / POTENCIJALNO ZANIMLJIVO**; nijedan ne upućuje na konkretan mehanizam ili ključ. Realni generatori ključa (32 modela) ne objašnjavaju lag-5, lag-3 ni T7 (§78). Tri signala unutar riječi (lag-3/5/6) ne pojavljuju se zajedno: zajednički mehanizam na razini riječi ODBAČEN (E60, snaga 0,84), na razini stranica test preslab (§92).

## 5. Metodološke pouke
1. **Instrument prije pretrage:** raniji dekoderi s pravim ključem čitali su samo 3,5–4,4 % runa jer nisu modelirali collision-retry (§33); E50 sken po stranicama imao je u najgorem slučaju z ≈ 0 (§66). Uvijek prvo pozitivna kontrola istim mehanizmom.
2. **Kalibracija maksimuma:** pet puta je „signal” (z 4,6–7,4, jednom i lažni z ≈ 95 zbog greške u kodu) nestao uz ≥ 200 nula iste duljine, Gumbelov rep i Bonferroni (§67, §73). z standardiziranog maksimuma ima Gumbelov rep: P(z > 4) ≈ 0,33 % i maksimum ≈ 7,5 za 26.290 testova očekuju se od čistog šuma (§72).
3. **Dvostruka provjera kandidata:** jezični model (LM ≈ −4,7 engleski / −8,9 šum za slučajan početak; za kandidata izabranog skenom referenca ovisi o duljini ključa i segmenta: ≈ −7,4 do −8,2 za cijele stranice, §84, ali ≈ −6,8 za 64 rune i 10⁸ pomaka, §90 → uvijek mjeriti nulu istog postupka) i prosti zbrojevi rečenica (≈ 0,44 / 0,13) — pravi ključ bio bi visok po oba.
4. **Negativ vrijedi samo za modelirani mehanizam:** isti statistički otisak daju barem četiri konstrukcije (KEYSKIP, V-DELETE, V-SILENT, V-TWOLAYER); dekoder za jednu s pravim ključem ne čita drugu (§81). Za svaki model treba vlastita pozitivna kontrola.
5. **Revizija koda** (neovisni agent) našla je dvije stvarne greške u kalibraciji/rubovima (B1, B2, §76), a druga revizija još jednu (G1: zadnjih 4n pomaka ključa nije bilo pregledano, §107) — zaključci su ostali, ali bez revizije to ne bi bilo poznato.
   Kontrole treba saditi i **na kraj** ključa, ne samo u sredinu (§107).

6. **Kompozicije su još jedna slijepa točka:** običan E51 ima z ≈ 0 kad je ključ ili šifrat dodatno transformiran (Atbash, Beaufort, NOT…), pa negativi E48–E56 ne pokrivaju kompozicije (§88).
7. **Nula za vrlo duge tokove** (10⁸ pomaka) ne mora se mjeriti izravno: maksimum preko L pomaka je Gumbel(loc + β·ln(L/L0), β) (max-stabilnost), što je provjereno ekstrapolacijom 2·10⁵ → 2·10⁶ (§87).

## 6. Što bi bilo potrebno za rješenje
`560.13` je skeniran i odbačen u testiranim modelima: KEYSKIP, kompozicije i V-SILENT (§87, §90, §98). Inače: ključ ili njegov izvor koji **nije** javno arhiviran (nova poruka, sjemenka, postupak), ili potvrda da je ključ transformacija nekog artefakta (npr. dekodirani PCM audio, XOR dviju datoteka, izvorni video). Za bilo koji takav kandidat test je sada brz: `_e48_scan` (jedan ključ kroz LP2, sekunde po MB) i `_e51_scan` (svaka stranica, ≈ 2,8 s po milijun pomaka po stranici), uz kontrolu i kalibraciju iz §70–§74 (`python -X utf8 cicada_istrazivanje.py --ext podaci/ext e51`).

## 7. NIJE TESTIRANO (svjesno)
kompozicije u kombinaciji s F-int./V-DELETE (E56 × E57) · `560.13` s V-DELETE/F-int. (E56) · druga preslikavanja bajtova `560.13` osim mod/rej/b5 · V-SILENT za 328 lokalnih tokova; V-TWOLAYER za naše izvore (§97) · V-BACK za `560.13` i lokalne tokove · V-DELETE na stranicama ≲ 80 runa i za 328 lokalno ravnih tokova (§85) · neaditivne ili višeslojne operacije sa slučajnim parametrima (statistički neodvojive od OTP-a) · otvoreni tekst koji nije engleski/Runeglish · transformirani izvori (PCM, XOR, video) · tvrdnja o „5 novih stranica / RSA bloku” (nije pronađena).
