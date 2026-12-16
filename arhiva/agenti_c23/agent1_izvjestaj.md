# Revizija koda E51 (cicada_istrazivanje.py) — neovisni revizor (agent1)

Datum: 2026-12-09. Ništa u <repozitorij> nije mijenjano. Svi testovi su u
`<radni direktorij>/agent1/` (`h.py` učitava modul kako je zadano; `t1_lm.py` … `t8_part.py`).
Sve brojke ispod su iz tih stvarno pokrenutih skripti.

## A. Provjereno i ispravno (bez greške)

| točka | test | rezultat |
|---|---|---|
| 1. retry uvjet u `_e51_core` je inverz `_encrypt_retry` i `_e49_enc` (sg = ±1, r = 1, 2, 3, rub s < r, početak ključa na 0/1/2) | `t2_retry.py`: q = 1, ključ namješten tako da se na odabranim runama dogode točno r = 1/2/3 retry (uključujući r = 3 na runi 1 i r = 2 na runi 2 uz početak 0); šifrat identičan izlazu `_encrypt_retry` i `_e49_enc` u 12/12 slučajeva | u 7/12 slučajeva Viterbi točno pogađa kraj, početak, 100 % runa i broj retryja; ostalih 5 objašnjeno je u B3 (aproksimacija, ne greška uvjeta). Indeksi `Po[s−r+1]` s negativnim indeksom pogađaju samo stanja koja `s[s >= r]` ionako odbacuje |
| 2a. `_e51_lm` Witten-Bell | `t1_lm.py` | svi retci redova 1–4 zbrajaju se na 1,000000; neovisna rekurzivna WB implementacija na 20 konteksta: max |razlika| = 9,5·10⁻⁷ |
| 2b. indeksiranje LM-a (baza 30, simbol 29) | `t1_lm.py` | kontekst (?,?,?) = unigram, (?,?,x) = bigram[x], (?,a,b) = trigram — sve True |
| 2c. povijest H (NX, Hn kod retryja) | `t2`, `t3` | istinit put se boduje točno onako kako ga boduje neovisni brojač povijesti (gdje Viterbi nađe pravi put, max = istinit put do 0,01 nat) |
| 3. blokovna obrada `_e51_scan` | `t4_block.py`: 41 slučaj, blokovi 256/1000/1024/4096 (i preklop 3n > blok), zadnji blok od 1 stanja, pravi tekst preko granice bloka, periodični ključ (izjednačenja) | (vrijednost, argmax) identični `_e51_core` u 41/41 |
| 4. `_e51_path` | `t2` | gdje je put jednoznačan: početak točan (0, 1, 2, 5000), 100 % runa, broj retryja točan; i uz `lo > 0` |
| 5a. nula uvijek sa sg = −1 | `t5_misc.py (a)`: `_e51_scan(C,k,+1) == _e51_scan(C,(−k) mod 29,−1)` | 10/10 identično → za uniformni slučajni ključ nula je ista za oba predznaka (egzaktno) |
| 5b. ddof u `_e51_grid` | čitanje koda | faktor √(nr/(nr−1)) je ispravan za skupni sd s procijenjenom sredinom po stranici; ponovljen sd 19,56 za L = 2000 (zapis §72: 19,6) |
| korpus LM-a | grep | `baseline-text.txt` = Rat i mir (Tolstoj); LP1 nije u korpusu (kontrola nije precijenjena tim putem) |

## B. Nalazi

### B1. POTVRĐENA GREŠKA (mala): zadnjih 9 simbola ključa nikad nisu kraj puta — `_e51_core`/`_e51_scan`, `L = len(k) − n − 8`
- Stanja s = 0 … L−1; rune koriste K[s+i] ≤ len(k) − 10. Ako stranica koristi dio ključa koji završava unutar zadnjih 9 simbola izvora (npr. ključ = **kraj datoteke**), pravi put ne postoji u skenu.
- Test `t5_misc.py (b)` (str. 20, 269 runa, bez retryja, ključ 3000):
  `zadnjih 0/4/8 simbola neiskorišteno → max −1821/−1787/−1811 na krivom s → PROPUŠTEN`; `9/12 → max −487,3 na pravom s → NAĐEN`.
  Ključ duljine točno n: `ValueError: negative dimensions are not allowed`.
