# Liber Primus — sve stranice na jednom mjestu

*Generirano naredbom `python -X utf8 cicada_istrazivanje.py --ext podaci/ext pregled`. Svaki otvoreni tekst ovdje je **izračunan našim kodom** iz runa (ne prepisan iz wikija); rune LP1 iz `scream314/cicada3301` `liber_primus.md`, rune LP2 iz `krisyotam/cicada3301` `runes-text.txt` (SHA-256 neriješenog dijela `023312066df4…`, isti kao Dukotahov `PROBLEM.json`).*

*English note: an all-in-one view of the Liber Primus — every solved page with its runes, method, key and the plaintext computed by this repository's code, and all 55 unsolved LP2 pages as runes and direct transliteration. Explanations are in Croatian.*

## Sadržaj
1. [Abeceda (Gematria Primus)](#1-abeceda-gematria-primus)
2. [Riješene stranice](#2-riješene-stranice)
3. [Odakle su dolazili ključevi](#3-odakle-su-dolazili-ključevi)
4. [Neriješene stranice LP2 (55)](#4-neriješene-stranice-lp2-55)
5. [Što je već isključeno](#5-što-je-već-isključeno)
6. [Kako čitati i kako predložiti ključ](#6-kako-čitati-i-kako-predložiti-ključ)

## 1. Abeceda (Gematria Primus)

29 runa; svaka ima redni broj (0–28, koristi se za šifriranje mod 29), latinično slovo i prost broj (gematrijska vrijednost, za zbrojeve riječi i rečenica).

| # | runa | latinica | prost broj | | # | runa | latinica | prost broj |
|---|---|---|---|---|---|---|---|---|
| 0 | ᚠ | F | 2 | | 15 | ᛋ | S | 53 |
| 1 | ᚢ | U | 3 | | 16 | ᛏ | T | 59 |
| 2 | ᚦ | TH | 5 | | 17 | ᛒ | B | 61 |
| 3 | ᚩ | O | 7 | | 18 | ᛖ | E | 67 |
| 4 | ᚱ | R | 11 | | 19 | ᛗ | M | 71 |
| 5 | ᚳ | C | 13 | | 20 | ᛚ | L | 73 |
| 6 | ᚷ | G | 17 | | 21 | ᛝ | NG | 79 |
| 7 | ᚹ | W | 19 | | 22 | ᛟ | OE | 83 |
| 8 | ᚻ | H | 23 | | 23 | ᛞ | D | 89 |
| 9 | ᚾ | N | 29 | | 24 | ᚪ | A | 97 |
| 10 | ᛁ | I | 31 | | 25 | ᚫ | AE | 101 |
| 11 | ᛄ | J | 37 | | 26 | ᚣ | Y | 103 |
| 12 | ᛇ | EO | 41 | | 27 | ᛡ | IA | 107 |
| 13 | ᛈ | P | 43 | | 28 | ᛠ | EA | 109 |
| 14 | ᛉ | X | 47 | | | | | |

Abeceda nema K, Q, V, Z: K se piše C, V kao U, Q kao CW, Z kao S; zato otvoreni tekst izgleda „krivo napisan” (`CNOW` = know, `BELIEUE` = believe). Sedam runa daje dva slova (TH, EO, NG, OE, AE, IA, EA). Šifriranje: **P = C − K (mod 29)** po rednim brojevima; Atbash: P = 28 − C.

## 2. Riješene stranice

| stranica | naslov | metoda | ključ | ᚠ-interrupteri | kvadrigram* |
|---|---|---|---|---|---|
| 01 | A WARNING | Atbash (abeceda naopako) | — | — | -4.48 |
| 03–04 | WELCOME | Vigenère, P = C − K | DIVINITY | 11 | -4.34 |
| 05 | SOME WISDOM | bez šifre (izravno) | — | — | -4.98 |
| 06–09 | A KOAN / AN INSTRUCTION | Atbash, pa pomak +3 (P = 28 − C + 3) | — | — | -4.15 |
| 10–13 | THE LOSS OF DIVINITY | bez šifre (izravno) | — | — | -4.58 |
| 14–15 | A KOAN (circumference) | Vigenère, P = C − K | FIRFUMFERENFE (= CIRCUMFERENCE, C→F) | 2 | -4.23 |
| 16 | AN INSTRUCTION | bez šifre (izravno) | — | — | -4.72 |
| LP2 56 | AN END | P = C − φ(pₙ), φ(p) = p − 1 za proste 2, 3, 5, … | totient prostih brojeva | 1 | -4.46 |
| LP2 57 | PARABLE | bez šifre (izravno) | — | — | -4.42 |

\* prosječni log₁₀ kvadrigrama po slovu: engleski tekst ≈ −4,2 do −5, slučajan niz ≈ −8 do −9. LP1 str. 00 („Liber Primus”) i 02 („Chapter I: Intus”) napisane su latinicom (nisu runske). ᚠ-interrupter = runa ᚠ koja stoji nešifrirana, a ključ na njoj ne napreduje (beam ih bira po jezičnom modelu).

### 01 — A WARNING

**Metoda:** Atbash (abeceda naopako). **Ključ:** —.

<details><summary>Rune</summary>

```
ᚱ•ᛝᚱᚪᛗᚹ
ᛄᛁᚻᛖᛁᛡᛁ•ᛗᚫᚣᚹ•ᛠᚪᚫᚾ•ᚣᛖᛈ•ᛄᚫᚫᛞ
ᛁᛉᛞᛁᛋᛇ•ᛝᛚᚱᛇ•ᚦᚫᛡ•ᛞᛗᚫᛝ•ᛇᚫ•ᛄᛁ•ᛇᚪᛡᛁ
ᛇᛁᛈᛇ•ᚣᛁ•ᛞᛗᚫᛝᚻᛁᚳᛟᛁ
ᛠᛖᛗᚳ•ᚦᚫᛡᚪ•ᛇᚪᛡᚣ
ᛁᛉᛋᛁᚪᛖᛁᛗᛞᛁ•ᚦᚫᛡᚪ•ᚳᚠᚣ
ᚳᚫ•ᛗᚫᛇ•ᛁᚳᛖᛇ•ᚫᚪ•ᛞᛚᚱᚹᛁ•ᚣᛖᛈ•ᛄᚫᚫᛞ
ᚫᚪ•ᚣᛁ•ᚾᛁᛈᛈᚱᛟᛁ•ᛞᚫᛗᛇᚱᛖᛗᛁᚳ•ᛝᛖᚣᛖᛗ
ᛁᛖᚣᛁᚪ•ᚣᛁ•ᛝᚫᚪᚳᛈ•ᚫᚪ•ᚣᛁᛖᚪ•ᛗᛡᚾᛄᛁᚪᛈ
ᛠᚫᚪ•ᚱᚻᚻ•ᛖᛈ•ᛈᚱᛞᚪᛁᚳ
```
</details>

**Otvoreni tekst** (izračunan):

```
A WARNNG
BELIEUE NOTHNG FROM THIS BOOC
EXCEPT WHAT YOU CNOW TO BE TRUE
TEST THE CNOWLEDGE
FIND YOUR TRUTH
EXPERIENCE YOUR DEATH
DO NOT EDIT OR CHANGE THIS BOOC
OR THE MESSAGE CONTAINED WITHIN
EITHER THE WORDS OR THEIR NUMBERS
FOR ALL IS SACRED
```

### 03–04 — WELCOME

**Metoda:** Vigenère, P = C − K. **Ključ:** DIVINITY. **Interrupteri (redni broj rune):** 48, 74, 84, 132, 159, 160, 250, 421, 443, 465, 514.

<details><summary>Rune</summary>

```
ᚢᛠᛝᛋᛇᚠᚳ
ᚱᛇᚢᚷᛈᛠᛠ•ᚠᚹᛉᛏᚳᛚᛠ•ᚣᛗ•ᛠᛇ•ᛏᚳᚾᚫ•ᛝᛗᛡᛡᛗᛗᚹ•ᚫᛈᛞᛝᛡᚱ•ᚩᛠ•ᛡᛗᛁ•ᚠᚠ•ᛖᚢᛝ•ᛇᚢᚫ
ᚣᛈ•ᚱᚫ•ᛁᛈᚫ•ᚳᚫ•ᚫᚾᚹ•ᛒᛉᛗᛞ•ᚱᛡᛁ•ᚠᛈᚳ•ᛇᛇᚫᚳ•ᚱᚦᛈ•ᚠᛄᛗᚩ•ᛇᚳᚹᛡ•ᛒᚫᚹ•ᛒᛠᛚᛋ•ᚱᚣ•ᛄᚫ•ᚱ•ᛗᚳᚦᛇᚫᛏᚳᛈᚹ•ᛗᚷᛇ
ᚳᛝᛈᚢ•ᛇᚳ•ᚱᛖᚹ•ᛡᛈᛁ•ᛒᚣᛒᛉ•ᚠᛚᛁᚱ•ᚱᛗ•ᚳᚷᛒ•ᚣᚱ•ᚳᚠᚢ•ᚦᛈᛡᛄᚹᛏᚠᛠ•ᛄᚷᛒ•ᚫᚦᚠᚠᛠᛈᚦ•ᛈᚠᚪᛉ•ᛄᛗᛖᛈᛝᛋᚩᛋᛗ•ᚹᛇᛄᛚ•ᚹᛉᚢᚦᚫᚹᛗᚦ•ᛞᚣᛄᚳ•ᛋᛡᛉᚩᛝᚱᛗᛒᚹ•ᚱᛗᛁ•ᛞᚣᛄᚳ•ᛉᚻᚢᚣᛈᛚ
ᛄᛝᚣᛗᚠᛄᛈᛇᚢᛡ•ᚹᛇᛄ•ᛞᚹᛉᚢ•ᚪᛚᚪᛋᛗᛡᛇᛉ•ᚫᛗ•ᛡᛗᛁ•ᛈᚣ•ᚫᛗᚢᚠ
ᛗᚣ•ᚣᛇ•ᚫᛉᚱᛄᛋᛖ•ᛖᚹᚾ•ᛞᛄᚢᛋᛉᚣᛏᛖᛏᛗ•ᛇᚱᚣ•ᛞᛋ•ᚾᛖᚫᛞᛡ•ᛈᛒᚢᚾᛠᛝᛄᛡᚫ•ᛄᚷᛒ•ᛈᚦᛉ•ᛈᚾᚹᚹᛁᛚᛗᚫ
ᛚᛈᛒᚢᚩᛠᛡ•ᚱᛡᛠᚠ•ᚱᚱᛇᛄᛗ•ᚱᛗᛁ•ᛞᚣᛄ•ᚻᛚᚠᚢ•ᛄᚢᛡᛚᚦᛠ•ᛇᛄᚩᛇᚱᚱᛗ
ᚢᛗᛋᚳ•ᛠᛇ•ᛚᛁᚫᚫᚳᛚ•ᚹᛁ•ᛚᛏ•ᛈᛖᚢᛈ•ᛠᛡᛈᚦᛏᛒ•ᛏᛗᛖ•ᚢᛚᚩᛚᛖ•ᛇᛄᛈ•ᚢᛠ•ᛚᚳᚷ•ᛠᚷᛋᛡᛏᛗ
ᛒᛗᚱᚦᚠᛈ
ᚹᚱᛄ•ᚱᛉᚳ•ᛝ•ᛄᛠᛟ•ᛄᛖᚣᛗ•ᛞᚣᛄᚳᚫᛡᚢᚠ
ᛈᚠᚪ•ᚳᚳᛠ•ᚱ•ᚢᛄᚱ•ᚪᛗᛒᛈ•ᚷᛈᛒᚢᚾᛠᛝᚠ
ᚾᛉᛖ•ᚣᚷᛁᛠᛝᚢᛗᛏᚳᚷᛠᛠ•ᛄᚫ•ᛒᛈᚹᛞ
ᚠᚣᛉ•ᚫᚢᚠ•ᛇᛄᛈ•ᛉᛚᚦᛠᚪ•ᛚᚦ•ᚳᚣᚢᛡ
ᚳᛖ•ᛚᚫᛇᛁᛉᚦᛋᚫᚻᚫ•ᚦᚣᚠᛚᚳᛖᚱ•ᛈᚠᚪᛉ•ᚱᛒᛖ•ᚫᚳᛒᚠ
```
</details>

**Otvoreni tekst** (izračunan):

```
WELCOME
WELCOME PILGRIM TO THE GREAT JOURNEY TOWARD THE END OF ALL THNGS
IT IS NOT AN EASY TRIP BUT FOR THOSE WHO FIND THEIR WAY HERE IT IS A NECESSARY ONE
ALONG THE WAY YOU WILL FIND AN END TO ALL STRUGGLE AND SUFFERNG YOUR INNOCENCE YOUR ILLUSIANS YOUR CERTAINTY AND YOUR REALITY
ULTIMATELY YOU WILL DISCOUER AN END TO SELF
IT IS THROUGH THIS PILGRIMAGE THAT WE SHAPE OURSELUES AND OUR REALITIES
JOURNEY DEEP WITHIN AND YOU WILL ARRIUE OUTSIDE
LICE THE INSTAR IT IS ONLY THROUGH GONG WITHIN THAT WE MAY EMERGE
WIDSOM
YOU ARE A BENG UNTO YOURSELF
YOU ARE A LAW UNTO YOURSELF
EACH INTELLIGENCE IS HOLY
FOR ALL THAT LIUES IS HOLY
AN INSTRUCTIAN COMMAND YOUR OWN SELF
```

### 05 — SOME WISDOM

**Metoda:** bez šifre (izravno). **Ključ:** —.

<details><summary>Rune</summary>

```
ᛋᚩᛗᛖ•ᚹᛁᛋᛞᚩᛗ
ᚦᛖ•ᛈᚱᛁᛗᛖᛋ•ᚪᚱᛖ•ᛋᚪᚳᚱᛖᛞ
ᚦᛖ•ᛏᚩᛏᛁᛖᚾᛏ•ᚠᚢᚾᚳᛏᛡᚾ•ᛁᛋ•ᛋᚪᚳᚱᛖᛞ
ᚪᛚᛚ•ᚦᛝᛋ•ᛋᚻᚩᚢᛚᛞ•ᛒᛖ•ᛖᚾᚳᚱᚣᛈᛏᛖᛞ
ᚳᚾᚩᚹ•ᚦᛁᛋ
272   138   ᛋᚻᚪᛞᚩᚹᛋ  131   151
ᚫᚦᛖᚱᛠᛚ  ᛒᚢᚠᚠᛖᚱᛋ  ᚢᚩᛁᛞ  ᚳᚪᚱᚾᚪᛚ  18
226   ᚩᛒᛋᚳᚢᚱᚪ  ᚠᚩᚱᛗ  245   ᛗᚩᛒᛁᚢᛋ
18   ᚪᚾᚪᛚᚩᚷ  ᚢᚩᛁᛞ  ᛗᚩᚢᚱᚾᚠᚢᛚ ᚫᚦᛖᚱᛠᛚ
151   131   ᚳᚪᛒᚪᛚ  138   272
```
</details>

**Otvoreni tekst** (izračunan):

```
SOME WISDOM
THE PRIMES ARE SACRED
THE TOTIENT FUNCTIAN IS SACRED
ALL THNGS SHOULD BE ENCRYPTED
CNOW THIS
272   138   SHADOWS  131   151
AETHEREAL  BUFFERS  UOID  CARNAL  18
226   OBSCURA  FORM  245   MOBIUS
18   ANALOG  UOID  MOURNFUL AETHEREAL
151   131   CABAL  138   272
```

### 06–09 — A KOAN / AN INSTRUCTION

**Metoda:** Atbash, pa pomak +3 (P = 28 − C + 3). **Ključ:** —.

<details><summary>Rune</summary>

```
ᚹ•ᚣᛠᚹᛟ
ᚹ•ᛇᚹᛟ•ᚻᛈᚣᛝᚻᛈᚻ•ᛋᛠ•ᚫᛠ•ᚹᛟᚻ•ᛏᛋᚢᚻᚳ•ᚪᛝᚠ•ᚹ•ᛇᚹᛏᛋᛈᛡ
ᛞᛈ•ᚪᛈᛟᛋ•ᛋᛠ•ᚠᛈ•ᚻᛠᛠᛡ•ᛠᚦ•ᚠᛈ•ᛇᚹᛏᛋᛈᛡ
"ᚪᛞᛠ•ᚹᛡᛈ•ᚳᛠᚢ•ᚪᛞᛠ•ᚪᛝᛏᛞᛈᛏ•ᛋᛠ•ᛏᛋᚢᚻᚳ•ᛞᛈᛡᛈ"•ᚹᛏᚣᛈᚻ•ᚠᛈ•ᛇᚹᛏᛋᛈᛡ
ᚠᛈ•ᛏᛋᚢᚻᛈᛟᛋ•ᛋᛠᛄᚻ•ᚠᛈ•ᛇᚹᛏᛋᛈᛡ•ᛞᛝᛏ•ᛟᚹᛇᛈ
"ᚠᚹᛋ•ᛝᛏ•ᛟᛠᛋ•ᚪᛞᚹᛋ•ᚳᛠᚢ•ᚹᛡᛈ•ᚠᚹᛋ•ᛝᛏ•ᛠᛟᛄᚳ•ᚪᛞᚹᛋ•ᚳᛠᚢ•ᚹᛡᛈ•ᚣᚹᛄᛄᛈᚻ
ᚪᛞᛠ•ᚹᛡᛈ•ᚳᛠᚢ•ᚪᛞᛠ•ᚪᛝᛏᛞᛈᛏ•ᛋᛠ•ᛏᛋᚢᚻᚳ•ᛞᛈᛡᛈ"•ᛞᛈ•ᚹᛏᚣᛈᚻ•ᚹᚫᚹᛝᛟ
ᚠᛈ•ᛇᚹᛟ•ᚠᛠᚢᚫᛞᛋ•ᚦᛠᛡ•ᚹ•ᛇᛠᛇᛈᛟᛋ•ᚹᛟᚻ•ᛡᛈᛖᛄᛝᛈᚻ•"ᛝ•ᚹᛇ•ᚹ•ᛖᛡᛠᚦᛈᛏᛏᛠᛡ"
"ᚠᚹᛋ•ᛝᛏ•ᚪᛞᚹᛋ•ᚳᛠᚢ•ᚻᛠ•ᛟᛠᛋ•ᚪᛞᚹᛋ•ᚳᛠᚢ•ᚹᛡᛈ"•ᛡᛈᛖᛄᛝᛈᚻ•ᚠᛈ•ᛇᚹᛏᛋᛈᛡ
"ᚪᛞᛠ•ᚹᛡᛈ•ᚳᛠᚢ•ᚪᛞᛠ•ᚪᛝᛏᛞᛈᛏ•ᛋᛠ•ᛏᛋᚢᚻᚳ•ᛞᛈᛡᛈ"
ᚣᛠᛟᚦᚢᛏᛈᚻ•ᚠᛈ•ᛇᚹᛟ•ᚠᛠᚢᚫᛞᛋ•ᛏᛠᛇᛈ•ᛇᛠᛡᛈ
ᚦᛝᛟᚹᛄᛄᚳ•ᛞᛈ•ᚹᛟᛏᚪᛈᛡᛈᚻ•"ᛝ•ᚹᛇ•ᚹ•ᛞᚢᛇᚹᛟ•ᛉᛈᛁ"
"ᚠᚹᛋ•ᛝᛏ•ᛠᛟᛄᚳ•ᚳᛠᚢᛡ•ᛏᛖᛈᚣᛝᛈᛏ:ᛟᛠᛋ•ᚪᛞᛠ•ᚳᛠᚢ•ᚹᛡᛈ
ᚪᛞᛠ•ᚹᛡᛈ•ᚳᛠᚢ•ᚪᛞᛠ•ᚪᛝᛏᛞᛈᛏ•ᛋᛠ•ᛏᛋᚢᚻᚳ•ᛞᛈᛡᛈ":ᚹᛏᚣᛈᚻ•ᚠᛈ•ᛇᚹᛏᛋᛈᛡ•ᚹᚫᚹᛝᛟ
ᚹᚦᛋᛈᛡ•ᚹ•ᛇᛠᛇᛈᛟᛋ•ᛠᚦ•ᚠᛠᚢᚫᛞᛋ:ᚠᛈ•ᛖᛡᛠᚦᛈᛏᛏᛠᛡ•ᛡᛈᛖᛄᛝᛈᚻ•"ᛝ•ᚹᛇ•ᚹ•ᚣᛠᛟᛏᚣᚱᚢᛏᛟᛈᛏᛏ•ᛝᛟᛞᚹᛉᛝᛋᛁ•ᚹᛟ•ᚹᛡᛉᛝᛋᛡᚹᛡᚳ•ᛉᛠᚻᚳ"
"ᚠᚹᛋ•ᛝᛏ•ᛇᛈᛡᛈᛄᚳ•ᚪᛞᚹᛋ•ᚳᛠᚢ•ᚹᛡᛈ:ᛟᛠᛋ•ᚪᛞᛠ•ᚳᛠᚢ•ᚹᛡᛈ
ᚪᛞᛠ•ᚹᛡᛈ•ᚳᛠᚢ•ᚪᛞᛠ•ᚪᛝᛏᛞᛈᛏ•ᛋᛠ•ᛏᛋᚢᚻᚳ•ᛞᛈᛡᛈ"
ᚠᛈ•ᛇᚹᛟ•ᚪᚹᛏ•ᚫᛈᛋᛋᛁ•ᛝᛡᛡᛝᛋᚹᛋᛈᚻ
"ᛝ•ᚹᛇ:"•ᛞᛈ•ᛏᛋᚹᛡᛋᛈᚻ:ᛉᚢᛋ•ᛞᛈ•ᚣᛠᚢᛄᚻ•ᛟᛠᛋ•ᚠᛝᛟᚣ•ᛠᚦ•ᚹᛟᚳᚠᛁ•ᛈᛄᛏᛈ•ᛋᛠ•ᛏᚹᚳ:ᛏᛠ•ᛞᛈ•ᛋᛡᚹᛝᛄᛈᚻ•ᛠᚦᚦ
ᚹᚦᛋᛈᛡ•ᚹ•ᛄᛠᛁ•ᛖᚹᚢᛏᛈ•ᚠᛈ•ᛇᚹᛏᛋᛈᛡ•ᛡᛈᛖᛄᛝᛈᚻ:•"ᚠᛈᛟ•ᚳᛠᚢ•ᚹᛡᛈ•ᚪᛈᛄᚣᛠᛇᛈ•ᛋᛠ•ᚣᛠᛇᛈ•ᛏᛋᚢᚻᚳ"
ᚹᛟ•ᛝᛟᛏᛋᛡᚢᚣᛋᚱᛟ
ᚻᛠ•ᚦᛠᚢᛡ•ᚢᛟᛡᚩᛏᛠᛟᚹᛉᛄᛈ•ᚠᛁᛏ•ᚩᚣᛞ•ᚻᚹᚳ
```
</details>

**Otvoreni tekst** (izračunan):

```
A COAN
A MAN DECIDED TO GO AND STUDY WITH A MASTER
HE WENT TO THE DOOR OF THE MASTER
"WHO ARE YOU WHO WISHES TO STUDY HERE" ASCED THE MASTER
THE STUDENT TOLD THE MASTER HIS NAME
"THAT IS NOT WHAT YOU ARE THAT IS ONLY WHAT YOU ARE CALLED
WHO ARE YOU WHO WISHES TO STUDY HERE" HE ASCED AGAIN
THE MAN THOUGHT FOR A MOMENT AND REPLIED "I AM A PROFESSOR"
"THAT IS WHAT YOU DO NOT WHAT YOU ARE" REPLIED THE MASTER
"WHO ARE YOU WHO WISHES TO STUDY HERE"
CONFUSED THE MAN THOUGHT SOME MORE
FINALLY HE ANSWERED "I AM A HUMAN BENG"
"THAT IS ONLY YOUR SPECIES:NOT WHO YOU ARE
WHO ARE YOU WHO WISHES TO STUDY HERE":ASCED THE MASTER AGAIN
AFTER A MOMENT OF THOUGHT:THE PROFESSOR REPLIED "I AM A CONSCIAUSNESS INHABITNG AN ARBITRARY BODY"
"THAT IS MERELY WHAT YOU ARE:NOT WHO YOU ARE
WHO ARE YOU WHO WISHES TO STUDY HERE"
THE MAN WAS GETTNG IRRITATED
"I AM:" HE STARTED:BUT HE COULD NOT THINC OF ANYTHNG ELSE TO SAY:SO HE TRAILED OFF
AFTER A LONG PAUSE THE MASTER REPLIED: "THEN YOU ARE WELCOME TO COME STUDY"
AN INSTRUCTIAN
DO FOUR UNREASONABLE THNGS EACH DAY
```

### 10–13 — THE LOSS OF DIVINITY

**Metoda:** bez šifre (izravno). **Ključ:** —.

<details><summary>Rune</summary>

```
ᚦᛖ•ᛚᚩᛋᛋ•ᚩᚠ•ᛞᛁᚢᛁᚾᛁᛏᚣ
ᚦᛖ•ᚳᛁᚱᚳᚢᛗᚠᛖᚱᛖᚾᚳᛖ•ᛈᚱᚪᚳᛏᛁᚳᛖᛋ•ᚦᚱᛖᛖ•ᛒᛖᚻᚪᚢᛡᚱᛋ•ᚹᚻᛁᚳᚻ•ᚳᚪᚢᛋᛖ•ᚦᛖ•ᛚᚩᛋᛋ•ᚩᚠ•ᛞᛁᚢᛁᚾᛁᛏᚣ
ᚳᚩᚾᛋᚢᛗᛈᛏᛡᚾ
ᚹᛖ•ᚳᚩᚾᛋᚢᛗᛖ•ᛏᚩᚩ•ᛗᚢᚳᚻ•ᛒᛖᚳᚪᚢᛋᛖ•ᚹᛖ•ᛒᛖᛚᛖᛁᚢᛖ•ᚦᛖ•ᚠᚩᛚᛚᚹᛝ•ᛏᚹᚩ•ᛖᚱᚱᚩᚱᛋ•ᚹᛁᚦᛁᚾ•ᚦᛖ•ᛞᛖᚳᛖᛈᛏᛡᚾ
1•ᚹᛖ•ᛞᚩ•ᚾᚩᛏ•ᚻᚪᚢᛖ•ᛖᚾᚩᚢᚷᚻ•ᚩᚱ•ᚦᛖᚱᛖ•ᛁᛋ•ᚾᚩᛏ•ᛖᚾᚩᚢᚷᚻ
2•ᚹᛖ•ᚻᚪᚢᛖ•ᚹᚻᚪᛏ•ᚹᛖ•ᚻᚪᚢᛖ•ᚾᚩᚹ•ᛒᚣ•ᛚᚢᚳᚳ•ᚪᚾᛞ•ᚹᛖ•ᚹᛁᛚᛚ•ᚾᚩᛏ•ᛒᛖ•ᛋᛏᚱᚩᛝ•ᛖᚾᚩᚢᚷᚻ•ᛚᚪᛏᛖᚱ•ᛏᚩ•ᚩᛒᛏᚪᛁᚾ•ᚹᚻᚪᛏ•ᚹᛖ•ᚾᛖᛖᛞ
ᛗᚩᛋᛏ•ᚦᛝᛋ•ᚪᚱᛖ•ᚾᚩᛏ•ᚹᚩᚱᚦ•ᚳᚩᚾᛋᚢᛗᛝ
ᛈᚱᛖᛋᛖᚱᚢᚪᛏᛡᚾ
ᚹᛖ•ᛈᚱᛖᛋᛖᚱᚢᛖ•ᚦᛝᛋ•ᛒᛖᚳᚪᚢᛋᛖ•ᚹᛖ•ᛒᛖᛚᛁᛖᚢᛖ•ᚹᛖ•ᚪᚱᛖ•ᚹᛠᚳ
ᛁᚠ•ᚹᛖ•ᛚᚩᛋᛖ•ᚦᛖᛗ•ᚹᛖ•ᚹᛁᛚᛚ•ᚾᚩᛏ•ᛒᛖ•ᛋᛏᚱᚩᛝ•ᛖᚾᚩᚢᚷᚻ•ᛏᚩ•ᚷᚪᛁᚾ•ᚦᛖᛗ•ᚪᚷᚪᛁᚾ
ᚦᛁᛋ•ᛁᛋ•ᚦᛖ•ᛞᛖᚳᛖᛈᛏᛡᚾ
ᛗᚩᛋᛏ•ᚦᛝᛋ•ᚪᚱᛖ•ᚾᚩᛏ•ᚹᚩᚱᚦ•ᛈᚱᛖᛋᛖᚱᚢᛝ
ᚪᛞᚻᛖᚱᛖᚾᚳᛖ
ᚹᛖ•ᚠᚩᛚᛚᚩᚹ•ᛞᚩᚷᛗᚪ•ᛋᚩ•ᚦᚪᛏ•ᚹᛖ•ᚳᚪᚾ•ᛒᛖᛚᚩᛝ•ᚪᚾᛞ•ᛒᛖ•ᚱᛁᚷᚻᛏ
ᚩᚱ•ᚹᛖ•ᚠᚩᛚᛚᚩᚹ•ᚱᛠᛋᚩᚾ•ᛋᚩ•ᚹᛖ•ᚳᚪᚾ•ᛒᛖᛚᚩᛝ•ᚪᚾᛞ•ᛒᛖ•ᚱᛁᚷᚻᛏ
ᚦᛖᚱᛖ•ᛁᛋ•ᚾᚩᚦᛝ•ᛏᚩ•ᛒᛖ•ᚱᛁᚷᚻᛏ•ᚪᛒᚩᚢᛏ
ᛏᚩ•ᛒᛖᛚᚩᛝ•ᛁᛋ•ᛞᛠᚦ
ᛁᛏ•ᛁᛋ•ᚦᛖ•ᛒᛖᚻᚪᚢᛡᚱᛋ•ᚩᚠ•ᚳᚩᚾᛋᚢᛗᛈᛏᛡᚾ
ᛈᚱᛖᛋᛖᚱᚢᚪᛏᛡᚾ
ᚪᚾᛞ•ᚪᛞᚻᛖᚱᛖᚾᚳᛖ•ᚦᚪᛏ•ᚻᚪᚢᛖ•ᚢᛋ•ᛚᚩᛋᛖ•ᚩᚢᚱ•ᛈᚱᛁᛗᚪᛚᛁᛏᚣ
ᚪᚾᛞ•ᚦᚢᛋ•ᚩᚢᚱ•ᛞᛁᚢᛁᚾᛁᛏᚣ
ᛋᚩᛗᛖ•ᚹᛁᛋᛞᚩᛗ
ᚪᛗᚪᛋᛋ•ᚷᚱᛠᛏ•ᚹᛠᛚᚦ
ᚾᛖᚢᛖᚱ•ᛒᛖᚳᚩᛗᛖ•ᚪᛏᛏᚪᚳᚻᛖᛞ•ᛏᚩ•ᚹᚻᚪᛏ•ᚣᚩᚢ•ᚩᚹᚾ
ᛒᛖ•ᛈᚱᛖᛈᚪᚱᛖᛞ•ᛏᚩ•ᛞᛖᛋᛏᚱᚩᚣ•ᚪᛚᛚ•ᚦᚪᛏ•ᚣᚩᚢ•ᚩᚹᚾ
ᚪᚾ•ᛁᚾᛋᛏᚱᚢᚳᛏᛡᚾ
ᛈᚱᚩᚷᚱᚪᛗ•ᚣᚩᚢᚱ•ᛗᛁᚾᛞ
ᛈᚱᚩᚷᚱᚪᛗ•ᚱᛠᛚᛁᛏᚣ
```
</details>

**Otvoreni tekst** (izračunan):

```
THE LOSS OF DIUINITY
THE CIRCUMFERENCE PRACTICES THREE BEHAUIARS WHICH CAUSE THE LOSS OF DIUINITY
CONSUMPTIAN
WE CONSUME TOO MUCH BECAUSE WE BELEIUE THE FOLLWNG TWO ERRORS WITHIN THE DECEPTIAN
1 WE DO NOT HAUE ENOUGH OR THERE IS NOT ENOUGH
2 WE HAUE WHAT WE HAUE NOW BY LUCC AND WE WILL NOT BE STRONG ENOUGH LATER TO OBTAIN WHAT WE NEED
MOST THNGS ARE NOT WORTH CONSUMNG
PRESERUATIAN
WE PRESERUE THNGS BECAUSE WE BELIEUE WE ARE WEAC
IF WE LOSE THEM WE WILL NOT BE STRONG ENOUGH TO GAIN THEM AGAIN
THIS IS THE DECEPTIAN
MOST THNGS ARE NOT WORTH PRESERUNG
ADHERENCE
WE FOLLOW DOGMA SO THAT WE CAN BELONG AND BE RIGHT
OR WE FOLLOW REASON SO WE CAN BELONG AND BE RIGHT
THERE IS NOTHNG TO BE RIGHT ABOUT
TO BELONG IS DEATH
IT IS THE BEHAUIARS OF CONSUMPTIAN
PRESERUATIAN
AND ADHERENCE THAT HAUE US LOSE OUR PRIMALITY
AND THUS OUR DIUINITY
SOME WISDOM
AMASS GREAT WEALTH
NEUER BECOME ATTACHED TO WHAT YOU OWN
BE PREPARED TO DESTROY ALL THAT YOU OWN
AN INSTRUCTIAN
PROGRAM YOUR MIND
PROGRAM REALITY
```

### 14–15 — A KOAN (circumference)

**Metoda:** Vigenère, P = C − K. **Ključ:** FIRFUMFERENFE (= CIRCUMFERENCE, C→F). **Interrupteri (redni broj rune):** 49, 58.

<details><summary>Rune</summary>

```
ᚪ•ᛋᚹᚪᛁ
ᛈᚢᛟᚫ•ᛈ•ᚠᛖᚱᛋᛈᛈ•ᚦᛗ•ᚾᚪᚱᛚᚹᛈ•ᛖᚩᛈᚢᛠᛁᛁᚻᛞ•ᛚᛟ•ᛠ
"ᛄᛖ•ᛠ•ᛁᚫ•ᚷᛖ•ᚦᛟᛁᛞᛟ•ᛝᚠ•ᛄᛖ•ᛞᛁᛉᚾᚢᛚᚠᚻᚱᚹᛈᛞᛡ"•ᚻᚹ•ᛋᚳᛉᛞ
ᚻᛡᛖᛡ•ᛠᚱᛉᛖᛇ•ᛒᚹ•ᛠ•ᛋᛒᛚᛞᚹᛈᚳ•ᚫᚩ•ᚹᛉᛞᚪᚪᛄᛠ•ᚹᚣᛠᚳ•ᛄᚪᚳ•ᛗᚾᛈᛏ
ᚩᚻ•ᛗᛈᛗᚳᛡᚱ•ᚱᚪᛚᛡ•"ᛁᛒ•ᚠᛋ•ᛈ•ᚳᛝᛗᚳᚹ•ᛁᛗᛗᛁᚪᚻ•ᚣᛝᚳᛟ•ᛒᛠᛇ"
"ᛁ•ᚱᚹᚾ'ᛒ•ᛡᚪᛗᛟ•ᛈ•ᛁᚩᛠᚳᛠ•ᛉᚾ•ᛚᛏ•ᚻᛒᛡ"•ᛚᛇᚢᚪᚻᚣ•ᚷᛖ•ᛏᚷᚢᛇᛟᛡᚫ•ᚪᛡᛞ•ᛖᛟ•ᚱᚫᚠᛋᚹᛡ•ᚣᛗᛋ•ᚣᚪᛗᛡ•ᛏᚱ•ᚷᛖᚾᚪ•ᛚᛡ•ᛗᛈᛋᚣᛟᚱ
ᚩᚻ•ᛗᛈᛗᚳᛡᚱ•ᚱᛏᛈᛒᛈᛗᛈ•ᚦᚹ•ᛗᚳᛁᛞᚹᚾᚣ•ᛠᚾᚪ•ᚳᚪᛠᛡ"•ᛚᛡ•ᚢᛝᛁᛋᛟ•ᚦᚫᚷ•ᛄᛗᛗᚳ•ᚪᚪᛠᛞ•ᚹᚹᚢ•ᚾᛉᚢᚹ•ᛈᛝ•ᛁᚩᛠᚳᛠ•ᛉᚾ•ᛡᛟᚢᛟ•ᛇᛒᚩ•ᛁᚱ•ᚦᛠ•ᛉ"
ᚪᛁᛈ•ᚦᚹ•ᛗᚳᛁᛞᚹᚾᚣᛗ•ᚹᛗᛞᛖ•ᚹᛈᚾᛗᚷᚣᛏᛠᛈᛖᚪ
```
</details>

**Otvoreni tekst** (izračunan):

```
A COAN
DURNG A LESSON THE MASTER EXPLAINED THE I
"THE I IS THE UOICE OF THE CIRCUMFERENCE" HE SAID
WHEN ASCED BY A STUDENT TO EXPLAIN WHAT THAT MEANT
THE MASTER SAID "IT IS A UOICE INSIDE YOUR HEAD"
"I DON'T HAUE A UOICE IN MY HEAD" THOUGHT THE STUDENT AND HE RAISED HIS HAND TO TELL THE MASTER
THE MASTER STOPPED THE STUDENT AND SAID" THE UOICE THAT JUST SAID YOU HAUE NO UOICE IN YOUR HEAD IS THE I"
AND THE STUDENTS WERE ENLIGHTENED
```

### 16 — AN INSTRUCTION

**Metoda:** bez šifre (izravno). **Ključ:** —.

<details><summary>Rune</summary>

```
ᚪᚾ•ᛁᚾᛋᛏᚱᚢᚳᛏᛡᚾ
ᚳᚹᛖᛋᛏᛡᚾ•ᚪᛚᛚ•ᚦᛝᛋ
ᛞᛁᛋᚳᚩᚢᛖᚱ•ᛏᚱᚢᚦ•ᛁᚾᛋᛁᛞᛖ•ᚣᚩᚢᚱᛋᛖᛚᚠ
ᚠᚩᛚᛚᚩᚹ•ᚣᚩᚢᚱ•ᛏᚱᚢᚦ
ᛁᛗᛈᚩᛋᛖ•ᚾᚩᚦᛝ•ᚩᚾ•ᚩᚦᛖᚱᛋ
ᚳᚾᚩᚹ•ᚦᛁᛋ
```
</details>

**Otvoreni tekst** (izračunan):

```
AN INSTRUCTIAN
CWESTIAN ALL THNGS
DISCOUER TRUTH INSIDE YOURSELF
FOLLOW YOUR TRUTH
IMPOSE NOTHNG ON OTHERS
CNOW THIS
```

### LP2 56 — AN END

**Metoda:** P = C − φ(pₙ), φ(p) = p − 1 za proste 2, 3, 5, …. **Ključ:** totient prostih brojeva. **Interrupteri (redni broj rune):** 56.

<details><summary>Rune</summary>

```
ᚫᛄ•ᛟᛋᚱ.ᛗᚣᛚᚩᚻ•ᚩᚫ•ᚳᚦᚷᚹ•ᚹᛚᚫ.ᛉ
ᚩᚪᛈ•ᛗᛞᛞᚢᚷᚹ•ᛚ•ᛞᚾᚣᛄ•ᚳᚠᛡ•ᚫᛏ
ᛈᛇᚪᚦ•ᚳᚫ.
ᚳᛞ•ᚠᚾ•ᛡᛖ•ᚠᚾᚳᛝ•ᚱᚠ•ᚫᛁᚱᛞᛖ•ᛋᚣᛄᛠᚢ
ᛝᚹ•ᛉᚩ•ᛗᛠᚹᚠ•ᚱᚷᛡ•ᛝᚱᛒ•ᚫᚾᚢᛋ.
&$
```
</details>

**Otvoreni tekst** (izračunan):

```
AN END.WITHIN THE DEEP WEB.TH
ERE EXISTS A PAGE THAT HA
SHES TO.
IT IS THE DUTY OF EUERY PILGR
IM TO SEEC OUT THIS PAGE.
&$
```

### LP2 57 — PARABLE

**Metoda:** bez šifre (izravno). **Ključ:** —.

<details><summary>Rune</summary>

```
ᛈᚪᚱᚪᛒᛚᛖ.ᛚᛁᚳᛖ•ᚦᛖ•ᛁᚾᛋᛏᚪᚱ•ᛏ
ᚢᚾᚾᛖᛚᛝ•ᛏᚩ•ᚦᛖ•ᛋᚢᚱᚠᚪᚳᛖ.
ᚹᛖ•ᛗᚢᛋᛏ•ᛋᚻᛖᛞ•ᚩᚢᚱ•ᚩᚹᚾ•ᚳ
ᛁᚱᚳᚢᛗᚠᛖᚱᛖᚾᚳᛖᛋ.ᚠᛁᚾᛞ•ᚦ
ᛖ•ᛞᛁᚢᛁᚾᛁᛏᚣ•ᚹᛁᚦᛁᚾ•ᚪᚾᛞ•ᛖᛗᛖᚱᚷᛖ.
§
```
</details>

**Otvoreni tekst** (izračunan):

```
PARABLE.LICE THE INSTAR T
UNNELNG TO THE SURFACE.
WE MUST SHED OUR OWN C
IRCUMFERENCES.FIND TH
E DIUINITY WITHIN AND EMERGE.
§
```

## 3. Odakle su dolazili ključevi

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

**Razlika LP2:** 55 neriješenih stranica statistički se ponašaju kao šifrat s **jakim, nasumičnim ključem** (učestalosti runa ravne: χ² unigrama 26,4, Δ χ² 41,4 uz prag 45, E23b/E33) i s pravilom koje izbjegava dvije iste rune zaredom (86 dvojki na 12901 susjednih parova unutar stranica = 0.67%, uz slučajan ključ očekivano 3,45 %, „collision-retry”). Kratka ključna riječ ponovljena u krug (kao DIVINITY) ostavila bi periodičnost — nje nema. Ako je ključ i dalje „u nečemu što je Cicada dala”, to je nešto dugo (datoteka, slika, tekst) ili izvedeno (prosti brojevi, funkcija) — upravo to tražimo u skenovima.

## 4. Neriješene stranice LP2 (55)

Rune su prepisane redak po redak kako stoje na stranici; `•` = razmak između riječi, `.` = točka (u transkripciji), ostale oznake (`&`, `$`, `§`, brojke) prenesene su iz transkripcije kakve jesu. **Izravna latinica** je samo zamjena runa slovima (bez dešifriranja) — za lakše uspoređivanje duljina i oblika riječi, nije smislen tekst.

„Naša str.” = redni broj u našim skenovima (segment transkripcije); izvorna LP2 stranica je ista za 0–49, a za 50–54 je +1 (izvorna str. 50 je tablica brojeva u bazi 60, vidi dolje).

| naša str. | izvorna str. | slika | runa | riječi | duljina prve riječi |
|---|---|---|---|---|---|
| 0 | 0 | 17.jpg | 262 | 59 | 8 |
| 1 | 1 | 18.jpg | 266 | 63 | 5 |
| 2 | 2 | 19.jpg | 201 | 38 | 2 |
| 3 | 3 | 20.jpg | 217 | 44 | 2 |
| 4 | 4 | 21.jpg | 261 | 61 | 2 |
| 5 | 5 | 22.jpg | 263 | 59 | 2 |
| 6 | 6 | 23.jpg | 196 | 45 | 6 |
| 7 | 7 | 24.jpg | 208 | 50 | 2 |
| 8 | 8 | 25.jpg | 255 | 51 | 4 |
| 9 | 9 | 26.jpg | 268 | 57 | 5 |
| 10 | 10 | 27.jpg | 263 | 65 | 1 |
| 11 | 11 | 28.jpg | 273 | 55 | 4 |
| 12 | 12 | 29.jpg | 261 | 65 | 2 |
| 13 | 13 | 30.jpg | 272 | 61 | 6 |
| 14 | 14 | 31.jpg | 137 | 31 | 2 |
| 15 | 15 | 32.jpg | 159 | 37 | 4 |
| 16 | 16 | 33.jpg | 267 | 60 | 13 |
| 17 | 17 | 34.jpg | 273 | 69 | 2 |
| 18 | 18 | 35.jpg | 260 | 61 | 6 |
| 19 | 19 | 36.jpg | 271 | 66 | 5 |
| 20 | 20 | 37.jpg | 269 | 65 | 1 |
| 21 | 21 | 38.jpg | 273 | 55 | 3 |
| 22 | 22 | 39.jpg | 131 | 28 | 2 |
| 23 | 23 | 40.jpg | 213 | 46 | 2 |
| 24 | 24 | 41.jpg | 270 | 64 | 3 |
| 25 | 25 | 42.jpg | 273 | 58 | 2 |
| 26 | 26 | 43.jpg | 265 | 59 | 1 |
| 27 | 27 | 44.jpg | 234 | 52 | 3 |
| 28 | 28 | 45.jpg | 269 | 59 | 2 |
| 29 | 29 | 46.jpg | 277 | 71 | 3 |
| 30 | 30 | 47.jpg | 263 | 61 | 4 |
| 31 | 31 | 48.jpg | 269 | 64 | 8 |
| 32 | 32 | 49.jpg | 121 | 22 | 1 |
| 33 | 33 | 50.jpg | 214 | 53 | 2 |
| 34 | 34 | 51.jpg | 261 | 61 | 2 |
| 35 | 35 | 52.jpg | 271 | 61 | 4 |
| 36 | 36 | 53.jpg | 238 | 50 | 2 |
| 37 | 37 | 54.jpg | 228 | 53 | 4 |
| 38 | 38 | 55.jpg | 228 | 47 | 6 |
| 39 | 39 | 56.jpg | 240 | 55 | 2 |
| 40 | 40 | 57.jpg | 231 | 55 | 3 |
| 41 | 41 | 58.jpg | 273 | 62 | 3 |
| 42 | 42 | 59.jpg | 272 | 58 | 1 |
| 43 | 43 | 60.jpg | 274 | 59 | 2 |
| 44 | 44 | 61.jpg | 273 | 57 | 2 |
| 45 | 45 | 62.jpg | 270 | 64 | 1 |
| 46 | 46 | 63.jpg | 270 | 61 | 7 |
| 47 | 47 | 64.jpg | 274 | 59 | 3 |
| 48 | 48 | 65.jpg | 271 | 67 | 4 |
| 49 | 49 | 66.jpg | 66 | 18 | 1 |
| 50 | 51 | 68.jpg | 92 | 20 | 3 |
| 51 | 52 | 69.jpg | 263 | 60 | 1 |
| 52 | 53 | 70.jpg | 179 | 40 | 5 |
| 53 | 54 | 71.jpg | 232 | 50 | 1 |
| 54 | 55 | 72.jpg | 76 | 17 | 1 |

Ukupno 12956 runa.

### Naša str. 0 (izvorna LP2 str. 0, slika 17.jpg) — 262 runa

```
ᛋᚻᛖᚩᚷᛗᛡᚠ•ᛋᚣᛖᛝᚳ.ᚦᛄᚷᚫ•ᚠᛄᛟ•
ᚩᚾᚦ•ᚾᛖᚹᛒᚪᛋᛟᛇᛁᛝᚢ•ᚾᚫᚷᛁᚦ•ᚻᛒᚾᛡ•
ᛈᛒᚾ•ᛇᛄᚦ•ᚪᛝᚣᛉ•ᛒᛞᛈ•ᛖᛡᚠᛉᚷᚠ•
ᛋᛈᛏᚠᛈᚢᛝᚣᛝᛉᛡ•ᚣᚻ•ᛒᚢ•ᚷᚩᛈ•ᛝᚫᚦ•ᛁ
ᚫᚻᛉᚦᛈᚷ•ᚣᚠᛝᚳᛄ•ᚦᚪᛗᛁᛝᛁᛡᚣ•ᚻᛇ•ᛏᚻᚫ
ᛡ•ᛉᚣ•ᛖᚢᛝ•ᚳᚠᚾ•ᛇᚦᛄᛁᚦ•ᚦᛈ•ᚣᛝᛠ•ᚣᚾ
ᛖᚣ•ᛞᛉᛝᚹ•ᛒᚳᛉᛞᛒᚠ•ᛗᛏᚾᛖ•ᛠᛄᚾᛚᚷ
ᛒ•ᛉᚷᚦ.ᚣᛁᛞᚪ•ᛝᚷᛗᛄᚱᚩᛚᛇ•ᚣᛏᛈᛁᚦᛞᛄ•
ᛟᚻᛚ•ᛠ•ᚠᛉᚫᛈᚷᛉ•ᚠᛚᚹᛇᛏᚫ•ᚠᚷᚾ•ᛗᛇᛚᚾ•
ᛝᛗᚠᚱᛡ•ᚪᛋ•ᛠᛗᛝᛉᛉᛇᛞᛒ•ᛟᛞᛗᚩ•ᛠ
ᛇᚻ•ᛞᛝᚷ•ᛟᛝᛚᚢᚱᚾᛏ•ᚫᛋᚣᚢᚻᚱᛏ•ᚻᚳ•ᛋᛟ
ᛏᛟᛝᚢᚱ•ᛋ•ᚠᚩᛖᚹᛠᛟᛚᚠᚫ•ᛗᚱᛝ•ᛞᚪᛗᚱ•ᚹ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
SHEOGMIAF SYENGC.THJGAE FJOE 
ONTH NEWBASOEEOINGU NAEGITH HBNIA 
PBN EOJTH ANGYX BDP EIAFXGF 
SPTFPUNGYNGXIA YH BU GOP NGAETH I
AEHXTHPG YFNGCJ THAMINGIIAY HEO THAE
IA XY EUNG CFN EOTHJITH THP YNGEA YN
EY DXNGW BCXDBF MTNE EAJNLG
B XGTH.YIDA NGGMJROLEO YTPITHDJ 
OEHL EA FXAEPGX FLWEOTAE FGN MEOLN 
NGMFRIA AS EAMNGXXEODB OEDMO EA
EOH DNGG OENGLURNT AESYUHRT HC SOE
TOENGUR S FOEWEAOELFAE MRNG DAMR W
```
</details>

### Naša str. 1 (izvorna LP2 str. 1, slika 18.jpg) — 266 runa

```
ᚪᛁᛗᛋᚾ•ᛋᛟᚱᚢᚹᛋᛚᛡ.ᛟᚪᚫᛝᛋᛞᛈᛏ•ᚳᚱᚦ
ᛡ•ᚱᛒᚩᛞᚦᚠ•ᚣᛉᛁᛏ.ᛟᛁ•ᚠᛚᚩ•ᚠᛠ•ᚱᚩᛟᛗᚻ
ᛗᚷᛈᚻ•ᚫᚻᚾᚩᚻᚣ•ᛟᛋᛚ•ᚾᚷ•ᚫᚣ•ᛟᚳᛒᛚᛄ•ᛝ
ᛚᛟ•ᚫᛄᛠᚹ•ᛠᚦᚩ•ᛒᛟᚣ•ᚳᚠᚳᛄ•ᛚᚫ.ᚾ•ᚦᛈ•
ᚢᛉ•ᛟᛉᚷ•ᛈᚠᛋᛇᚫᛟ•ᛝᛈᛇᚩᛖᚪ•ᚷᚫᛡᛝᚦᚩ
•ᛈᚪᛟᚦᚱᛝᚫ•ᚳᛋᛒᛇᚣᚻ•ᛏᛉᛖᛚᚱ.ᚷᚹᚣ•ᛄᚠ
ᛁᚾᛡᚳᚣᛠᛁᛡ•ᚩᚦ•ᛖᚳᚫᚳᛉᛡᛠ•ᚩᛚᚳ•ᚠᚱ
ᛞᛝᛖᚢ•ᛞᚳᛚᛠᛋᛉᚳᚷᛡ.ᚹᛋᚦ•ᚠᛞᛝ•ᛁᛡ
ᛗᚪᚫᚷ•ᚹᛋ•ᚾᛞ•ᚳᛈᚦᛉᛈᛠᛠ•ᚹᚢ•ᛠᚹ•ᚠᚹ
ᛄᚣ•ᛉᛞᚹᚳᚷᚳᛟ•ᛞᛉᛟ•ᚱᛡᚷ•ᚾᛈᚪᚣᛈ•ᚳ
ᚣᚻ•ᚠᛖᛄᛠᚾ•ᛟᚫ•ᚢᚪ•ᚻᚱ•ᛖᛠᚦᚠᛄᚪ•ᛚᛉ
ᛋᛏ•ᛗᚠᛚᚠᛏ•ᚷᛁᚦ•ᚢᛚᚷ•ᛉᛠᛏᛋᛚᛄᛈ•ᛚᛉᛁ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
AIMSN SOERUWSLIA.OEAAENGSDPT CRTH
IA RBODTHF YXIT.OEI FLO FEA ROOEMH
MGPH AEHNOHY OESL NG AEY OECBLJ NG
LOE AEJEAW EATHO BOEY CFCJ LAE.N THP 
UX OEXG PFSEOAEOE NGPEOOEA GAEIANGTHO
 PAOETHRNGAE CSBEOYH TXELR.GWY JF
INIACYEAIIA OTH ECAECXIAEA OLC FR
DNGEU DCLEASXCGIA.WSTH FDNG IIA
MAAEG WS ND CPTHXPEAEA WU EAW FW
JY XDWCGCOE DXOE RIAG NPAYP C
YH FEJEAN OEAE UA HR EEATHFJA LX
ST MFLFT GITH ULG XEATSLJP LXI
```
</details>

### Naša str. 2 (izvorna LP2 str. 2, slika 19.jpg) — 201 runa

```
ᛟᛗ•ᚢ.ᚻᛏ•ᛒᛇᛚᛞᚻᛒᛗ•ᛠᚱᛒ•ᚾᚻᛒᛖᚷᛇ•
ᛞᛚᚹᛇᛡᛈᚩ•ᚻᛖᛠ•ᚹᛁᚱᛁᚻ•ᚢᚦᚻᚣ•ᚾᛉᛒᚷᛄ
ᛈᚢ•ᛝᛠᚠᚾᛁᛖᛞᛡᛝᚱ•ᛞᛒᛄᛡᛟᛗᛁ•ᚠᛏ•ᛄ
ᛞᛁᚦᚱᛚᛋ•ᛖᛇᚩᚷᛒᛏᛞ•ᚦᚪᚾᚳᚣ•ᛡᛋᚦᛞ•ᛝᚠᛚ
ᛖᚷᚻᚳ•ᛖᚩᛁᛏᚾᛉ•ᛈᛏᚠᚻᚱᛞᛖᚠᛏ•ᚫᚹᚻ•ᛒ
ᚳ•ᚠ•ᛈᚪᛚᚢᛠᚾᛚᛄ•ᛄᚳᛚᚹᛠᛞᚢᛞᛇ•ᛠᛉ
ᛞᚹᚻᛠ•ᚦᛡᚫᚳᛚᛏᚹᛖᛁᚳ•ᛈᛟᛞᚳ•ᚾᚻᚪ•ᚱᛁᚷ
ᚦᛠᛖᛏᚷ•ᚦᚻᚩᛡᚹᚫᛄᛖ•ᛝᛠᛞ•ᚩᚫ•ᚪᛚ•ᛒᛄ
ᚳᚢᛉᛏᚪᛒᛄᛈ•ᚠᛠ•ᚻᛞᚾᛡᚢᛈᛋᚢᚹ.
&$
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
OEM U.HT BEOLDHBM EARB NHBEGEO 
DLWEOIAPO HEEA WIRIH UTHHY NXBGJ
PU NGEAFNIEDIANGR DBJIAOEMI FT J
DITHRLS EEOOGBTD THANCY IASTHD NGFL
EGHC EOITNX PTFHRDEFT AEWH B
C F PALUEANLJ JCLWEADUDEO EAX
DWHEA THIAAECLTWEIC POEDC NHA RIG
THEAETG THHOIAWAEJE NGEAD OAE AL BJ
CUXTABJP FEA HDNIAUPSUW.
&$
```
</details>

### Naša str. 3 (izvorna LP2 str. 3, slika 20.jpg) — 217 runa

```
ᛚᛄ•ᛇᚻᛝᚳᚦᛏᚫᛄᛏᛉᚻ•ᛏᚢᛟ.ᛋᛈᚱᚷ
•ᚣᚾᚪᚷᛇᛝᚾ•ᚹᚠᚣᚾᛒᛠᛡ•ᛈᚾᚣᚪᛋᛗ
ᛒ•ᛡᛠᛡᛁ•ᚩᛒᚱᚾᛚᛠ•ᚱᛚᛚᛖᛒᚹᚾᚻᛗᚠ
ᛟᛒ•ᛝ•ᚱᚪᛡᚷᛟᛇᛏᛗᛉ•ᛞᛇ•ᛗᚣᚻᛠ•ᛁᛚᛋ•ᚾ
ᚹᚳᚠᛈᛗᛈᛚ•ᛠᛋᚦᚠᛟᛡ•ᚦᛖᚣ•ᚳᛄᛚᚳᛡᛗ•
ᛒᛞᚳᛇ•ᛄᛁᛏᛟ•ᛞᛠᛖᛡᚾᛏ.
&ᛈᛞᚦ.ᛇᛞᛇ•ᚫᛚᚳ•ᛡᛇ•ᛠᚻ•ᚹᛗᚣᚦ
ᚢ•ᚻᛏᚦᚱᚻᛝ•ᛚᛝᛋ•ᚾᚫᛠᚷᛋᛚ•ᛋᛉ
ᚩᚻᚹᛞᛗᛖᛗᚪᚠ•ᚳᚣᚳᚫᚾ•ᛏᚦᚷ•ᛁᛄᛁ
•ᚳᛞᛡᛉ•ᚻᚫᚫᛠᚷ•ᛠᛝ•ᚠᛏᚩᚱᛞᚳᛇ•ᚠᚢ
ᛉᛠᛒᚩ•ᛉᛁᚣᚷᛋᛋᛒᛠ•ᚩᛁᛈ•ᛁᛄᛁᚩᛖ•ᚻᛠᚻ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
LJ EOHNGCTHTAEJTXH TUOE.SPRG
 YNAGEONGN WFYNBEAIA PNYASM
B IAEAIAI OBRNLEA RLLEBWNHMF
OEB NG RAIAGOEEOTMX DEO MYHEA ILS N
WCFPMPL EASTHFOEIA THEY CJLCIAM 
BDCEO JITOE DEAEIANT.
&PDTH.EODEO AELC IAEO EAH WMYTH
U HTTHRHNG LNGS NAEEAGSL SX
OHWDMEMAF CYCAEN TTHG IJI
 CDIAX HAEAEEAG EANG FTORDCEO FU
XEABO XIYGSSBEA OIP IJIOE HEAH
```
</details>

### Naša str. 4 (izvorna LP2 str. 4, slika 21.jpg) — 261 runa

```
ᛚᛡ•ᚣᛈᛉᛁᚹᛗᚳᛁ•ᛚᚷᚠᚾᛡᚳᛉ•ᛈᚩᚱᛡ•ᚻ•ᛄ
ᛗ•ᛟᛉᛝ•ᚢᛗᛇᛠᚷᛝ•ᛝᚹᚳ•ᛚᛝᚢ•ᛉᛄᚠᛟ
ᚢ•ᚷᛠ•ᛗᛉ•ᚪᚹ•ᛚᚢᛉᚫ•ᛗᛞᛝᚻᚱᚣ•ᚻᚪ•ᚷᛁ
ᚠᚷᚳ•ᚫᛝᛄᛇᛉᛡ•ᚾᚦᛒᚢᛄᚱ.ᚹ•ᚷᛚᛟᚷ•ᚦᛇᚠ•
ᚦᛠᛁ•ᛋᚷ•ᚷᚣ•ᛠᛡᛈ•ᛡᚫᛚ.ᚦᛠᛉᚫ•ᛖᛗ
ᛖᛏᛟᛏ•ᛠᚳᚠ•ᚳᛠᚷ•ᚦ•ᛈᛁᚳᚾ.ᛇᚣᛝᛄᛝ
ᛗᚹᚳᚾ•ᛒᚣᛠ•ᚩᛟᚷᚱ•ᛗᚱᛗᛈᛡᚹ•ᚫᛟᚦᛟ•ᛈ
ᛉᛄᛚ•ᚱᛚᚱᛒᚪᛈᛏᛉᛚᛏ•ᛗᛉᛁᚹ.ᛄᛋᛟᛗᚾᚱ
ᛖᛒᛋ•ᚳᛏᛚᛟ•ᛋᛒᚠᛉᚦᚪᛠᚢ•ᛇᛉ•ᚱᚷᛏᛇᛠ
ᛁᛄᛒᛟ•ᛉᚷᛄᛝ•ᛠᚦ•ᚱᛝᛒ•ᚾᚢᚪᛝᛒᛈᛋᛠ•ᛈ
ᚹᚩᚻᛖ•ᚫᛇᚷᚾᚫᛋᛇ•ᚩᛈᛗ•ᛖᛉᛡᛒᚹ•ᚢᛖᛁᛞ•
ᛈᚪᛇᚷᛋᚳᚷᛞᛈᚣ•ᛡᛚᚦᚱ•ᚳᚢᚠᛇᚦ•ᛉᛖᛚ•ᚢ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
LIA YPXIWMCI LGFNIACX PORIA H J
M OEXNG UMEOEAGNG NGWC LNGU XJFOE
U GEA MX AW LUXAE MDNGHRY HA GI
FGC AENGJEOXIA NTHBUJR.W GLOEG THEOF 
THEAI SG GY EAIAP IAAEL.THEAXAE EM
ETOET EACF CEAG TH PICN.EOYNGJNG
MWCN BYEA OOEGR MRMPIAW AEOETHOE P
XJL RLRBAPTXLT MXIW.JSOEMNR
EBS CTLOE SBFXTHAEAU EOX RGTEOEA
IJBOE XGJNG EATH RNGB NUANGBPSEA P
WOHE AEEOGNAESEO OPM EXIABW UEID 
PAEOGSCGDPY IALTHR CUFEOTH XEL U
```
</details>

### Naša str. 5 (izvorna LP2 str. 5, slika 22.jpg) — 263 runa

```
ᚱᚫ•ᛉᚻᛄᚫᛗᛚᚠ•ᚳᛝᛞ•ᛁᛝᚩ•ᚳᛋᛟᛖᚣᛟᚻᚢ•
ᚷᛞᚹᚪ•ᛖᛋᚷᛝᚠᛉ•ᛞᛉᛄ•ᛠᚻᛁ•ᚦᛈᛉᚣ•ᛡ•
ᛇᛞᛇᛝᛇᛝ•ᛖᛠᛞᚱ•ᛚᛇᛏ•ᛉᛏᚣ•ᚱᛇ•ᛈᛝᛇ
ᛈᚩᛁᛚᛖᚠ•ᛇᚫᚪ•ᚣᛝᚠᚣ•ᚠᛞᚾᛚ•ᛉᛏᚾᚫᛋ.ᛁᚩ
ᚳᚢ•ᚣᛠᚾᛏᚷᚳᚪ•ᛉᛡᛇ•ᚦᛄᚣᛄᛚᛟᛖᛚ•ᚣ.
ᛈᛡ•ᛖᚹᛟ•ᛇᚾᚪ•ᚻᛞᛇᛋ•ᚦᚣᛇᚦᛄᚦᚱᚢ•ᚳᛠ
ᚪ•ᚢᛄᛡᛈ•ᚣᚫᛇᛋ•ᚻᛠᛏᚣᛞᚣᚫᚠᚻᚩ•ᛟᛗ
ᛉᛟᛄᚷ•ᚢᛡᚱᛡᚳ•ᛁᚠᛟ•ᛁᛄᛈᛒ•ᛖᛝᚣᚦᚩᚫᚣ•
ᛠᛉᛡᛖᛚ•ᛁᚱᚣᛞᛠᛄ•ᚫᚳ•ᛗᚷᛁᚫᚢᚪᚫ•ᛄᚪ
ᚻᛈ•ᚠᛞᛚᛁᛠᛈᛟᚣᚩ•ᚢᛒᚷᛝᛟᚢᛝᛋᚢᚳ•ᛏ
ᛞ.ᚫᛈᚩᛄ•ᛒᚻᚱᛁᚷᚻᛄ•ᚣᚹᛗᛇᚾᚫ•ᛞᛝᛇ•ᛟᛄ
ᛝᚳᛖᛠ•ᛉᚪᚱᚣ•ᚪᚢᛏ•ᚳᛈᚳ•ᚩᛇᛟ•ᚫᛈ•ᛏ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
RAE XHJAEMLF CNGD INGO CSOEEYOEHU 
GDWA ESGNGFX DXJ EAHI THPXY IA 
EODEONGEONG EEADR LEOT XTY REO PNGEO
POILEF EOAEA YNGFY FDNL XTNAES.IO
CU YEANTGCA XIAEO THJYJLOEEL Y.
PIA EWOE EONA HDEOS THYEOTHJTHRU CEA
A UJIAP YAEEOS HEATYDYAEFHO OEM
XOEJG UIARIAC IFOE IJPB ENGYTHOAEY 
EAXIAEL IRYDEAJ AEC MGIAEUAAE JA
HP FDLIEAPOEYO UBGNGOEUNGSUC T
D.AEPOJ BHRIGHJ YWMEONAE DNGEO OEJ
NGCEEA XARY AUT CPC OEOOE AEP T
```
</details>

### Naša str. 6 (izvorna LP2 str. 6, slika 23.jpg) — 196 runa

```
ᛉᚳᛏᚻᛞᛇ•ᛉᛒᛠ•ᚫᚾᛄ•ᛠᚪᛒ•ᛖᛠᚹ•ᛡᛚ•
ᚹᛁᛡᛋᛈᛚᚦᚪᛋᛄ•ᛡᛞᚣᚱᛞᛟ•ᚦᚱᛉᛟᚹ•ᚣᛞᛏ•
ᚷᛚᛡᚻᚹᛗᚱ•ᛝᚠᚳ•ᚱᚫᛁᛒᚷᛈᚣ•ᛞᚪᚱᚪᛉᛟ•ᚢ
ᚩᛁᛠ.
&ᚪᛏᛉᛒ•ᛗ•ᚷᛡᛋᛒ•ᛉᛇ.ᚷᚾᛠᚫᚷᛝᛞ•
ᛉᛖᛏᚩᚷᛡ•ᛝᚻᛏ•ᚳᛁᚣ•ᛄᛏ•ᛟᚩᚻᚱᛄ•
ᚳᛖᛡᚩ•ᛞᚪᛏᚣᚢᚾᚱᛇ•ᚫᚫᛁᛖᚠᛝᚦᚻ•
ᛉᛁᛟᛋᛁ•ᛗᚪ•ᚢᛄᚳᛋᚹᚾᚣ•ᚩᛈᛉᚱ•ᛚᚫᛟᛏᛡ•ᛄ
ᛈᛗ•ᛞᛋᚠᛗ•ᛟᚹ•ᛞᛚᛏ•ᚷᚱ•ᚩᚢᛋᚻᚪ•ᚣᛇᛡᛚ
ᚢᚻ•ᛈᚹᛄᛚᚷᛒ•ᛗᚢᛄᛗ•ᛇᚾᛇ.ᚫᛚᚪᛚᚷᚪ•ᛋ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
XCTHDEO XBEA AENJ EAAB EEAW IAL 
WIIASPLTHASJ IADYRDOE THRXOEW YDT 
GLIAHWMR NGFC RAEIBGPY DARAXOE U
OIEA.
&ATXB M GIASB XEO.GNEAAEGNGD 
XETOGIA NGHT CIY JT OEOHRJ 
CEIAO DATYUNREO AEAEIEFNGTHH 
XIOESI MA UJCSWNY OPXR LAEOETIA J
PM DSFM OEW DLT GR OUSHA YEOIAL
UH PWJLGB MUJM EONEO.AELALGA S
```
</details>

### Naša str. 7 (izvorna LP2 str. 7, slika 24.jpg) — 208 runa

```
ᚻᛝ•ᛚᚦᛒ•ᛋᚳᚢᚳᚩᛡ•ᛚᚳᛄ•ᛉᚪᚾᛇᛉ.ᛠ
ᛗᛈᚢ•ᛗᚠᛚᛠᛝ•ᛒᛉᛁ•ᛚᚦᚱ•ᛠᛡᛁᚳ•ᚩᛉᛖ
ᛞᛡ•ᛏᛋᛗᛠᛄᛈ•ᛠᛟ•ᛡᚫᚦᚹᚻᛈᛇᚪᚷᛈᚻ
ᛠ•ᚳᛚᛠᛈ•ᛡᚣᚾᛁ•ᛚᛡᛁᚳ•ᚫᛇᚾ•ᚫᚳᛡᚱᛡᛚ
ᛞ•ᛒᛟᛝᛡ•ᛉᛗᛝ•ᚳᚻᛟᛠᚾᛈᚳᚦ•ᛁᛇᚦ•ᛇᚢᚩ
•ᚦᛈᚪ•ᛡᛚᛟᚹᛡᛈ•ᛄᛗ•ᚷᛒᛈᛋᚾᛇ•ᛏᚩᚷᚢᚾᚫ
ᛖ•ᚾᚣᛁᛖ•ᛞᛝ•ᛞᛝ•ᛚᚢᛚᛉ•ᚪᚾᛝ•ᛇᚪᛄ•ᚻ•ᛞ
ᚹᛈᚫᚹᚫ•ᛇᛁᛚᛝ•ᚦᚾᚳ.ᛒᛁᛏ•ᛠᚳᚩᛇᛖᛝ•ᚳᚻ
ᛟᚻᚫᛄ•ᛟᛉ•ᛁᚳᛖᛏᛋᚹᛖᚾᛡᚣᛄᛗ•ᛖᚳᚪ.
&ᛞᚩ•ᛟᛏᚦᚫ.ᚳᚹᛄ•ᛉᛠ•ᚷᛠᛗ.
&$
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
HNG LTHB SCUCOIA LCJ XANEOX.EA
MPU MFLEANG BXI LTHR EAIAIC OXE
DIA TSMEAJP EAOE IAAETHWHPEOAGPH
EA CLEAP IAYNI LIAIC AEEON AECIARIAL
D BOENGIA XMNG CHOEEANPCTH IEOTH EOUO
 THPA IALOEWIAP JM GBPSNEO TOGUNAE
E NYIE DNG DNG LULX ANNG EOAJ H D
WPAEWAE EOILNG THNC.BIT EACOEOENG CH
OEHAEJ OEX ICETSWENIAYJM ECA.
&DO OETTHAE.CWJ XEA GEAM.
&$
```
</details>

### Naša str. 8 (izvorna LP2 str. 8, slika 25.jpg) — 255 runa

```
ᛉᛁᛉᛗ•ᚢᛉᛗᚳᚦᛈᚩᛒ.ᛡᚾᛏ•ᛠᛉ
•ᛈᚱᚣ•ᚩᚳᛠᛗᛝᚷᛉᛚᚢ•ᛝᛁᛏᚩ•
ᛄᚠᛝ•ᛋᛚᚾᛞ.ᚩᛗ•ᛇᚫ•ᚱᛞᚹᛏᛄᚦ•
ᚣᚦᛋ•ᚫᚣᛖᛋᛉᛟᛒ•ᛠᚱᛇ•ᛈᛝᚢᛈ•ᚩᚦᛉ•ᚪᚻ
ᛟᚱᛝᚢᛖᚱ•ᚣᛚᛉᛚ•ᛡᛚᚱ•ᛈᚹᛇᚾ•ᛠᚪᚱᛉᛝ•
ᚣᛋᚻᚢᛚ•ᛋᚣ•ᚷᚾᚢ•ᛇᚫᚾᚾ•ᚩᚫᛖᛞ•ᚪᚩᛄᛡᚢ
ᚪᛉ•ᚱᛉᛡᛟᛄ•ᛗᛁᛇᛚᛠᚻᚦᛗᛠᚣ.ᚷᛒᚳᛈ
ᛉᚳ•ᚾᛟᛟᛋᚷᛗᛈᛖᛏᛚᚾᛄ•ᛄᚳᛝᚩ•ᛁᚹᛚᛠᛒ•
ᚠᚪᛖ•ᛏᛝ•ᚾᛈᛠᚩᛏᚦ•ᚻᛝᛉᛈᚻᛈᚳᛈᚱᚢ•ᛚ
ᚠᛖᛟ•ᚷᚪᛒᚠᛁᚫᚠᚢᛟ•ᛗᚠᚣᛝᛄᚳ•ᚻᛏᚠᛚᚫ•ᛖ
ᚦᛋᛚᚩᚢ•ᚫᚩᚪᛗᛟᚢᚹᛇ.ᛒᚾᛋᛚᛝᛄᛟᚾ•ᛗᛚᛒ•
ᛟᛏ•ᚾᛞᛒᚩᚾᚦᛡᚻᛟ•ᚱᛈᚾᚠᛈᛞ•ᛋᚩᛁᛠᚣᚾ•ᛇ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
XIXM UXMCTHPOB.IANT EAX
 PRY OCEAMNGGXLU NGITO 
JFNG SLND.OM EOAE RDWTJTH 
YTHS AEYESXOEB EAREO PNGUP OTHX AH
OERNGUER YLXL IALR PWEON EAARXNG 
YSHUL SY GNU EOAENN OAEED AOJIAU
AX RXIAOEJ MIEOLEAHTHMEAY.GBCP
XC NOEOESGMPETLNJ JCNGO IWLEAB 
FAE TNG NPEAOTTH HNGXPHPCPRU L
FEOE GABFIAEFUOE MFYNGJC HTFLAE E
THSLOU AEOAMOEUWEO.BNSLNGJOEN MLB 
OET NDBONTHIAHOE RPNFPD SOIEAYN EO
```
</details>

### Naša str. 9 (izvorna LP2 str. 9, slika 26.jpg) — 268 runa

```
ᚣᚹᚫᚷᛄ•ᛝᛗᚪᚹᛈ•ᚪᚢᚾ•ᛈᛡᛗᛖᛞᛟ.ᛁ•ᛉ
ᛡᛗ•ᚠᛈᚩ•ᚦᛉᛞ•ᚩᛞ•ᛋᛈᛉᛡᚷ•ᛟᚻᚠᚦᛉᛄ
ᛟᛋᚦᚣᚦ•ᛏᚻᛋᚣ•ᚻᛠᚷᛚᚫᚱᛏ•ᚢᛋᛟ•ᚦᚠᚠᚣ
ᛟᛡ•ᛇᚳᚣᛒᛚᛝ•ᛠᚱᚻᛞ•ᛄᚣᛏᚫ•ᚻᛞᚳᛋ•ᛉ
ᚠᛞ•ᚦᛗ•ᚳᛇᛝ•ᚫᚾᛡᛠᚹᛁᛡ•ᛒᛗᛝ•ᚷᛈᛁᚳ•ᛠ
ᛚᚷᛉᚣᚣᚱᛄ•ᛉᛁᛄᚢ•ᛖᚣ•ᚪᛝᛈ•ᛡᚫᚳ•ᛖᛠ
ᚹᛒᚦᛟᚠᛗ•ᚫᚱᚠᚩᛏ•ᛝᛉᛞ•ᛗᛖᛡ•ᚩᛈᛋ•ᛇᛞ•
ᛇᛟᚫᚾ•ᚷᛗᚣᛁᚫᛁᛄ•ᛈᛄᚩᛡᚷ•ᛈᚳᛄ•ᛚᛖᛡᚻᛚ
ᚷᚱᛇ•ᛟᚣ•ᛠᚣᛗᚹᚾᚹ•ᚠᛁᛄᚢᛗᚫᚾᚳᛗᛠᛁ.
ᚩᛇ•ᛒᛚᛞ•ᚾᚹᚠᚾᛒᚱ•ᛋᛟᚦᛡ•ᚪᛡᛏᚷᚷᚹ•ᚪᛋᛡᚦ
ᛋᚦᛋᚠᛗᚷᛞᛠ•ᛝᛈᚩᚪᚣᛝᛈᛋ•ᛟᚾᛇᚪᛖ•ᚻᚢ
ᚷ•ᚩ•ᚢᚦᛏ•ᛒᚷᚣᛝᚠᚣᛁᚻ•ᚹᛡᛠᚱᚫᚹᛡᛞᚪᚦ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
YWAEGJ NGMAWP AUN PIAMEDOE.I X
IAM FPO THXD OD SPXIAG OEHFTHXJ
OESTHYTH THSY HEAGLAERT USOE THFFY
OEIA EOCYBLNG EARHD JYTAE HDCS X
FD THM CEONG AENIAEAWIIA BMNG GPIC EA
LGXYYRJ XIJU EY ANGP IAAEC EEA
WBTHOEFM AERFOT NGXD MEIA OPS EOD 
EOOEAEN GMYIAEIJ PJOIAG PCJ LEIAHL
GREO OEY EAYMWNW FIJUMAENCMEAI.
OEO BLD NWFNBR SOETHIA AIATGGW ASIATH
STHSFMGDEA NGPOAYNGPS OENEOAE HU
G O UTHT BGYNGFYIH WIAEARAEWIADATH
```
</details>

### Naša str. 10 (izvorna LP2 str. 10, slika 27.jpg) — 263 runa

```
ᚳ•ᛉᚢ•ᛈᛏᛋᚢᛖ•ᚷᚦᛡᛚ•ᛖᛋᛠᛝᛉᛈᛉ•ᚾ
ᛟ•ᛞᛟᛒ•ᚾᚹᚢᛁᛇᛚᛞ•ᛁ•ᚦᚣᚷ•ᛟᛈᛡ•ᛖᚪ.ᚠᛋᛉ
ᛞ•ᛖᚷᚦᛠ•ᚾᛋ•ᛞᛟᛗᛖ•ᛗᚾᛉ•ᚹᛒᛠᛈᛟ•ᛗ
ᛉᚫ•ᛄᚩᛞᚻᛡᚷᚠ•ᚣᛗ•ᛁᚷᛉᚻᚹ•ᚾ•ᛋᛗᚷᛠ•
ᚣᛚᚱᛄᛗᛉᚣ•ᛇᚱᚢᛟ•ᚣᚦᚢᛟᚩ•ᚱᚢᚹ•ᛁᛒᚳ.
ᛠᛏᛞ•ᛚᛖᛋᛄ•ᚳᛟ•ᚷᛞᛡ•ᚢᚹᛝᚻᚫᚢᛈ•ᛏᛈ
ᚩᚣ•ᚾᛇᚦᛟᛏᛇᚳᚠ•ᛒᚪᚾ•ᛗᚦᛝ•ᛟᛠᚢᛁᚪ•ᚾᚻᛝ
ᛉᚩ•ᛇᛁᛡᚠᛟᛒᚦᚠ•ᛋᛒ•ᚠᛞᛇ•ᚩᚦᛏ•7•ᚷ•ᛚᛄᛖᚫ
.ᚣᛁᚫᚹᚻ•ᚫᛏ.ᛁᛉ•ᛉᚻᛞᚩᛠ•ᚫᛋᛝᛚᛝ•ᛖᚩ
ᚻᛗᚩᛟᛒᚦ•ᚱᛚᛋ•ᚳᚻ•ᚪᛡᚾᛇᚱᛉᚦ•ᚣᛉᚻ•ᛡᚾ
ᚢ•ᛗᛉᚹ•ᛖᛈᛖ•ᚩᚳᛈᚳᛞᚪᛉᚢᛗᛝᛟ•ᛋᚾᛟ
ᛉ•ᚠᚱᚳᛒᚢᛄᚱᚫᛝ•ᛒᛋᛟᛠᛡᚪᛚ•ᛏᛟᚾᚫᛟᚪ•ᛁ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
C XU PTSUE GTHIAL ESEANGXPX N
OE DOEB NWUIEOLD I THYG OEPIA EA.FSX
D EGTHEA NS DOEME MNX WBEAPOE M
XAE JODHIAGF YM IGXHW N SMGEA 
YLRJMXY EORUOE YTHUOEO RUW IBC.
EATD LESJ COE GDIA UWNGHAEUP TP
OY NEOTHOETEOCF BAN MTHNG OEEAUIA NHNG
XO EOIIAFOEBTHF SB FDEO OTHT 7 G LJEAE
.YIAEWH AET.IX XHDOEA AESNGLNG EO
HMOOEBTH RLS CH AIANEORXTH YXH IAN
U MXW EPE OCPCDAXUMNGOE SNOE
X FRCBUJRAENG BSOEEAIAAL TOENAEOEA I 
```
</details>

### Naša str. 11 (izvorna LP2 str. 11, slika 28.jpg) — 273 runa

```
ᛡᛋᚳᛖ•ᚹᛒ.ᚾᛚᛝ•ᚦᚾᛁᛠ•ᛒᛡᚱᚠᛖᛁᚹ•ᚾᚠᛗᚢ
ᚷᚾ•ᛄᛚᚳᚱ.ᛝᚣᛉᛋᚪᛟᚱᛉᚳ•ᛒᚫ•ᚠᚢᚪᛖᚪᚹ•
ᛚᚾ•ᛄᛉ•ᚻᚦᛉ•ᛗᛚᚾᛖ•ᛏᛝᚦᚪᚩᚢᛗᚣ•ᚠᛝᚪ•
ᚻᛡᛇᛡ•ᛚᛏᛁ•ᛇᛁ•ᚳᚢᚢᛖ•ᚳᛒ•ᚫᛇᚠᚦᚳᛚᚩᛉᛚ
ᚩᛚ•ᚠᚳᛠ•ᚪᚠᛟᚫᚠ•ᚾᚳ•ᚢᛒᚱ•ᚾᛇᚩᛉ•ᛁᚳᛟ•ᛞ
ᛉᛠᛝᚠᚱᛡᚳᛇ•ᛉᛟᛈᛗᛞᚳᚦᚹᛈ.ᛡᚻ•ᚾᚦ
ᛇᛏᚹᛖᚢ•ᚫᛇᚦ•ᛝᛟᛏᚳᚷᛒᛠ•ᚪᚳᛒᚪᚩᚹᚫ•ᛉ
ᚢ•ᚫᛖᛒ.ᛇᛏᚢᚩ•ᛟᛞᚠᚢᛋ.ᛡᛄᛗᚦᛠᛏᚪ•ᛒ
ᚹᚣ•ᛏᛄᚻᚦᚫ•ᛚᚪᚱᚫᛟᚦᚩᚾᛟᛁᛖ•ᛡᚠᚷ•ᛋᚠᚦᛏ•
ᛠᛡᛠᛁᚢᛡᛇᛝᛞ•ᛉᛏᚠᛒᚻᚢᛋᚳᚱᛇᚹ•ᛇᛈ
ᛋᚢᛚᚪᛈᚢᚳᛖᚠᛞᛉ•ᚦᛠᛇᛝᚻ•ᚣᚱᛗ•ᛟᚾᛚ.
ᛈᚹᛞᚱᛄ•ᚪᛝᛞ•ᛁᚦᛏᚷᚢᚹᚳᚻᛖᚩᚪᛖ•ᛉᚪᚢ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
IASCE WB.NLNG THNIEA BIARFEIW NFMU
GN JLCR.NGYXSAOERXC BAE FUAEAW 
LN JX HTHX MLNE TNGTHAOUMY FNGA 
HIAEOIA LTI EOI CUUE CB AEEOFTHCLOXL
OL FCEA AFOEAEF NC UBR NEOOX ICOE D
XEANGFRIACEO XOEPMDCTHWP.IAH NTH
EOTWEU AEEOTH NGOETCGBEA ACBAOWAE X
U AEEB.EOTUO OEDFUS.IAJMTHEATA B
WY TJHTHAE LARAEOETHONOEIE IAFG SFTHT 
EAIAEAIUIAEONGD XTFBHUSCREOW EOP
SULAPUCEFDX THEAEONGH YRM OENL.
PWDRJ ANGD ITHTGUWCHEOAE XAU 
```
</details>

### Naša str. 12 (izvorna LP2 str. 12, slika 29.jpg) — 261 runa

```
ᚳᛁ•ᚱᚳᚹ•ᛠᛇᛏ•ᚦᚳᚻᚢ.ᛡᚹᛟ•ᚷᛇᛈ•ᚢᛈᚦ•
ᚷᚣᚢᚪᛗ•ᚹᚳᛖᛝᚱᛠᛞᛏᚻ•ᛄᛁᛈᚻᚠᛉᛝᛈ
ᚾ•ᛒᚳᚪᚷᛋᛟ•ᛉᛠᛈᚪᚩᚷᚠᚳᛡᛄ•ᛠᚢᚠᛋᛚ•
ᚣᛚ•ᚢᛒ•ᛉ.ᚱᚣᚾ•ᛁᛠ•ᛚᚹᛋ•ᚠᚦᚪᛠ•ᛈᚷ.ᛏ
ᚷᛡᛟᛠᛡᛒ•ᛉᛄᛒ•ᛖᚾ•ᛞᚠᛠᛗ•ᚦᚪᛗᚠᚪ.
ᚻᛡ•ᛗᛁᛏᛟ•ᚻᚣᚹᛏ•ᚠᛒᛁ•ᚫᛖ•ᛝᛒ•ᛚᛏᛠᛉ•ᛟ
ᛋᚾᛉ•ᚹᛏᛠᛏ•ᛖᚢᛡᛖ•ᛉᚾᛇ•ᛟᚳᚾᚠᚩᚾᚠ•ᚳ
ᚪ•ᚷᚱᚩ•ᛠᚦᚹᚣ•ᛒᛁ•ᛝᛇᛟ•ᚣ•ᚷᛗᚩ•ᛁᚷᛄ•ᚩᛇ•ᚢ
ᛁᛉᛝᚪᚱᛉ•ᛏᛄᛞᛈ•ᚾᛝᚷᛏᚢ•ᛚᚷᚳᛏ•ᚢᛒᛇ•
ᛈᚩᚣᚢᛏ•ᛡᚫᛏᚹᛏᛇ•ᛡᚫᚫ•ᚦᛏᛝ.ᛠᚳᛁᛉ
ᚻᚦᚣ•ᚻᛚᚾᛋᚱᛡᚫᛚᚫ•ᛖᚷᚻ•ᛞᚾᚻᛠ•ᚠᚪᚹᛖᚠ
ᛄ•ᛒᛇᚱᚹᛏᛉᚾᛠᛖᛁ•ᚠᚾᛡᚳ.ᛋᛟᚹ•ᛈᚷᛝᛟ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
CI RCW EAEOT THCHU.IAWOE GEOP UPTH 
GYUAM WCENGREADTH JIPHFXNGP
N BCAGSOE XEAPAOGFCIAJ EAUFSL 
YL UB X.RYN IEA LWS FTHAEA PG.T
GIAOEEAIAB XJB EN DFEAM THAMFA.
HIA MITOE HYWT FBI AEE NGB LTEAX OE
SNX WTEAT EUIAE XNEO OECNFONF C
A GRO EATHWY BI NGEOOE Y GMO IGJ OEO U
IXNGARX TJDP NNGGTU LGCT UBEO 
POYUT IAAETWTEO IAAEAE THTNG.EACIX
HTHY HLNSRIAAELAE EGH DNHEA FAWEF
J BEORWTXNEAEI FNIAC.SOEW PGNGOE 
```
</details>

### Naša str. 13 (izvorna LP2 str. 13, slika 30.jpg) — 272 runa

```
ᚷᚦᚠᛄᚷᚳ•ᛒᛁᛗᛚᛇᛠᚹ•ᚾᚫᚹᚷ.ᚩᚻᚪᛏᚾᛄ•ᚣ
ᛝᛏᛡᛝ•ᚢ•ᚩᚠᚣ•ᛗᚢᛒ•ᛏᚠᛈ.ᚱᚩ•ᛉᚩᛝᛒ•ᛖ
ᛏᚩᛉ•ᚣᛗᚠᛉ•ᛖᚩᚫᚷᚣᛚ•ᚩᛇ•ᚠᛋᚫᛇᛗ•ᛡᛟᚹ
ᚾᚩᚢᚹᛖᛁ•ᚾᚦᚫᛠᚪ•ᛠᛚ•ᚹ•ᛡᚩ•ᚢᚦᛗ•ᛝᛚᚪᚠ
ᛝ•ᛚᚠᛚᚳᛒᚢᛝᛉ•ᚣᛡᚪᚷ•ᚹᛟᚪᚻᚹᚢ•ᛖᛠᚷ•
ᛁᚪᛏᛄᛗ•ᛏᛖᛁ•ᚣᛡ•ᚦᚾᚠᚦ•ᚩᛈᚻᚪ•ᚻᛋᛠ•ᛡᛉ
ᚪᚫ•ᚠᚣᛞᛠᛇᚠᚫ•ᛏᛗ•ᚳᛡᚷ•ᚱᚢᛞ•ᛄ•ᛋᛡᛇᚩ
•ᛚᛟ•ᚦᚱᚫᛒᛚᚦ•ᛖᚪᚦᛗᛚ•ᚦᛉᚪᚱ•ᛟᛖᛒᛄᚱᛄᛖᛁ
ᛈ•ᚪᛖᛠᚠᛄᚢ•ᛞᚹᚦᚣ•ᛉᚷᚩᚳᛡ•ᛇᛗᛞᚳᛏ•
ᚻᛚᚦᛝᛖᛗᚱ•ᛒᚷᛞᛉᛗᛒᛉᚳᛝᚦᚣᛞᚫᛠ•ᛋ
ᛏᛗᛏᚻᚹ•ᛇᚳᚪᛞ•ᛠᚢᛒᛉ•ᛡᛁᛡᛚ•ᚷᛋᚦᛞ•ᚠ
ᚢᚩᛠ•ᛚᛋᚣᛏ•ᛋᚪᛞᚫᚹᛄᛞ•ᛋᛈᛋᛄ•ᚪᛖᛁᛇᛒᛟ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
GTHFJGC BIMLEOEAW NAEWG.OHATNJ Y
NGTIANG U OFY MUB TFP.RO XONGB E
TOX YMFX EOAEGYL OEO FSAEEOM IAOEW
NOUWEI NTHAEEAA EAL W IAO UTHM NGLAF
NG LFLCBUNGX YIAAG WOEAHWU EEAG 
IATJM TEI YIA THNFTH OPHA HSEA IAX
AAE FYDEAEOFAE TM CIAG RUD J SIAEOO
 LOE THRAEBLTH EATHML THXAR OEEBJRJEI
P AEEAFJU DWTHY XGOCIA EOMDCT 
HLTHNGEMR BGDXMBXCNGTHYDAEEA S
TMTHW EOCAD EAUBX IAIIAL GSTHD F
UOEA LSYT SADAEWJD SPSJ AEIEOBOE
```
</details>

### Naša str. 14 (izvorna LP2 str. 14, slika 31.jpg) — 137 runa

```
•ᛏᛄ•ᚠᚩᛚᛞ•ᚾᚷᚳ•ᛚᚷᛗ•ᛠᚦᚢ•ᛟᚻᚾᛟᚣᛡ.
ᛇᚻᚣᚪᛈ•ᚾᛋ.ᛞᚫᛠᚳᛉᛄ•ᚦᚹᛋᚱᚦᚫᚾ•ᛡᛚᚣ
ᚫᛋᛖ•ᛟᚣᛝᛡ•ᚦᚣᚷᛇᚱ•ᛋᛠᛏ•ᛡᚳᛉ•ᛠᚷ•
ᚳᛒᛋ•ᚹᚾᚻᛖᛝᛋ•ᚩᛡᛗᛉᛝ•ᛉᚦ•ᛠᛞᚳᛒᚷ
ᛉᚹᛝᚢ•ᛉᛞᛈ.ᛉᛡᛈᛟ•ᚾᛡᚠᛡᚢᛋ•ᛉᚪᛖ
ᚻᚱᚣᛠᛇ•ᛒᛟ•ᚪᛝᛡ•ᚳᚱᚳᛈᚩᛏ•ᚻᚣᚫᛁᛋᚩᚦᛚ
•ᛟᛚ•ᛋᚪᚢᚪᛈᚻ.
&
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
 TJ FOLD NGC LGM EATHU OEHNOEYIA.
EOHYAP NS.DAEEACXJ THWSRTHAEN IALY
AESE OEYNGIA THYGEOR SEAT IACX EAG 
CBS WNHENGS OIAMXNG XTH EADCBG
XWNGU XDP.XIAPOE NIAFIAUS XAE
HRYEAEO BOE ANGIA CRCPOT HYAEISOTHL
 OEL SAUAPH.
&
```
</details>

### Naša str. 15 (izvorna LP2 str. 15, slika 32.jpg) — 159 runa

```
ᚠᚢᛚᛗ•ᚪᛠᚣᛟᚪ.
&$ᛚᚢᛝᚾ•ᚳᚢ•ᛒᚾᛏᚠᛝ.ᛁᚢᛁᚢ•ᛟᚫᛄᚠᚫ•ᚢ
ᚷᛉᛇᛈᛉ•ᚣᛠᛚᚪᛉ•ᛟᛉᛡᚦᚻᛠ•ᚾ
ᚪᚳ•ᚢᚷᚾ•ᛈᛖᚾᚦᚩᚢᛁᛡᚱ•ᛏᛁᛒᛇᚳᚠᚷ•ᚩ
ᚦᚪ•ᛁᛈᚻᛡᛒ•ᚹᛈᚻᚱᛞᛉᛏᚢ•ᚣᛒ•ᚠᛋᛉᚢ•ᛗᛁ•
ᛡᚱ•ᛝᚢᚠᚦᛝ•ᛈᛟᛒ•ᚻᚷᚻᛡᛚ•ᚩᛞᚪᚳ•ᚦᛈᛞᛋ
ᛡᚻᛇᛚ•ᚢᛏᛋᛞ•ᚦᚢᛞᛝ•ᛚᛉᛝ•ᛏᚩᛚ•ᚪᛚ•ᚣ•ᛟ
ᛡᛉᚣ•ᛒᚻᚫᛄᛡᛁ•ᚱᚦᛚᚠ•ᛠᚾᛝ•ᛉᛗᛒᚩᛠᛈ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
FULM AEAYOEA.
&$LUNGN CU BNTFNG.IUIU OEAEJFAE U
GXEOPX YEALAX OEXIATHHEA N
AC UGN PENTHOUIIAR TIBEOCFG O
THA IPHIAB WPHRDXTU YB FSXU MI 
IAR NGUFTHNG POEB HGHIAL ODAC THPDS
IAHEOL UTSD THUDNG LXNG TOL AL Y OE
IAXY BHAEJIAI RTHLF EANNG XMBOEAP 
```
</details>

### Naša str. 16 (izvorna LP2 str. 16, slika 33.jpg) — 267 runa

```
ᛖᛞᚪᚫᛏᚩᛠᛖᛠᛉᚳᛠᛏ•ᚩᛞᚳᛠᚾᚳᚦ
ᛗ•ᛞ•ᚷᛁᚳᚹᛟ•ᚪᚢᛒᚳᚫ•ᚦᚱ•ᛋᚣᚪ•ᛏᚦᛒ•ᛝᚹᛋᚱᛁ
ᛝ•ᛒᛁᚪᚫᛚ•ᛏᚱᛡᚫᚠᛞ•ᛝᛄᚩ•ᛡᛠᛉ•ᚪᛡᚻ•ᚱᛒ
ᛁ•ᛞᛡᛄᚪᛈᚱᛋ•ᚢᛡ•ᚻᚷ•ᛚᛟᚠ•ᚻᚷᚫᛋ.ᛈᚹᚷᚷ
•ᛗᛟᚪᚾᚱ•ᚩᛟᛞ•ᚷᛟᚠᛠ•ᛡᚷᚳ•ᛉᛠᚠᛚ•ᛒᚫ
ᛈ•ᚩᛄᛈ•ᛄᛗᛠ•ᚾ•ᛉᚪ.ᛡᛖᛋᚷᚫᚦ•ᛄᚷᛉᚩᚦ
ᛄᚳᚣ•ᚢᛄᚦᛄᚪᚾᛏᛒ•ᚳᛈᛡᛄᛋᚫ•ᛋᛗ•ᚻᛞᛠ
ᛉᚢᛗ•ᛏᛠᛖᚣᚠ•ᛄᛏᛋᛗᛞᛟᛁᛝᚪᛉᛖᛈ•ᛚ
ᛇᛞᚦ•ᚪᛋᛉ•ᚳᛒᚢᛟᚳᛒᛚᚾᛟᛝᛉᚩ•ᛖᚳ•ᛝᛟ
ᚳᛁᛒᛈᚫ•ᚣᛖᛄᛝ•ᛞᚢᚱ•ᛉᛟᚩ•ᚠᚹᚩ•ᚣᛁᚠᚢᛇ•ᛚ
ᛏᛈᛒᛗ•ᛇᛝ•ᚢᚳᚱᛡ•ᛖᚩᛁᚣᛄᛏᛡ•ᛖᚠᛇᚠᛚ•ᛁ
.ᚣᚷᚠᛝᛡᛈᚷᛒ•ᛡᚩᚷᛡ•ᛟᚾᚹᛡᛈᛟ•ᚦᛈ•ᛟᚷ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
EDAAETOEAEEAXCEAT ODCEANCTH
M D GICWOE AUBCAE THR SYA TTHB NGWSRI
NG BIAAEL TRIAAEFD NGJO IAEAX AIAH RB
I DIAJAPRS UIA HG LOEF HGAES.PWGG
 MOEANR OOED GOEFEA IAGC XEAFL BAE
P OJP JMEA N XA.IAESGAETH JGXOTH
JCY UJTHJANTB CPIAJSAE SM HDEA
XUM TEAEYF JTSMDOEINGAXEP L
EODTH ASX CBUOECBLNOENGXO EC NGOE
CIBPAE YEJNG DUR XOEO FWO YIFUEO L
TPBM EONG UCRIA EOIYJTIA EFEOFL I
.YGFNGIAPGB IAOGIA OENWIAPOE THP OEG
```
</details>

### Naša str. 17 (izvorna LP2 str. 17, slika 34.jpg) — 273 runa

```
ᛚᚦ•ᛈᛞ•ᚦᛇᛒ•ᛡᚪᛒᚪ•ᚾᛗ•ᚳᚾᛖᛡᚹᛝᛏᚱ•ᛝᚫ
ᛚᛟᛁᛇᚣ•ᛝᛡᚾᛏ•ᚱᛁ•ᛋᚪᛖ•ᛇᚢ•ᛝᛞᛄ•ᚠᚱᛠᛗ
ᛠᚪ•ᚫᛈ•ᛏᚠ•ᛖᛏᚷᚾᚠᛁᚠ•ᚱᚻᚱᛇᛒ.ᚻᛈᛏ•ᛇᚱ
ᛝᛡᛒᚹᛚᛏ•ᛗᛉᚦ•ᚾᛄᚳᚫ•ᚷᛈ•ᛋᛖᚩ•ᚢᛝᚩ•ᛏ
ᛈᛁᚣᚾᚪ•ᛏᚹ•ᚠᛗᚾᛟᚾᚳᛒ.ᛄᛉᛡ•ᛟᚪᛁᚫᛝ•ᛒ•
ᛉᛏᛄᛁᛋ.ᛠ•ᚳᛖᚱᚦᚣᚩᚣ•ᛈᚫᚷ•ᛡᛄᛁᚩ•ᚱᚦ
ᛠ•ᛇᚦᚩᛉ•ᚾᚱᚾᚫᛁᛉ•ᛁ•ᛝᚣᚫᛡᚫᛗ•ᚹᛖ•ᛇᚷᚻ
ᛖᛗ•ᚷᚢᛞᚹ•ᛄᚻ.ᛉᚱᚢᛄᚢᚾᛈ•ᛋᚣᛄᚫ•ᛈᚳ
ᚣᚳᛒᛡ•ᚫᛟᚪᚠ•ᛏ•ᚷᚩᛇᛟ•ᛁᚱᛗ•ᛖᛉᛟ•ᛗᛇᚫᛟ
ᚦ•ᚱ•ᛞᛁᚢᚦᚻᛗᛡᚾ•ᛁᚦᚻᛚ.ᛏᚳ•ᚪᚦ•ᚠᚪᚫᚣᚻ
ᛠ•ᚦᚠᛋᚠᛝᚷᚱᛈ•ᛏᛄᛉᛟ•ᚷᛚᚻ•ᚩᚪᚦᛏᚳᛁ•ᚠ
ᚣᚢᛁᚹ•ᛟᚪᚣᛁᛠᛄᚪ•ᛟᛝᚦ•ᛟᚠᚦᚾ•ᛇᚷ•ᛠᛚᛒᚠ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
LTH PD THEOB IAABA NM CNEIAWNGTR NGAE
LOEIEOY NGIANT RI SAE EOU NGDJ FREAM
EAA AEP TF ETGNFIF RHREOB.HPT EOR
NGIABWLT MXTH NJCAE GP SEO UNGO T
PIYNA TW FMNOENCB.JXIA OEAIAENG B 
XTJIS.EA CERTHYOY PAEG IAJIO RTH
EA EOTHOX NRNAEIX I NGYAEIAAEM WE EOGH
EM GUDW JH.XRUJUNP SYJAE PC
YCBIA AEOEAF T GOEOOE IRM EXOE MEOAEOE
TH R DIUTHHMIAN ITHHL.TC ATH FAAEYH
EA THFSFNGGRP TJXOE GLH OATHTCI F
YUIW OEAYIEAJA OENGTH OEFTHN EOG EALBF
```
</details>

### Naša str. 18 (izvorna LP2 str. 18, slika 35.jpg) — 260 runa

```
•ᛠᚪᛄᛇᛠᛚ•ᚱᚷᛋ•ᚹᚩᛒᛁ•ᛠᚳ•ᛁᛞᛄ•ᛖᛗᚱ•ᚷ
ᚪᚻᛠᛚᚷᚩ•ᛉᚻ•ᛡᛝ•ᛞᚱᚹᚩᛈᛡ•ᚣᚳᚦ•ᛁᛇᚢᛁ•
ᛟᚦᚠᚳᚻ•ᚩᛁ•ᛝᚾᛁᛞ•ᛏ•ᚫᚱᛝᚫᛈ•ᛠᛞᛇᛉᚳ
ᛠᚩᛟᛖ.ᛗᛈᛒᚦᛝᛋᚢᛡ•ᚻᛡᛏ•ᛉᛇᚷᚠᛡᛡ
ᛟᚢ•ᛡᚦᚣᛞᚪᚫᛝᛒ•ᚳᚩᚷ•ᛏᛞᚦᛁ•ᚠᛒᛖ•ᚦᛟᚳ•
ᚠᚻ•ᛞᚠᚣᛋᚾᛟ•ᛠᛇᛄ•ᛖᛉ•ᚩᛈᛠᛚᚪ•ᛟᚩᚾ•
ᛄᛉᛋ•ᚣᚫᚷᛖᚩᛟᚢᚱᚹᚢ•ᛟᛡᛄᛇᚢᛞᛉ•ᛒᛇ
ᚳ•ᛝᛚᛗᛠᛗ•ᚪᚱᛡᛗᛒᚩᚹ•ᛋᛖᚾᚻᚣ•ᛈ•ᛞᛚᛞ
•ᛈᛏ•ᚪᛞᛚᛉ•ᛟᚱᚾᚹ.ᛠᚠᛁ•ᛟᚾᛒ•ᛇᛟᛖᛝᚳᚠ
ᛏᛞᛏ•ᛇᚫ•ᛝᚢ•ᛠᛡᚫᛖᛟᛞᛝᛠ•ᚠᛗᛒᛚ•ᛏ
ᚢ•ᛈᚱᚹᛟᛇᛉ•ᚳᛟᛈᛏ•ᚢᚠᚳᛞ•ᛄᛋᛞᛈᛚ•ᚠᛝ
ᚱᛄᚣ•ᛞᛗᛖᚣ•ᚢᛖᛝᛠᚳᛞᛈᚩᛠ•ᛏᛒᚳ•ᚷ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
 EAAJEOEAL RGS WOBI EAC IDJ EMR G
AHEALGO XH IANG DRWOPIA YCTH IEOUI 
OETHFCH OI NGNID T AERNGAEP EADEOXC
EAOOEE.MPBTHNGSUIA HIAT XEOGFIAIA
OEU IATHYDAAENGB COG TDTHI FBE THOEC 
FH DFYSNOE EAEOJ EX OPEALA OEON 
JXS YAEGEOOEURWU OEIAJEOUDX BEO
C NGLMEAM ARIAMBOW SENHY P DLD
 PT ADLX OERNW.EAFI OENB EOOEENGCF
TDT EOAE NGU EAIAAEEOEDNGEA FMBL T
U PRWOEEOX COEPT UFCD JSDPL FNG
RJY DMEY UENGEACDPOEA TBC G
```
</details>

### Naša str. 19 (izvorna LP2 str. 19, slika 36.jpg) — 271 runa

```
ᚾᚩᛟᚾᚠ•ᚩᛁᚠᚢᛋᚾ•ᛞᚹᛠᛇᛈ•ᚱᚩᚩᛄ•ᚪᛟ•ᛇᛠ
ᛄᛁ•ᛟᛄᛞᚢᚳᛝᚩ•ᚱᛝᛋ•ᛄᛁᛈᛉᛖ•ᛞᛁᚾᛗᛗᚳ
.ᛉᚩᛁᛄᛞᚳ•ᚢᚪᛇ•ᚦᛡᛇᚻᛠᚣ•ᛠᚻ•ᚠᚩ•ᛡ
ᛠᛋᛟᚪ•ᚹ•ᚫᚻᚩᛄᚢᚱᚩᚣ•ᛏᚫᚪᛡᚷ•ᛄᛚᛄ•ᛝᛏ
ᛖᛒᛚᛉᚻ•ᚱᚩᚫᛇᛈᛄᛠ•ᚳᛈᛚᚣᛈ•ᚪᛠᚻᚻᛋ
ᚫ•ᚩᛝᚹ•ᛋᛞᚠᚳᛠ•ᚩᛇᚫᚪᚩᚹᛗᚪ•ᚣᚫᚷᚫᛄᚱᚹ
ᛞ•ᚱ•ᚦᚷᚳᚹ•ᚾᚷᛡ•ᛚᛒᚳ•ᛄᚷᚹᚹ.ᚱᛁᚠᛏ•ᚠᛚ•ᛋᛄ
ᛚᚪᛄᚱᛏ•ᛞᚷᚫᛠᚠᛉᛞ•ᚫᚷᚻᛏ•ᛗᚣᛈ•ᛏᛒᛟ
ᛝ•ᛄᛋᚾ•ᛝᛁᚹ•ᚦ•ᛠᛝᛞᚾᛟᚷᚫ•ᛁᛗ•ᛝᛉᚱᛞᛋ
ᛗ•ᚠᚫᚹ•ᛟᛋ•ᚦᛞᛞᛈᛝ•ᛞᛡᚷᛒ•ᚪᛟ.ᚦᛡᛒ•ᚪᚹ•
ᚾᛉᚫ•ᛚᛈᛁ•ᛒ•ᚠᚾᚠ•ᛡᚩᛏᛞᚾᛋᛖᚳᚻ•ᛖᚻ•ᚢᛟ•
ᚪᛖᛗᛝ•ᛠᚫ•ᛈᚩᚪᛞ•ᚠᚫᚻ•ᚠᛏᚦᛄᛚᛄᛒ•ᛗᛇ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
NOOENF OIFUSN DWEAEOP ROOJ AOE EOEA
JI OEJDUCNGO RNGS JIPXE DINMMC
.XOIJDC UAEO THIAEOHEAY EAH FO IA
EASOEA W AEHOJUROY TAEAIAG JLJ NGT
EBLXH ROAEEOPJEA CPLYP AEAHHS
AE ONGW SDFCEA OEOAEAOWMA YAEGAEJRW
D R THGCW NGIA LBC JGWW.RIFT FL SJ
LAJRT DGAEEAFXD AEGHT MYP TBOE
NG JSN NGIW TH EANGDNOEGAE IM NGXRDS
M FAEW OES THDDPNG DIAGB AOE.THIAB AW 
NXAE LPI B FNF IAOTDNSECH EH UOE 
AEMNG EAAE POAD FAEH FTTHJLJB MEO
```
</details>

### Naša str. 20 (izvorna LP2 str. 20, slika 37.jpg) — 269 runa

```
ᛈ•ᛄᚢᛒ•ᚷᛁᛇ•ᛈᛉᚣ•ᛈᛟᚦᛞᚱᛠᚪᛡ•ᛝᛡᛒᛚ
ᚻᚦᚫᛉ•ᛟᚫ•ᚪᛇ•ᛉᚳ•ᛠᚠᚫ•ᚢᚣᚦᛋ•ᚠᛝᚠᚱᚹ•
ᛟᛒᛗᚷᛞᚾᛡ•ᛞᚪ•ᚻᚣᛇ•ᚱᛚ•ᛖᚣᛇᚻᛠᚩ•ᚢ
ᚳᚱᚻ•ᛡᛟᛗᛠᛝᛄᚦ•ᛄᚢᛁᛇ•ᛄᛁ•ᛖᚷᛁ•ᚪᛇᛏ•ᛝ
ᛡᚳᛚ•ᛇᚠᛗᚪ•ᚷᛚᛒᛋ•ᛉᛞᚫᛟᛋᛚ•ᚹᛏᛠᛗ•ᛚᚦ
ᛗ•ᛝᚦ•ᚣᛈᚠ•ᚪᛞᛚᚪᛖᛚᚩ•ᚱᚷ•ᛚᚳᛇᛏᚷᚣᛟᛗ.
ᚪᛁ•ᚷᛄᛒᛡᛗ•ᛞᛈᚪᚳᛠᚷᛋ•ᛏᛈ•ᚩᛋᛏᛗᚱᚣ
ᛋᛉ•ᛁᛄᛚᛝᛚᛁ•ᛉᚢᛠᛗᛇᚢᛋᚻ•ᚳᛉᛄᚩ•ᚠᛄᚠ•
ᛁᚣᛁᛟ•ᛏᚷᚱᚦ•ᛡᛒᛋᚳ•ᛇᚢᚷ•ᛚᚱ•ᛁᛗᚱ•ᛗᛝᚻᛈ
ᚫ•ᛝᛋᚫ•ᛖᛈᛁ•ᛒᛇᚹᚫᚢᛄᚳᛒ•ᚦᛋᚹᚦᚫ•ᛡᛟᚷᛚ•
ᛞᛚᚢᛟᛡ•ᚱᛞᚱᛒᛄᚳᚢᛠ•ᚩᛉᛉ•ᛝᛡᛄ•ᛁᚫᛟ
•ᛖᛗᚹ•ᛖᛉᚦᛗᚪᛋᛉ•ᛞᚦ•ᛡᚢ•ᛉᛗᚫᛋᚳᛖ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
P JUB GIEO PXY POETHDREAAIA NGIABL
HTHAEX OEAE AEO XC EAFAE UYTHS FNGFRW 
OEBMGDNIA DA HYEO RL EYEOHEAO U
CRH IAOEMEANGJTH JUIEO JI EGI AEOT NG
IACL EOFMA GLBS XDAEOESL WTEAM LTH
M NGTH YPF ADLAELO RG LCEOTGYOEM.
AI GJBIAM DPACEAGS TP OSTMRY
SX IJLNGLI XUEAMEOUSH CXJO FJF 
IYIOE TGRTH IABSC EOUG LR IMR MNGHP
AE NGSAE EPI BEOWAEUJCB THSWTHAE IAOEGL 
DLUOEIA RDRBJCUEA OXX NGIAJ IAEOE
 EMW EXTHMASX DTH IAU XMAESCE 
```
</details>

### Naša str. 21 (izvorna LP2 str. 21, slika 38.jpg) — 273 runa

```
ᚳᚫᛠ•ᛞᚳᚷ•ᚩᛁᛇ•ᚾᛟᚷᚣᚳᚦᚳᚦ•ᛗᚣ•ᛈᚪᛒ
ᛈ•ᚻᚢᚻᚾᛏᚫᛒᛇᚩᛁᛈ•ᚫᚩᚣ•ᛡᚣᛗᚷ•ᚠᚱᛡᛚ
ᛏ•ᛖᛟᚩᛈᛚᚩᚷᛁᛟᛠ•ᛞᛖᚳᛗᛁᚣ•ᛈᛚ•ᛁᚹᛋᛄᚹ•
ᛟᛡᚪ•ᚦᛖᚩᛄᚷᛋᛝᚣᛗᛟᚻ•ᛗᚠᚦᛉᚦᚫᛋᛈᚣᚩ
ᚠ•ᛈᛟᛋᛖᚫᛇᛗᛚᛈᚾ•ᛡᚠᚳᚾᚩᛄᛋᛡ•ᚫᛄᚦᚪᛠ
•ᛈᚻᛋᛟ•ᛗᚹ•ᚱᚣᛁᚢ•ᛉᚹᛋᚱ•ᛞᛈᚦᛈᚩ•ᛞᛄᚩ•
ᚢᛈᛖᚪᚫᛉᚫ•ᛏᚱᛟᛏᛒ•ᛠ•ᚫᚳᚾ•ᛖᛝᚦᛄᛄᚠ
ᛚᚾᚩᛒ•ᛉᚷ•ᚪᚩᛚ•ᚪᚢ•ᛞᚻᚳᚹᛚᛡᛞᛇ•ᛟᚩᛡᛚᚳ
•ᛡᚳᛉ•ᛝᛠᛝᚷᛝᛞᛄᛏ•ᛠᛈ•ᚹᛈᛗ•ᛈᚱ•ᚫ
ᛏᛖᚢᛝᚫᛡ•ᚾᛁᛠᚻᚦᚣᛠ•ᚫ•ᚩᛉᛋᚩ•ᛄᚠᛏᚷ•
ᚹᛁᚪᛁᚩᛁ•ᛝᛠ•ᚾ•ᚷᛗᚹᚦᛖ.ᚷᛟᚪᚹᛞᚻᚢ•ᛡᚹ•
ᚣᚷᛉᛒᚪᚾᛝᛡᛄᛡ•ᚠᚷᛈᚦᚠᚦ•ᛁᛈᚪᛝᛋᛞᛟᚩ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
CAEEA DCG OIEO NOEGYCTHCTH MY PAB
P HUHNTAEBEOOIP AEOY IAYMG FRIAL
T EOEOPLOGIOEEA DECMIY PL IWSJW 
OEIAA THEOJGSNGYMOEH MFTHXTHAESPYO
F POESEAEEOMLPN IAFCNOJSIA AEJTHAEA
 PHSOE MW RYIU XWSR DPTHPO DJO 
UPEAAEXAE TROETB EA AECN ENGTHJJF
LNOB XG AOL AU DHCWLIADEO OEOIALC
 IACX NGEANGGNGDJT EAP WPM PR AE
TEUNGAEIA NIEAHTHYEA AE OXSO JFTG 
WIAIOI NGEA N GMWTHE.GOEAWDHU IAW 
YGXBANNGIAJIA FGPTHFTH IPANGSDOEO
```
</details>

### Naša str. 22 (izvorna LP2 str. 22, slika 39.jpg) — 131 runa

```
ᛝᛗ•ᛁᚷ•ᛄᚷ•ᚳᚩᚦᛖᚦᛄ•ᚣᚠ•ᚦᚳᛄᛡᛖᚢ•ᛉᛄ
ᚳᚻᛄᚱᛄ•ᚪᚻᚾᚦ•ᛚᚷ•ᚱᚦ.ᛒᚪᚩᛖᚢᛡᛄᚹᛏᚱᚹ
ᛟ•ᚦᚳᛗᚦᚠᚫᚻ•ᛡᚠᛠᚣᚪᚦᛚᛏᛒᚢᛝ•ᛖᛋᛗᚱ•
ᚪᚹᛒ•ᚹᛒᛗᚱᚾᛗᚻᛗᛁᚾᚪᛞ•ᛡᛖᚩ•ᚾᚹᛡ•ᚢᛄ
ᚦᛠ•ᛚᚳᚷᛚᛇ•ᛟᛠᛠᚪ.ᛇᛉᚣᚪ•ᚷᛏᚩ•ᛖ
ᚹᛒᛈᚷᛝᛒ.ᛡᚦᚠᛋᚾ•ᛒᚦᚠ•ᛇᛝᛠ•ᚠᚾᛉ.
&$
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
NGM IG JG COTHETHJ YF THCJIAEU XJ
CHJRJ AHNTH LG RTH.BAOEUIAJWTRW
OE THCMTHFAEH IAFEAYATHLTBUNG ESMR 
AWB WBMRNMHMINAD IAEO NWIA UJ
THEA LCGLEO OEEAEAA.EOXYA GTO E
WBPGNGB.IATHFSN BTHF EONGEA FNX.
&$
```
</details>

### Naša str. 23 (izvorna LP2 str. 23, slika 40.jpg) — 213 runa

```
ᚢᚪ•ᚹᛝᚷᛉᛞᚷ•ᛁᛒᛁ•ᛇᛏᛒᛁᚣ.ᛠᚷᛋᚫ
ᛈᚹᛗᛠ•ᛇᛄᛇ•ᚹᚻᛁ•ᚷᛠᛒᚢᚣᚻᚣ•
ᛝᚹᚢᚱᛋ•ᚩᛡᚠᛡᛠ•ᛞᛟᚦᛗᚳᚾᛉ•
ᛞᚦᛖᚱᛇᚳ•ᚪᛄᛋᛟ•ᚢᚹᚱᛏ•ᛋᛖᛋᛏ•ᚣᚱᛠᚫᚾ
ᛞ•ᛈᛒᛡᛋᚢᛞᛖᚣᚦ•ᛚᚹᛟᛋ•ᚷᛚᛄ•ᚫᛖᚩᚳᚦᚹ
ᛗ•ᚢᚩᚷ•ᚠᚪᚩᛡᛝᛒᛠᚦᚳᚪ•ᚱᛡᛏ•ᛟᚹᚠᚣᛝᚢ
ᚣᛁ•ᛚᛏᚫᚫ•ᚪ•ᚱᛈᚠᛗᚹᚩᛞ•ᛠᛒᛈ•ᛝᛟ•ᚾᚷᛗ•
ᛡᛖᚩ•ᚾᛚᛉᛝ•ᛁᛡᚫᛗ•ᚻᛖᚹᛗ•ᛝᛈᛇᛗᛡᛄ•ᚫ
ᚩᛡ•ᚠᚣᛉᛟᚫᚦ•ᚫᛒᚩ•ᚪᚦᛄᚱᛄᚾᚦ•ᛡᚠᚪᛏᚾᚻ•ᚷ
ᚢ•ᛞ•ᚳᚦᚢᚱᚢᛟ•ᛞᚻᚱ•ᚷᚹᛏᛈᛖᚠ•ᚪᚻᛠᚦ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
UA WNGGXDG IBI EOTBIY.EAGSAE
PWMEA EOJEO WHI GEABUYHY 
NGWURS OIAFIAEA DOETHMCNX 
DTHEREOC AJSOE UWRT SEST YREAAEN
D PBIASUDEYTH LWOES GLJ AEEOCTHW
M UOG FAOIANGBEATHCA RIAT OEWFYNGU
YI LTAEAE A RPFMWOD EABP NGOE NGM 
IAEO NLXNG IIAAEM HEWM NGPEOMIAJ AE
OIA FYXOEAETH AEBO ATHJRJNTH IAFATNH G
U D CTHURUOE DHR GWTPEF AHEATH
```
</details>

### Naša str. 24 (izvorna LP2 str. 24, slika 41.jpg) — 270 runa

```
ᛞᚱᚠ•ᛖᛄᚫ•ᚾᚳᚻᚹ•ᛇᛡᛈᛠᚹ•ᛗᛚ•ᚹᛟᚹᛠ•ᚪ
ᚾᚪ•ᚳᚪ•ᚷᛚᚦᛒᚩᚹᚢ•ᚷᛚᚠᛋᚻ•ᚾᛉᛝᛗ•ᛖᚦᚢᛝ
ᛡ•ᛈᚣᚢ•ᛉᚷᚷ•ᚹᛞᛁᛋ•ᚦᛡᛡᛈᚳᚪᚩ•ᚢᛗᚢ
ᛉᚩᚣᚻᛏ•ᚩᚫᛗᚢ•ᚩᚾᛏᛠᛒᛟᛒᚠᛁᛈ•ᛚᛋᛝᚫᚳ
•ᚫᛟᛏ•ᚢᚩᛉᚾᛡᛋᚠᛖ•ᛉᚱ•ᛗᚩᚩᚫ•ᚠᚢᚦᛖᛞᚾ
ᚣ•ᛡᛋ•ᛋᚱᛚᛟ•ᚢᚻ.ᚢᚾᛈ•ᛁᚻ•ᛖᛉ•ᚦᛞᛗ•ᛈᛟ
ᚠ•ᛈᚠᛝᚫᛝᛋ•ᛟᛄᚹ•ᛠᛒᚣ•ᛟᚹᛞ.ᚠᚣᛄᛁᛏᛉ
ᛚ•ᚩᚦᛝ•ᚠᚪᛋᛡᛁᚻᛒᚱ•ᚪᚢᚣ•ᚫᚢ•ᛟᛠᚪᚣ•ᛖᛟ
ᚫ•ᛖᛈᚠᛒ•ᛈᛄᛁ.ᛋᛝᛒ•ᚱᚦᚳᛇ•ᛚᛁᚢᛈᛏᚳᛒᛉ•
ᛖᚪᚣᚠᛗᚳᚣᚱ•ᚻᚹᛏᚾᛡᛉᚫᚦᛟ•ᚳᚹ•ᛠᚠ•ᛏ
ᛠ•ᛝᚩᚻ•ᛡᛠᛒᛋᚻᛟ•ᚫᛁ•ᛠᛏᛁᛋ•ᛏᚫᚻᚱ•ᚻᛄ
ᛋᛡᚹᚾᚾᛡᚹᛚ•ᚢᛖ•ᛏ•ᚱᛝᚳᚣ•ᚪᛉᛇᛝᛋᛖᛇᛁ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
DRF EJAE NCHW EOIAPEAW ML WOEWEA A
NA CA GLTHBOWU GLFSH NXNGM ETHUNG
IA PYU XGG WDIS THIAIAPCAO UMU
XOYHT OAEMU ONTEABOEBFIP LSNGAEC
 AEOET UOXNIASFE XR MOOAE FUTHEDN
Y IAS SRLOE UH.UNP IH EX THDM POE
F PFNGAENGS OEJW EABY OEWD.FYJITX
L OTHNG FASIAIHBR AUY AEU OEEAAY EOE
AE EPFB PJI.SNGB RTHCEO LIUPTCBX 
EAYFMCYR HWTNIAXAETHOE CW EAF T
EA NGOH IAEABSHOE AEI EATIS TAEHR HJ
SIAWNNIAWL UE T RNGCY AXEONGSEEOI
```
</details>

### Naša str. 25 (izvorna LP2 str. 25, slika 42.jpg) — 273 runa

```
ᚻᚾ•ᚷ•ᚹᛉᚳᛉᚣ•ᛋᛈᚳᛟᚱ•ᛒᚣᛄᛝᛖᛁ•ᚾᚷᚪ•
ᚣᚷ•ᛚᛒ•ᚢᛄᚩ•ᛝᛉᛉᚪᛖ•ᛒᚦᛉᛡᚱ.ᛏᚷᚹᛄᛋ
ᛁᚠ•ᛠᛁᛡᚦᛝᚾᛖᚾᚠᚩᛗᛖᚣᚪ•ᚳᛖᚳᚹᚪᚫᚹ•ᛇ
ᚢᚦᚻᛉᚢᚾ•ᛠᛚᚢᚾᚦᛈᛋᚢᛈᚱ•ᛞᚫᛟᚱᛡᚫᚪ
ᚢ•ᚢᛗᛚᚦᛠ•ᛚᛝᛈᚣ•ᚩᛋᛟᚪᚱᛗᚦᛟᛈ•ᛚᛋ•ᛏᛁ
ᚠᛋᛖᚹᛝ•ᛗᛞᚩ•ᛠᚫᛡᛒᛏᚩᛋ•ᛖᛏᚪᚠ•ᚫᛒ•ᛚᚾ•
ᛋᚪᛉᛟ•ᚾᛚᚹᛖ•ᚩᛚᛁᛄᛏ•ᛒᚪᚠᛉᛏ•ᚩᛟᛄ•ᚾᚷᛋ•
ᚷᛚᚷᛠ•ᛒᚷᛖᚩᚪᚩᛖᛞ•ᚷᛇᛗ•ᚳᚱᚷ•ᛈᛞᚩᚠᚹ
ᛇ•ᛠᛞᚣᛝ•ᚾᛁᚠᛈᛚ.ᛖᛟ•ᚢᚳᛗ•ᛚᚫᛏᛉᛄᚱ
ᛉ•ᛁᛠᚷᛚ•ᚷᚳᛋᚩᛝ•ᚫᚦ•ᛗᚻᛟᚠ•ᚱᛋᚳᚦ•ᚣᚩ•ᛒᛁ
ᚫᚻᛖᚢᛏᛚᛚ•ᛇᚷᛟᚣ•ᛒᚾᚦᚻ•ᛠᛖᛄᛒᚾᛁᛚᛠ
ᚱ•ᛄᚠᚳᛋᛝᚳᛈ•ᚷᚻᛋᛗ•ᛇᛞᛇ•ᚣ•ᛡᛖᛏᛠᚢ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
HN G WXCXY SPCOER BYJNGEI NGA 
YG LB UJO NGXXAE BTHXIAR.TGWJS
IF EAIIATHNGNENFOMEYA CECWAAEW EO
UTHHXUN EALUNTHPSUPR DAEOERIAAEA
U UMLTHEA LNGPY OSOEARMTHOEP LS TI
FSEWNG MDO EAAEIABTOS ETAF AEB LN 
SAXOE NLWE OLIJT BAFXT OOEJ NGS 
GLGEA BGEOAOED GEOM CRG PDOFW
EO EADYNG NIFPL.EOE UCM LAETXJR
X IEAGL GCSONG AETH MHOEF RSCTH YO BI
AEHEUTLL EOGOEY BNTHH EAEJBNILEA
R JFCSNGCP GHSM EODEO Y IAETEAU
```
</details>

### Naša str. 26 (izvorna LP2 str. 26, slika 43.jpg) — 265 runa

```
ᛡ•ᚩᚾᛠᚩ•ᛄᚣᛇᛉᛠᚪᛡ•ᚾᛞᛝᚻ•ᛈᛠᚻᛡ
ᚢ•ᛝᚻᚦᛈ•ᛉᚢ•ᛠᚣᛈᛟᚦᛋᚣᛈ•ᚠᛏ•ᛒᛁᛟᚪᚷ
ᛚ•ᛠᚻ•ᛝᛁᛡᛚᛝᚾᛞᚪᛈᚷ•ᚾᛏᚦᛋᛒ•ᛋᛋᛠ•ᚷᚳ
•ᛠᛗᚢ•ᛖᛉᛒᚷᚫᚠᚩᛁᛉ.ᚠᚪ•ᛠᚱᛇ•ᚩᛁᛞᛋᛚ
ᚦᛖᛒᛇ•ᛟᚷᚣᚷᚾᚷ•ᚦᚠᚳᛗ•ᚩᛖᛖ•ᚩᚠᛒᚻᛝ•ᚳᛁ
ᛄᚪᚾᚩᚪ•ᛈᚻᚱᛗ•ᚱᛗᛟ•ᚦᚷᛄ•ᛒᚱᚦᚪᛠ•ᛉᛖᛡ
ᛞᚦ•ᚱᛝᛄᛒ•ᚾᛏᚣ•ᛏᛋᛒᚾᚫ•ᚢᛖᛁᚩᛡ•ᛄᛇᚢᚦᛚ
ᚳᛖ•ᛚᛁ•ᛒᚢᚠᚪᚱᛠ•ᛗᛒ•ᛞᛉᛗ•ᚢᛠᛏᚣ•ᚪᛄ
ᛈᚢᛈᛠᚣᚷ•ᛗᛡᛗᚢᚪᛗᛝ•ᚣᛡ.ᚪᛖᛏ•ᛖ
ᛋᚪᛟ•ᚳᚻᛁᛋᚠᛁᚾ•ᛈᛟᛝ•ᛇᚦᚣᛏᚫᛉ•ᛖᛟᛏ•ᛞᛡ
ᛚᛖᛈᛏᚪ•ᛏᚠᚱᚾ•ᚪᛠᚱ•ᛠᚳ•ᚾᚻᚹᛒᛇᛋ•ᛁᚻᚣ
ᛋᚹᚩᛉᚹ•ᚩᛝᚢ•ᚻᛝᛟ•ᛏᛚᚠ•ᛄᚷᛏᛝᛄᛝ.
&$
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
IA ONEAO JYEOXEAAIA NDNGH PEAHIA
U NGHTHP XU EAYPOETHSYP FT BIOEAG
L EAH NGIIALNGNDAPG NTTHSB SSEA GC
 EAMU EXBGAEFOIX.FA EAREO OIDSL
THEBEO OEGYGNG THFCM OEE OFBHNG CI
JANOA PHRM RMOE THGJ BRTHAEA XEIA
DTH RNGJB NTY TSBNAE UEIOIA JEOUTHL
CE LI BUFAREA MB DXM UEATY AJ
PUPEAYG MIAMUAMNG YIA.AET E
SAOE CHISFIN POENG EOTHYTAEX EOET DIA
LEPTA TFRN AEAR EAC NHWBEOS IHY
SWOXW ONGU HNGOE TLF JGTNGJNG.
&$
```
</details>

### Naša str. 27 (izvorna LP2 str. 27, slika 44.jpg) — 234 runa

```
ᛗᛈᚣ•ᛚᛋᚩᚪᚫᚻᛚᛖᛇᛁᛗᛚ•ᛚᛋᚳᛈ.ᚾ
ᚻᚷᚢᛡᚻᚢ•ᛒᚠ•ᛞᛄᚢ•ᛒᛖᛁ•ᚫᚠ•ᛈ•
ᚫᛈᚦ•ᚱᛗᛚᚳ•ᛒᚷᚣᛗᛠᛒᚫ•ᚾᚦ•ᛗᚠ
ᛡᛠᚳᛒᚷᚫᚠ•ᛖᛄᚱᚩ•ᛈᛒ•ᚠᛒᚩ•ᛇᚱᛠᚱ•ᛠᚷ
ᛖᛚ•ᛇᚱᚾᛋᚩᚩᚳᚪᛖᚣᛖᛖ•ᛏᚱ•ᚢᚣ•ᛟᛄᛉ•
ᛠᚷᛝ•ᚣᛏᛝᚾ•ᚪᛏᛋ•ᛝᚪᛄ•ᚠᛚᛋᚢ•ᚹᛠᛈᛁᛏ•
ᛁᚾ•ᚱᚱᛝᛗ•ᚣᛗᚠᛁᚫᛁᚪ•ᚢᛟᛒᚹ•ᛗᛁᚻᚣᚹᛞᛚ.ᛟ
ᛏᛞ•ᛟᚳᛒ•ᛡᛒ•ᚪᛏ•ᚹᛏᛈ•ᚹᛠᚩᚱᚩᛖ•ᚣᛚᛋ.
ᚢᛡᚱᚠᛄᛇᚱᛡᚦᛖᚢᛏ•ᛝᚫ•ᚾᚪᛠᚩᚪᚾᚪᚦᚷᚩ•
ᚫᛉᛒᛏᛖᛠᛗᚷᚱᛗ•ᚣᛝᚠᛒ•ᛞᛟᛞᚪ•ᛠᚱᚳᛁ
ᛈᛞᚠᛗᛝᚻ•ᛋᚩ•ᛞᛈᛉᚾ•ᛟᚱᛡᚾᚳᚳᛏ•ᚾᛈᚠ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
MPY LSOAAEHLEEOIML LSCP.N
HGUIAHU BF DJU BEI AEF P 
AEPTH RMLC BGYMEABAE NTH MF
IAEACBGAEF EJRO PB FBO EOREAR EAG
EL EORNSOOCAEYEE TR UY OEJX 
EAGNG YTNGN ATS NGAJ FLSU WEAPIT 
IN RRNGM YMFIAEIA UOEBW MIHYWDL.OE
TD OECB IAB AT WTP WEAOROE YLS.
UIARFJEORIATHEUT NGAE NAEAOANATHGO 
AEXBTEEAMGRM YNGFB DOEDA EARCI
PDFMNGH SO DPXN OERIANCCT NPF
```
</details>

### Naša str. 28 (izvorna LP2 str. 28, slika 45.jpg) — 269 runa

```
ᛈᚳ•ᛄᚦᛒᛁᚹ•ᛞᚹᛝᛠᛡᚹᛚ•ᚹᛄᚾᚪᛟ•ᛏᛞᛉᚣ
ᛖᚱᛞ•ᚱᛏᛇᛁᚳᛈ•ᛝ•ᚦᛟᚷᛄᚦ•ᚣᛋ•ᛠᚻ•ᚠᛒᛚ•ᛁ
ᚫᛚᛞᛉᚪ•ᛁᚹᚷ•ᛒᚩᚹᚾᛠ•ᛋᛖᛗᛒᛋ•ᚳᚹᚦᛟᚠᚻᚫ
•ᛞᚢᛁᛒᛞ•ᛇᛝᛈᚠᛁ•ᛟᚢᚣᛏ•ᚻᚱᛖᚾᚳᛈᛡᛈᛞ
ᛄ•ᛁᛏᛗᛋᚫᛉᚩᚣ•ᚪᛄᛗᛡᛖ•ᛇᛄᚠᛗᚱ.ᛞᛟᚪᛒ
ᛞᚻ•ᚾᛈᚪ•ᛇᚱᚻᚾᛝᛠᚠᚾᚠ•ᚩᛗᛋᚾ•ᛠᚪᛁᚢᛚ•
ᚪᚫ•ᛄᛉᛡᚠ•ᛁᛖᛈᛠᚻ•ᚠᛇᚩᚹ•ᛠᛄᛇᛁᛠᚫ•ᛄ
ᛒ•ᛋ•ᚠᛖᚷ•ᛋᛁ•ᛟᛗᛒᛁᛝᛏᚪᚢᛁᚦ•ᚩᛝᛗᚠ•ᚹᛟᛒᛟ
ᛡ•ᚠᚣᛝᚩᛠ•ᚳᛚᛈᚱ•ᛞᛄᚩᛝᛄ•ᚪᛖᛗᛈᚾ•ᚠ
ᛠᚷᛞᛒ•ᚩᛉᚷᚾᚣᚷ•ᛠᛈᛄᛞᚾᛟᚩᚢᚾᚹᛗ.
ᛄ•ᚢᚷᛠ•ᛗ•ᛇᚪ.ᚻᚦᛡ•ᛝᛈᛞᛒ•ᚳᛉᚳ•ᛠ
ᛉ•ᛟᚣ•ᛒᚦᛁᛄᛚᛡᛝᛡ•ᚹᛄᚫ•ᛋᛗᚪᛡᛠᛇᛝᛏ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
PC JTHBIW DWNGEAIAWL WJNAOE TDXY
ERD RTEOICP NG THOEGJTH YS EAH FBL I
AELDXA IWG BOWNEA SEMBS CWTHOEFHAE
 DUIBD EONGPFI OEUYT HRENCPIAPD
J ITMSAEXOY AJMIAE EOJFMR.DOEAB
DH NPA EORHNNGEAFNF OMSN EAAIUL 
AAE JXIAF IEPEAH FEOOW EAJEOIEAAE J
B S FEG SI OEMBINGTAUITH ONGMF WOEBOE
IA FYNGOEA CLPR DJONGJ AEMPN F
EAGDB OXGNYG EAPJDNOEOUNWM.
J UGEA M EOA.HTHIA NGPDB CXC EA
X OEY BTHIJLIANGIA WJAE SMAIAEAEONGT 
```
</details>

### Naša str. 29 (izvorna LP2 str. 29, slika 46.jpg) — 277 runa

```
ᚦᛞᚷ•ᚢᛏᛚᛏᚣ•ᚢᛝ•ᚷᛟᚪᛏ•ᛄᚦᚣ•ᚫᚻᚪ•ᛒᛝ•
ᚦᚢᚱᚪᚾᛞ•ᛁᛝᚫ•ᛚᚫᚷ•ᚹᛁᛒᚣ•ᚾᚫᚠ•ᛚᛋᛒ•ᛈᛟᚪᛟ
ᛞᚷᛟᚣᛉᚷᛚ•ᛋᛠᛁ.ᚳᛟᛁᚦᛈᚹᛉ•ᛖᚢ•ᛟᛄᛝ
ᛋᚢᛝ•ᚳᛡᛠ.ᛚᛇ•ᛚᚷᚢᛁᛏᛒᛋ•ᛞᛁ•ᚠᚠᚷᚠ•ᚦᛄ
ᚳ•ᚫᛟ•ᛁᛗᛡᛁᛇᚦ•ᚩ•ᚢᛈᛒ•ᚻᛋ•ᛄᚣᛄᛖ.ᛒᛇᛇᚱ•
ᚹᛄᛏᛡ•ᚳᚪᚫ.ᚩᛈᚱ•ᛡᚾᛗᛁᛝ•ᚻᚹᚦ•ᛡᚦᚻᚦ•ᛉ
ᚫᚫᛋᚳᛡᚾᛇ•ᛟᛉᚢ•ᚱᛄᛖ•ᛚᚾᛞ•ᛗ•ᛏᚱᛟᚦ•ᛁᛝ
ᛡᛒ•ᚳᚩᚹᛟ•ᛏᛗᛋᚱᚷ•ᚱᛚᛞᛚ•ᚩᚣ•ᛞᚳᚪᛖᛞᚠ
ᚳ•ᛇᛖᛉᛚᚫ•ᛖᚩᛁᛋ•ᛡᛁᛟᛋᚪᛒᛗ•ᛗᚣᚹᛄ•ᛖᚫᛝ
ᛚ•ᛄᚱᛇ•ᛈᛚᚩᚻ•ᚪᛞ•ᛡᛄ•ᛞᚠᚹᛞᛄᚳ•ᚾᚦᛉ•ᛄ
ᚻ•ᚷᛚ•ᚠᛖᚦ•ᛇᚻ•ᛝᛖᛒᛚᛞᛁᛗᚠ•ᚹᛒᛗᛟᛁᛖᛁᛠ•
ᛈᚻᛝᛖᛞᛟᚩᚻᛄ•ᚹᚩᚾᛄᛈᛗ•ᛖᚳ•ᛖᛇ•ᚷᚻᛗ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
THDG UTLTY UNG GOEAT JTHY AEHA BNG 
THURAND INGAE LAEG WIBY NAEF LSB POEAOE
DGOEYXGL SEAI.COEITHPWX EU OEJNG
SUNG CIAEA.LEO LGUITBS DI FFGF THJ
C AEOE IMIAIEOTH O UPB HS JYJE.BEOEOR 
WJTIA CAAE.OPR IANMING HWTH IATHHTH X
AEAESCIANEO OEXU RJE LND M TROETH ING
IAB COWOE TMSRG RLDL OY DCAEDF
C EOEXLAE EOIS IAIOESABM MYWJ EAENG
L JREO PLOH AD IAJ DFWDJC NTHX J
H GL FETH EOH NGEBLDIMF WBMOEIEIEA 
PHNGEDOEOHJ WONJPM EC EEO GHM
```
</details>

### Naša str. 30 (izvorna LP2 str. 30, slika 47.jpg) — 263 runa

```
ᛞᚪᛈᛖ•ᛗ•ᛉᚫᛒᛇᚱ•ᛖᚣᛟᚣ•ᚱᛠᛈᚢᛠ•ᚣ
ᛖᚪᚻ•ᚩᛉᛠᚢᚻᛡᛟ•ᚷᚫᚩᛒᛉ•ᚫᚱᛞᛋᚩᚱ•ᚷ
ᛠ•ᛉᚻᛁ•ᚷᚳᛞᛠᛡᚳ•ᛄᛠᛉᛇᚻᛋᚹ•ᛝᛡᚷ
ᛖᛡᚣ•ᛠᚩᚷ•ᚱᚦᚠᛟᚩᚦ•ᚦᛁᛏᚱ•ᛇᛉᛇ•ᚢᚷᛠ•
ᛟᛏ•ᚩᚠᛚ•ᛟᛝᛈ•ᚱᛡᚪᚩᛏ•ᚩᛠᚷᚫᛗ•ᛈᛋᚱ•ᛖ
ᚦᚠ•ᛞᚹᚾᛚ•ᛝᚩᛇᛄ•ᚳᛚᚢᚹᛏ•ᚩᛖᛏᚠᚪᛚ•ᛟᛇᛟ•
ᛠᚱᛇ•ᚢᚪᚦᛈᛟᛡᛉ.ᛡᛒᚱᛒᚠᚢᛚᚢᛟ•ᛒᛇᛒ•
ᛉᚦᚹ•ᛝᚣᛖ•ᚳᚫᚣᛟ•ᚹᛁᛝᚫᛏ•ᚫᛇᛈᛡᛟᚠ•ᛚ•ᛝ
ᚠᛡ.ᛞᚪᛚᛈ•ᛋᛁ•ᚢᚣᚪᛚᛠᛝᚹ•ᚪᛏᛈᚳᚣ•ᛝᚫ
ᚻᛗᛞᚷᛚ.ᛠᛉᛒ•ᛇᛡᛋᛖ•ᚣᛁᛚ•ᚣᛠᚣ•ᚻ.
ᚣᛉᚾᛏᚫᛉᛋᚦᚪᚹᛗ•ᚪᚱ•ᚪᚩᚻ.ᛗᛖᚫᛞᛠᛁᛗ
•ᛒᛟᚾᚳᚩᚱᛉ•ᛋᚹᚫ•ᚻᛖ•ᛋᚠᚾ•ᚢᚦᛟᚷᛖᚪᛟᛇᛇ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
DAPE M XAEBEOR EYOEY REAPUEA Y
EAH OXEAUHIAOE GAEOBX AERDSOR G
EA XHI GCDEAIAC JEAXEOHSW NGIAG
EIAY EAOG RTHFOEOTH THITR EOXEO UGEA 
OET OFL OENGP RIAAOT OEAGAEM PSR E
THF DWNL NGOEOJ CLUWT OETFAL OEEOOE 
EAREO UATHPOEIAX.IABRBFULUOE BEOB 
XTHW NGYE CAEYOE WINGAET AEEOPIAOEF L NG
FIA.DALP SI UYALEANGW ATPCY NGAE
HMDGL.EAXB EOIASE YIL YEAY H.
YXNTAEXSTHAWM AR AOH.MEAEDEAIM
 BOENCORX SWAE HE SFN UTHOEGEAOEEOEO 
```
</details>

### Naša str. 31 (izvorna LP2 str. 31, slika 48.jpg) — 269 runa

```
ᚦᚳᛒᛝᛏᛉᛡᛞ•ᛋᛡ•ᚩᚠ.ᛈᛖᛞᛋᛁ•ᛚᛁᚻᚾᛝᚱ•
ᚻᛈ•ᛇᚢᚫᛞ•ᛚᚻᛉᚳᛈ•ᛁᛗᛉᚳ.ᛄᚫᚾᛞᛋ•ᛏᛚ
ᛡᚩᛋᛗ•ᛚᛞᚾ•ᛈᚫᛏᚷᛈ•ᚫᚦᛄᛗ•ᛒᚻᚩᚻᛁᚷᚻᚳ•
ᛚᚹᛋᚱᛇᛗᛏ•ᛄᚳᛁ•ᛠᚦᛞ•ᛏᛚ•ᚱᛖᛠᛒᚪ•ᛒᚠᛒ•ᛁ
ᛒᛡᛇᛏᚣ•ᛏᛖᚣᚳᚱᛋᚠ•ᛁᚦᚪᛉ•ᚪᚣᚫᛠ•ᛄ•ᛈ
ᛗ•ᚠᛋ•ᚪᛒᚱ.ᛉᚣᚻ•ᚦᚩ•ᛇᛞᚢ.ᚠᛁ•ᚻᚩᚫᚠᚣᚷ
ᚱᚪᛄ•ᛏᛉᛇ•ᛖᛠᛞ•ᛏᚠᚢᛝ•ᚫᛄᛖᛈᚳᛒᚦᚢ
ᛝ•ᛡᛒᚹᚱ•ᛖᚾᛈᛇᚣᛇ•ᛉᚱᚹ•ᛒᛡᛞ•ᛖᚱᚩᚻᚣ
ᛠᛈᚦ•ᛗᛁᚷᛚ•ᚹᛉᚫ.ᚠᛞᚾ•ᛄᛟ•ᚻᛚᛡ•ᛗᛖᚷ•
ᛟᛁᛡ•ᚻᛟᚱᛇᚹᚣᚠ•ᛈ•ᛄᚷᚦ•ᚪᛒᛝ•ᛈᛒᚪᛖ•ᚢᚹᚻ
ᚩᛒᛋᛉ•ᚹᛞ.ᚦᛇᚱᛖ•ᛄᚾᛞᛝᚹᚪ•ᚻᛖᚹ•ᛟᛡᛄ
ᛡᛟᛝᛄᛉᛚᛄ•ᛞᛉᛟᛈ•ᚱᚪᛁᛏᚷᛉᛝᛇ•ᛠᛗᚩ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
THCBNGTXIAD SIA OF.PEDSI LIHNNGR 
HP EOUAED LHXCP IMXC.JAENDS TL
IAOSM LDN PAETGP AETHJM BHOHIGHC 
LWSREOMT JCI EATHD TL REEABA BFB I
BIAEOTY TEYCRSF ITHAX AYAEEA J P
M FS ABR.XYH THO EODU.FI HOAEFYG
RAJ TXEO EEAD TFUNG AEJEPCBTHU
NG IABWR ENPEOYEO XRW BIAD EROHY
EAPTH MIGL WXAE.FDN JOE HLIA MEG 
OEIIA HOEREOWYF P JGTH ABNG PBAE UWH
OBSX WD.THEORE JNDNGWA HEW OEIAJ
IAOENGJXLJ DXOEP RAITGXNGEO EAMO
```
</details>

### Naša str. 32 (izvorna LP2 str. 32, slika 49.jpg) — 121 runa

```
ᛚ•ᚦᚫᚹ•ᚫᚢᛈᛡᚳ•ᚹᛝᚻᚹᛒᛗᛋᛟᛖᛁᛡ•ᛟᚹᚦᚻᛒ
•ᛡᚱᛏᚦᚠ•ᚠᚩᚦ.ᚻᚩᛗᛖᛉᚹᛞᛋᛚᚠᛞ•ᛝᛒᛇᛡ
ᛚᚪ•ᚹᛞᚾᚫᛉᛏᚣᛗᚷ•ᚦᚹᛉᛡᚦ•ᚹᛒᛋᚱᛉᛡᛉ
ᚪ•ᚢᛒᚻᛠ•ᚹᛝᚢᚻᛇᛝᛡᛠᛄ•ᛋᛈᚦᛏ•ᛟᛝᚩ
ᛗᛒᚢᛞᛋ•ᛒᛄ•ᛠᚱᛟ•ᛖᚾ•ᚾᚹᚷᚢᛚᚪᚩᚣ•ᚢᛏ
ᚠᛄᛏ•ᚪᚷᛒᛇ.
&$
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
L THAEW AEUPIAC WNGHWBMSOEEIIA OEWTHHB
 IARTTHF FOTH.HOMEXWDSLFD NGBEOIA
LA WDNAEXTYMG THWXIATH WBSRXIAX
A UBHEA WNGUHEONGIAEAJ SPTHT OENGO
MBUDS BJ EAROE EN NWGULAOY UT
FJT AGBEO.
&$
```
</details>

### Naša str. 33 (izvorna LP2 str. 33, slika 50.jpg) — 214 runa

```
ᛞᛇ•ᛉᚳᚠᛁᚪᚹᚻᚷ.ᛇᛟ•ᚠᛏᛖᛟᛠᚪ
ᛡᛋᚷ•ᚣᛠᚾᚦᚫᚱ•ᚩᛡᛗ•ᚹᛉᛗ•ᚣ
ᛞᛒᛏᚱ•ᚢᛄᚻ•ᚫᛟ•ᛡᛝᚹᚻᛋᚠᛡ•ᛚᚦ
ᛏ•ᛁᚹᛏ•ᚩᚢᚾᚹᛗᛚ•ᛋᚦᛠᚹᛄ•ᚪᛄᚫᚷᚣᛗᚹᛞ•
ᛈᛡ•ᛖᛄᚹ•ᛖᚢ•ᚻᚹ•ᛝᛁ•ᛋᚫᚷ•ᛄᛚ.
&ᛝᚦᛇ•ᛁᚠᚳᛟᛇ.ᛞᛒᚣᛡᚣᚢ•ᚣᚾᚦᚱᛖ
ᛗᛁ•ᛇᛞᚱᚹ•ᛉᛒᚻ•ᚳᛄᛡᚪ•ᚾᚹ•ᚾᛗ•ᚠ
ᛇᛁ•ᛇᚪ•ᚩᛋᛒᛟ•ᛏᛄ•ᛈ•ᛖᛈᛄᚩᚹᚢᛠ
ᛝᚹ•ᛗᚳᚩᛏᛏᚠᚢᛄ•ᛞᛠᛉᚩ•ᛉᚦᚷᛞ•ᛒᚩᛏᛚ
ᛇᛁᛒᛡᚪ•ᛖᚠᛠᚢᛖ•ᛈᛋᚹᛞᛞ•ᛋᛡ•ᚹᚦᛞᛋ•ᛝ
ᛄ•ᛚᚷᚢᛡ•ᚾᛉᚠ•ᚱᚪᚣᛗᚠᚦᚻ•ᚱᚪᚱ•ᚫᚪᚷᛟᛞ•ᛒ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
DEO XCFIAWHG.EOOE FTEOEEAA
IASG YEANTHAER OIAM WXM Y
DBTR UJH AEOE IANGWHSFIA LTH
T IWT OUNWML STHEAWJ AJAEGYMWD 
PIA EJW EU HW NGI SAEG JL.
&NGTHEO IFCOEEO.DBYIAYU YNTHRE
MI EODRW XBH CJIAA NW NM F
EOI EOA OSBOE TJ P EPJOWUEA
NGW MCOTTFUJ DEAXO XTHGD BOTL
EOIBIAA EFEAUE PSWDD SIA WTHDS NG
J LGUIA NXF RAYMFTHH RAR AEAGOED B
```
</details>

### Naša str. 34 (izvorna LP2 str. 34, slika 51.jpg) — 261 runa

```
ᛗᛒ•ᚾᚻ•ᛇᛞ•ᚻᛗᛚᛁ.ᛠᚾᛁ•ᚫᛖᚢ.ᛏᚦᛇᛋᛈᚻ
•ᚻᛇᚳᛠᚫ•ᛞᛚᛋᛝ•ᛁᚹ•ᚪᚳᚩᛏᛇᛝᚷ•ᚳᚦᛋᛠᚠ
ᚢᛝᛚᚻ•ᚹᚩᛇᚪᛈᚷ•ᛇᛗᛚᛄᛋᛏ•ᛚᚳᛈ•ᚾᛋᛝ•ᚳᚪ
ᚳ•ᚾᛉ•ᚾᚢᛉᚫᛗᛏᛞᛏᚫ•ᛟᛗᛋᛉ•ᛏᚣᛉ•ᛇ
ᛠᚷ•ᚻᛒᚾᚷᛇᚢᛟ•ᛄᚦᛉᚩ•ᚾᚪ•ᛞ•ᚩᛈ•ᛠᛚᛋ
ᛏ•ᛒᚷᛁᚢᛟᛖᛁ•ᛄᚦᛖᚻᚹ•ᛄᚫᛄᚾᚻᛉᚹ•ᛒᚪᛋ•ᚠᚱ
ᚱᛁᛉᚢᚦᚻ•ᚢᛗᚪ•ᛞᛝᛠᚪ•ᚫᛉᛖᚾᚹ•ᛟ.ᛝᛞ
ᚾ•ᛈᚫᚳᛡ•ᛈᚠᛉᚩ•ᛒᚷᛗᚫ•ᛚᚻᛞᚣᛖᛉᛒ•ᛄᚹ
ᛇ•ᛈᚩᛁᚦᚠ•ᚷᚾᛈᛞᛝᛏᛖᚪ•ᛄᛋᛠ•ᛈᛝᚢ•ᛒᚷ
ᚳᛉ•ᚪᚢᛈᛚ•ᛄᚱᚷᚣᚪ.ᚪᚠ•ᛗᛝᚣᚳᛟ•ᚹᚣᚷ
ᛈ•ᛗᛖᚩᚹᚢ•ᛟᛞᛋᚱ•ᚣᛞᛋᚳᛡᛉ•ᚻᚦᚹᛚᛞ
ᛠᚩᛞᛠᚢᛟᛖ.ᛠᚹ•ᛉᚻᛡᚹᛞ•ᚪᛗ•ᚠᚦᛈ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
MB NH EOD HMLI.EANI AEEU.TTHEOSPH
 HEOCEAAE DLSNG IW ACOTEONGG CTHSEAF
UNGLH WOEOAPG EOMLJST LCP NSNG CA
C NX NUXAEMTDTAE OEMSX TYX EO
EAG HBNGEOUOE JTHXO NA D OP EALS
T BGIUOEEI JTHEHW JAEJNHXW BAS FR
RIXUTHH UMA DNGEAA AEXENW OE.NGD
N PAECIA PFXO BGMAE LHDYEXB JW
EO POITHF GNPDNGTEA JSEA PNGU BG
CX AUPL JRGYA.AF MNGYCOE WYG
P MEOWU OEDSR YDSCIAX HTHWLD
EAODEAUOEE.EAW XHIAWD AM FTHP 
```
</details>

### Naša str. 35 (izvorna LP2 str. 35, slika 52.jpg) — 271 runa

```
ᛝᛏᚳᚪ•ᛠᚣᚷ•ᚳᚦᛖᚾᚢᛁᚫᛁᚢᛡ•ᚹᛚᚳ•ᚻᛈ•ᛞ
ᛄᚳ•ᛗᛒ•ᛗᚪᛄ•ᚩᚪᛞᛁ•ᚩᚱᛟᚠᛖᚣᛟᛁ.ᛇᛟ•ᛁᛈᚣ
ᛚᚪᛡ•ᚳᛏᛠᛋᛖᛒᛝ•ᚫᛟᚫᛞᛖᛞᚣᛡ•ᛠᚪᛖ
ᚦᛚᚫ•ᚳᛋᚪᚩᚷᚹᛚ.ᛈᛖᛏ•ᛄᛉᛝᛚ•ᛏᛉᚩᚣᛝ
ᚠᚩᚣ•ᛁᚻ•ᛟᚫᚷᛄᛝᛡᚾᛗᚣᛟᛡ•ᛝᚷᛖᛉ•ᛟᛉ
ᛈᛚᛋᛉᛠ•ᛚᛡ•ᚱᚪᛞ•ᛠᚷ•ᚱ•ᚳᛇᚻ•ᛗᚪᛟᚷ•
ᛞᚪᛋᛡᚻ•ᛈᚷᛖᚳᛟᚱᛟᚢ•ᛁᚫᛟᚦ•ᛄᚱᛡ•ᚱᛖᚦ
ᚣᛏᛝᛡᚩᛒ•ᛏᚦᚳ•ᛉᚳ•ᛋᚪᚫ•ᛗᚠᛄᚱᛖ•ᛡᛇᛁᛇ
ᛟᛉᚳᚹᚪᛖ•ᛋᚢᛉ•ᛋᛟᛚ•ᛄᚾ•ᛈᛇᛒ•ᚦᚦ•ᛁᚫᛚᛋᛝ
ᛄᛄᛡ•ᛟᚻᛇᚢᛚ•ᛁᚱ•ᛡᚻᛚᛏᚹᛉᛇ•ᚱᛏᛠ•ᛁᚫᛚ
ᛗ•ᛁᚱᚷᛏᛠ•ᛇᛟᚻᛟᚳᛋᛏᚾᚩ•ᛁᚱᚷ•ᚹ•ᛞᚢᚣᛚᛁ
ᛗᛒᚢ•ᛚᚱ•ᛏᛁᚢ•ᚷᚳᚠᛇ•ᛚᛇᚣᛏ•ᛏᚫᚢ•ᚫᛠᛇ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
NGTCA EAYG CTHENUIAEIUIA WLC HP D
JC MB MAJ OADI OROEFEYOEI.EOOE IPY
LAIA CTEASEBNG AEOEAEDEDYIA EAAE
THLAE CSAOGWL.PET JXNGL TXOYNG
FOY IH OEAEGJNGIANMYOEIA NGGEX OEX
PLSXEA LIA RAD EAG R CEOH MAOEG 
DASIAH PGECOEROEU IAEOETH JRIA RETH
YTNGIAOB TTHC XC SAAE MFJRE IAEOIEO
OEXCWAE SUX SOEL JN PEOB THTH IAELSNG
JJIA OEHEOUL IR IAHLTWXEO RTEA IAEL
M IRGTEA EOOEHOECSTNO IRG W DUYLI
MBU LR TIU GCFEO LEOYT TAEU AEEAEO
```
</details>

### Naša str. 36 (izvorna LP2 str. 36, slika 53.jpg) — 238 runa

```
ᚣᚾ•ᚢᚹᛝᚻ•ᚷᚣᚱ•ᚩᛁ•ᛚᚾᛉ•ᚾᚩᛈ•ᚠᛠᚫᚫᚩ•ᛉ
ᚾᛋᛟᚫᛚ•ᚾᚫ•ᚦᚢᛠᚣᚫ•ᛈᛁᛇᚢᚱᛄ•ᛈᛟᛄᚪᛝᛈ
ᚦᛈᚪᛝ•ᚣᛗᛟ•ᛉᛒᚢᛏᛇᛗᛈᚫᚣ•ᛉᚫᚣᚱᚫᚣ
ᚠᚠᛗᛡ•ᛉᛖ•ᚱᚢᛏᚷᚢᚣᚱ•ᛡᚢᚩᛇᛁ•ᛄᚠᛈᛄ
ᛞ•ᛁᚦᚩᚻᛡᚷᚻ.
1•ᛚᚦᛇᛟ•ᚪᚫᛠ•ᛗᛉᚻᚳᛉᚪᛏᚦ•ᚫᛉ•ᚩᛋᚳᛞ
ᛏ•ᚣᚹᚾ•ᛟᛏᛉ•ᚹᛁᛟᛄᚠᛁᚩ•ᛁᚱᛋ•ᛉᚾᛗᚪᛡ•ᚱᛈᛋ
ᛞ•ᛁᛟ•ᚻᛖᛏᚢᚹ•ᛠᛟᛞᛟᛄᛁᛝᛡ•ᛄᚱᛞᛗᛒ•ᚩ
ᚳᚩ•ᚦᛟᚱᚢᛚ•ᚢᚦᛋᚢᛞᛚ•ᚷᛁᚣᛝᚩᛟ•ᛁᛖᚣ•ᛖᚠ•
ᛇᛝᛒᛚᛁᚢᚣᚠᛟᚾᛟ•ᛒᛟᚷᛄᚪᚾᛗᚫ•ᚣᚦᚠ•ᛁᛒᛝᛈ
ᚾᛁᚱᚷ•ᛄᛇᚫ•ᚻᚪ•ᚱᛉᛉ•ᚩᛚᚾᚫ•ᛞᚣᛒᚾᚪ.
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
YN UWNGH GYR OI LNX NOP FEAAEAEO X
NSOEAEL NAE THUEAYAE PIEOURJ POEJANGP
THPANG YMOE XBUTEOMPAEY XAEYRAEY
FFMIA XE RUTGUYR IAUOEOI JFPJ
D ITHOHIAGH.
1 LTHEOOE AAEEA MXHCXATTH AEX OSCD
T YWN OETX WIOEJFIO IRS XNMAIA RPS
D IOE HETUW EAOEDOEJINGIA JRDMB O
CO THOERUL UTHSUDL GIYNGOOE IEY EF 
EONGBLIUYFOENOE BOEGJANMAE YTHF IBNGP
NIRG JEOAE HA RXX OLNAE DYBNA.
```
</details>

### Naša str. 37 (izvorna LP2 str. 37, slika 54.jpg) — 228 runa

```
2•ᚾᚣᛖᛉ•ᚾᚢᛉᛁ•ᛝᛏᛈᚹᛋᚣ•ᛏᛠᛈᛉ•ᚪᛁ
ᛄᛋᚱᚪᛏᛋᛝᛏ•ᚳᚷᚳᚻ•ᛖᛟᚱᚪᛡᚻᚳ•ᛝᛒᛖᚱ
ᛠᚪ•ᛚᛟᛖᛚᚪ•ᚦᛋ•ᚳᚹᚱᚹ•ᚩᚻᚣ•ᚢᛝᚩ•ᛈᛚᛁᛏᚪ
•ᚠᛋᛝᛞ•ᚳᚪᚱᛒ•ᚹᛈ•ᚾᚩᚦᚳᚦᚾᛗᚩᛖ•ᚣᛇᚾ•ᚠᛒ.
3•ᛞᚢᛈ•ᚹᚾᛖᚪ•ᚱᛚᛁᚹ•ᚫᛉ•ᛝᚠᛞᚪᚠ•ᛒᛄᛉ•ᛞ
ᛄᛝᚣᛇᚪ•ᚫᛄ•ᛝᛈᚪ•ᚢᛠ•ᛇᛏᚱ•ᛖ•ᚫᛗ•ᚫᛠ
ᚻ•ᛁᚫᛟ•ᛠᚹᚳᛄᚦᚻ•ᛡᚩᚢ•ᚩᚦᚷᛡ•ᚻᛋᚷᚪᛁᛟᛞ
ᚪᛄ•ᛁᚹᛡᛒ•ᛗᛝᛡᛞᚠᛒᛋᛏ•ᛒᚷᚠ•ᚷᛟᚢᚳᚫᛏᛁ
ᛖ•ᚱᚷᛗᚣ•ᚪᚷᚹ.
4•ᛝᛄᛋᛄᛗᚱᛗ•ᚾᛒᛋᛗᛉᛞᚻᛉᛁ•ᚣᛡᚻᚣ
ᛠᛉᚻ•ᛞᛖ•ᚹᛖᚦ•ᚢᚳ•ᛉᛗᚪᚣᛠ•ᚹᚫᚪᚳ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
2 NYEX NUXI NGTPWSY TEAPX AI
JSRATSNGT CGCH EOERAIAHC NGBER
EAA LOEELA THS CWRW OHY UNGO PLITA
 FSNGD CARB WP NOTHCTHNMOE YEON FB.
3 DUP WNEA RLIW AEX NGFDAF BJX D
JNGYEOA AEJ NGPA UEA EOTR E AEM AEEA
H IAEOE EAWCJTHH IAOU OTHGIA HSGAIOED
AJ IWIAB MNGIADFBST BGF GOEUCAETI
E RGMY AGW.
4 NGJSJMRM NBSMXDHXI YIAHY
EAXH DE WETH UC XMAYEA WAEAC 
```
</details>

### Naša str. 38 (izvorna LP2 str. 38, slika 55.jpg) — 228 runa

```
ᚢᚫᚳᛇᚳᚣ•ᛡᚫᛏᛖᚳᚠ•ᛋᚻ•ᛋᚱᚢᚦ•ᛁᛋᛝᛗᛞ
ᚫᚢᛠᚢᚪ.ᚾᛝᚳ•ᛖᛈᚹᛉ•ᚢᛉᚫ•ᚾᛈᚳᚻᚱᚣ
ᚹᛚᛉᚱᛒ•ᛗᚫᛟᚣᚩ•ᚳᛇᛗ.
5•ᚻᚫᛉᚦᛒᛟ•ᛏᛟᚹᛄ•ᚫᛠᛗᚠᚫᚳᚷ•ᛇ•ᚻᚹᛗ
ᚻᛝᚣ•ᛁᚩᛁ•ᛏᛁᛖᛡᛄ•ᛗᚣᛚ•ᚻᚱᚩᛞᛒᛡᛈᛠᛗ•
ᚳᛠ•ᛖᛒᚢ•ᚷᛁᚦ•ᛟᚫ•ᛡᚻᛝᛖᚾ•ᚱᛠᛡᛋ•ᚻᛏ
ᛝᚻᚪᚷᚩᛝᚫ•ᚹᛚᛏᚱ•ᚷᛁᚾ•ᛖᛠᛄᛡᛞᛋᚻ•ᛝᚾ
ᚳᛋᚾᛞᛇᚾᛋᛁᚳᛡ•ᚱᛝᛚᚫᚣᛇᛚᚩ•ᚳᛞᚾ•ᛝᚷᛡ.
ᛝᛄ•ᚻᛄᛚᛠᛟ•ᛄᛏᚷ•ᛚᛒᛝᚢᛏ•ᚻᚳ.
&ᚫᛞᛟᚫᛟᛗ•ᛟᚫᚪᚻᚱᛗᚢ•ᚣᚢᚣ•ᛈᛗ•ᚪᛄᚫᛟ
ᛠᛚᚠᛖᛡᚢ•ᛉᚻ•ᚪᚩᛡᛒᛠᚢᚷ•ᚻᛏᛠᚪᛞ•
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
UAECEOCY IAAETECF SH SRUTH ISNGMD
AEUEAUA.NNGC EPWX UXAE NPCHRY
WLXRB MAEOEYO CEOM.
5 HAEXTHBOE TOEWJ AEEAMFAECG EO HWM
HNGY IOI TIEIAJ MYL HRODBIAPEAM 
CEA EBU GITH OEAE IAHNGEN REAIAS HT
NGHAGONGAE WLTR GIN EEAJIADSH NGN
CSNDEONSICIA RNGLAEYEOLO CDN NGGIA.
NGJ HJLEAOE JTG LBNGUT HC.
&AEDOEAEOEM OEAEAHRMU YUY PM AJAEOE
EALFEIAU XH AOIABEAUG HTEAAD 
```
</details>

### Naša str. 39 (izvorna LP2 str. 39, slika 56.jpg) — 240 runa

```
ᛋᚹ•ᚦ•ᚾᛋᛁᚻᛒ•ᛉᛠᛝ•ᛒᚢᛚᛟᚢᚾ•ᚢᚦᚩᛗᚪ•ᚾ
ᛞᚫᛇ•ᚫᚣᚪᛋ•ᚣᛝᛡᛗᚷᛇᚾᛈ•ᛠᚳᚻᛝᛚ•ᚠᚷ
ᛡ•ᛁᛡᚪᚠᛒᛈ•ᚳᛋᚦᛠᚦᚫᚱ•ᚷᛞᛚᛟ•ᚷᚱᛁᛇ•ᚣᚩ
ᛟᚢᛝᚱᚷ•ᛗᛏᚷᛒᛈᚷ•ᛗᛏ•ᛗᚣᚹᛒᛏᛒ•ᚷᚣᛈ
ᚷ.ᚾᚦᛇᛒᚳ•ᚷᛖᛇᛟᛚᛈ•ᚹᚾ•ᚻᚷᚱᛇᛏ•ᛈᚷᛒ•ᚹ
ᛗᛋᚹᛟᚻ.
&ᛡᚳᛋ.ᛈᛞᛋᛡ•ᚪᚹᛏᚳᚹᛟ•ᛗᚹᛁᛒᛞ•ᚷ
ᛇᚢᛚ•ᛉᛋᚫ•ᛟᚻᛚᚦᛒ•ᚣᚪᛚᛞᚦᚠ•ᚻ•
ᛞᛝᚩᚢᛋᚪᚫ•ᛖᚦᛁ•ᛏᛄᛏ•ᛝᚦᚾᚳᛉ
ᛏᛝ•ᚳᛈᛁ•ᚾᛏ•ᛒᚾᛡᚱᛒ•ᚢᛈᛋᚦᛁᚳᛈᛋᛁᚹ•ᚹᛚᚣᚾ
ᚢ•ᛒᛁᚪᛠ•ᚹᛟᚳ•ᛠᚢᚪ•ᛚᚦᚹ•ᚠᚾᛏᚳᛡᛁ•ᛚᚩ•ᚾ
ᛗᛄᛠ•ᚦᛟᛄ•ᚪᚦᚹ•ᛡᚾᛖᛠᛈ•ᛒᛋᛄ.
&$
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
SW TH NSIHB XEANG BULOEUN UTHOMA N
DAEEO AEYAS YNGIAMGEONP EACHNGL FG
IA IIAAFBP CSTHEATHAER GDLOE GRIEO YO
OEUNGRG MTGBPG MT MYWBTB GYP
G.NTHEOBC GEEOOELP WN HGREOT PGB W
MSWOEH.
&IACS.PDSIA AWTCWOE MWIBD G
EOUL XSAE OEHLTHB YALDTHF H 
DNGOUSAAE ETHI TJT NGTHNCX
TNG CPI NT BNIARB UPSTHICPSIW WLYN
U BIAEA WOEC EAUA LTHW FNTCIAI LO N
MJEA THOEJ ATHW IANEEAP BSJ.
&$
```
</details>

### Naša str. 40 (izvorna LP2 str. 40, slika 57.jpg) — 231 runa

```
ᚠᚾᛗ•ᚣᚷᛞᚫᚻ.ᚪᛈᛉᚣᚻ•ᛇᛠᚩᛖ•ᛏᛝ
ᛠ•ᛚᛁᛏᚦᚠ•ᛗᚪᚳᛖ.ᛞᚳ•ᛏᚱᛟᚷᛠᚾ
ᚫᛒᚢᛖᛒᚢ•ᚦᚠᛟ•ᚷᛋᛟ•ᛁᛈ•ᛟᛉᛋᛒ•ᚹᛄᛒ
ᚣᛗᚢᛠ•ᚱᛁᚢᛟᛄᛁ•ᛗᛖᚫ•ᚱᛋᛉᛝ.ᛠᛈᛚ•
ᛞᚩᛚᛁᛉᛠᛝᛖᚱ•ᚾᛈᛖᚹᛡ•ᚾᛄᛏᚣ.ᛋᚩᛋ
ᛏᛝ•ᚢᚾᛇᚪ•ᛖᛏᚪᛄᚳᚣ•ᛟᛒ•ᛚᛋ•ᛒᛞᛄ•ᛁᛝᚣᛖ
ᚳ•ᛄᚻᛚᚣ•ᚷᚫᛚᛞ•ᛚᚫᛚᚦᛉ•ᛚ•ᛖᛉᚩᛉᛁᚳᚢᛗ
ᚾᚢ•ᚩᚾᛇ•ᚻᛡᛚᛇᚩᚫᚪ•ᚩᛟᚩ•ᚣᚱ•ᛖᚠᚢ.ᛁᚻ•ᛟᛚ
ᚾᛏ•ᚠᛞᚱᛠᚷ•ᛈᚩᛇᚩᛗᛠᛒ•ᛄᛡ•ᛋᛗᚠ•ᛏ
ᚠᚫᚩ•ᛟᚳᛚᛞᛡᛚ•ᚩᚳᛝᚢ•ᛈᚹᛏ•ᚷᚳᛋ•ᚢᛟᚷᚦ•
ᚠᛉᚠᛏ•ᚳᛋᛉᛟ•ᚷᚠᛉᚾᛞ•ᛒᛏᛠᛡ.ᛈᛡ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
FNM YGDAEH.APXYH EOEAOE TNG
EA LITTHF MACE.DC TROEGEAN
AEBUEBU THFOE GSOE IP OEXSB WJB
YMUEA RIUOEJI MEAE RSXNG.EAPL 
DOLIXEANGER NPEWIA NJTY.SOS
TNG UNEOA ETAJCY OEB LS BDJ INGYE
C JHLY GAELD LAELTHX L EXOXICUM
NU ONEO HIALEOOAEA OOEO YR EFU.IH OEL
NT FDREAG POEOOMEAB JIA SMF T
FAEO OECLDIAL OCNGU PWT GCS UOEGTH 
FXFT CSXOE GFXND BTEAIA.PIA
```
</details>

### Naša str. 41 (izvorna LP2 str. 41, slika 58.jpg) — 273 runa

```
ᛠᛁᚪ•ᛋᚣᛗᛞᚣᛋ•ᛒᛞᛄᛞ.ᚩᚾᛏᛚ•ᚳᚪᛝ•ᚱᚷ
ᚻᚷ•ᛄᚹᚠ•ᚪᚢᛇ•ᛞᛏᛗᛄᛁ•ᛝᚫ•ᛉᛈᚳᛈᛠ•ᛟᚪ
ᛒᛁᛁᛋ•ᛇᚷᚻᛋ•ᛇᛡᛒ•ᚠᚹᛝ•ᚫᚪᚠᚩᚣᛡᚪᚾᚻ•ᛒᚦᛟ
ᛇᚣᛟᛁᛒ•ᛟ•ᚩᛋᚹ•ᛞᚳᚠᚪᛁ.ᛉᛏᛟᚢᚩᛟᚦᛈᛋᚩ•
ᚻᛇᚦᛝ•ᛏᛠᚠᛝᛠ•ᚩᛗ•ᛏᚠᚣᛚᚣ•ᚹᛚᛞ•ᚪᛉ
ᛠ•ᚪᛄ•ᚩᛋᛒᛚ•ᚳᛖᚾᚪᚩᚱᛏᚦ•ᚱᛒᚳᚣ•ᛠᛗᚹᛚ•
ᚻᛈ•ᛇᛈᛖ•ᛚᛄᚩᛡᚪ•ᛖᛋᚫᚩ•ᛠᛉᛝᚣ•ᛖᚫᛒ
ᛗ•ᛖᚻᚱ•ᛈᚾᛗ•ᚹᛏᛟᚣᚢ•ᚠᛉᛈᛗᚩᚷᚾ•ᛡᛇᚳ
ᚠᛒᛈᛗ•ᛋᛇᛁ•ᛖᛈᚢᚱᛏᚳᚣ•ᛄᛚᚠ.ᚱᛚᚱᚫᛖᚻᛟ
•ᛇᚣᛡ•ᚩᛉ•ᚪᛋᚣᛁᛝ•ᛉᛚᛄᚳ•ᛖᚣᚢᛝᚦᛇᚱ•
ᛠᛁᚫ•ᚦᚠᛟᚷᛠᛁ•ᛈᛋᛒ•ᛗᛒᛄᚠᚾᚳᛖ•ᚻᚫᚩᛄ•
ᛉᛄᛚᛈᚪᛁ•ᛟᚹᚱᛁᚱᚦᛖᛉ•ᚪᚾ•ᛞᛄᚷ•ᛟᛟᚳᛏᛄ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
EAIA SYMDYS BDJD.ONTL CANG RG
HG JWF AUEO DTMJI NGAE XPCPEA OEA
BIIS EOGHS EOIAB FWNG AEAFOYIAANH BTHOE
EOYOEIB OE OSW DCFAI.XTOEUOOETHPSO 
HEOTHNG TEAFNGEA OM TFYLY WLD AX
EA AJ OSBL CENAORTTH RBCY EAMWL 
HP EOPE LJOIAA ESAEO EAXNGY EAEB
M EHR PNM WTOEYU FXPMOGN IAEOC
FBPM SEOI EPURTCY JLF.RLRAEEHOE
 EOYIA OX ASYING XLJC EYUNGTHEOR 
EAIAE THFOEGEAI PSB MBJFNCE HAEOJ 
XJLPAI OEWRIRTHEX AN DJG OEOECTJ
```
</details>

### Naša str. 42 (izvorna LP2 str. 42, slika 59.jpg) — 272 runa

```
ᛞ•ᛉᚾᛗᚦ•ᛁᛄᚱ•ᛈᛉᚢᚫᚦᛒᚠᛄᚦ•ᚠᚪᛝᛖ•ᚹᚹᚣ
ᛚᛇ•ᚢᚣ•ᚾᚱᚪ•ᛈᚾᚹ•ᛚᚾᛏᛚᚢᛒᚱᛝᚪᛋ•ᚫᛈ•ᛄᛚ
ᚢᚳᚷ•ᛚᛏᛄᚹᛈ•ᚫᛗᛚ•ᛉᛚᛗᛏᛞᚠᛈᛁ.ᚠᚳᚦ
ᛗᛄᚹᚱᚪᛚ•ᚩᛝᚱᚢᛈᚱᛟᛡ•ᚳᛉᚱ•ᛇᛏᚦᚾ•ᚱᛇᚫ
ᛞᛟᚻ•ᛒᚾᚣ•ᚠᛡᚪᛡᛖᚫᛞᛄᚢᛖ•ᚦᚱ•ᚩᛇᚱᛡ•
ᚣᛁᛉᛇᚻᚩᛠ•ᚫᚻᛡᛝᛠᚦ•ᚾᚣ•ᚾᚠᛁᛝ.ᛏ
ᚻᚹᚫ•ᛒᛇ•ᛡᚻᛉᛒ•ᛞᛝᚱᛄᚦᚻ•ᚪᚷᚣᛁᚠᚷ•ᛁᛏᛞ
ᛠᛒᚠᚩᛈ•ᛇᛡᛟᚹᚱᚾᚩᛏ•ᛋᚹᚢ.ᛖᛡᛖᛡᚦ•ᛉ
ᚪᚷᛈᚾ•ᛋᚱᚠᛞᛝᚻᛖᛄᛞ•ᛄᛡ•ᚱᚹ•ᚷᛝᚪᛒ•ᛄᛈ
ᛄ•ᛏᚠᛉ•ᚪᛄ•ᛁᚠᛉᚢᚩᚣᚻᚦ•ᚻᚾᛁᛒ•ᛡᛟᛡᛋᛈᚣ
ᛉ•ᛠᚢᛠᛚ•ᚠᛝᛗᚻ•ᚦᛒᚩ•ᛗᛚ•ᚩᛠᛋᚦᛠ•ᛇ
ᛋᛉ•ᚠᛗᛒ•ᚫᛋᛇᚾᛡᚾ•ᚢᚫᚹ•ᛞᛠᚢᚾᛝᚠᚾᛖᚫ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
D XNMTH IJR PXUAETHBFJTH FANGE WWY
LEO UY NRA PNW LNTLUBRNGAS AEP JL
UCG LTJWP AEML XLMTDFPI.FCTH
MJWRAL ONGRUPROEIA CXR EOTTHN REOAE
DOEH BNY FIAAIAEAEDJUE THR OEORIA 
YIXEOHOEA AEHIANGEATH NY NFING.T
HWAE BEO IAHXB DNGRJTHH AGYIFG ITD
EABFOP EOIAOEWRNOT SWU.EIAEIATH X
AGPN SRFDNGHEJD JIA RW GNGAB JP
J TFX AJ IFXUOYHTH HNIB IAOEIASPY
X EAUEAL FNGMH THBO ML OEASTHEA EO
SX FMB AESEONIAN UAEW DEAUNNGFNEAE
```
</details>

### Naša str. 43 (izvorna LP2 str. 43, slika 60.jpg) — 274 runa

```
ᚻᛄ•ᛁᛖᛏᛡ•ᚷᛁᚩᚾ•ᚳᚢᚫᛗᛈᛋᚪᛡ•ᚷᛚᚣᚹᛟ•
ᚠᚢ•ᛉᚠᚫᛞᚠᛡᛄᚾ.ᚻᛋᚦᚠ•ᛏᚠᛄᚱᚹᚠᛋᚾᚹᛄ
ᛖᛒᚢᚦ•ᚩᛇᚫᛈ•ᛡᛟ.ᚢᛁᚩᛄᚩᛇᛟᛄᛞᚩ•ᛈᚹᛞ
ᚷᚱ•ᚠᛟ•ᛇᚷ•ᛄᛟᛇᚫᛋᚫᚣ•ᛒᛏᛞᛟ•ᛠᚻᛡᚱᛠ
ᛠᛉᛋ•ᚠᚾᚣᚱᚠ.ᚪᚾᛡᚪᛖᚫ•ᚳᛇᛁᛝ•ᛒᛡᛞᛠ
ᚫᛒᛠᚳᛉᚠ•ᚫᛏᛁᚱᚪᛗᚩ•ᛚᛉᛋᚪ•ᛒᚩᛈᚫᚩᛝᚻᛇ
ᛖᛇᚫ•ᚻᛖᛇᛠ•ᚱᛗᛞ•ᚫᛇᛗ.ᚾᚾᚣᛡ•ᚱᚾᛗ
ᛠ•ᛄᛉᛋᛄ•ᛟᛖᛒ•ᛏᚻᚾ•ᚠᚪᚠ•ᛒᚾ•ᚩᚾ•ᛖᛋᛏᛒᚹ
ᛡ.ᚻᛏ•ᚩᛟᚩ•ᛒᚾᛖᚳᛁᚹᚣᛟ•ᛟᚩᛒ•ᛋᛖᚩ•ᚫᚻᛟ
ᚠᚫᚷᚩᛄ•ᛟᛒᚻ•ᚳᛖᛁᛚᚫᚣᛚ•ᚢᛚᛁ•ᚾᛟᛏ•ᚫᛈᛟᛈ
ᛝᛗ•ᚳᚢᛁ•ᚣᛋᚳᚢᛡᛇᚩ•ᚠᛖ•ᚷᛟ•ᚻᚫ•ᛝᚠ•ᛗᚠ
ᛝᛉᛞᛁ•ᛗᛝᚣᚪᛝᚠᛉᛁᛟᚷᛚ•ᛇᚩ•ᚫᛡᛏ•ᛄᛏ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
HJ IETIA GION CUAEMPSAIA GLYWOE 
FU XFAEDFIAJN.HSTHF TFJRWFSNWJ
EBUTH OEOAEP IAOE.UIOJOEOOEJDO PWD
GR FOE EOG JOEEOAESAEY BTDOE EAHIAREA
EAXS FNYRF.ANIAAEAE CEOING BIADEA
AEBEACXF AETIRAMO LXSA BOPAEONGHEO
EEOAE HEEOEA RMD AEEOM.NNYIA RNM
EA JXSJ OEEB THN FAF BN ON ESTBW
IA.HT OOEO BNECIWYOE OEOB SEO AEHOE
FAEGOJ OEBH CEILAEYL ULI NOET AEPOEP
NGM CUI YSCUIAEOO FE GOE HAE NGF MF
NGXDI MNGYANGFXIOEGL EOO AEIAT JT
```
</details>

### Naša str. 44 (izvorna LP2 str. 44, slika 61.jpg) — 273 runa

```
ᛠᚢ•ᚷᚦᚣ•ᚦᚾᛟᚣᚩᛖᚻ•ᛁᛋᛖᚣᚦᚪᛡᛝᛟᛇᛚ•
ᛡᛏᛝ•ᛁᛚ•ᚠᛉᛡᛠᛏ•ᚠᚾᛄᚠᚻᚳ•ᚻᛞᛠᚣᛟ
ᛝ•ᛉᛇᚻᚩᛋᚻ.ᛇᛏᚠ•ᛚᚱᛇᚦᚪᛁᛁ•ᛒᚠᛁᛚ•ᛄᛡᛒᚣ
ᛗᚫᚫ•ᛞᚻᛟ•ᚪᚹᛉᛚᛏᛁᚪ•ᛟᛞᛖᚾᛈᚻᚣ•ᚦᛚᛖᛋ
ᛖᛟᚫᛖ•ᛏᚱᚪ•ᛁᚫᚹᚫ•ᛋᛈᚱ•ᛄᛡᚪᛏ•ᚫᚦ•ᚠᛠᚢ
ᛈᚣᚫᛝ•ᚣᚾᚻᛡ•ᚳᛗᚠᚾ•ᛞᛄ•ᛖᚩ•ᛒᚷᚻᚪ•ᛖᛞ
ᛟᚠᛇᛞᛟ•ᛈᚳᛁᚪᛒᚷᛒᛈᛟ•ᛟᛄᚠᚪᛖ•ᛄᚣᚩᛄ•ᚣ
•ᚫᛋ•ᚦᛁᚫᛄᚫᛏ•ᛖᛇᚻᛟ•ᚣᚠᚹᛞᚷ.ᛡᚱᛒᚢ•ᛒᛚ
ᚢ•ᚷᛈᛄᚪ•ᛏᛡ•ᚳᛄᚠᛡᛝᛚᚣᛒ•ᛗᚻ•ᚱᛚᛟᛠᛋ
ᚦᛝ•ᛏᚳᛟᛉᛁ•ᛄᚱᚳᛖᛏᛄᚷ•ᛡᛈᛏᛉᚩᛁᛄᛟ•ᚷ
ᚩᚪᚢ•ᚣᛖᚪᛋᛟᛇᚢᚪᛡ•ᛗᚱᛚᚳᚠ•ᛒᛗᛝ•ᚻᛉ•
ᛠᛄᚫ•ᛉᚪᚷᚻᚣᛏᛖᛝ•ᛉᛉᛗᚾᚫᛋ•ᚱᛗᛞᛋ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
EAU GTHY THNOEYOEH ISEYTHAIANGOEEOL 
IATNG IL FXIAEAT FNJFHC HDEAYOE
NG XEOHOSH.EOTF LREOTHAII BFIL JIABY
MAEAE DHOE AWXLTIA OEDENPHY THLES
EOEAEE TRA IAEWAE SPR JIAAT AETH FEAU
PYAENG YNHIA CMFN DJ EO BGHA ED
OEFEODOE PCIABGBPOE OEJFAE JYOJ Y
 AES THIAEJAET EEOHOE YFWDG.IARBU BL
U GPJA TIA CJFIANGLYB MH RLOEEAS
THNG TCOEXI JRCETJG IAPTXOIJOE G
OAU YEASOEEOUAIA MRLCF BMNG HX 
EAJAE XAGHYTENG XXMNAES RMDS
```
</details>

### Naša str. 45 (izvorna LP2 str. 45, slika 62.jpg) — 270 runa

```
ᚳ•ᚦᛚᛟ•ᛝᛇᚢ•ᚻᚩ•ᛏ.ᚢᛁᚦᛄᚾᚠᚱᚦ•ᛋᛟᚷᛠ
ᛗᚪ•ᛝᛚᚪᛁᛒᛠᚢᛋ•ᚩ•ᛖᛋᛝ•ᚠᛡᚢᛟᛞᛇᚪ•ᛞ
ᛡᛒᚹᚩ•ᛄᛋ•ᛟᛝᛏᚳ•ᚻᚾᛇᛋ•ᛗᛚᚻᛞᛖᛈ•ᚫᛄᚱ
ᚪᚢᚻᚱᚦᚱ•ᛟᛄ•ᛟᛗᚩᛟᛏ•ᚫᛇ•ᛉᛒᚳ•ᛄᛁ•ᚪᚩᛉ•
ᚹᚪᚾᛈᛏᚢᚣ•ᛁᛒᚢ.ᚦᚩᛡ•ᛗᚳᚠᛉᚱᛁ•ᚪᛗᛏᛒ•
ᛗᛚᛁᚦᛏᛠᛋᚾᚷᛚ•ᛏ•ᛇᛈ•ᚩᛚᛞ•ᛚᚹᚳᛄᚹᛉ•ᚪ
ᛡᚹᛇ•ᛖᛖᚹ•ᛏᚪ•ᚣᚠᛉᚳ•ᛗᚩᚷᛞᚷ•ᛚᚳ•ᛒᚣᛋ
ᚣᚠᛞᚣᛝ•ᛠᛇᛏᚩᚢᚫ•ᛟᛁᛒ•ᛏᚾᚫᚠ.ᛄᛟᛗᚾ
ᛈ•ᛠᛡᚩᛏᛡᚪᚱᛞ•ᚪᛝᛈᚹᛗᛄᛟᛠᚩ•ᛚᚹᛉ•
ᚱᛗ•ᚩᛏᚹᛄᚹᚾ•ᚷᚳᛠ•ᛄᚳᚢᚱ•ᛟᛇᛟᚾᚻᚫᛉ•
ᚣᛚᚩ•ᚩᛡᚳᚻᛄ•ᛋᚣᚹᛁ•ᚣᚠᛋᚾᚪ•ᚷᛖᚾᛄᚪᚹᛠ•
ᛞᚠᛟ•ᚢᛁ•ᛖᛇᚦ•ᚫᛞ•ᚳᛄ•ᚷᚢᚻᚣᚻᛁᛒᛉᚾ•ᚹᛝ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
C THLOE NGEOU HO T.UITHJNFRTH SOEGEA
MA NGLAIBEAUS O ESNG FIAUOEDEOA D
IABWO JS OENGTC HNEOS MLHDEP AEJR
AUHRTHR OEJ OEMOOET AEEO XBC JI AOX 
WANPTUY IBU.THOIA MCFXRI AMTB 
MLITHTEASNGL T EOP OLD LWCJWX A
IAWEO EEW TA YFXC MOGDG LC BYS
YFDYNG EAEOTOUAE OEIB TNAEF.JOEMN
P EAIAOTIAARD ANGPWMJOEEAO LWX 
RM OTWJWN GCEA JCUR OEEOOENHAEX 
YLO OIACHJ SYWI YFSNA GENJAWEA 
DFOE UI EEOTH AED CJ GUHYHIBXN WNG
```
</details>

### Naša str. 46 (izvorna LP2 str. 46, slika 63.jpg) — 270 runa

```
ᚻᛏᛉᚫᛁᛄᚢ•ᛞᚠᛡᚫ•ᛋᛁᚹᛝᛈ•ᛗᛉᛄᛈ•ᛞᛗ
ᛝ•ᛇᛚᛞᚣ•ᚠᚩᛞ•ᛝᚷᚾᛇ•ᚷᛖ•ᛚᛉᚣ•ᚫᛚᛖᛉ.
ᛡᛝᛋ•ᚳᛁᚦ•ᚷᛏᚣ•ᚹᚩ•ᛝᛖ•ᛒᚪᛗᛏᚪᚷᛒ.ᛈᛡ
ᛟ•ᚪᛉᛝᛒᛞᛉᛄᚦᚢ•ᛏᛇᛖ•ᚣᚪᚳ•ᛠᚦᚹ•ᛏᛉ
ᚩᚳᛞᛒ•ᛟᚩᛠᚾᚠᚪ.ᛚᛗᛖᛁᚦᚫᚪᛡᛄᛁᚪᚱ•ᚦᚱᛖ
ᛖᚣᛋᚾ•ᛖᛏᚢᚻᛈᚳᚦᛋ•ᚳᛇᛉᛖᛇᚠ•ᛞᛠᛏ
ᛈ•ᚣᛇᛠᚢᛏ•ᛉᚦᚷᚻ•ᚫᚾᛠᚱ•ᛡᛒᛏᛁᛉ•ᚩᚢ
ᛝ•ᛚᛒᛇᚩ•ᛟᛉ•ᚦᛞᚷᚠ•ᚩᚱᛈᚪᛏ•ᚫᛋᚪᚦ•ᛖᛟᚪᛝ
ᚫ•ᚣᛒᛚ•ᛡᚦᚾᚠᛈᛟᛡᚾ•ᛖᚹ•ᛖᛗᚩ•ᛉᚹᚦᛠ•ᛁᚦ
ᛒᛖᚱ•ᛟᚳᛉ•ᛈᛖ•ᛁᚢᚦ•ᛈᚠᛞᛈᛄ•ᛁᛟᚻ•ᛒᚦᛏᚩ
ᚳᚢᛚ•ᛞᛄᛝ•ᚦᛄᛁᚪ•ᚹᚣ•ᚢᛝᚾ•ᛋᚾᛈᚠᚫᛒᛄᚫ•ᛡ
ᛗᚹ•ᛇᚪᚩᚾᛄᚳᛚᛒᛉ•ᚣᛠᚦᚹ•ᛝᛚᛗᚳᛡᛇᚠᚫ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
HTXAEIJU DFIAAE SIWNGP MXJP DM
NG EOLDY FOD NGGNEO GE LXY AELEX.
IANGS CITH GTY WO NGE BAMTAGB.PIA
OE AXNGBDXJTHU TEOE YAC EATHW TX
OCDB OEOEANFA.LMEITHAEAIAJIAR THRE
EYSN ETUHPCTHS CEOXEEOF DEAT
P YEOEAUT XTHGH AENEAR IABTIX OU
NG LBEOO OEX THDGF ORPAT AESATH EOEANG
AE YBL IATHNFPOEIAN EW EMO XWTHEA ITH
BER OECX PE IUTH PFDPJ IOEH BTHTO
CUL DJNG THJIA WY UNGN SNPFAEBJAE IA
MW EOAONJCLBX YEATHW NGLMCIAEOFAE
```
</details>

### Naša str. 47 (izvorna LP2 str. 47, slika 64.jpg) — 274 runa

```
ᛠᛁᚦ•ᛒᛠᛚᚦᚳᛞᛁᛇ•ᚠᚢᛉᛋᛉᛁᚦᚫᛋᛗ•ᚦᚹ.
ᛈ•ᛒᛋᛏᚫᚾᚱᛁ•ᚦᛇᛡᚱᛚᛡᚹ•ᚢᚩᛋᚱ•ᚹᚫ•ᛒᚹᛡᛖ
ᛟᛄ•ᛡᚣᛖᚩᛖᛡᚷᚫᚠᚾᚹ•ᛟᛏᚫᚠᛄᚹᛠ.ᚦᛞ•ᛁ
ᚫᚩᚾ•ᛋᚷᛈᚪᛖᚩ•ᚣᚦᚹ•ᚾᚷ.ᛠᛋᚩᛇᛏ•ᛝᛚᚷᛞ
•ᛒᛈᛈ•ᛗᛁᚪᛖ•ᛚᛏᛁ•ᚫᛄᛖ•ᛒᚾᚠᚪᛋᚷᛒᚠ•ᚫᚹᚣᚷ
ᚢᛡᚠᛠ•ᛖᛋᛞ•ᛚᚳᛒᛞᛏᛈ•ᛖᚾᛈᚣ•ᚱᚠᚻ•ᚫ
ᛝ•ᛟᚪᛗ•ᛒ•ᛡᛚ•ᛝᛋᚱᚢᚹᚱᚣᚻᚹ•ᚹᛡᛈ•ᛁᚻᚾᚻᚱ
•ᚳᛖᛏᚫᚩᛋ•ᚣᛋ.ᛝᚫᛡᛝᚫ•ᚻᚦ•ᛇᚪᛞᛋ•ᛒᛁᚳᛈ
•ᛇᛒᛟᚫ•ᛠᛝᛖ•ᛝᛠᚣ•ᛒᚣᛉᚻᚢᚠᚦᛞᚹ•ᛗ
ᚢᛁᛡᛄᚩ•ᛋᛇᚫᛇᛝᚱ•ᛚᛇᛠ•ᛏᚩᛄ•ᚩᛝᛈ•ᚱᚻ
ᛠᚢᛉᚦ•ᚣᚢᛋ•ᛡᛚᛖᚷᛗᛝᚹᚻᚱᛋ•ᚢᛟᚣᛠ
ᚷᚩᚷ•ᛇᛁᛖ•ᛠᛄᛇᛁᚾᛄᚩᛗᚱᛡᛉ•ᚠᚻᚳ•ᚪᚩᚪᚫ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
EAITH BEALTHCDIEO FUXSXITHAESM THW.
P BSTAENRI THEOIARLIAW UOSR WAE BWIAE
OEJ IAYEOEIAGAEFNW OETAEFJWEA.THD I
AEON SGPAEO YTHW NG.EASOEOT NGLGD
 BPP MIAE LTI AEJE BNFASGBF AEWYG
UIAFEA ESD LCBDTP ENPY RFH AE
NG OEAM B IAL NGSRUWRYHW WIAP IHNHR
 CETAEOS YS.NGAEIANGAE HTH EOADS BICP
 EOBOEAE EANGE NGEAY BYXHUFTHDW M
UIIAJO SEOAEEONGR LEOEA TOJ ONGP RH
EAUXTH YUS IALEGMNGWHRS UOEYEA
GOG EOIE EAJEOINJOMRIAX FHC AOAAE
```
</details>

### Naša str. 48 (izvorna LP2 str. 48, slika 65.jpg) — 271 runa

```
ᚻᚳᛁᚦ•ᛄᚷ.ᛝᛖᚢ•ᛡᛏᛁ•ᛚᚩᚱᛈ.ᚠᚪ•ᛈᛞᚱᛒ•
ᛝᛁᛋ•ᚷ•ᚠᚾᛈᚠᛒ•ᛟᚦᛁᛠᚪ•ᛡᛏᚾᚳ.ᚦᛟᚻᛈᛖᛚ
ᚫ•ᛟᚠᛗ•ᛡᛝ.ᛒᛝᚦᛝᛠᚠ•ᛇᛗᛟ•ᚩᛠᛈ•ᛁᛡᚱ
•ᚹᚹᛟᚩᛒᚩ•ᚾᚩᛄᛟᚾ•ᚦᛡᚠ•ᚩᛄᛞᚦᛏᛁ•ᛈᚾᚪᚱᛄ•
ᛉᚱᚣ•ᛝᛡ•ᛏᛗ•ᛈᛞᚣᚻ•ᛗᛝᚫᚳᛇ.ᛡᚣᛄᛟ
•ᛝᚩᚢᛇᛁᚱ•ᛏᚪ•ᚩᚻᚪᛚᚫᛚᚪ•ᛋᛈ•ᛏᚪᛄᚳᚦᚢᛏᚹ
ᚦ•ᛗᚷᛖᛗᚣᛡᛁᛞ•ᚢᛋᚠᛒ•ᛟᛚᛟ•ᚪᛒ•ᚦᛚᚣ•ᚳ
ᛠᚣ•ᛞᛇᛁ.ᚹᛉ•ᛟᛝᛒᚢᛋᛞᚻᛞ•ᚢ•ᛠᚱ•ᚫᚩ
ᚻᛝᛒᚪᚹ•ᛈᛡᚾᛚᛇ•ᛖᛟᛝ•ᛡᚠᛇᛡ•ᚳᚦᚹ.ᛚᚦᚪᛁ
ᛈ•ᛞᛟᛄ•ᚢᛉᚢᚾᛠᚠ•ᚩᚾᚪ•ᚱᛠᚷ•ᛗᚢ•ᛗᛁᛄ
ᛒᛗᚱᚾᛗ•ᚩᚾᚠᚣ•ᛗᚠᛇᚠᛄ•ᛒᛡᛈᛄᛖᛡᛏ•ᛈᛟ
ᚫᛏᛟ•ᚻᛖᚾ•ᚳᛇᚩ•ᛋᚻᚫᛇ•ᛝᛁᛟ•ᛇᚠᚢᛞᚣᚪᛚᚠ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
HCITH JG.NGEU IATI LORP.FA PDRB 
NGIS G FNPFB OETHIEAA IATNC.THOEHPEL
AE OEFM IANG.BNGTHNGEAF EOMOE OEAP IIAR
 WWOEOBO NOJOEN THIAF OJDTHTI PNARJ 
XRY NGIA TM PDYH MNGAECEO.IAYJOE
 NGOUEOIR TA OHALAELA SP TAJCTHUTW
TH MGEMYIAID USFB OELOE AB THLY C
EAY DEOI.WX OENGBUSDHD U EAR AEO
HNGBAW PIANLEO EOENG IAFEOIA CTHW.LTHAI
P DOEJ UXUNEAF ONA REAG MU MIJ
BMRNM ONFY MFEOFJ BIAPJEIAT POE
AETOE HEN CEOO SHAEEO NGIOE EOFUDYALF
```
</details>

### Naša str. 49 (izvorna LP2 str. 49, slika 66.jpg) — 66 runa

```
ᛡ•ᛖᛄ•ᚠᛚᛟ•ᛁᚳ•ᛁᛝᚷᚦ•ᛗᛋᚫᚷᚪᛠ•ᛗᛁ•ᛒᛡᛏ
ᚾ•ᛝᛗᚦ•ᛏᚣᚫᛄ•ᛖᚻᚠᚪᛡᚷ•ᚪᛗᛁ•ᛞᛉᛏ•ᚢᛖ
ᚦᚾ•ᛖᚪᛈᚹᛠᛚ•ᛒᚢᚱᛡᛟ•ᚪᚣ•ᛟᛇᚹᛄᛈᛞ.
&
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
IA EJ FLOE IC INGGTH MSAEGAEA MI BIAT
N NGMTH TYAEJ EHFAIAG AMI DXT UE
THN EAPWEAL BURIAOE AY OEEOWJPD.
&
```
</details>

### Naša str. 50 (izvorna LP2 str. 51, slika 68.jpg) — 92 runa

```
ᚹᚹᛈ•ᚠᛡᛚᛉᛒᚾ•ᚳᛗᚾᚱᛗ•ᚻᚦᚫᛞᛄ•ᛒᛡᚫ•ᛇᚹ
ᛗᚢ•ᚪᛈᛡ•ᛈᛁᛄ•ᚪᚢᚾᛠᛖᛞᛗᚪ•ᛏᛟᛗ•ᛋᛞ
ᛝᚷᛚᛋᛞᛝ•ᛟ•ᛋᛄᛞ•ᛚᛟᚠᛄᚫᚠᚪ•ᛝᛟᚣᛈ•ᚣᚩ
ᛒᚷᚳᛖᛏᚹ•ᚪᛋᛒ•ᛗᛠᚣᛇᛗᚫᛚᚱ•ᚹᛇᛄᛒ•ᛈᛚᚠ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
WWP FIALXBN CMNRM HTHAEDJ BIAAE EOW
MU APIA PIJ AUNEAEDMA TOEM SD
NGGLSDNG OE SJD LOEFJAEFA NGOEYP YO
BGCETW ASB MEAYEOMAELR WEOJB PLF
```
</details>

### Naša str. 51 (izvorna LP2 str. 52, slika 69.jpg) — 263 runa

```
ᛈ•ᚠᛗ•ᛝᚪᛇᚾᛟᚹᛇᛉ•ᚣᚫᛉᛞᛟᚱᛒ•ᛡᚱᛟ•ᚹᛏ
ᚷᚱᛄᛖ•ᛠ•ᛈᛚᛞ•ᚻᚦᚱ•ᚦᚣᛚᛉ•ᛠᛈᚫᚠᚪ•ᚫᚪ
ᛒ•ᛈᛋ•ᛗ•ᛏᚫᚳᛈᛝᚹᚦ•ᚻᛠ•ᛞᚩᛄᚷ•ᛋᚩᛠᚳ
ᛖᛋ•ᚣᛖᚫ•ᛈᚦ•ᛁᛇᛈᚳᛝ.ᛈᚳᛇᚢᛏᚳᛡᛇᛝᚾ
ᚢᚻᚦ•ᚣᚠᛗᚾ•ᛝᚠᛄᛉᛟᚱᛗ•ᛝᛠᛄᛏᚳ•ᚢᚷ
ᚦ•ᚠᚦᛋ•ᚪᛈᚩᚪᚫᛞᛋᛝ•ᛒᛗᚩᚷ•ᚹᚠᛗᛖ•ᛠᛇᚻᚠ
ᚻᚳᚱᚫ•ᛝᛗᛉᚳ•ᛋᚪᚹᛋᛠ•ᚩᚣᛚᛉᛝ•ᛠᛟᛉ
ᛟᛠᛡᛝᛒ•ᛝᚳᚫᛁᚱ.ᛒᚠ•ᛏᚣᚣ•ᛠᛒ•ᚣᛚᚩ•ᛇ
ᛉ•ᚩᚷᛗᚩ•ᚠᛚᛟᛝᚦᛠ•ᚦᚣᛖᚣ•ᚾᚷᚾ.ᛡᛏ•ᛄ
ᛟᚾᛁ•ᛋᛟ•ᛠᚦᚣ•ᛋᛒ•ᚫᛚᚪᛄᛡᛖᚷᛉᛡᚾᛉᛏ•
ᛡᛒᚻᛚᚷ•ᚢᚦᛠ•ᚢᚾᛁᚩᛗᛠᛁᚷ•ᛟᚦᚱᚣ•ᛒᛖ
ᛠᚩᛈ•ᛗᛏᚱᚫᚢᚻᛁᛝ•ᛇᚳᚠ•ᛄᚾᚱᚷ•ᛟᚷᚻᚣᚻ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
P FM NGAEONOEWEOX YAEXDOERB IAROE WT
GRJE EA PLD HTHR THYLX EAPAEFA AEA
B PS M TAECPNGWTH HEA DOJG SOEAC
ES YEAE PTH IEOPCNG.PCEOUTCIAEONGN
UHTH YFMN NGFJXOERM NGEAJTC UG
TH FTHS APOAAEDSNG BMOG WFME EAEOHF
HCRAE NGMXC SAWSEA OYLXNG EAOEX
OEEAIANGB NGCAEIR.BF TYY EAB YLO EO
X OGMO FLOENGTHEA THYEY NGN.IAT J
OENI SOE EATHY SB AELAJIAEGXIANXT 
IABHLG UTHEA UNIOMEAIG OETHRY BE
EAOP MTRAEUHING EOCF JNRG OEGHYH
```
</details>

### Naša str. 52 (izvorna LP2 str. 53, slika 70.jpg) — 179 runa

```
ᛇᚫᛠᚫᚣ•ᚢᛗᛈ•ᛉᛁᚢᚾᚩᛟᚾ•ᚷᛞᚦ•ᛡᚫᚹ•ᛞ
ᛟᛖᚱ•ᛗᚾᛖᚻᚷᛒᚢᛄ•ᚢᚦᛗᛖᛞᛝ•ᛒᚷᚣᚱ•ᛖ
ᛁᚢᛄ•ᚣᛡᛚᚢ•ᛄᛟ.ᛠᛉᚣᛇᚱ•ᚩᛈᛋᚳᚫᛗ
ᛇ•ᚾᛄ•ᛖᚠᛋ•ᛖᚠᚪᛝ•ᚢᛝᛄᛇᚷᚠᛝᚱᛁᚦ•ᛄᚢᚫ•
ᚣᛋᚠᛖᚢᛋᚫᚣᛠ•ᛁᛏᛟᚱᛏᛟᚩ•ᚷᚾᚻ•ᛞᛗᚩᚳ
ᛞᛖᛏ•ᚹᛉᛞᛚ•ᚩᚫᛄ•ᛇᚢᛒ•ᛗᛏ•ᛞᛗᛖ.ᛏ
ᛈᚹᛇᛋ•ᚹᛒᛇᚦ•ᚾᚻᚷᛄ•ᚱᛡᛞᛡᚦᚪᛁᛇᚫᛉᛚ•ᛇ
ᛠ•ᛡᚪᛄ•ᚻᚱ•ᚦᛈᛞᛄᛝᚩ•ᚷᚠᛇᛗᚳ•ᚻᛞᚩᛏᚳ
•ᚢᚱ•ᛈᚾ.
&
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
EOAEEAAEY UMP XIUNOOEN GDTH IAAEW D
OEER MNEHGBUJ UTHMEDNG BGYR E
IUJ YIALU JOE.EAXYEOR OPSCAEM
EO NJ EFS EFANG UNGJEOGFNGRITH JUAE 
YSFEUSAEYEA ITOERTOEO GNH DMOC
DET WXDL OAEJ EOUB MT DME.T
PWEOS WBEOTH NHGJ RIADIATHAIEOAEXL EO
EA IAAJ HR THPDJNGO GFEOMC HDOTC
 UR PN.
&
```
</details>

### Naša str. 53 (izvorna LP2 str. 54, slika 71.jpg) — 232 runa

```
ᚪ•ᛗᛝᛞᛡᚦᛉᛁᛗ.ᛡᛞᛈᛝᚢᚹᚪᛗ•ᛏᚪ
ᛝ•ᛝᚦᛡᚹᛋᚻ•ᛁᚳ•ᚫᛈᚫᚷᚩ•ᛗᛁᚪ•ᛖᚩ•ᛏᚹ
ᚩ•ᚠᚣᚢᛏᛄ•ᚦᛄᛠᛖᚳᚾᛠ•ᚳᛠᛖ•ᚱ
ᚩᚢᛉ•ᛞᚹᚻᛒᛝᚠᚪᚳᛄᚢ•ᚩᛄᛡᛠᛁᛚᚷᚻ•ᛒᚢ
ᛄ•ᛉᚪᚳᚹᛡ•ᛗᚩᛈᚣᛞᛡᛚᛈ•ᛇᛁᚦᚱ•ᚣᚷᛗ•ᛉ
ᛟᚷᛋ•ᛗᛈᛄᛟᛞ•ᛟᛏᛡᛟ•ᛏᛝᛁ•ᛗᛝᚣᚪᚫ•ᛝ•ᚱ
ᚣᛄ•ᚾᛚᚢᛉᛒ•ᚻᛈᛄᚩᛠ•ᚷᚫᚹ•ᛉᛋᛞᚳ•ᚢᛏ•
ᛟᚻᛇᚾᛈᛏ•ᛠᚣᛒᚢᚷ•ᚷᚪᛇ•ᚾᚷᚩᛖᛚᛗᛒᚦ•ᚣ
ᛡᛟᛇᚣ•ᛗᚳᛟᚦ•ᛖᛚᚱᛇᛈᚱᛞᚣ•ᛉᛞ•ᛝᚣᛈ•
ᛋᛖᛉᚹ•ᚳᚷᚠᛞᚱᛖ•ᛞᛖᚹᚩᛇᛟ•ᚻᚩᛟ•ᛒᛋ•ᚻ
ᛠᚪᚳᛁᛗᛉᛄᛗᛖ•ᛗᛚ•ᚷᚩᛏᚦᛉᛖᛠᚱᚷᚣ
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
A MNGDIATHXIM.IADPNGUWAM TA
NG NGTHIAWSH IC AEPAEGO MIA EO TW
O FYUTJ THJEAECNEA CEAE R
OUX DWHBNGFACJU OJIAEAILGH BU
J XACWIA MOPYDIALP EOITHR YGM X
OEGS MPJOED OETIAOE TNGI MNGYAAE NG R
YJ NLUXB HPJOEA GAEW XSDC UT 
OEHEONPT EAYBUG GAEO NGOELMBTH Y
IAOEEOY MCOETH ELREOPRDY XD NGYP 
SEXW CGFDRE DEWOEOOE HOOE BS H
EAACIMXJME ML GOTTHXEEARGY
```
</details>

### Naša str. 54 (izvorna LP2 str. 55, slika 72.jpg) — 76 runa

```
ᛝ•ᚫᛗᛁᚹ•ᛋᛒ•ᛉᛗ•ᛋᛇᚷᛞᚦᚫ•ᚠᛡᚪᛒᚳᚢ•ᚹᚱ•ᛒ
ᛠᚠᛉᛁᛗᚢᚳᛈᚻᛝᛚᛇ•ᛗᛋᛞᛡᛈᚠ•ᛒᚻᛇᚳ•
ᛇᛖ•ᛠᛖᛁᚷᛉᚷᛋ•ᛖᛋᛇᚦᚦᛖᛋ•ᚦᛟ•ᚳᛠᛁᛗ
ᚳᛉ•ᛞᛄᚢ•ᛒᛖᛁ.
&$
```

<details><summary>Izravna latinica (bez dešifriranja)</summary>

```
NG AEMIW SB XM SEOGDTHAE FIAABCU WR B
EAFXIMUCPHNGLEO MSDIAPF BHEOC 
EOE EAEIGXGS ESEOTHTHES THOE CEAIM
CX DJU BEI.
&$
```
</details>

### Izvorna LP2 str. 50 (slika 67.jpg) — brojevi

Stranica nema runa nego 13 × 8 brojeva; u izvoru (`scream314`) zapisani su znamenkama baze 60 i preračunati u dekadske (0–255, dakle bajtovi). Prema izvoru OutGuess na njoj ne daje ništa.

## 5. Što je već isključeno

Sažetak (detalji: `ZAKLJUCNI_SAZETAK.md`, `REPORT.md`, `research_ledger.md`). Svaki negativ vrijedi **samo za testirani mehanizam** i jezike za koje je instrument pokazao snagu.

- Jednostavne obitelji ključa (pomaci, afine, periodički ključevi), prirodni jezik kao tekući ključ (engleski, LP1, 307 jezika), PRNG-ovi i hashevi.
- **Svi javno arhivirani Cicadini artefakti** kao ključ — bajtovi datoteka, pikseli slika, payloadi, Cicada OS `560.13` (119 M simbola) — pod KEYSKIP (collision-retry), V-BACK, V-NULL, V-SILENT, V-DELETE i V-TWOLAYER, svaki s pozitivnom kontrolom (i na kraju ključa) i nulom.
- Kompozicije (Atbash, Beaufort, Atbash + 3, ključ unatrag, NOT) s tim izvorima.
- Ograničenja: V-TWOLAYER samo engleski; V-DELETE engleski i francuski; ključ na nekom potpuno novom, neobjavljenom izvoru (OTP) nije moguće isključiti nikakvim skenom.

## 6. Kako čitati i kako predložiti ključ

- Usporedi oblik: duljine riječi, ponovljene riječi, interpunkciju — kod LP1 su ključne riječi stajale u **već objavljenim** pjesmama i tekstovima.
- Prijedlog ključa (riječ, rečenica, broj, datoteka, pravilo) možemo testirati odmah: šifriramo poznati tekst tim istim ključem (pozitivna kontrola), skeniramo svih 55 stranica i usporedimo s nulom; tek kad je kontrola nađena, a stranica jasno iznad nule, gledamo otvoreni tekst.
- Nijedan rezultat ovdje nije „rješenje” LP2 — sve stranice od 0 do 54 i dalje su neriješene.

