# Agent 4 — poznata Cicadina rješenja 2012–2014 i LP1, obrasci izbora ključa, kandidati za LP2

Datum: 2026-12-09. Radna mapa: `<radni direktorij>/agent4/` (skripte `testA.py`, `testB.py`, `testC.py`, `bigints.py`, logovi `testA.log`, `testB.log`, `testC1.log`, `testC2.log`; tekst wiki-dokumenata izvučen vlastitim XML parserom u `txt/`). U `<repozitorij>` ništa nije mijenjano.

Kratice izvora (sve lokalno, samo čitano):
- **W12a/W12b, W13a/W13b, W14a/W14b** = `<repozitorij>/podaci/ext3/cij/{2012,2013,2014}/… what happend part 1/2.docx` (preslika Uncovering Cicada wikija, cijhho123/cicada3301; javno: https://uncovering-cicada.fandom.com — nije dohvaćeno u ovoj sesiji). Tekst: `…/agent4/txt/*.txt`.
- **S314** = `<repozitorij>/podaci/ext/scream314_cicada3301/liber_primus.md`
- **DSP** = `<repozitorij>/podaci/ext/Dukotah_cicada3301/liber-primus/SOLVED-PAGES.json`; **DLED** = `…/liber-primus/LEDGER.json`
- **PGP** = `<repozitorij>/podaci/ext/Dukotah_cicada3301/corpus/A-primary-artifacts/pgp/messages/*.asc`
- **§n** = `<repozitorij>/research_ledger.md`
- „Provjera” stupac: **REPRODUCIRANO** = provjereno računom u ovoj sesiji ili u postojećem § (`known`); **izvor** = dokumentirano u navedenoj datoteci, nisam neovisno provjerio; **NEPOTVRĐENO** = izvor nejasan ili ga nema.

---

## 1. Pregled poznatih rješenja

### 1.1 2012.
| korak | postupak / šifra | ključ | ODAKLE ključ, kako ga je rješavač dobio | izvor | provjera |
|---|---|---|---|---|---|
| početna slika (4chan) | tekst u bajtovima slike, Caesar | pomak 4 (ASCII −4) | riječ uz tekst „…CAESAR says” imenuje šifru; pomak pogađan (`lxxt`→`http`) | W12a | REPRODUCIRANO: ASCII −4 daje `http://i.imgur.com/m9sYK.jpg` |
| slika patke | OutGuess (bez lozinke) | — | igra riječi „guess … out” imenuje alat | W12a | izvor |
| OutGuess poruka | book code (redak:znak) | tekst u subredditu r/a2e7j6ic78h0j | knjiga objavljena u subredditu; retci tamo Caesar-pomaknuti po retku, pomaci iz majanskih brojeva u zaglavlju i naslova `a2e7j6ic78h0j7eiejd0120` (a–j = 10–19) | W12a | izvor (opis u wikiju djelomično nejasan → detalji NEPOTVRĐENO) |
| telefon → URL | aritmetika | 3301 × 509 × 503 = 845145127 | **dimenzije slike** (509 × 503, prosti) + 3301 | W12a | REPRODUCIRANO (845145127) |
| plakati (QR, 14 lokacija) | book codes | Agrippa (W. Gibson); Encyclopaedia Britannica 11. izd., sv. 6 | opis knjige u potpisanoj poruci („poem of fading death, named for a king”; „twenty-nine volumes”; Mabinogion zastao na retku 69/75 → 6) | W12a, PGP `2012-01-book-code-poem.asc`, `2012-01-mabinogion-book-code.asc` | izvor (Britannica riješena tek 2017.) |
| e-mail | RSA (Crypt::RSA OAEP), mali modul | privatni ključ | faktorizacija **javnog n** (svaki rješavač svoj n) | W12b, PGP `2012-01-anonymous-email-enrollment.asc` | izvor |
| MIDI | supstitucija (ton → slovo) | — | crib: refren Blakeove „A Song of Liberty” („Let the Chorus be your guide”) | W12b, `…/cij/2012/MIDI puzzle/` | izvor |
| završna poruka | — | P.S. broj, 131 znamenka = 432 bita | značenje nepoznato | PGP `2012-01-end-of-puzzle.asc` | REPRODUCIRANO (duljina); smisao NEPOTVRĐENO |

### 1.2 2013.
| korak | postupak | ključ | izvor ključa | izvor | provjera |
|---|---|---|---|---|---|
| 232.jpg | OutGuess → book code (poglavlje:redak:znak) | Liber AL vel Legis (Crowley) | zagonetka „A book whose study is forbidden / Once dictated to a beast” | W13a, PGP `2013-01-opening-book-code.asc` | izvor |
| Cicada OS (ISO) | ispis prostih brojeva do 3301 (pauze na 1033, 3301), „**The key is all around you**” | — | — | W13a | izvor |
| 761.mp3 (ID3) | pjesma „Parable 1,595,277,641” | broj = umnožak gematrijskih zbrojeva redaka | gematrija | W13a | REPRODUCIRANO: 1259·1031·1229 = 1.595.277.641; „THE INSTAR EMERGENCE” = 761 |
| Twitter @1231507051321 | hex-dijelovi + **XOR s 761.mp3** → JPEG s Gematria Primus | 761.mp3 | **ranije objavljena datoteka** kao XOR-pad | W13a | izvor (1231507051321 je prost — REPRODUCIRANO) |
| Gematria JPEG | OutGuess → razmaci/tabovi = binarno → onion | — | — | W13a | izvor |
| telnet onion | „hint” **XOR s `_560.00`** (DATA na ISO-u) | `_560.00` | datoteka s ISO-a | W13a | izvor |
| ping (“knock on the sky”) | podaci u ICMP odgovorima | — | tekstualni nagovještaj | W13a | izvor |
| plakati + telefon | pristupni kod → gematrija; odgovor „Dataset:13 Offset:12821 Data:…” **XOR s `560.13` od pomaka** | `560.13` + eksplicitni pomak | **Cicada sama daje datoteku i pomak** | W13a | izvor |
| SSSS | Shamir 5-od-10 | dijelovi s 7 onion adresa | suradnja | W13a | izvor |
| TCP server (specifikacija) | `RAND n` (kriptografski slučajni 0–255), `BASE29 n`, `DH p`, `KOAN`… | — | — | W13b | REPRODUCIRANO: BASE29(3301) = `3QO` kao u specifikaciji |

### 1.3 2014. i LP1 (str. 00–16)
| korak / stranica | postupak | ključ | izvor ključa | izvor | provjera |
|---|---|---|---|---|---|
| tweet slika | OutGuess → book code (odlomak:rečenica:riječ:slovo) | Emerson, Self-Reliance | zagonetka „The work of a private man who wished to transcend” | W14a | izvor |
| Blake kolaž | RSA OAEP, n 432 bita | p, q | **faktorizacija** (cado-nfs, zajednica) | W14a, PGP `2014-01-rsa-oaep-challenge.asc` | REPRODUCIRANO: p·q = n |
| rastući niz → 3 JPEG-a | invertiranje bitova (XOR 0xFF), treći JPEG obrnut | — | prepoznavanje FF D8 | W14a | izvor |
| 3 OutGuess hex poruke | **XOR sve tri** → stupčana transpozicija 14 stupaca | redoslijed 2,8,9,1,12,13,11,4,5,7,3,0,6,10 | pokušaji | W14a | REPRODUCIRANO: XOR triju hash-block payloada daje „IDGTK UMLOO…”; transpozicija daje „GOOD WORK ULTIMATE TRUTH IS THE ULTIMATE ILLUSION …FV7LYUCMEOZZD5J4ONIO” |
| LP1 Runes 01.jpg (A WARNING) | Atbash (obrnuta gematrija) | — | rješavači preslagali Gematria Primus 2013 | W14a, S314, DSP | POTVRĐENO (§2) |
| 05.jpg SOME WISDOM, 10–13 (LOSS OF DIVINITY), 16 (AN INSTRUCTION) | izravno | — | — | S314, DSP | POTVRĐENO (§2) |
| 06–09.jpg (KOAN, AN INSTRUCTION) | Atbash + pomak 3 | — | — | S314, DSP | POTVRĐENO (§2) |
| 03–04.jpg WELCOME (+ nastavak) | Vigenère, ᚠ nešifriran (7 interruptera) | **DIVINITY** | riječ iz pjesme 2013. („Find the **divinity** within and emerge”) | W14a, S314, DSP | POTVRĐENO (§2) |
| mala OutGuess slika (rune) | Vigenère | **„WELCOME PILGRIM TO THE”** | **otvoreni tekst prethodne riješene stranice** | W14a | REPRODUCIRANO: navedeni pomaci 22,11,9,24,26,10,11,16,19,9,23,25,19,10,13,26,27,11 = 29 − gematrijski indeksi tih 18 runa |
| „for those who have fallen behind” | stupčana transpozicija, period 7 | 1736254 | pokušaji | W14a | izvor |
| Onion 5: Interconnectedness.mp3 | OpenPuff stego → 3 magična kvadrata | — | — | W14a | izvor (zbroj 772 — REPRODUCIRANO) |
| Goya portret | OutGuess → bzip2 → book code | Gödel, Escher, Bach | slike u poruci (Gödel, Escher oko, Bach) | W14a | izvor |
| 14–15.jpg (107/167) KOAN 2 | Vigenère, F-interrupteri | **CIRCUMFERENCE** (= FIRFUMFERENFE) | riječ iz iste pjesme 2013. („shed our own **circumferences**”) | W14a, S314, DSP | POTVRĐENO (§2) |
| LP2 str. 56 AN END | k_i = φ(p_i) = p_i − 1 mod 29, F-preskok | φ prostih od 2 | **matematička funkcija imenovana u riješenom tekstu** (SOME WISDOM: „THE PRIMES ARE SACRED / THE TOTIENT FUNCTION IS SACRED”) | W14b, S314 | POTVRĐENO (§2); AN END = TOTIENT = 311 (§47) |
| LP2 str. 57 PARABLE | izravno | — | ponavlja pjesmu iz 2013. | W14b | POTVRĐENO (§2) |
| LP2 str. 49–51 | brojevi u bazi 60 (256 vrijednosti, max `4F` = 255) | — | — | W14b | izvor; E35 (§46) |

2015–2017: nema novih šifri; poruka 2016. („words are the map, meaning is the road, numbers are the direction”, `…/agent4/txt/2016__2016__additional_docs__scream314_github.txt`), 2017. upozorenje o PGP-u.

---

## 2. Obrasci

### 2.1 Kako Cicada bira ključ
| obrazac | primjeri | statistički tip ključa |
|---|---|---|
| A. riječ iz ranijeg Cicadinog teksta | DIVINITY, CIRCUMFERENCE (pjesma 2013.); „WELCOME PILGRIM TO THE” (prethodna stranica) | kratki periodički ključ / prirodni jezik — niska entropija |
| B. funkcija imenovana u riješenom tekstu | φ(p) iz SOME WISDOM | strukturiran Δ (razlike prostih brojeva) |
| C. svojstvo slike / datoteke | 509 × 503 (dimenzije), OOB bajtovi → magični kvadrat | brojevi, ne tok |
| D. **ranija Cicadina datoteka kao XOR-pad, s danim pomakom** | 761.mp3 ⊕ tweetovi; hint ⊕ `_560.00`; podaci ⊕ `560.13` od „Offset:12821” | **visoka entropija** (MP3, slučajni/komprimirani podaci) |
| E. knjiga + zagonetka (book code) | Mabinogion/Britannica, Agrippa, Liber AL, Self-Reliance, GEB | odabir slova iz prirodnog jezika |
| F. transformacije bez parametara | Atbash, Atbash+3, Caesar 4, NOT bitova, obrnut redoslijed bajtova, XOR triju poruka, stupčane transpozicije, razmaci = binarno, gzip/bzip2, hex | — |
| G. računska težina | RSA 2012 i 2014 (faktorizacija) | — |
| H. gematrija kao potpis/validator | 761, 772, 1033, 3301, prosti zbrojevi redaka, Parable broj | — |

Za rješavače ključ je uvijek bio dostupan: ili riječ iz ranijeg teksta, ili funkcija koju tekst imenuje, ili datoteka koju je Cicada objavila (često s eksplicitnim pomakom), ili zagonetka koja imenuje knjigu.

### 2.2 Spojivost s otiskom LP2
LP2 traži: gotovo uniforman ključ (E33, §42), bez F-interruptera (§32) i collision-retry pravilo koje troši ključ (§33).
- Obrasci A, B, E i C dali bi niskoentropijski ključ. To je već isključeno: periodički ključevi ≤ 40 (§45), prirodni jezik (§42) i nizovi prostih brojeva / φ (§23, §26).
- Svi ključevi LP1 (DIVINITY, FIRFUMFERENFE, φ) koriste ručno pravilo „F ostaje, ključ stoji”. LP2 ga nema. Umjesto njega LP2 ima pravilo „kod dvojke uzmi sljedeći element ključa”, a to je tipična petlja programa (`while c == prev: k = next()`), ne ručna šifra. Zaključak da je LP2 šifriran programom, ne istim ručnim postupkom kao LP1, moja je interpretacija, NEPOTVRĐENO.
- **Jedini poznati Cicadini postupci spojivi s otiskom LP2:**
  1. **D — Cicadina datoteka kao pad s danim pomakom** (2013., triput). U obliku „bajt → 0–28, svaki pomak” testirano je u E48–E51 za sve lokalne datoteke, **osim `560.13`** (vidi K1).
  2. **Programski slučajni tok** (`RAND` „cryptographically random 0–255” i `BASE29` iz specifikacije 2013.). Ako je to pravi OTP, LP2 je bez objave ključa nerješiv (§61.3). Ako je izveden iz sjemenke (hash/PRNG), djelomično je testirano (§29, §34).
  3. Hash (AN END). Bajtovi hasha testirani su (§29; Dukotah R43-F6), preslik je nepoznat.

---

## 3. Testovi u ovoj sesiji (1 jezgra)
Svi testovi: model P = C ∓ K i **Atbash-kompozicija** P = 28 − (C ∓ K). Atbash se testira kao sken na C′ = 28 − C s oba predznaka. Uz to retry (q = 0,8075), pozitivna kontrola i nula iste duljine i istog modela, Gumbel i Bonferroni.

**A — Diffie-Hellman tip** (specifikacija 2013. `DH p`): k_i = g^i mod p, p ∈ {3301, 1033, 761, 509, 503, 167}, **svi** primitivni korijeni (2.008), preslikavanje mod 29 i odbacivanje. Analitički filtar: unigram ≈ 28, Δ ≈ 27 (prolazi kao slučajni ključ). Model G (jedan ključ kroz LP2, `_e48_scan`, prošireni DP).
- Kontrole: z 33,5 / 42,6 (p = 3301), 31,3 / 26,6 (p = 509).
- **16.064 testa**: z sredina +0,02, sd 0,98, max 5,12 (p = 503, g = 296, mod, Atbash); Gumbel p 0,0013 → × 16.064 = 1.
- → **ODBAČENO U TESTIRANOM MODELU** (samo model G; po stranici nije testirano).

**B — veliki Cicadini brojevi u bazi 29** (`BASE29`, 2013.): payload str. 49–51 (BE/LE, 422 znamenke), AN END hash (BE/LE), P.S. 2012, RSA 2014 n/p/q, kolačići 167/761, moduli PGP ključa 7A35090F (glavni ključ i podključ, 844 znamenke) i 3 hash-block payloada (1.632 znamenke). Ukupno 15 brojeva × MSD/LSD, kao periodički ključ.
- (B1) E51 po stranici, svaki pomak, kvadrigram. Kontrole: str. 20 z 60,5 / 60,4, str. 49 (66 runa) z 22,4 / 22,4.
- **6.600 testova**: z sredina +0,01, sd 1,01, max 4,77; najbolja tri imaju Gumbel p 0,0035–0,0058 (200 nula) → × 6.600 = 1. Dekodirano LM −8,3 do −8,6 = šum.
- (B2) model G, 120 testova: max z 2,80, Gumbel p 0,021 → × 120 = 1.
- → **ODBAČENO U TESTIRANOM MODELU.**

**C — φ(n), σ(n), φ(n) − 1 mod 29 s proizvoljnim početkom** („THE TOTIENT FUNCTION IS SACRED”; E24/E29 pokrili su samo pomake 0–499). Filtar: unigram 28–32, Δ ≈ 27 (prolazi).
- (C1) model G, n₀ ≤ 2·10⁶. Kontrola z 40,7. 12 testova: max z 1,67, Gumbel p 0,06 → × 12 = 0,72. → **ODBAČENO U TESTIRANOM MODELU.**
- (C2) po stranici, n₀ ≤ 5.000 (ključ kreće ispočetka na svakoj stranici), E51 kvadrigram, 200 nula po stranici. Kontrola (str. 20, n₀ = 1501): z 70,0. **660 testova**: z sredina +0,00, sd 1,03, max 4,24 (str. 39, φ, Atbash, +1); Gumbel p 0,0016 → × 660 = 1. → **ODBAČENO U TESTIRANOM MODELU.**

---

## 4. Netestirani kandidati izvedeni iz obrazaca (rangirano)

**K1. `560.13` iz Cicada OS-a (118.818.811 B) — iscrpni sken.** NIJE TESTIRANO kod nas.
- **Nalaz:** lokalni `…/cij/2013/additional files/Cicada OS/cicados/DATA/560.13` (i `.rev`) je **Git LFS pokazivač od 134 B** (sha256 `db79072c…`). E49 je filtrom „≥ 1500 B” preskočio datoteku, a §64 je pogrešno navodi kao testiranu. To je upravo datoteka koju je Cicada 2013. koristila kao pad s eksplicitnim pomakom (obrazac D).
- Dukotah ju je testirao samo na 8 pomaka, a kasnije na 0,782 % pomaka (DLED R12-A1, R40-B3).
- Definicija: bajtovi `560.13` → mod / rej / b5, ±, izravno i Atbash, i obrnuto. Alat: `_e48_scan` (G) i `_e51_scan` (po stranici).
- Memorija: `_e48_scan` za L = 118 M treba nekoliko float64 nizova od ~1 GB → obrađivati u blokovima, kao `_e51_scan`. E51 treba ≈ 118 M × 55 × 2,8 s/M ≈ 5 h po jezgri po konfiguraciji.
- Preduvjet: izvor `archive.org/download/3301.iso/3301.iso/DATA%2F560.13` (prema Dukotahu); iz ove sesije je **blokiran (proxy 403)**, pa treba korisnikovo odobrenje.
- Očekivano: vjerojatno negativno (Dukotahov djelomični negativ), ali to je kandidat s najjačim Cicadinim presedanom.

**K2. Atbash / Beaufort / Atbash+3 kompozicija za sve tokove iz E48–E51.** LP1 koristi Atbash (01.jpg) i Atbash+3 (06–09.jpg).
- E48–E51 testirali su samo P = C ∓ K.
- Definicija: skenirati C′ = 28 − C (Atbash), −C (Beaufort, P = K − C) i 2 − C (Atbash+3), svaki s oba predznaka.
- Alat: E51 (6) i (7) na C′, ≈ 2× trošak E51 `--full` po varijanti. Kod Dukotaha Atbash je pokriven samo za blobove i hash.
- Očekivano: negativno, osim ako je ključ među artefaktima.

**K3. Invertirani bitovi i obrnuti redoslijed bajtova** (onion 2014.: NOT + obrnuti JPEG; `.rev` datoteke 2013.).
- Za preslikavanje mod vrijedi (255 − b) mod 29 = 23 − (b mod 29). To je promjena predznaka uz Caesar 23, dakle **nije pokriveno**. Za rej i b5 nastaju novi tokovi.
- Obrnuti redoslijed u E48–E51 nije rađen, osim za `.rev` datoteke Cicada OS-a.
- Alat: E48 G + E51 (6) na transformiranim tokovima.

**K4. XOR parova Cicadinih datoteka** (Cicada je koristila XOR 4×).
- Prirodni parovi: `_560.00` ⊕ `560.17`, `560.13` ⊕ ostali, `761.MP3` ⊕ `_560.00`, `761.MP3` ⊕ Twitter feed (rezultat je Gematria JPEG, već artefakt).
- Provjereno ovdje: `folly` ⊕ `wisdom` = 0 (identične datoteke). XOR triju hash-block payloada = poznata poruka 2014. (prirodni jezik → nije ključ).
- Alat: `_e48_map` na XOR bajtovima, pa G i E51. NIJE TESTIRANO (§64, §74).

**K5. Neaditivna operacija XOR na 5-bitnom indeksu runa:** C = P ⊕ K, K ∈ 0–31 (preslikavanje b5); izlaz ≥ 29 → sljedeći element ključa (troši ključ), plus collision-retry.
- Statistički spojivo s E33 (C je uniforman na 0–28, Δ ravan), a izvedeno iz Cicadine sklonosti XOR-u.
- Treba novi Viterbi: dopušteni preskoci ključa ovise o P, kao kod retry uvjeta.
- NIJE TESTIRANO (spada u „neaditivne operacije”, §28/§35). Smislen samo s kandidatskim izvorima, dakle skup.

**K6. DH-tip po stranici** (dopuna testa A).
- E51 po stranici za najmanji primitivni korijen svakog p (Cicadin primjer `DH 23 → baza 5` koristi najmanji primitivni korijen), mod/rej, ±, Atbash.
- Jeftino: ≈ 48 tokova × 55 stranica; nula ≈ 15 min na 1 jezgri.

**K7. Ključ po stranici = hash identifikatora stranice** (motiv AN END: „a page that hashes to”).
- SHA-512 / Whirlpool od „0”…„54”, imena datoteka „17.jpg”…„71.jpg”, gematrijskog zbroja; CTR i chain; mod / rej; pomak 0.
- E25/E28 koristili su samo globalne tematske sjemenke. Alat: E51 sa stalnim pomakom 0 (vrlo jeftino). Niska apriorna vjerojatnost.

**K8. Tri onion „pre-page” 2048-bitna bloba** (markeri 761/1033/3301).
- Nisu lokalno dostupni. Dukotah ih je testirao kao bajtove (R44-P4), ne u bazi 29 i ne E51 skenom.
- Uklopilo bi se u test B. Niska vjerojatnost.

**K9. Ključ koji „stoji” > 3 %** (§74/4b) — već na popisu projekta, nije izveden ovdje.

Uz sve kandidate vrijedi: pravi ključ dao bi na stranici od 263 runa z ≈ 50 (§70). Kandidat bez z ≫ 7,5 (Gumbelov mod šuma za ~26.000 testova) i bez LM ≈ −4,7 je šum.

## 5. Ograničenja
- Wiki-tekstovi su preslika zajednice. Koraci označeni „izvor” nisu neovisno provjereni.
- Testovi A–C pretpostavljaju aditivnu šifru (i Atbash-kompoziciju), engleski Runeglish i retry q = 0,8075. Beaufort i Atbash+3 nisu pokriveni. A je samo model G; C2 samo n₀ ≤ 5.000.
- Nule po stranici u B i C imaju 100–200 replika; za najbolje kandidate B korišteno je izravno 200 nula.