- Udio izgubljenih početaka = 9/(len − n + 1): 0,31–0,74 % za ključeve 1500–3000; 1,2 % za payload od 991 simbola (mod). Slučaj „stranica = zadnji bajtovi datoteke” je međutim prirodan kandidat (npr. dodatak na kraju datoteke), pa je to sustavna rupa, ne samo statistički udio.
- Ozbiljnost: ne mijenja brojke §70–§74, ali tvrdnja „bilo koji pomak” nije doslovno točna (rupa ≤ 9 + broj retryja pozicija na kraju svakog izvora). Nule imaju isto ograničenje → z/p nisu pristrani.
- Ispravak: u `_e51_core` `L = len(k) − n + 1` (ili bar `−n`); `_e51_path` već uzima `+16` pa treba `ks = k[lo:min(len(k), s_end+n+16)]` i `L = len(ks) − n + 1`; uz to jasna poruka/preskok za len(k) < n. Ponoviti samo top-kandidate i/ili posebni sken zadnjih ~300 simbola svakog izvora (jeftino).

### B2. POTVRĐENO (kalibracija, ne mijenja zaključke): skupni sd preko stranica u `_e51_grid` (redak `SD = …`, korišteno u (6) i (7))
- `t6_sd.py` (isti ključevi/sjemenke kao `_e51_grid`, L = 2000, 40 × 55): skupni sd 19,56, ali sd po stranici 10,8–30,1 (korelacija s duljinom stranice r = 0,62). Str. 49 (66 runa) 11,9 (omjer 0,61), str. 54 (76) 10,8 (0,55), str. 0 (262) 30,1 (1,54). sd z-a po stranici je dakle 0,55–1,54 umjesto 1.
- Posljedice: (i) z u (6)/(7) nije standardiziran po stranici; duge stranice s velikim sd imaju napuhan z, kratke ispuhan → izbor top-3 za izravnu provjeru pristran je prema dugim stranicama. (ii) Slaganje „max 7,41 ≈ Gumbelov mod 7,49” (§72) ovisi i o toj mješavini skala, nije čista potvrda Gumbelovog modela. (iii) Snaga u (6)/(7) za kratke stranice manja je od navedene: `t8_part.py` str. 49 (66 runa), cijela stranica pravi tekst: z po sd stranice 21,7 (min 20,1), ali sa skupnim sd 19,56 samo **13,2 (min 12,2)**. To je još iznad maksimuma šuma (~7,4), pa pravi ključ ne bi bio propušten, ali tvrdnja „z ≥ 17” vrijedi za E51(4) (nula po stranici), ne za z u (6)/(7).
- Ispravak: sd po stranici (npr. SD_p(L) = SD(L) · omjer_p iz mreže 2·10³ s 40 ponavljanja) ili izravno više ponavljanja po stranici.

### B3. POTVRĐENO (svojstvo metode, malo): Viterbi s jednom poviješću po stanju nije egzaktan
- Za svako s čuva se samo povijest najboljeg puta, pa istinit put može biti odbačen u korist puta s drugom poviješću. `t2_retry.py`, sg +1, n 66, početak 0 s namještenim r = 3 na runi 1 i r = 2 na runi 2: max −175,21 < istinit put −163,40 (gubitak 11,8 nat), put počinje na 5 i dekodira 97 % runa. U drugim slučajevima s retryjima na početku nađen je put s **višom** ocjenom od istinitog (npr. −582,73 > −583,41): prva runa se zamijeni sljedećom (K[j0+t] = kolizijska vrijednost) i izbjegnu se kazne r·log q — dvoznačnost na početku stranice, ne greška.
- Prirodni retry (`t3_nat.py`, 60 kontrola, q = 0,8075, 273 retryja): gubitak > 0,01 nat u 2/60, najveći 2,74 nat; argmax = pravi kraj u 59/60. Prema razlici od ~+1000 nat za pravi ključ to je zanemarivo.
- Ispravak nije nužan; ako se želi egzaktno: stanje (s, zadnje 3 rune) samo za retry grane ili beam od 2–3 povijesti po s.

### B4. SUMNJA / NEPOTVRĐENO: ekstrapolacija sredine nule izvan mreže (L > 2·10⁶, do 9.701.724 = MP3 b5)
- `t7_extra.py` (mreža s istim sjemenkama kao `_e51_grid`, pa izravno L = 9.701.724):
  str. 54: izmjereno −398,7 ± 2,0 (12 nula), ekstrapolirano −395,4 (razlika −3,3);
  str. 19: −1727,9 ± 5,3 (6 nula), ekstrapolirano −1745,6 (**+17,8**);
  str. 0: −1670,6 ± 6,9 (6 nula), ekstrapolirano −1673,9 (+3,3).
