# Filozofski sadržaj Liber Primusa (LP1 i riješeni dijelovi LP2) i testabilne hipoteze za LP2

Agent 3 · 2026-12-09 · radna mapa `<radni direktorij>/agent3/` (skripte `t1.py`–`t13.py`, `rg.py`, `load.py`)
Kategorije: POTVRĐENO · REPRODUCIRANO · ODBAČENO U TESTIRANOM MODELU · NEPOTVRĐENO · POTENCIJALNO ZANIMLJIVO · NIJE TESTIRANO.
Za svaku tvrdnju o izvoru navodim razinu: **[D]** doslovno podudaranje (provjereno u ovoj sesiji), **[T]** razumno tumačenje, **[N]** nagađanje.

---

## 0. Sažetak

1. **Teme.** Riješeni tekst je jedna kratka doktrina u pet slojeva: (i) epistemologija (*vjeruj samo onom što znaš*: WARNING, AN INSTRUCTION), (ii) hodočašće prema unutra i „kraj jastva” (WELCOME, PARABLE), (iii) „circumference” kao granica ega, koja je i „glas” unutarnjeg monologa (KOAN 2, LOSS OF DIVINITY, PARABLE), (iv) tri ponašanja koja oduzimaju „primality → divinity”: potrošnja, čuvanje, pripadanje dogmi (LOSS OF DIVINITY, SOME WISDOM), (v) sakralnost brojeva i šifriranja (SOME WISDOM: *the primes / the totient function are sacred, all things should be encrypted*).
2. **Izvori.** Doslovnih citata je malo i kratki su: Blake (*For every thing that lives is Holy* → FOR ALL THAT LIVES IS HOLY), biblijski idiom *a law unto themselves* (Rim 2,14 → YOU ARE A LAW UNTO YOURSELF), popularna lažna parafraza Kalama sutte (*Believe nothing…* → A WARNING). Crowleyjev *Liber AL* doslovno stoji iza zagonetke iz 2013. Emersonov esej *Circles* daje cijelu sliku kruga i opsega (*circumference*) te igru *eye*/I. Singerov *The Untethered Soul* (2007) ima istu poantu kao KOAN 2. Kvantitativno (n-gram preklapanje s 85 lokalnih korpusa) LP1 **nije kolaž citata**: nijedan korpus nema više preklapanja od generičke engleske proze.
3. **Najvažniji most prema ključu:** u LP1 je **filozofski sadržaj sam ključ**. To su DIVINITY (WELCOME), CIRCUMFERENCE/FIRFUMFERENFE (KOAN 2 o „glasu opsega”) i φ(p) za AN END, što je doslovno SOME WISDOM: *the primes are sacred, the totient function is sacred*. Poruka iz 2016. kaže: *its words are the map, their meaning is the road, and their numbers are the direction*. No §42/E33 isključuje svaki prirodni jezik kao running key. Zato su opravdane samo hipoteze o **visokoentropijskim izvedbama** iz tih riječi i brojeva.
4. **Novi kvantitativni nalazi (bez ključa, jer pri OTP-u procure samo granice riječi i rečenica):**
   - LP2 je **prozni**, a ne aforistički tekst: medijan je 12 riječi po rečenici (LP1 6; Emerson 14; W&P 11).
   - Učinak prostih zbrojeva rečenica u LP1 postoji **samo u kratkim rečenicama**: ≤ 8 riječi 0,57 (n = 70), ≥ 9 riječi 0,16 (n = 32). Validator treba ograničiti na kratke rečenice.
   - Uzorci duljina riječi: LP2 **ne ponavlja** rečenice ni naslove iz LP1 i **nema refrena** tipa KOAN 1.
   - **Nijedan engleski registar** (ni filozofski, ni ezoterični), a ni latinski ne objašnjava manjak dvorunskih riječi.
   - 11 crvenih naslova ima uzorke koji ne odgovaraju nijednom naslovu iz LP1.
   - **E51 jezični model ne koristi granice riječi.** 99 jednorunskih riječi (u LP1 uvijek A/I) i 465 dvorunskih (top-20 ≈ 95 % u engleskom) daju neiskorišten crib-signal, analitički z ≈ 87 za cijeli LP2.

---

## 1. Što je pokrenuto (pravilo 1)

| skripta | što | ulaz |
|---|---|---|
| `t2.py` | transliteracija svih `solved_*.txt` (relikd) u latinicu, učestalost riječi | relikd pages |
| `t3.py` | doslovna pretraga u lokalnim tekstovima (Emerson I/II, Self-Reliance, Crowley *Liber AL*, *Book of Lies*, Upanišade, *Gospel of Buddha*, Blavatsky…) | Dukotah `data/keys/armada18/19` |
| `t4.py` | n-gram (3/4) preklapanje LP1 engleskog s 85 korpusa + gustoća tematskih riječi | isto + relikd `baseline-text` |
| `t5.py`, `t6.py`, `t8.py`, `t13.py` | struktura rečenica, LP1-rečenice/naslovi u LP2 (uzorci duljina riječi), refreni, nule (W&P isječci, 60–200 ponavljanja, MERGE2-nula iz §13) | runes-text (krisyotam), relikd |
| `t9.py` | točni uzorci duljina riječi crvenih naslova (položaji iz §57) | runes-text |
| `t10.py` | raspodjela duljina riječi LP2 naspram 85 korpusa, uključujući latinsku *Eneidu* (pretvorba po §7) | korpusi |
| `t7.py` + `rg.py` | runski pravopis (§7: ING/NG→ᛝ, IO/IA→ᛡ, TH, EO, EA, AE, OE; V→U, K→C, QU→CW), broj runa i gematrijski zbroj kandidata za crib | — |
| `t11.py`, `t12.py` | prosti zbrojevi rečenica po duljini rečenice (LP1), jednorunske i dvorunske riječi, Poissonova ekstrapolacija | relikd |
| web | 6 pretraga (Blake, Singer, Emerson/Dickinson, Kalama, Lilly, Rim 2,14, Shaw). **WebFetch i gutenberg.org nedostupni** (mrežna pravila sesije), pa web-tvrdnje počivaju na sažecima pretraživača, ne na izvornom tekstu | — |

Nisam pokretao naredbe iz `cicada_istrazivanje.py` (samo `exec` definicija za `segments`, `words`, `LAT`, `PRIMES`, `corpus_words`, `word_to_key`). Nijedan sken (E48/E51) nije pokrenut; za sve hipoteze u §5 test je **NIJE TESTIRANO**, osim ako je izričito drugačije navedeno.
**Napomena o postupku:** u jednom koraku `load.py` je zbog `os.chdir` zapisao `sents.pkl` u korijen projekta. Datoteku sam odmah premjestio u radnu mapu (`git status` sada pokazuje samo `M cicada_istrazivanje.py`; tu izmjenu nisam napravio ja, postojala je od prije).

