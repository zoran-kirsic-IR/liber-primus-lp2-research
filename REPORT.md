# Liber Primus LP2: what 37 research cycles excluded, and how strongly

*Final report, December 2026. Full log (Croatian): `research_ledger.md` §0–§138. One-page summary: `ZAKLJUCNI_SAZETAK.md`. All pages in one place (solved pages with computed plaintext, all 55 unsolved pages as runes): `LIBER_PRIMUS_PREGLED.md`. Every number below comes from a command in `cicada_istrazivanje.py` and is cited by ledger section.*

## 1. Bottom line
LP2 (pages 0–54 of Cicada 3301's Liber Primus, 12,956 runes) is **not decrypted**. Its statistics fit an additive cipher, P = C ∓ K (mod 29), with a high-entropy key and a rule against repeated letters. Every key source we could obtain gave a negative result under every encryption construction we modelled. Every candidate decrypt we found stayed inside the noise of a matched null.

What makes these negatives useful is that each one states its scope. For every negative we give:
- the construction it was tested under;
- the sources of key material;
- the alignment (whether the key restarts on every page, and at which offsets);
- the plaintext languages the instrument can actually see;
- the measured power: z of planted controls, including one at the very end of the key.

## 2. The fingerprint (reproduced)
- 86 doublets in 12,901 adjacent pairs (0.667 %; a random key would give 3.45 %). Δ χ² 42.1, a within-word lag-5 excess and T7 r₁ = +0.38 (§3, §69).
- **Collision-retry rule.** When a letter would repeat, about 81 % of the time a fresh key symbol replaces it, and the replacement consumes key (q ≈ 0.8075, §14, §15, §33). Decoders that do not model this rule read only 3.5–4.4 % of runes, even with the true key (§33).
- **No F-interrupters.** ᚠ appears at 3.54 % ≈ 1/29, so LP1's F-interrupter convention is not used (§32).
- **No text running key.** A letter-by-letter text key is excluded by rune frequencies alone: English or LP1 as key gives χ² ≈ 600, against 26.4 for LP2 (§42, §103). The same holds for 307 Latin-script languages, as key and as plaintext: every pair gives χ² ≥ 314 (§106). This does not cover hashed or otherwise processed text.

## 3. Constructions modelled
These are the constructions that give LP2-like doublet statistics. Definitions follow the public analysis in Dukotah/cicada3301 and were reimplemented here (`arhiva/agenti_c27/`).

| construction | what happens on a would-be doublet | instrument |
|---|---|---|
| KEYSKIP (collision-retry) | with probability q, take the next key symbol (consumes key) | E51: per-rune Viterbi, exact retry rule, rune quadgram |
| V-NULL | print a null rune, the key advances | E65; E51 keeps full power for it (§102) |
| V-BACK | the key pointer steps back and retries | E65 (§102) |
| V-DELETE (+ LP1 F-interrupters) | strict skip, then 18.7 % of runes deleted with their key | E56 (§80–§85) |
| V-SILENT | key mod 36; 7 cipher symbols are silent; word space is enciphered | E62 (§96) |
| compositions | Atbash, Beaufort, Atbash+3, reversed key, NOT applied to C or K | E57 (§88) |
| V-TWOLAYER | strict skip, then a shift s that jumps to a new uniform value with p 0.186 per rune; C = A + s | E78: Viterbi over (shift × alignment), C kernel (§126–§129) |

## 4. What was excluded
"Per page" means the key restarts on every page at any offset. "Languages" is the instrument's measured plaintext coverage (§110, §113, §116–§119):
- **28/29** = all 29 UDHR test languages except Tagalog at 120 runes; 29/29 at 262 runes;
- **28** for V-SILENT = all except Welsh.
- For the `560.13` rows the coverage was re-measured **at the real scan scale** (controls planted in the real 1.19·10⁸-symbol key, family-wise p over L × N, §138): KEYSKIP and V-BACK 29/29 on pages ≥ 200 runes (Welsh missing at 120 runes), V-SILENT 26/29 (not Hungarian, Polish, Welsh).

| key source | construction | tests | result | languages | § |
|---|---|---|---|---|---|
| maths sequences, PRNGs (330 seeds), hashes, periodic and autokey keys | KEYSKIP | — | rejected | — | §20–§45 |
| bytes and pixels of all archived Cicada artefacts 2012–2017, one key through LP2 | KEYSKIP | — | rejected | — | §62–§66 |
| 478 globally flat streams, per page | KEYSKIP | 26,290 | max z 7.41 ≈ noise | 28/29 | §70–§74, §110 |
| 328 locally flat streams (incl. LP-image pixels), per page | KEYSKIP | 36,080 | max z 8.03, p × N = 1 | 28/29 | §84 |
| payloads + 478 streams × compositions | KEYSKIP + compositions | 113,740 | max z 10.44, p × N = 1 | 28/29 | §88 |
| 328 local streams × compositions | KEYSKIP + compositions | 155,760 | max z 9.70, p × N = 1 | 28/29 | §94 |
| **`560.13`** (Cicada OS XOR pad, 118.8 MB): one key through pages 0–2, and per page | KEYSKIP | 6 + 330 | min p × 6 = 0.754; p × 330 = 1 | 29/29 on ≥ 200 runes (real scale) | §87, §138 |
| `560.13` × compositions, 64-rune prefixes | KEYSKIP + compositions | 1,430 | max z 4.52, p × N = 1 | 20/29 | §90 |
| all E51 sources above | V-NULL | — | covered by E51's full power | 28/29 | §102 |
| payloads + 478 streams, per page | V-BACK | 27,280 | max z 7.09 < noise 7.51 | 27/29 → 29/29 | §102, §107, §116 |
| **`560.13`**, per page, full pages | V-BACK | 330 | max z 3.49, min p × 330 = 1; controls z 80–92 incl. end of key | 29/29 on ≥ 200 runes (real scale) | §120, §138 |
| 328 locally flat streams, per page | V-BACK | 36,080 | max z 6.85 < noise 7.73; controls z 69 and 46 at the end of the stream | 27/29 → 29/29 | §125 |
| payloads + 478 streams, per page | V-DELETE + F-int. | 26,290 | max z 6.61, p × N = 1 | English, French at 120 runes; 7/29 at 262 (eng, deu, fra, spa, ita, ron, swe) | §85, §113 |
| same, multilingual quadgram, full pages | V-DELETE + F-int. | 26,290 + 990 | max z 7.03 < noise 7.49 | 26/29 at 262 runes, **reduced power** (see below) | §119 |
| **`560.13`**, per page, full pages | V-DELETE + F-int. | 330 | max z 3.25, min p × 330 = 1; controls z 22–38 incl. end of key | English, French; 7/29 at 262 | §124 |
| payloads + 87 flat sources, 64-rune prefixes | V-SILENT | 19,800 | max z 7.75, p × N = 1 | English, French | §96, §107 |
| same, multilingual quadgram, 120-rune prefixes | V-SILENT | 19,800 | max z 6.80 < noise 7.26 | 28 | §117 |
| bytes of all 75 LP images (64-rune / 120-rune multilingual) | V-SILENT | 16,500 × 2 | max z 7.75 / 6.24, p × N = 1 | Eng/Fr / 28 | §100, §117 |
| 21 LP-image pixel streams (64 / 120 multilingual) | V-SILENT | 4,620 × 2 | key-specific null needed; best candidates unremarkable | Eng/Fr / 28 | §104, §117 |
| **`560.13`**, any offset in 1.19·10⁸ (64 / 120 multilingual) | V-SILENT | 220 × 2 | min p × 220 = 0.43 / 1 | Eng/Fr / 26 (real scale) | §98, §117, §138 |
| 41 sources of the locally flat streams (120 multilingual) | V-SILENT | 9,020 | max z 6.19 < noise 6.65; key-specific null for candidates | 28 | §125 |
| payloads; page ↔ bytes of its own LP image; 21 LP-image pixel streams (full pages) | V-TWOLAYER | 990 + 330 + 2,310 | max z 5.10 / 4.31 / 6.94; best p × N ≥ 0.84 | English only (E84: 1/29) | §126–§129 |
| 87 flat sources; bytes of 75 LP images; **`560.13`** (mod/rej, full pages) | V-TWOLAYER | 17,380 + 16,500 + 220 | max z 7.15 (noise 7.16) / 10.63 / 7.31; key-specific null (LP images) and a 2·10⁷ null (`560.13`, page 44) give p × N = 1; decoded path unreadable, like the nulls | English only (E84: 1/29) | §131–§133, §135 |
| LP1 word-indexed rows (U2b, U3 ρ1, WORDNET, FREQRANK, SENSE), pages 0–2 C0/CS/CE, word lengths unknown (b′, Dukotah Round 57) | KEYSKIP / word shift (semi-Markov segmentation decoder E93) | 198,716 decodes, 105 pairs | best p × 105 = 1; controls 67/67 cells 0.85–1.00 | English only; ρ2/ρ3 not tested | §143–§144 |
| Content-keyed word shifts G3 (cw/dw, A1/A2) and R14 W1–W4, word lengths unknown (b′, Dukotah Round 57 Phase 2) | word shift from previous word (per-rune Markov DP E94) | 276 pairs (56 G3 + 220 R14) | best p × 276 = 1; controls 36/36 cells 0.95–1.00 | English only; G3 A3 not tested | §145, §147 |
| 183 locally flat streams (pixels, artefact bytes b5, files), full pages | V-TWOLAYER | 20,130 | max z 6.94 < noise 7.28; key-specific null for the top 5: p × N = 1; controls z 51.6 / 37.5 (end of stream) | English only | §137 |

**Reduced power of multilingual V-DELETE.** On English LP1 control text, the weakest control reached only z 3.4 at 262 runes, against 51 for KEYSKIP. The 26/29 coverage figure comes from the leave-one-out UDHR test (§116), not from this run (§119).

## 5. How the instruments were validated
1. **Positive controls.** Every scan includes controls: real or LP1 plaintext enciphered with the same mechanism, planted in the same kind of key. Since §107 one control sits at the very end of the key. Two silent range errors would otherwise have gone unnoticed: V-SILENT skipped the last ≈ 4n offsets (G1) and V-BACK the last ≈ (back-steps + 4) offsets (G5). Both were fixed and the affected scans re-run (§107, §116).
2. **Nulls and the maximum.**
   - A standardized scan maximum has a Gumbel tail. Candidates are judged with ≥ 200 nulls of the same length and model, a Gumbel fit and a family-wise correction (§72).
   - For keys of 10⁷–10⁸ symbols the null is extrapolated by max-stability, loc + β·ln(L/L0). This was validated for KEYSKIP over 2·10⁵ → 2·10⁶ (§87), for V-SILENT over 2·10⁴ → 2·10⁵ (§96) and for V-BACK over 2·10⁵ → 2·10⁶ (§120). For V-TWOLAYER it underestimates the tail (loc −0.9 … −1.6): the best `560.13` candidate went from p × 220 = 0.0105 (2·10⁶ null) to 1 (2·10⁷ null) (§133).
3. **Non-uniform keys.** A null built from uniform random keys inflates z for non-uniform streams: for LP-image pixel streams the mean z was +0.6 to +1.5. The key-specific null (E73) scans the same key over 200 random ciphertexts with the anti-doublet rule, and over the other pages. It turned nominal p × N ≈ 0.04 into unremarkable results (§104, §117).
4. **Plaintext language is a property of the instrument.**
   - Power for non-English plaintext was measured with UDHR texts in 29 languages, with plans committed before the measurements (§109–§116).
   - The English quadgram sees other languages well in the KEYSKIP and V-BACK Viterbi decoders.
   - It sees them hardly at all in V-DELETE and in short-prefix V-SILENT, where the decoder's extra freedom (deletions, hidden symbols) lets noise fit English almost as well.
   - In V-TWOLAYER it sees **no language except English** (z ≈ 0 at 262 runes for 28 languages, §135); a multilingual quadgram covers 9/29, not Latin. All V-TWOLAYER negatives hold for English plaintext only.
5. **Independent code reviews.** Two reviews found real errors: B1 and B2 (§76), and G1 (§107). Every conclusion survived the fixes.
6. **C kernels.** The decoders have C kernels, checked equal to the numpy versions on 1,600 random inputs (command `e69`). They run 2–19× faster, which made full runs over `560.13` take hours instead of days (§107).

## 6. Weak signals (none survives correction)
- Lag-5 excess within words.
- The lag-6 rule within words, c[i+6] ≡ 24 − 2·c[i]: preregistered family-wise p 0.195 (§82).
- Lag-3 anti-pattern.
- The three signals do not co-occur at word level: a shared mechanism is rejected with power 0.84 (§92).

## 7. Not tested
- V-TWOLAYER for any plaintext language other than English (§135); b5 mapping for the 87 sources and LP images; pages under 262 runes. Running (cycle 37, §134): V-TWOLAYER × `560.13` b5.
- V-DELETE for the 328 locally flat streams and on pages under about 80 runes.
- Other byte or pixel mappings: only 2 of the 6 six-bit phases of the pixels were used.
- Non-Latin scripts and our Runeglish transliteration only.
- Running keys with other letter values, such as Gematria primes.
- Transformed sources (decoded audio, XOR of files, video).
- A key that is not publicly archived.

## 8. Reproduce
```
pip install -r requirements.txt
python priprema_podataka.py          # public sources at pinned commits → podaci/
python -X utf8 cicada_istrazivanje.py --ext podaci/ext data     # transcription check
python -X utf8 cicada_istrazivanje.py --ext podaci/ext e69      # C kernels equal to numpy
```
Each analysis is a command (`e8` … `e86`). Long runs use checkpoints in `podaci/ckpt/`. To get `560.13`, see the README. Preregistration record: `PREREGISTRATION.md`.