- Nema jednoznačnog sustavnog pomaka; dominira šum mreže (8 ponavljanja na 2·10⁶ → SE sredine po stranici ≈ 3–5 nat, a ekstrapolacija na 9,7 M množi tu pogrešku s ≈ 1,7). Za str. 19 to je ≈ +1,4 z (napuhano) za najdulje ključeve. Na konačne odluke ne utječe (kandidati se provjeravaju izravnom nulom iste duljine), ali utječe na rangiranje.
- Prijedlog: dodati točku mreže ~10⁷ ili više ponavljanja na 2·10⁶.

### B5. SUMNJA (NEPOTVRĐENO): nula s uniformnim ključem naspram neuniformnog („mod” bajtova)
- `t8_part.py`: str. 20, L = 2000, 40 nula s ključem `bajt mod 29`: −1837,4 ± 24,1 naspram uniformne −1832,8 ± 17,1 (razlika sredina −1,21 SE). Sredina se ne razlikuje značajno; sd je veći, ali uz 40 ponavljanja to nije dokazano. Ne mijenja zaključke (izravna nula je isto uniformna, ali pravi ključ daje ~+50 sd).

### B6. Granice modela (nisu greške koda, ali odgovor na pitanje 6 „kad bi pravi ključ bio propušten”)
- Ključ ispočetka usred stranice (dva dijela ključa na jednoj stranici): `t8_part.py`, str. 20 (269 runa): pravi tekst na 1/2 stranice z 32,0 (min 28,8), na 1/3 z 17,8 (min 14,4) → nađen; str. 49 (66 runa): 1/2 (33 rune) z 5,7 (min **2,2**), 1/3 (22 rune) z 1,7 (min **−0,8**) → **propušten**. Dakle ako se ključ resetira unutar kratke stranice ili se granica sekcije ne poklapa s '%' granicom, dijelovi < ~40 runa nisu pokriveni.
- Retry preko granice stranice (runa 0 stranice ponovljena prema zadnjoj runi prethodne): pomak to apsorbira — nema gubitka (runa 0 nema retry u skenu, ali s₀ je slobodan).
- r ≥ 4 retryja: vjerojatnost po runi (q/29)⁴ = 6,0·10⁻⁷ — zanemarivo.
- Ključ koji „počinje prije početka toka”: ne postoji u modelu neprekinutog ključa; ciklički (omotani) izvor nije modeliran — stranica koja prelazi kraj izvora u njegov početak propuštena je (povezano s B1).
- Stranice < 30 runa: u LP2 ih nema (66–277).
- Poznate granice iz §74 (ključ stoji > 3 %, preskok > 3) ostaju.

### B7. Sitnice (bez učinka)
- `cmd_e51` (4): `nl.std(0)` s ddof = 0 (200 nula → 0,25 % razlike).
- `_e51_check`: iste sjemenke nula (900000+i) za sve kandidate iste duljine/stranice → koreliranе p-vrijednosti, nije pristranost.
- `_e51_own`: preslikavanje stranica → slika (17+p / 18+p) isto je kao u E48(4) (redak 1807); samo preslikavanje stranica↔slika nisam neovisno provjerio (nema OCR-a).

## C. Zaključak za §70–§74
Nijedan nalaz ne poništava zaključke ODBAČENO U TESTIRANOM MODELU iz §71–§73: jezgra (retry uvjet, LM, povijest, blokovi, put) je ispravna. Potvrđene greške: B1 (rupa od zadnjih 9 simbola svakog izvora; to treba navesti kao granicu ili ispraviti i ponovno skenirati samo krajeve izvora) i B2 (z u (6)/(7) nije standardiziran po stranici; snaga za kratke stranice u tim koracima ≈ z 12–13, ne 17). B3/B4 su male netočnosti metode/kalibracije.

## Što NIJE pokrenuto
- Ponovni izvod `e51`/`e51 --full` (zabranjeno trajanjem i resursima); ispravci nisu testirani u izvornoj datoteci.
- Točan skup 478 tokova (`glob_f`) nisam ponovno izračunao; najveća duljina ključa (9.701.724) izračunata je samo za MP3 b5.