---

## 2. Teme po sekcijama (doslovni tekst iz relikd transkripcije)

| sekcija | ključne rečenice | tema |
|---|---|---|
| A WARNING | BELIEVE NOTHING FROM THIS BOOK EXCEPT WHAT YOU KNOW TO BE TRUE · TEST THE KNOWLEDGE · FIND YOUR TRUTH · EXPERIENCE YOUR DEATH · DO NOT EDIT OR CHANGE THIS BOOK … EITHER THE WORDS OR THEIR NUMBERS · FOR ALL IS SACRED | epistemička autonomija; **riječi i brojevi su sveti** (integritet teksta = integritet gematrije) |
| WELCOME | WELCOME PILGRIM TO THE GREAT JOURNEY TOWARD THE END OF ALL THINGS · … AN END TO ALL STRUGGLE AND SUFFERING, YOUR INNOCENCE, YOUR ILLUSIONS, YOUR CERTAINTY AND YOUR REALITY · … AN END TO SELF · JOURNEY DEEP WITHIN AND YOU WILL ARRIVE OUTSIDE · LIKE THE INSTAR IT IS ONLY THROUGH GOING WITHIN THAT WE MAY EMERGE | hodočašće prema unutra, prestanak patnje, kraj jastva; cikadin *instar* |
| WISDOM (u WELCOME) | YOU ARE A BEING UNTO YOURSELF · YOU ARE A LAW UNTO YOURSELF · EACH INTELLIGENCE IS HOLY · FOR ALL THAT LIVES IS HOLY · (AN INSTRUCTION) COMMAND YOUR OWN SELF | autonomija, svetost svega živog |
| SOME WISDOM | THE PRIMES ARE SACRED · THE TOTIENT FUNCTION IS SACRED · ALL THINGS SHOULD BE ENCRYPTED · KNOW THIS + kvadrat (zbrojevi 1033, §20) | sakralna matematika, kriptografija (RSA: prosti brojevi + φ) |
| A KOAN (1) | „WHO ARE YOU WHO WISHES TO STUDY HERE” (7×) · ime / zanimanje / vrsta / „A CONSCIOUSNESS INHABITING AN ARBITRARY BODY” odbijeni · na kraju šutnja → WELCOME TO COME STUDY · AN INSTRUCTION: DO FOUR UNREASONABLE THINGS EACH DAY | samoispitivanje („tko si ti?”); identitet ≠ etikete; šutnja kao odgovor (zen) |
| THE LOSS OF DIVINITY | THE CIRCUMFERENCE PRACTICES THREE BEHAVIORS… CONSUMPTION · PRESERVATION · ADHERENCE (WE FOLLOW DOGMA… OR WE FOLLOW REASON… TO BELONG IS DEATH) · … LOSE OUR PRIMALITY AND THUS OUR DIVINITY · SOME WISDOM: AMASS GREAT WEALTH · NEVER BECOME ATTACHED TO WHAT YOU OWN · BE PREPARED TO DESTROY ALL THAT YOU OWN · AN INSTRUCTION: PROGRAM YOUR MIND · PROGRAM REALITY | „opseg” (ego) kao akter; tri prianjanja; **primality = divinity** (igra riječi prost/prvotan) |
| A KOAN (2) | THE I IS THE VOICE OF THE CIRCUMFERENCE · IT IS A VOICE INSIDE YOUR HEAD · … THE VOICE THAT JUST SAID YOU HAVE NO VOICE IN YOUR HEAD IS THE I · AND THE STUDENTS WERE ENLIGHTENED | ego = unutarnji monolog = opseg |
| AN INSTRUCTION (229) | QUESTION ALL THINGS · DISCOVER TRUTH INSIDE YOURSELF · FOLLOW YOUR TRUTH · IMPOSE NOTHING ON OTHERS · KNOW THIS + kvadrat (zbroj 3301, §20) | autonomija + nenametanje |
| AN END (LP2 56) | WITHIN THE DEEP WEB THERE EXISTS A PAGE THAT HASHES TO [512-bit] · IT IS THE DUTY OF EVERY PILGRIM TO SEEK OUT THIS PAGE | hash kao kanonska Cicadina operacija; hodočašće u mreži |
| PARABLE (LP2 57) | LIKE THE INSTAR TUNNELING TO THE SURFACE · WE MUST SHED OUR OWN CIRCUMFERENCES · FIND THE DIVINITY WITHIN AND EMERGE | sažetak cijele doktrine: presvlačenje opsega → izlazak |

Poruke (Dukotah `pgp/messages`, doslovno): 2014 *Hello. Your enlightenment awaits you*; 2014 *Let the text guide you*; 2013 *The key is all around you*, *knock on the sky and listen to the sound*; 2012 *The key has always been right in front of your eyes*; **2016** *The path lies empty; epiphany seeks the devoted. Liber Primus is the way. Its words are the map, their meaning is the road, and their numbers are the direction. Seek and you will be found.*

Najčešće sadržajne riječi u riješenom tekstu (735 riječi, `t2.py`): MASTER 11, STUDY 7, THINGS 7, WITHIN 6, VOICE 5, WISHES 5, DIVINITY 4, INSTRUCTION 4, STUDENT 4, ENOUGH 4, FIND 4, END 4, OWN 4.

---

## 3. Izvori: tvrdnja → dokaz → status

