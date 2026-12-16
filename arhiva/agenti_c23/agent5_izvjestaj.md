# Pregled javnog stanja LP2: 2026-12-01 → 2026-12-09

Pregled je napravljen 2026-12-09. Samo sam čitao: nisam ništa objavio niti mijenjao u `<repozitorij>`. Tuđi kod nisam pokretao. Vlastite provjere (Python, `-I`) nalaze se u `<radni direktorij>/agent5/kod/`.

## 0. Izvori i što nije bilo dostupno
- **GitHub API** (`gh api`, `curl api.github.com`) vraća 403 („GitHub access … not enabled for this session”). Zato sam repozitorije klonirao s `git clone --filter=blob:none --no-checkout` u `…/agent5/repos/` i pročitao povijest. Issue i PR stranice pročitao sam preko WebFetcha na github.com.
- **Nedostupno:**
  - reddit.com: WebFetch ga odbija, a curl prema old.reddit.com odbio je klasifikator dopuštenja. Nisam ga zaobilazio.
  - `uncovering-cicada.fandom.com` i `www.cicadasolvers.com`: DNS je blokiran mrežnim postavkama sesije.
  - Discord: nema javnog pristupa.
- **Posljedica:** forumi, Reddit i wiki **NISU PROVJERENI** izravno, nego samo web pretragom. Pretraga nije našla nijednu objavu o dešifriranju LP2 u prosincu 2026.

## 1. Što je novo (kronološki)

### 1.1 Dukotah/cicada3301: 11 commitova nakon `c8745c1` (2026-12-01)
Svi commitovi su iz `git log`; LEDGER ima 427 redaka (prije 425).