| tvrdnja | dokaz | razina / status |
|---|---|---|
| **Blake, *The Marriage of Heaven and Hell*, „A Song of Liberty”:** *For every thing that lives is Holy* → LP: FOR ALL THAT LIVES IS HOLY | web pretraga (Britannica i drugi izvori navode završni stih *A Song of Liberty*). Lokalno nemam Blakeov tekst | **[D] gotovo doslovno** (1 riječ razlike); POTENCIJALNO ZANIMLJIVO kao izvor |
| Blake, MHH: *Reason is the bound or outward circumference of Energy* → LP „circumference” kao granica koja ograničava (THE CIRCUMFERENCE PRACTICES THREE BEHAVIORS…; ADHERENCE: WE FOLLOW DOGMA… OR … REASON) | rečenica potvrđena web pretragom (više izdanja) | rečenica **[D]** postoji; veza s LP **[T]** (isti pojam *circumference* kao granica; LP odbacuje i razum kao pripadanje) |
| **Emerson, *Circles* (1841):** *The eye is the first circle; the horizon which it forms is the second…*; *It is the highest emblem in the cipher of the world*; *…a circle whose centre was everywhere and its circumference nowhere*; *There is no outside, no inclosing wall, no circumference to us*; *Over-Soul*: *…from our remote station on the circumference instantaneously to the centre of the world* | **lokalno provjereno** (`emerson_essays_first_series.txt`, `t3.py`) | rečenice **[D]**. Veza s KOAN 2 (THE I IS THE VOICE OF THE CIRCUMFERENCE; *eye*/I igra) i PARABLE (SHED OUR OWN CIRCUMFERENCES) je **[T]**. *Cipher of the world* **[T]** |
| **Emerson, *Self-Reliance*:** *Nothing is at last sacred but the integrity of your own mind* → DISCOVER TRUTH INSIDE YOURSELF / FOR ALL IS SACRED | lokalno provjereno; n-gram preklapanje SR–LP1 = 1 četvorka (W&P 21 na 572 k riječi) | **[T]** tematsko, ne frazno. *The soul is no traveler* (SR) **proturječi** slici hodočašća |
| Dickinson, pismo Higginsonu 1862.: *My Business is Circumference* | web | **[T]**: pojam je u američkoj transcendentalističkoj tradiciji; nema doslovne veze |
| **Singer, *The Untethered Soul* (2007), pogl. „The Voice Inside Your Head”:** čitatelj koji kaže *„I don't have any voice inside my head!”* – *that's the voice we're talking about* → KOAN 2: THE VOICE THAT JUST SAID YOU HAVE NO VOICE IN YOUR HEAD IS THE I | web, samo sekundarni izvori (citat nisam provjerio u knjizi) | **[T] jaka strukturna podudarnost** (isti obrat); POTENCIJALNO ZANIMLJIVO kao izvor (2007 < 2014) |
| **Rim 2,14 (KJV)** *these, having not the law, are a law unto themselves* → YOU ARE A LAW UNTO YOURSELF | web (bible.com KJV) | **[D] idiom**; Crowley: *Every man and every woman is a star* (lokalno, *Liber AL* I:3) → YOU ARE A BEING UNTO YOURSELF **[T]** |
| **Crowley, *Liber AL*, Comment:** *The study of this Book is forbidden. It is wise to destroy this copy after the first reading.* → zagonetka 2013: *A book whose study is forbidden / Once dictated to a beast; / To be read once and then destroyed* | lokalno (`crowley_book_of_the_law_hermetic.txt`) + Dukotah `2013-01-opening-book-code.asc` | **[D] POTVRĐENO** (za puzzle 2013, ne za LP tekst) |
| Kalama sutta (popularna lažna parafraza *Believe nothing, no matter where you read it… unless it agrees with your own reason*) → A WARNING: BELIEVE NOTHING FROM THIS BOOK EXCEPT WHAT YOU KNOW TO BE TRUE | web (Thanissaro *Lost in Quotation*, Lion's Roar, Wikipedia): parafraza je moderna i nije u Pali tekstu | **[D] parafraza**; LP koristi baš popularnu, „internetsku” verziju |
| Budizam: END TO ALL STRUGGLE AND SUFFERING (dukkha), AN END TO SELF (anattā), NEVER BECOME ATTACHED TO WHAT YOU OWN (upādāna) | tematski; *Gospel of Buddha* (lokalno) ima *bodily conditions which spring from attachment are painful* | **[T]** |
| Zen koan i samoispitivanje (Ramana Maharshi, „Who am I?”) | žanr „A KOAN” je doslovan; Ramana nije provjeren u sesiji | žanr **[D]**, Ramana **[N]** |
| Shaw, *Man and Superman*: *the unreasonable one persists… all progress depends on the unreasonable man* → DO FOUR UNREASONABLE THINGS EACH DAY | web: Shawova rečenica postoji, izraz „four unreasonable things” nije nađen ni u jednom izvoru | **[N]** |
| Lilly, *Programming and Metaprogramming in the Human Biocomputer* (1968) → PROGRAM YOUR MIND · PROGRAM REALITY | web (knjiga i pojam postoje) | **[N]/[T]** |
| Gnosticizam („božanska iskra unutra”, Evanđelje po Tomi) → FIND THE DIVINITY WITHIN | nije provjereno u sesiji | **[N]** |
| Matej 7,7 *Seek, and ye shall find* → 2016: *Seek and you will be found* (obrat) | opće poznato, nije provjereno u sesiji | **[T]** |
| Biologija cikade: *instar*, *emergence*; periodične cikade 13/17 godina (prosti brojevi) → THE PRIMES ARE SACRED; 5 nimfalnih stadija ↔ lag-5 | opće znanje, **nije provjereno u sesiji** | **[N]** |
| Cypherpunk etos → ALL THINGS SHOULD BE ENCRYPTED; *deep web*, hash | tematski | **[T]** |

**Kvantitativni test „je li LP1 kolaž citata” (`t4.py`).** 607 trigrama i 650 četvorki iz LP1 (svaka s barem jednom sadržajnom riječi) traženo je u 85 korpusa. Najviše preklapanja po √N imaju Grimm (12 četvorki), Dracula (12) i W&P (21). Sve su to generičke pripovjedne fraze (*he went to the door*, *thought for a moment*, *after a long pause*). Emerson I ima 3, Self-Reliance 1, *Liber AL* 0, Upanišade 0, Blavatsky 10. → **NEPOTVRĐENO** da je LP1 sastavljen od citata iz ijednog od tih korpusa. Tekst je **izvorna kompozicija s kratkim, odabranim odjecima** (Blake, Rim 2,14, Kalama-parafraza). Blake nije u lokalnim korpusima. Ograničenje: popis korpusa je Dukotahov; Singer, Dickinson, Blake, Ramana i Watts nisu lokalno dostupni.

**Za ključ najvažnije: sadržaj ↔ ključ u LP1** (iz §2 zapisa + tekst):

| sekcija | ključ | filozofski izvor ključa u samom tekstu |
|---|---|---|
| WELCOME | DIVINITY (Vigenère) | PARABLE / LOSS OF DIVINITY: FIND THE DIVINITY WITHIN |
| KOAN 2 | FIRFUMFERENFE = CIRCUMFERENCE s F umjesto C | KOAN 2: THE I IS THE VOICE OF THE CIRCUMFERENCE |
| AN END | φ(pₙ) | SOME WISDOM: THE PRIMES ARE SACRED · THE TOTIENT FUNCTION IS SACRED |
| (sve) | — | 2016: *words are the map … numbers are the direction*; A WARNING: *the words or their numbers* |

→ **[T]** Autori su ključeve birali **iz pojmova koje tekst izriče kao svete**. Za LP2 to vodi na hipoteze iz §5 (a). Ograničenje: §42/E33 isključuje svaku riječ ili tekst izravno kao running key (i Vigenère s riječju kao periodičkim ključem, §45: period ≤ 40). Riječ zato može biti samo **sjemenka** visokoentropijskog toka.

---

## 4. Novi kvantitativni nalazi (neovisni o ključu)

Pri aditivnoj šifri s ključem nalik OTP-u (§61.3) jedine informacije o otvorenom tekstu bez ključa su **granice riječi (`-`), rečenica (`.`) i odlomaka (`&`, `$`)**. Pretpostavka svih nalaza ispod: granice u ciphertextu su granice otvorenog teksta (u LP1 to vrijedi; za LP2 vidi MERGE2, §13).

### 4.1 LP2 je prozni tekst — POTVRĐENO (opisno)
| | rečenica | riječi/rečenici (medijan / sredina) | rune/rečenici (medijan) | ≤ 8 riječi | ≥ 20 riječi |
|---|---|---|---|---|---|
| **LP2** | 175 | **12 / 16,7** | 54 | 0,38 | 0,35 |
| LP1 riješeni | 102 | 6 / 7,3 | 25 | 0,69 | 0,05 |
| W&P | 5.000 | 11 / 14,3 | 44 | 0,41 | 0,26 |
| Emerson, *Self-Reliance* | 634 | 14 / 16,1 | 54 | 0,25 | 0,28 |

LP2 po duljini rečenica nalikuje esejističkoj prozi (Emerson), a ne aforizmima i koanima LP1. Raspodjela je široka: 24 rečenice imaju 1–3 riječi (naslovi, kratki iskazi), a 13 ih ima ≥ 40 riječi.

### 4.2 Prosti zbrojevi rečenica ovise o duljini rečenice (LP1) — POTENCIJALNO ZANIMLJIVO (post hoc)
| duljina rečenice (riječi) | n | udio prostih zbrojeva |
|---|---|---|
| 1–4 | 40 | **0,57** |
| 5–8 | 30 | **0,57** |
| 9–12 | 18 | 0,11 |
| 13–40 | 14 | 0,21 |

(nula ≈ 0,13–0,15, §5/§8). Autori su očito podešavali **kratke** rečenice. Posljedice za LP2:
- validator na svih 175 rečenica očekuje ≈ 0,38·0,57 + 0,62·0,15 ≈ **0,31**, ne 0,44 (gruba procjena);
- ograničen na rečenice ≤ 8 riječi (≈ 66 u LP2) očekuje ≈ 0,57 naspram 0,13, z ≈ 10,6 umjesto ≈ 7,1 (binomna procjena).

Prijedlog **H5** u §5. Ograničenje: n je malen, a podjela po duljini određena je nakon gledanja podataka. Treba je potvrditi kao unaprijed fiksirano pravilo na drugim dijelovima LP1, npr. po sekcijama.

### 4.3 Nijedan registar ne objašnjava manjak dvorunskih riječi (§13) — ODBAČENO U TESTIRANOM MODELU
Raspodjela duljina riječi (1–10+ runa) LP2 naspram 85 korpusa, svaki sa 40.000 riječi pretvorenih po §7 (`t10.py`, χ² homogenosti, df 9). LP2: 1-runskih 3,4 %, 2-runskih 15,9 %, prosjek 4,42.
- Najbliži: Milton, *Paradise Regained* (stih), χ² = 79,7, 2-runskih 21,0 %; W&P 91,9 (21,7 %).
- Filozofski i ezoterični registri su **dalje**: *Self-Reliance* 148, *Gospel of Buddha* 195, Emerson I 198, Upanišade 217, *Book of Lies* 250, *Liber AL* 282, Blavatsky 314–333 (26–30 % dvorunskih).
- **Latinski** (Vergilije, *Eneida*): χ² = 1.645; 2-runskih 8,3 %, 1-runskih **0,4 %** (LP2 3,4 %), prosjek 5,63.

→ „LP2 je napisan u stilu filozofskog izvora X” ne objašnjava E15; filozofska proza ima čak **više** dvorunskih riječi. **Latinski kao cjeloviti otvoreni tekst je isključen** samom raspodjelom duljina riječi (neovisno o ključu). Mehanizam E15 ostaje: MERGE2 (§13) ili namjerno izbjegavanje funkcijskih riječi. Ograničenje: drugi jezici (njemački, staroengleski, mješavine) nisu testirani; *Eneida* je stih.

### 4.4 LP2 ne ponavlja rečenice ni naslove iz LP1 — ODBAČENO U TESTIRANOM MODELU
- Svih 60 različitih LP1 rečenica s ≥ 5 riječi traženo je kao **kontinuirani uzorak duljina riječi** u cijelom LP2 (2.928 riječi): **2 pogotka**. Nula (60 W&P isječaka iste duljine): 0,8 ± 0,85, max 3; s MERGE2 (μ = 0,28) 0,72 ± 0,75.
- **Točno podudaranje cijele rečenice** (175 LP2 rečenica naspram LP1 rečenica, LP1 naslova i rečenica iz poruka 2012–2017; 30 dodatnih fraza): **0**, očekivano iz W&P 2,86 (P(0) ≈ 0,06).
- **Model koji je odbačen:** LP2 doslovno sadrži ≥ 4 LP1 rečenice od ≥ 5 riječi uz poštene granice riječi. Nije isključeno: parafraze, pojedinačni citati, rečenice s promijenjenom segmentacijom.

### 4.5 Nema refrena tipa KOAN 1 — ODBAČENO U TESTIRANOM MODELU
Ponovljeni uzorci duljina riječi (n-gram riječi) unutar LP2:

| n | LP2 | W&P nula (40) | LP1 (740 riječi) |
|---|---|---|---|
| 6 | 41 | 75,8 ± 26,1 | 42 |
| 7 | 11 | 12,8 ± 6,2 | 28 |
| 8 | **0** | 3,4 ± 2,9 (P(0) = 0,125; MERGE2 0,37) | **19** |
| 10 | 0 | 0,2 ± 1,0 | 6 |

LP2 je spojiv s engleskom prozom (nula nije značajna), ali **isključuje refren** od ≥ 8 riječi ponovljen više puta (KOAN 1 daje 19 ponovljenih osmorki na 740 riječi). → Crib „WHO ARE YOU WHO WISHES TO STUDY HERE” i dijaloška forma s refrenom su malo vjerojatni. Ograničenje: ako je MERGE2 slučajan, refren bi se različito segmentirao.

### 4.6 Crveni naslovi: uzorci duljina riječi (položaji iz §57, `t9.py`)
Naslov je uvijek **cijela prva rečenica** stranice (do `.`). Broj runa odgovara §57 (str. 0: 12 + inicijal, str. 3: 15 + 1 …).

| str. | uzorak (rune po riječi) | ukupno | primjeri koji odgovaraju uzorku [N] |
|---|---|---|---|
| 0 | (8, 5) | 13 | — |
| 3 | (2, 11, 3) | 16 | THE/AN/OF + 11 (PRESERVATION, UNREASONABLE, ENLIGHTENED) + 3 |
| 6 (runa 71) | (4, 1, 4, 2) | 11 | — |
| 8 | (4, 8) | 12 | SOME/KNOW + 8 (DIVINITY, YOURSELF, EPIPHANY, DECEPTION) |
| 15 (str. s Fibonaccijevim kvadratom) | (4, 5) | 9, zatim `&$` | analogno LP1 „KNOW THIS” (4, 3) prije kvadrata — ne odgovara |
| 23 | (2, 6, 3, 5) | 16 | THE ______ ARE _____ (npr. THE PRIMES ARE … (2,6,3,·)) |
| 27 | (3, 12, 4) | 19 | 12: CONSCIOUSNESS, INTELLIGENCE, PRESERVATION |
| 33 | (2, 8) | 10 | AN EPIPHANY, THE DIVINITY, AN EXERCISE, AN ARGUMENT |
| 33 (runa 91) | (3, 5) | 8 | — |
| 40 | (3, 5) | 8 | — |
| 54 | (1, 8) | 9 | **A** + 8 (A DOCTRINE, A PROPHECY, A PRACTICE …) |
| 53 (crveni odlomak, runa 128) | (5,4,4,11,2,3,2,6,5,5,2,2) | 51 | — |

**Nijedan uzorak nije jednak nijednom LP1 naslovu** (A WARNING (1,5), WELCOME (7), SOME WISDOM (4,6), A KOAN (1,4), THE LOSS OF DIVINITY (2,4,2,8), AN INSTRUCTION (2,10), AN END (2,3), PARABLE (7), KNOW THIS (4,3), CONSUMPTION (10), PRESERVATION (11), ADHERENCE (9), INTUS (5)) ni nijednoj rečenici iz poruke 2016. → „LP2 sekcije nose LP1 naslove” **ODBAČENO U TESTIRANOM MODELU** (poštene granice riječi). Naslovi u LP2 drukčiji su od LP1 i dulji (2–4 riječi). Str. 54 je jedina analogija LP1 obrascu „A + imenica”.
*Ispravak tijekom rada:* prvo ručno čitanje dalo je str. 23 = (2,6,3,6) i „pogodak” THE PRIMES ARE SACRED. Kod (`t9.py`) pokazuje (2,6,3,5), dakle pogotka nema.

### 4.7 „Utori” za duge riječi u LP2
Riječi od 12 runa: 18 (str. 3, 7, 7, 8, 9, 11, 16, 16, 22, 22, 27, 27, 27, 34, 38, 40, 46, 52); **13 runa: 4 (str. 11, 16, 52, 55)**; **14 runa: 3 (str. 13, 25, 43)**; ≥ 15: **0**.
→ CIRCUMFERENCE (13 runa) se u LP2 može pojaviti najviše 4 puta, CIRCUMFERENCES (14) najviše 3 puta, „THECIRCUMFERENCE” (15, spojeno po MERGE2) nijednom. Naivna ekstrapolacija iz LP1 (λ = 8 odnosno 4, `t12.py`) je s time u sukobu, dakle tema se mijenja (riječi teme dolaze u nakupinama). Isto vrijedi za CONSCIOUSNESS, INTELLIGENCE, PRESERVATION (12): najviše 18 utora; ENLIGHTENMENT (13): najviše 4.

### 4.8 Jednorunske i dvorunske riječi kao crib — instrument (NIJE TESTIRANO u skenu)
- LP1: jednorunske riječi su **A (19), I (8)** i jedan „T” iz DON'T. U W&P (runski): A+I = 70,6 % jednorunskih; dvorunske top-20 (TH-E, T-O, O-F, H-E, I-N, I-T, A-T, O-N, A-S, I-S, B-E, B-Y, S-O, U-P, A-N, M-Y, M-E, N-O, O-R, I-F) = **94,7 %**.
- LP2: **99 jednorunskih i 465 dvorunskih riječi**. Slučajni ključ: očekivano 6,8 + 11,1 „pogodaka”. Pravi ključ (konzervativno, 30 % dvorunskih „pokvareno” zbog MERGE2): ≈ 378 → **z ≈ 87** za cijeli LP2 (analitički).
- `_e51_lm` gradi n-gram iz **spojenog** toka riječi (`eng = [x for w in corpus_words … for x in w]`) i **ne koristi `-` granice LP2**. Ta informacija je dosad neiskorištena.
- Ograničenje: na početku stranice je slaba (str. 0 i 15 nemaju nijednu jednorunsku riječ u prvih 66 runa), pa pomaže uglavnom modelu „jedan ključ kroz LP2” i duljim stranicama.

---

## 5. Hipoteze za LP2 (što, kako, pozitivno/negativno, je li već isključeno)

Rangirano po omjeru **(prethodna vjerojatnost × snaga testa) / cijena**. Vjerojatnosti su **subjektivne procjene**, ne mjerenja.

### H1 — Riječni crib-član u skenu (1-runske ∈ {A, I}, 2-runske ∈ top-20) — **(b) cribovi / instrument**
- **Što:** dodati u `_e51_scan` (ili kao naknadni filtar na `_e51_path`) član S_w = Σ log p(riječ | duljina) za 1- i 2-runske riječi LP2 (i log p(prva/zadnja runa riječi) za ostale). Za pretrage sjemenki koristiti brzi filtar: ključ izračunati samo na položajima prvih k kratkih riječi i odbaciti kandidata ako manje od m daje A/I ili top-20 (prolaz šuma ≈ (2/29)^k).
- **Pozitivna kontrola:** LP1/W&P engleski s poštenim `-` granicama šifriran slučajnim tokom + retry (q = 0,8075), umetnut na str. 3/20/40 (kao §70), i varijanta s MERGE2 μ = 0,28. Mjeri se dobitak najslabijeg z na 30/66/180 runa. **Nula:** 200 slučajnih ključeva iste duljine, Gumbel.
- **Pozitivno:** rast najslabije kontrole (npr. 66 runa: z 17 → > 25) i brz filtar s lažno pozitivnom stopom < 10⁻⁴ uz gubitak kontrola < 5 %. **Negativno:** nema dobitka (npr. ako su granice u LP2 nepouzdane; tada je to dokaz za MERGE2).
- **Status:** NIJE TESTIRANO (E51 LM ne vidi granice). Tema: KOAN 2 — „the **I**”.

### H2 — Rječnik filozofskih sjemenki za hash/PRNG (proširenje §29/§34) — **(a) izvor ključa**
- **Obrazloženje:** u LP1 ključ = sveti pojam iz teksta (§3). Visokoentropijska izvedba (hash, PRNG) jedina je spojiva s §42.
- **Sjemenke (unaprijed popisati, ≈ 10³–10⁴):** svi LP1 naslovi i **sve LP1 rečenice** (sada samo 31 sjemenka, §29: naslovi i riječi, bez rečenica); riješeni ključevi i njihove kombinacije (DIVINITY, FIRFUMFERENFE, CIRCUMFERENCE, TOTIENT…); rečenice poruka 2012–2017 (THE PATH LIES EMPTY, EPIPHANY SEEKS THE DEVOTED, ITS WORDS ARE THE MAP…, THE KEY IS ALL AROUND YOU, LET THE TEXT GUIDE YOU, KNOCK ON THE SKY…); pojmovi iz §3 (SELF RELIANCE, CIRCLES, UNTETHERED, INSTAR EMERGENCE, INTERCONNECTEDNESS, EPIPHANY, PRIMALITY, CONSCIOUSNESS, 7A35090F, 1231507051321); **gematrijski zbrojevi** svih tih fraza kao cjelobrojne sjemenke za PRNG (npr. 1229 = FIND THE DIVINITY WITHIN AND EMERGE, 1031 = WE MUST SHED OUR OWN CIRCUMFERENCES, 1039 = THE TOTIENT FUNCTION IS SACRED, 311, 376, 3301, 1033…; zbrojeve vidi `t7.py`).
- **Obitelji:** kao E25/E27/E28 (SHA-1/2/3, MD5, BLAKE2b, Whirlpool; CTR/chain; mod/rej; ±; UP/low/rune kodiranje; MT/glibc/MSVC/minstd/Java).
- **Alat:** tok → `_e48_scan(..., back=True)` (jedan ključ kroz LP2) i `_e51_scan` (svaka stranica, svi pomaci). Kandidate provjeriti s ≥ 200 nula iste duljine, Gumbelom + Bonferronijem, pa dekodirati (`_e51_path`, `_beam_retry`): LM ≈ −4,7, prosti zbrojevi (H5).
- **Pozitivno:** z ≈ 50 na stranici (§72), LM ≈ −4,7. **Negativno:** maksimum ≈ Gumbelov mod šuma (≈ 7,5 za 2,6·10⁴ testova; više za 10⁶).
- **Status:** djelomično ODBAČENO (§29, §34: 31 sjemenka; 330 PRNG sjemenki); proširenje NIJE TESTIRANO. Prethodna vjerojatnost niska (≈ 1–3 %), ali test je jeftin.

### H3 — Veliki brojevi i konstante u **bazi 29** — **(a) izvor ključa**
- **Obrazloženje:** *numbers are the direction*; *the primes are sacred*. Decimalne znamenke π/e isključio je §42 (neuniformne su u 0–28), ali **znamenke u bazi 29 su uniformne** i prolaze E33 filtar.
- **Kandidati:** π, e, φ (zlatni rez), √2, √3301, ln 3301, 3301^(1/k); 512-bitni hash AN END i 2048-bitni payload kao cijeli broj (prekratki za cijeli LP2: ≈ 105 / 422 znamenke, ali dovoljni za sken po stranicama); broj iz „P.S.” poruke 2012.; RSA modul iz 2014. (`rsa-oaep-challenge`); **Copeland–Erdősov tok** (prosti brojevi zapisani u bazi 29 jedan za drugim) i isto za φ(pₙ) — doslovna „primes/totient are sacred” obitelj koja **nije** pₙ mod 29 (to isključuje §23/§26).
- **Alat:** prvo E23b/E33 analitički filtar (`_e50_tools → local_f`), pa `_e48_scan` (G) i `_e51_scan` (P). Kontrola: LP1 šifriran π_29 od nasumičnog pomaka + retry.
- **Pozitivno/negativno:** kao H2.
- **Status:** NIJE TESTIRANO (§62 granice: „veliki cijeli broj → baza 29” izričito netestirano). Vjerojatnost niska; cijena vrlo mala (mpmath, ≈ 10⁵ znamenki po konstanti).

### H4 — Crib na ograničenim utorima → known-plaintext napad na generatore (LFG s velikim lagovima, LCG) — **(b)+(a)**
- **Obrazloženje:** §60: LFG s k > 15 ne može se isključiti bez ključa. §55/5: predložen je napad linearnom algebrom uz cribove. Teme daju cribove, a §4.7 daje vrlo malo utora: CIRCUMFERENCE(S) u 7 utora od 13/14 runa, CONSCIOUSNESS/INTELLIGENCE/PRESERVATION u 18 utora od 12 runa, DIVINITY u utorima od 8 runa, A/I (H1).
- **Test:** za svaki (utor, crib, ±) dobiva se 12–14 uzastopnih vrijednosti ključa (uz retry mogući pomak 0–1). Za LFG (j, k ≤ 100) provjeriti linearnu konzistentnost više fragmenata na poznatim razmacima. Za LCG/minstd/glibc iz fragmenta mod 29 pretraživati stanje (vektorizirano numpyjem).
- **Pozitivno:** fragmenti iz ≥ 2 nezavisna utora konzistentni s istim generatorom (lažna konzistentnost ≈ 29^(−n) po fragmentu), zatim dekodiranje cijelog LP2 (LM ≈ −4,7). **Kontrola:** isti postupak na umjetnom LFG-ključu s retry pravilom i umetnutim cribovima.
- **Status:** NIJE TESTIRANO. Vjerojatnost niska; vrijednost je u tome što zatvara rupu iz §60.

### H5 — Validator prostih zbrojeva **samo na kratkim rečenicama** — **(c) struktura / instrument**
- **Što:** u E11/E13b/E48(6)-tipu dekodiranja računati udio prostih zbrojeva samo za rečenice ≤ 8 riječi (≈ 66 u LP2). Pravilo fiksirati **prije** primjene na kandidate.
- **Kontrola:** riješene sekcije LP1 (0,57 naspram 0,16) uz leave-one-section-out (da pravilo nije prilagođeno jednoj sekciji). Nula: slučajni ključevi kroz isti dekoder (kao §8).
- **Pozitivno:** pravi kandidat ≈ 0,5 (z ≈ 10). **Negativno:** ≈ 0,13.
- **Status:** NIJE TESTIRANO (§5 je po sekcijama, ne po duljini rečenice). Ovo je dodatni o LM-u neovisan kriterij.

### H6 — Naslovi kao cribovi — **(b)/(c)**
- **Što:** 11 naslova (§4.6) su najvjerojatnija mjesta kratkih, predvidljivih imeničkih fraza. Str. 54 (1, 8): prva riječ je gotovo sigurno **A** (u LP1 jednorunske = A/I). To je jedan siguran crib na poznatom položaju: str. 54, runa 0.
- **Test:** za svakog kandidata generatora ili sjemenke koji se pojavi u H2/H3, dekodirati naslove i provjeriti jesu li engleske fraze s prostim zbrojem. U LP1 5/9 naslova ima prost zbroj: WELCOME 317, THE LOSS OF DIVINITY 643, AN END 311, PARABLE 449, KNOW THIS 157.
- **Status:** „LP2 naslovi = LP1 naslovi” ODBAČENO U TESTIRANOM MODELU (§4.6). Kratki ključevi za naslove ODBAČENI (§57/E44). Pojedinačni kandidati NIJE TESTIRANO (nema smisla bez ključa).

### H7 — Ključ iz „sakralnih” brojevnih tablica — **(c)**
- Kvadrat SOME WISDOM (1033), kvadrat AN INSTRUCTION (3301), tablica sa str. 15, 3301/1033: **ODBAČENO** kao periodički/running ključ (§20, §45: period ≤ 40 i uz retry). Kao **sjemenke** za hash/PRNG uključiti u H2 (zbrojevi, retci kao nizovi). Ostatak NIJE TESTIRANO.

### H8 — Samoreferencija („COMMAND YOUR OWN SELF”, „A LAW UNTO YOURSELF”) = autokey — **(a)**
- Plaintext-autokey (ključ = sam otvoreni tekst) ima raspodjelu ključa kao engleski → **ODBAČENO** (§42/E33, unigram z > 10). Ciphertext-autokey lag 1–60 **ODBAČENO** (§9). Autokey uz ε-miješanje na lagu 3 nije objasnio lag-3 anomaliju (§59).

### H9 — Biološka numerologija cikade (13/17 godina; 5 stadija ↔ lag-5) — **(c)**, [N]
- Period 13/17 kao periodički ključ: ODBAČENO (§45, period ≤ 40). LFG (13, 17): djelomično (§54: k ≲ 15 snažno, (13, 31) z ≈ 5,5). Per-word ključ perioda 5: ODBAČENO (§4/E8). → nema preostalog testa niske cijene.

### H10 — Jezik i registar otvorenog teksta — **(c)**
- Latinski kao cjeloviti otvoreni tekst: **ODBAČENO** (§4.3). Filozofski/ezoterični engleski registar kao objašnjenje E15: **ODBAČENO** (§4.3). Mješavina engleskog i latinskog, staroengleski: NIJE TESTIRANO (provedivo istim `t10.py` uz korpus).

---

## 6. Cribovi (runski pravopis po §7; gematrija = Σ prostih vrijednosti; „P” = prost zbroj)

**Vjerojatnost** je subjektivna, a u zagradi je LP1-utemeljen razlog. LP1 Poissonova ekstrapolacija (λ = f_LP1 · 2.928) sustavno precjenjuje: u §4.7 je za CIRCUMFERENCE λ = 8, a utora je samo 4.

| crib | rune | n | gem. | vjer. da je u LP2 | napomena |
|---|---|---|---|---|---|
| A / I (jednorunske riječi) | ᚪ / ᛁ | 1 | 97 / 31 | **≈ 0,95 po jednorunskoj riječi** | 99 položaja (H1) |
| THE | ᚦᛖ | 2 | 72 | ≈ 1 (ako je engleski) | najčešća dvorunska riječ; MERGE2 |
| TO, OF, IS, WE, IT, BE, AN, HE, IN | ᛏᚩ, ᚩᚠ, ᛁᛋ, ᚹᛖ, ᛁᛏ, ᛒᛖ, ᚪᚾ, ᚻᛖ, ᛁᚾ | 2 | 66, 9, 84, 86, 90, 128, 126, 90, 60 | ≈ 1 skupno | 465 dvorunskih utora |
| YOU / YOUR / YOURSELF | ᚣᚩᚢ / ᚣᚩᚢᚱ / ᚣᚩᚢᚱᛋᛖᛚᚠ | 3/4/8 | 113 P / 124 / 319 | visoka (0,9) | LP1 se obraća čitatelju |
| WITHIN | ᚹᛁᚦᛁᚾ | 5 | 115 | visoka (0,8) | 6× u LP1, sve sekcije |
| TRUTH / KNOW | ᛏᚱᚢᚦ / ᚳᚾᚩᚹ | 4 / 4 | 78 / 68 | visoka (0,7) | |
| SELF | ᛋᛖᛚᚠ | 4 | 195 | srednja-visoka (0,6) | |
| DIVINITY | ᛞᛁᚢᛁᚾᛁᛏᚣ | 8 | 376 | srednja (0,5) | utori od 8 runa (≈ 5,4 %) |
| CIRCUMFERENCE / -S | ᚳᛁᚱᚳᚢᛗᚠᛖᚱᛖᚾᚳᛖ(ᛋ) | 13/14 | 398 / 451 | srednja-niska (0,3) | **samo 4 + 3 utora** (str. 11, 16, 52, 55 / 13, 25, 43) |
| INSTAR / EMERGE / EMERGENCE | ᛁᚾᛋᛏᚪᚱ / ᛖᛗᛖᚱᚷᛖ / ᛖᛗᛖᚱᚷᛖᚾᚳᛖ | 6/6/9 | 280 / 300 / 409 P | srednja (0,4) | PARABLE je zadnja stranica |
| PILGRIM / PILGRIMAGE / JOURNEY | ᛈᛁᛚᚷᚱᛁᛗ / ᛈᛁᛚᚷᚱᛁᛗᚪᚷᛖ / ᛄᚩᚢᚱᚾᛖᚣ | 7/10/7 | 277 P / 458 / 257 P | srednja (0,4) | |
| PRIMES / PRIME / PRIMALITY / SACRED | ᛈᚱᛁᛗᛖᛋ / ᛈᚱᛁᛗᛖ / ᛈᚱᛁᛗᚪᛚᛁᛏᚣ / ᛋᚪᚳᚱᛖᛞ | 6/5/9/6 | 276 / 223 P / 519 / 330 | srednja (0,4) | |
| TOTIENT / FUNCTION | ᛏᚩᛏᛁᛖᚾᛏ / ᚠᚢᚾᚳᛏᛡᚾ | 7/7 | 311 P / 242 | niska-srednja (0,25) | |
| MASTER / STUDENT | ᛗᚪᛋᛏᛖᚱ / ᛋᛏᚢᛞᛖᚾᛏ | 6/7 | 358 / 359 P | srednja (0,4) | refren isključen (§4.5), pojedinačne riječi ne |
| CONSCIOUSNESS / INTELLIGENCE | ᚳᚩᚾᛋᚳᛡᚢᛋᚾᛖᛋᛋ / ᛁᚾᛏᛖᛚᛚᛁᚷᛖᚾᚳᛖ | 12 | 480 / 556 | srednja-niska (0,3) | 18 utora; str. 27 naslov (3, **12**, 4) |
| ENLIGHTENMENT / ENLIGHTENED | ᛖᚾᛚᛁᚷᚻᛏᛖᚾᛗᛖᚾᛏ / ᛖᚾᛚᛁᚷᚻᛏᛖᚾᛖᛞ | 13/11 | 621 / 551 | niska (0,2) | 2014: *your enlightenment awaits you* |
| REALITY / ILLUSION(S) / DECEPTION | ᚱᛠᛚᛁᛏᚣ / ᛁᛚᛚᚢᛋᛡᚾ(ᛋ) / ᛞᛖᚳᛖᛈᛏᛡᚾ | 6 / 7(8) / 8 | 386 / 369 (422) / 474 | srednja (0,4) | |
| VOICE / MIND / PROGRAM | ᚢᚩᛁᚳᛖ / ᛗᛁᚾᛞ / ᛈᚱᚩᚷᚱᚪᛗ | 5/4/7 | 121 / 220 / 257 P | srednja (0,4) | |
| ENCRYPT(ED) / HASH / DEEP WEB / PAGE | ᛖᚾᚳᚱᚣᛈᛏ(ᛖᛞ) / ᚻᚪᛋᚻ / ᛞᛖᛖᛈ ᚹᛖᛒ / ᛈᚪᚷᛖ | 7(9) / 4 / 4+3 / 4 | 325 (481) / 196 / 413 / 224 | niska-srednja (0,25) | AN END slijedi neposredno |
| EPIPHANY / DEVOTED / PATH | ᛖᛈᛁᛈᚻᚪᚾᚣ / ᛞᛖᚢᚩᛏᛖᛞ / ᛈᚪᚦ | 8/7/3 | 436 / 381 / 145 | niska (0,15) | poruka 2016 (nakon LP2) |
| **fraze** | | | | | |
| A KOAN · AN INSTRUCTION · SOME WISDOM · KNOW THIS (kao naslov) | (1,4) · (2,10) · (4,6) · (4,3) | | 243 · 520 · 468 · 157 P | **≈ 0 kao naslov** (§4.6), niska u tekstu | |
| FIND THE DIVINITY WITHIN AND EMERGE | (4,2,8,5,3,6) | 28 | 1229 P | niska (0,05) | doslovno ponavljanje ≥ 5 riječi praktički isključeno (§4.4) |
| THE I IS THE VOICE OF THE CIRCUMFERENCE | (2,1,2,2,5,2,2,13) | 29 | 859 P | vrlo niska | 13-runski utori: str. 11, 16, 52, 55 |
| WHO ARE YOU | (3,3,3) | 9 | 337 P | niska (0,1) | |

---

## 7. Što bi bio sljedeći korak (prijedlog, po cijeni)
1. **H1** (dobitak snage E51 uz granice riječi, ≈ 1–2 h kodiranja + kontrole). Ako uspije, ponoviti E51 (6) samo za stranice gdje je kontrola bila najslabija i za 328 lokalno ravnih tokova (§74/4a).
2. **H5** (validator na kratkim rečenicama, minute) kao drugi kriterij za sve buduće kandidate.
3. **H3** (baza 29 i Copeland–Erdős tokovi prostih brojeva i φ: prvo analitički filtar, pa `_e48_scan`/`_e51_scan`, < 30 min).
4. **H2** (rječnik od ≈ 10⁴ sjemenki, ≈ 1–3 h na 4 jezgre uz `_e48_scan` za model G; per-page samo za tokove koji prođu).
5. **H4** (cribovi u 7 dugih utora + LFG linearna algebra; istraživački, nekoliko sati).

## 8. Granice
- Sve tvrdnje §4 pretpostavljaju da su `-` i `.` u LP2 stvarne granice otvorenog teksta. MERGE2 (§13) to djelomično dovodi u pitanje, pa su nule s MERGE2 dane gdje je bilo moguće.
- Web-provjera izvora počiva na sažecima pretraživača (gutenberg.org i WebFetch nedostupni u ovoj sesiji). Blake i Singer nisu provjereni u izvornom tekstu, nego preko više nezavisnih sekundarnih izvora.
- Procjene vjerojatnosti cribova su subjektivne.
- §4.2 (učinak samo u kratkim rečenicama) je post hoc nalaz na n = 102.

### Izvori (web, samo čitano)
- [Gutenberg: The Marriage of Heaven and Hell](https://gutenberg.org/cache/epub/45315/pg45315-images.html) · [UVA Metaphors: „Reason is the bound or outward circumference of Energy”](https://metaphors.lib.virginia.edu/metaphors/20140) · [Britannica: Blake as a poet](https://www.britannica.com/biography/William-Blake/Blake-as-a-poet)
- [Heroic: The Untethered Soul (philosopher's note)](https://legacy.heroic.us/pn/the-untethered-soul-michael-singer) · [Shortform: The Voice Inside Your Head](https://www.shortform.com/blog/the-voice-inside-your-head/) · [Blinkist: The Untethered Soul](https://www.blinkist.com/en/books/the-untethered-soul-en)
- [Dartmouth: „My Business is Circumference”](https://journeys.dartmouth.edu/whiteheat/2018/07/22/july-16-22-1862-circumference/) · [Wikipedia: Circles (essay)](https://en.wikipedia.com/wiki/Circles_(essay)) · [Project MUSE: Dickinson's Circumference](https://muse.jhu.edu/article/245243)
- [Thanissaro Bhikkhu: Lost in Quotation](https://accesstoinsight.org/lib/authors/thanissaro/lostinquotation.html) · [Lion's Roar: I can't believe it's not Buddha](https://www.lionsroar.com/i-cant-believe-its-not-buddha/) · [Wikipedia: Kalama Sutta](https://www.wikipedia.com/wiki/Kalama_sutta)
- [Bible.com: Romans 2:14 KJV](https://www.bible.com/bible/1/ROM.2.14.KJV)
- [Project MUSE: Bernard Shaw's „Unreasonable Man”](https://muse.jhu.edu/article/498124/summary)
- [Wikipedia: Programming and Metaprogramming in the Human Biocomputer](https://en.wikipedia.org/wiki/Programming_and_Metaprogramming_in_the_Human_Biocomputer) · [Wikiquote: John Lilly](https://en.wikiquote.org/wiki/John_Lily)
- Lokalno (podaci/ext, samo čitano): Emerson *Essays I* (Circles, Over-Soul), *Self-Reliance*, Crowley *Liber AL* (+ Comment), *Gospel of Buddha*, Blavatsky, Dukotah `pgp/messages`.