| datum | commit / issue | što | status kod njih |
|---|---|---|---|
| 12-01 | `c8745c1` | C15 (dovrši redak ledgera), C16 preuzeo Carcey, C5b najava, C2/C3 u sandboxu, redak `R48-C5-FINISH-LINE-FALSEPOS` | – (već u §0) |
| 12-04 | `0ffb913`, `0f01775` (PR #27, spojen 12-08) | **C16 obitelj 1** (`R26-C` + `R37-C1-U1`): 2.470 tokova ključa na prvih 240 runa LP2, 11 jezičnih registara, konstrukcije V-DELETE i V-SILENT | 21/22 ćelija negativno uz snagu ≥ 0,80. EN_HALFVOWEL/V-DELETE nije pokriven (0,70). **Još nije u ledgeru:** čeka njihov re-run (issue #26, komentar 12-09). |
| 12-05 | `bb37d20`, `714e847` (PR #28, issue #29) | **C11 key families na stvarnim stranicama**: 2.202 ključa = 12 numeričkih tokova (pomaci 0–60), panel str. 49–51 (naprijed/natrag × 0–255) i **958 „Cicada key streams” na pomaku 0**. Ključevi su testirani na **8 početaka sekcija × prozor od 240 runa**, s predznakom ± i Atbashom, na 11 registara, pod V-DELETE (mod 29) i V-SILENT (mod 36). | Negativno u 22/22 ćelija uz snagu 0,85–1,00. Dva kandidata (GREEK: φ(n), s40; HEBREW: onion5 PGP hex, s8) prešla su nul-prag za +0,007 i +0,038, ali padaju u 2. fazi za oko 3 nata/runi i čitaju se kao šum. Ledger `R48-C11-REALPAGE-KEYFAMILIES` (12-08). |
| 12-06 | `7c11ea8`, `d645e1f` | Novi izazovi: **C5b** (može li se mehanizam za T7 razlikovati od slučaja), **C17** (veličina prostora konstrukcija koje nijedan dekoder ne čita), **C18** (revizija vlastitih nula: razlikuje li se LP2 od „prihvaćenog zakona” po bilo čemu osim broja dvojki i T7) | C17 i C18 otvoreni. U C18 nitko još nije ništa predao (issue #32, 12-07). |
| 12-07 | `93319a0` (issue #30) | **C5b PREĐEN (Jben34):** normalizirana marginalna vjerodostojnost alternirajućih „sesija” (DP preko 15 skrivenih točaka promjene) | Snaga 0,855 uz lažnu pobjedu 0,045 (dva zapečaćena seeda); dosadašnji najbolji 0,595, orakl 0,920. **Nije primijenjeno na LP2.** Detektor ima tvrdo upisan prior (15 rezova, kontrast 1,8); robusnost nije izmjerena. |
| 12-08 | `e332a5b`, `3fbb83a`, `5d93fb9`, `ab95204`, `f745f76` | Spojeni PR-ovi #25 (C11 rev2 dekoder, `BEAM` 1000), #27 i #28; C16 i C17 formalno otvoreni | LEDGER 426 → 427, „OTP-class unchanged” |

**Što tvrde:** nijedno dešifriranje. Tri nalaza važna su za nas:
- **(i)** Četiri konstrukcije (KEYSKIP = naš collision-retry, V-DELETE, V-SILENT, V-TWOLAYER) daju **istu statistiku tiskanih runa**. Referentni beam s **pravim** ključem čita 0/40 V-DELETE i V-SILENT plantova. To je poznato od 11-27 (M1), C11 je riješen 11-30, a tek sada (12-04/12-05) postoje stvarni sweepovi pod tim konstrukcijama.
- **(ii)** Njihovi negativi sada pokrivaju i 10 nеengleskih registara, ali samo za njihove obitelji ključeva.
- **(iii)** T7 je načelno „odlučiv” na 86 dvojki (C5b), ali na LP2 to još nitko nije primijenio.

**Neovisna potvrda:** Dukotah je ponovio V-DELETE gate (220 plantova, bit po bit). Oba ~7-satna searcha, nule i V-SILENT gate nije ponavljao (napomena u ledgeru). **Kategorija:** NEPOTVRĐENO izvan njihova tima; od nas NIJE TESTIRANO.

### 1.2 Issue #33 (JunoAndEugene, 2026-12-07): „The Artwork Layer of LP2”
Mjerenja crteža:
- „dot-flowers” na str. 40–55: 5 + 3 točke i 2 „ghost” kruga, isto na svih 16 stranica;
- crvene oznake prijeloma: 33 × 13 točaka [4,5,4] i rjeđa varijanta od 10 točaka na str. 36, 38, 49 i 56;
- „ghost layer” od sive tinte.

Njihove maske, preklapanja i klasične šifre daju razinu slučaja; sami pišu da se slažu s presudom „OTP”. Bez dešifriranja i bez novog ključa. Kategorija: NEPOTVRĐENO (opisno, nije šifrantski relevantno).

U dodatku tvrde da WELCOME (str. 3) Vigenèreom daje „SUMMOSTUR”, a ne „SUFFERING”, uz napomenu da **nisu imali LP1 ciphertext**. **Naša provjera** (`kod/welcome.py`, stvarni ciphertext `scream314 liber_primus.md`, ključ DIVINITY, sve kombinacije F-interruptera u prozoru): `SUFFERING` i `SUMMOSTUR` ne postoje ni u jednoj fazi. Pozicija 157 daje **„SUFFERNG YOUR INNOCENCE”**: ciphertext ima 7 runa bez „I”. Njihova anomalija je artefakt rekonstrukcije. Tvrdnja je **NEPOTVRĐENA**, a naše WELCOME rješenje (§2) ostaje.

### 1.3 Novi javni repozitorij **gahitchi/cicada_3301** (objavljen 2026-12-08)
Arhiva istraživanja „Claude + vlasnik” od rujna do prosinca 2026: oko 440 testova (`INDEX_tests.md`). Sadržaj je stariji, ali je javno vidljiv tek od 12-08. Ranije faze imaju ručno postavljene datume commitova pa točan datum nastanka ne mogu potvrditi. Nema tvrdnje o dešifriranju („Nothing here decrypts LP2”). Novi nalazi:
- **Afino pravilo unutar riječi na lagu 6:** c[i+6] ≡ 24 − 2·c[i] (mod 29), izvještaj `lag6-affine/REPORT_lag6_affine_2026-12-04.md`. Brojke: 77/1.267 parova (nula miješanja unutar riječi 44,7 ± 6,5), isto pravilo je 1. u obje polovice (A 42, B 35). Pravilo potječe iz „user's archive”, dakle nađeno je post hoc.
- **T7 po polovicama** (T390, 12-07): A (img 17–44) +0,518 (4/5.000), B +0,236 (242/5.000). Miješanje unutar sekcija s očuvanim brojem dvojki: 0/20.000, dakle stope po sekcijama ne objašnjavaju T7. Nosi ga oko 5 razmaka (400 → 712 → 537 i 553 → 390), isto što i naš §16.
- **T170 „word order is not English”:** trigramski model duljina riječi daje zN −0,8 (engleski 10–20, LP1 4,4–5,9). Dobivena je i MI duljina susjednih riječi (z −0,9). Zaključuju da su riječi preuređene prije šifriranja ili da su razmaci „mamci”. To se slaže s Dukotah R45 („the spaces are not the words”, 11-24) i s našim E15/MERGE2.
- „Step 12”: vrh u duljinama riječi na razmaku od 12 riječi (u LP1 i u LP2 sekcijama 2, 3, 4 i 6); manjak na lagu 6 unutar riječi (31 naspram 37); jeka na lagu 5 (104 naspram 78; mi imamo 102/2.073, §3).
- Navode da je „560.13 bytes 0–64,166 = b64.txt XOR gematria.jpg” (Cicada OS, `ISO_PATTERNS_2026-10-19.md`). To je primjer XOR-transformacije artefakata, koju naš §6/§7 vodi kao NIJE TESTIRANO.

### 1.4 Ostalo (bez novih tvrdnji)
- **open-liber-primus** (`open-liber-primus/open-liber-primus.github.io`): zadnji commit i PR #380 su od 2026-12-01. **Ništa novo**; PR #368 (marginalia kao ključ) i dalje otvoren od 11-30.
- **2retooz… 27×27:** README promijenjen 2026-12-05 (tri commita). Autor sada piše da projekt „cannot yet be considered complete” i da hipoteze „have not produced plaintext on other pages”. Tvrdnja je oslabljena; naš §41 vrijedi.
- **fabmas787/trithemius** (12-03 i 12-08): samo alati (batch-crack, GF(29) solveri), bez tvrdnje o rješenju.
- **FlareZ123** (zadnji 11-30), **ozkilim** (11-29), **RiskAverseTech/cicada-ioc** („frozen at v1”), **krisyotam** (zadnji commit 11-08): ništa novo od 12-01.
- **iBotPeaches/cicada_3301** ima samo dependabot. `zerox-exe8/cicada-3301` je Discord bot, nije povezan.
- **„5 novih stranica / RSA blok” (17. 11. 2026.):** ni web pretraga ni kloni (gahitchi .md) nisu našli ništa. I dalje **NEPOTVRĐENO / nije pronađeno**.
- **Pastebin:** pretraga nalazi samo već poznatu objavu od 12. 11. („Not cracked”). Nove objave od 12-01 nisam našao (pretraga je ograničena).

## 2. Naše provjere u ovom pregledu (stvarno pokrenuto)
| provjera | rezultat | kategorija |
|---|---|---|
| Lag-6 afino pravilo (`kod/affine_check.py`, `kod/halves.py`, `kod/hits.py`, `kod/cross.py`) | Unutar riječi **77/1.267** (oček. 43,7; binom p = 2,1·10⁻⁶); A 42 / B 35 (točno kao gahitchi); lag-5 jednakih 102/2.073 (= naš §3); lag-6 jednakih 31 (oček. 43,7). **Preko granica riječi nema efekta:** 405/11.683 (oček. 402,9). Pogoci su raspršeni: 72 riječi, najviše 4 po stranici, 0 ponovljenih riječi duljine ≥ 7. **Nula po našem modelu** (uniformne rune + retry q = 0,8075, iste duljine riječi, 200 replika): samo lag 6 × 812 pravila → 0/200, Gumbel p ≈ 1,1·10⁻³; lagovi 1–10 × 812 pravila → 13/200 = 0,065, Gumbel p ≈ 0,04. Najbolje pravilo u polovici A isto je kao u polovici B **samo na lagu 6** (od lagova 1–10). | **REPRODUCIRANO** (brojke); značajnost **POTENCIJALNO ZANIMLJIVO** (post hoc; family-wise p ≈ 0,04–0,07, slično lag-3 iz §50) |
| T7 po polovicama (`kod/t7.py`, 5.000 slučajnih položaja) | cijeli tekst +0,380 (p 0,0008); A +0,518 (p 0,0002); B +0,236 (p 0,053) | **REPRODUCIRANO** (slaže se s T390) |
| WELCOME „SUMMOSTUR” (`kod/welcome.py`) | Stvarni ciphertext daje „SUFFERNG YOUR INNOCENCE” | tvrdnja **NEPOTVRĐENA** |

## 3. Odnos prema našim rezultatima (§69–§74)
- **(a) Novo dešifriranje ili djelomično čitanje LP2:** nema ga ni u jednom izvoru.
- **(b) Novi kandidati izvora ključa:** nema novih. Dukotah ima 958 „Cicada key streams” (pomak 0, 8 početaka sekcija), a gahitchi XOR-odnos u Cicada OS-u (560.13 = b64.txt ⊕ gematria.jpg).
  - **Naše pokrivanje je šire po pomacima:** E48–E51 pokrivaju sve pomake i svaku stranicu.
  - **Ali je uže po konstrukciji:** samo KEYSKIP i samo engleski. Naši negativi (§70–§74) zato nose uvjet „KEYSKIP”. Ako je LP2 šifriran kao V-DELETE ili V-SILENT, naš `_e51_scan` s pravim ključem možda čita šum. To **nismo izmjerili**, a u §74 nije navedeno kao granica.
- **(c) Statistika:**
  - Dvojke (86), T7 (+0,380) i lag-5 (102) podudaraju se s našim brojkama.
  - Novi trag je **lag-6 afino pravilo unutar riječi**. To je drugi nalaz vezan uz riječi, uz lag-5 jeku (§9/E12). Isto pravilo je najbolje u obje polovice i nema ga preko granica riječi.
  - Čisti OTP s nezavisnim ključem ne bi smio ostaviti takav trag. To bi upućivalo na strukturu ključa ili otvorenog teksta **unutar riječi**, što je u napetosti s E8/E14 (per-word ključ odbačen u testiranom modelu).
  - **Ograničenje:** pravilo je nađeno post hoc, a family-wise p uz sve lagove je oko 0,04–0,07.
  - Lag-3 (naš §50) nitko drugi ne spominje: u Dukotah LEDGER-u 0 pogodaka za „lag-3”, a u gahitchi indeksu nema ničeg o lagu 3.
- **(d) Metode za reimplementaciju** (bez pokretanja njihova koda): V-DELETE/V-SILENT enkripcija i hidden-step beam (opis u `challenges/examples/c11_beam_hidden_rev2.md` i u CHALLENGES C11); C5b DP marginalizacija točaka promjene (opis u VERDICT.md i commitu `93319a0`); T170 MI duljina susjednih riječi; C18 shema (5 faza, nule koje nose T7).

## 4. Prijedlozi za naš projekt (ciklus 23)
1. **E52, lag-6 afino pravilo:**
   - preregistrirati sken svih (a, b) × lag 1–12 unutar riječi i odvojeno preko granica;
   - ≥ 1.000 nula našim modelom (retry) iste strukture riječi, Gumbel + family-wise, replikacija polovica;
   - pozitivna kontrola: engleski + slučajni ključ + retry, pa mehanizmi koji bi mogli dati c[i+6] + 2c[i] ≡ 24 (struktura ključa unutar riječi, kao u E46);
   - usporediti s lag-3 (E38: pravila s a = 1).
   Alat: nova naredba u `cicada_istrazivanje.py` (osnova je `kod/affine_check.py`). Oko 30 min na 1 jezgri.
2. **Kontrola snage `_e51_scan`/`_beam_retry` pod V-DELETE i V-SILENT:** reimplementirati obje enkripcije prema opisu (strogi filtar + 18,7 % brisanja; mod 36 sa 7 nijemih simbola), šifrirati engleski i izmjeriti z s pravim ključem. Ako z padne, dodati u §74 granicu „samo KEYSKIP” i u Viterbi dodati skriveni korak (isti posao kao „ključ stoji”, §74/4b).
3. **T7 po polovicama i sesije:**
   - dodati u E19 rezultat A +0,518 / B +0,236;
   - reimplementirati C5b DP (marginalizacija točaka promjene) s rešetkom krive specifikacije (4/8/16/32 sesije, kontrast 1,4–2,5) i primijeniti na 86 stvarnih dvojki;
   - nula: soft-0,813 retry i nule koje nose T7.
4. **T170 reprodukcija:** MI duljina susjednih riječi i jednostavan model duljina na LP2 naspram LP1 i engleskog. Brzo, a izravno utječe na sve dekodere koji pretpostavljaju da su `-` granice riječi otvorenog teksta (E8, E14, word-level LM).
5. **Konstrukcija i registar kao granica u zapisu:** u §74/§7 sažetka dodati da negativi E48–E51 vrijede za KEYSKIP i engleski. Dukotah je za svoje obitelji ključeva pokrio V-DELETE/V-SILENT i 11 registara, a za naše artefakte po svim pomacima to nitko nije napravio.
