# Liber Primus LP2 — reproducible cryptanalysis and exclusion record

**Status: LP2 (the unsolved pages 0–55 of Cicada 3301's Liber Primus, 12,956 runes) is NOT decrypted.**
This repository is a reproducible record of what was tested, how, and with what power — 37 research cycles (Dec 2026), each with a positive control and a calibrated null.
**Final report (English): `REPORT.md`** — what was excluded, under which construction, for which plaintext languages, with what power. Preregistration record: `PREREGISTRATION.md`. **All Liber Primus pages in one place** (solved pages with runes, method, key and plaintext computed by this code; all 55 unsolved LP2 pages as runes and direct transliteration; Croatian): `LIBER_PRIMUS_PREGLED.md`.
The full log is in Croatian (`research_ledger.md`, §0–§138; one-page summary `ZAKLJUCNI_SAZETAK.md`); this README is the English overview.

The analyses were carried out with the help of an AI assistant (Claude, Anthropic) and directed and reviewed by the repository owner. Every number in the ledger comes from a command in `cicada_istrazivanje.py`.

## Conclusion categories
CONFIRMED · REPRODUCED · REJECTED IN THE TESTED MODEL · UNCONFIRMED · POTENTIALLY INTERESTING · NOT TESTED
(in the ledger: POTVRĐENO · REPRODUCIRANO · ODBAČENO U TESTIRANOM MODELU · NEPOTVRĐENO · POTENCIJALNO ZANIMLJIVO · NIJE TESTIRANO).
A rejection always holds only for the modelled mechanism.

## Fingerprint (reproduced)
- 86 doublets (0.667 % vs 3.45 % expected), Δ χ² 42.06, within-word lag-5 4.92 %, T7 r₁ = +0.38 (§3, §69).
- Consistent with an additive cipher P = C ∓ K (mod 29) with a high-entropy key (one-time pad or cryptographic stream) and an anti-doublet rule: ≈ 81 % of collisions are replaced by a fresh-key-like symbol (collision-retry, q ≈ 0.8075, consumes key; §14, §15, §33).
- No LP1-style F-interrupters (ᚠ = 3.54 % ≈ 1/29; §32). A letter-by-letter text as running key is excluded by rune frequencies alone, also with the collision-retry rule: English/LP1 keys give χ² ≈ 600 vs 26.4 for LP2 (§42, §103); for 307 languages/variants in Latin script, as key and as plaintext, every pair gives expected χ² ≥ 314 (§106).

## What is excluded (in the stated models)
| key source | model / instrument | result | § |
|---|---|---|---|
| mathematical sequences (primes, φ, Fibonacci, …), LP1 and natural-language texts, periodic keys (p ≤ 60), autokey (lag 1–60), hashes, PRNGs (330 seeds) | key-free fingerprints + collision-retry decoder | rejected | §20–§45 |
| bytes and pixels of all publicly archived Cicada artefacts 2012–2017 | one key through LP2, every offset | rejected | §62–§66 |
| same, key restarting on every page at any offset — 478 flat streams × 55 pages (26,290 tests) | E51: per-rune Viterbi with exact retry rule + rune quadgram; weakest control z ≥ 12 on a 66-rune page | max z 7.41 ≈ Gumbel noise, Bonferroni 1 | §70–§74 |
| 328 locally flat streams (incl. 21 pixel streams of the LP images) × 55 pages (36,080 tests) | E52 | max z 8.03, Bonferroni 1 | §84 |
| other constructions with the same doublet statistics: LP1 F-interrupters, V-DELETE — 478 streams × 55 pages | E53/E56 | max z 6.61, Bonferroni 1 | §80–§85 |
| **`560.13` (Cicada OS 2013 XOR pad, 118.8 MB)**, any offset in 10⁸ symbols, (G) one key through pages 0–2 and (S) restart on every page | E58 + max-stability null (Gumbel from 2·10⁶ extrapolated to 118.8 M, validated) | G: min p × 6 = 0.754; S: 330 tests, p × 330 = 1 | §87 |
| compositions (Atbash, Beaufort, Atbash+3, reversed key, NOT) × payloads and × 478 flat streams (113,740 tests) | E57: scan on C′ = εC + c | max z 10.44, Gumbel p 10⁻⁴ × 113,740 = 1; decoded text unreadable | §88 |
| **compositions × `560.13`**, every page from any offset (covers a continuous key through LP2) | E59 (first 64 runes per page, 1,430 tests) | max z 4.52, p × 1430 = 1 | §90 |
| compositions × all 328 locally flat streams (155,760 tests) | E61 | max z 9.70 ≈ Gumbel mode of noise 8.87, Gumbel p × N = 1; decoded text unreadable | §94 |
| **V-SILENT** construction (key mod 36, 7 silent cipher symbols, word space enciphered): payloads + 87 globally flat sources, bytes mod 36 / rejection ≥ 252, ±, key restarting on every page at any offset, first 64 runes (19,800 tests) | E62: own V-SILENT decoder (Viterbi with hidden symbols, quadgram with space); controls z 16.6–37.5 with readable text; null calibrated (max-stability) | max z 7.75 ≈ Gumbel mode 7.26, p × N = 1; text null and full-page check negative (re-run after the fix below) | §96, §107 |
| **V-SILENT × `560.13`** (key from any offset in 1.19·10⁸, both byte mappings, ±, restart on every page, first 64 runes; 220 tests) and page ↔ own LP image under V-SILENT (220 tests) | E63; controls from Cicada's offset 12821 in the full key p 5·10⁻⁶ and 5.7·10⁻¹² | min p × 220 = 0.427; best candidate on the full page p 0.86 with a different start; own images max z 2.59 | §98 |
| **V-SILENT × bytes of all 75 LP images** × 55 pages (both mappings, ±, any offset; 16,500 tests) | E64 (decoder E62); controls on a real LP image z 14.9–32.3 | max z 7.75 (same file as the best E62 candidate), p × N = 1; full-page and text-null checks negative (re-run after the fix below) | §100, §107 |
| **V-SILENT × 21 pixel streams of the LP images** × 55 pages (6-bit groups, 2 of 6 bit phases, ±; 4,620 tests) | E67; controls on a real pixel stream z 16.4–30.6 | max z 6.38, p × N = 1; the null is not calibrated for these non-uniform streams, so the decision rests on the full-page check (p 0.11 / 0.32, different start) | §104, §107 |
| **V-BACK** (key pointer steps back on a collision): payloads + 478 flat streams × 55 pages (27,280 tests) | E65; weakest control z ≥ 20 on 66–262 runes | max z 7.09 < Gumbel mode 7.51, p × N = 1 | §102 |
| **V-BACK × `560.13`**: mod/rej/b5 × ± × 55 full pages, any offset in 1.19·10⁸ (330 tests) | E74; controls z 80–92 incl. one at the very end of the key; max-stability of the V-BACK null validated (2·10⁵ → 2·10⁶) | max z 3.49, min p × 330 = 1; candidate text (proper V-BACK path) unreadable | §120 |
| **V-SILENT re-run with a multilingual quadgram** on 120-rune prefixes (covers 28/29 languages): payloads + 87 sources, bytes of 75 LP images, 21 pixel streams, own image, `560.13` | E62–E64, E67 with the multilingual LM; key-specific null (E73) for the non-uniform pixel streams | max z 6.80 / 6.24 / — / 3.17 / 2.84, all p × N = 1 or below noise | §117 |
| **V-DELETE re-run with a multilingual quadgram** on full pages: payloads + 478 streams (27,280 tests) | E56 multilingual; **reduced power** (English LP1 control z 3.4 at 262 runes) | max z 7.03 < noise mode 7.49 | §119 |
| **V-NULL** (a null rune is printed on a collision): payloads (990 tests), and all sources previously scanned with E51 | E65; the plain E51 scan has full power for V-NULL (weakest control z 20.5) | max z 4.31 < Gumbel mode 4.93; earlier E51 negatives carry over | §102, §107 |
| **V-DELETE × `560.13`**: mod/rej/b5 × ± × 55 full pages, any offset in 1.19·10⁸ (330 tests) | E75 (E56 + max-stability, validated for E56, conservative); controls z 22.4 / 37.5 / 29.0 incl. the very end of the key | max z 3.25, min p × 330 = 1; decoded text unreadable | §124 |
| **V-BACK × 328 locally flat streams** × 55 full pages (36,080 tests) | E76; controls on a real non-stationary stream z 68.7, and 45.7 at its very end | max z 6.85 < Gumbel mode 7.73, p × N = 1 | §125 |
| **V-SILENT × sources of the locally flat streams** (41 sources, 14.6 MB, multilingual LM, 120 runes; 9,020 tests) | E77; controls z 38.1 and 64.2 at the end of the stream | max z 6.19 < noise 6.65; candidates with a key-specific null p × N = 1 | §125 |
| **V-TWOLAYER** (strict skip + a shift that jumps with p 0.186 per rune): payloads (990), page ↔ own LP image (330), 21 pixel streams (2,310), full pages | E78 own Viterbi over shift × alignment (power test: weakest control z 26.9 at 262 runes; reproduced to the digit on a second computer) + C kernel; controls at the end of the key z 24 | max z 5.10 / 4.31 / 6.94, best p × N ≥ 0.84; English LM only | §126–§129 |
| **V-TWOLAYER** × 87 flat sources (17,380), bytes of 75 LP images (16,500), **`560.13`** mod/rej (220), full pages | E82 (C kernel); controls at the end of the longest key z 10.1 / 12.0, `560.13` z 18.7 (end) and 34.2 | max z 7.15 (noise mode 7.16) / 10.63 / 7.31; LP images: key-specific null p × N = 1; `560.13` page 44: 2·10⁷ null p × N = 1, decoded path (new `_e78_path`) unreadable like the nulls. **English plaintext only** (E84) | §131–§133 |
| **V-TWOLAYER × 183 locally flat streams** (pixels 21, artefact bytes b5 71, files 91; 20,130 tests), full pages | E85; controls on a real non-stationary stream z 51.6 and 37.5 (5 symbols from its end) | max z 6.94 < noise mode 7.28; key-specific null for the top 5: p × N = 1. **English plaintext only** | §137 |

**Correction (cycle 32, §107).** A code review found that the V-SILENT scan skipped the last ≈ 256 offsets of every key (≈ 26 % of the offsets for the ~1,000-byte payloads, median 0.33 % for the 87 sources, ≤ 0.15 % for the LP images). It is fixed; E62, E64 and E67 were re-run with full coverage and remain negative. `560.13` (E63) was not re-run, the gap there is ≈ 2·10⁻⁶ of the offsets.

**Plaintext language (cycle 33, §109–§110; plan committed before the measurement).** The English rune quadgram used by the per-page scan also detects KEYSKIP-enciphered plaintext in other languages: with the Universal Declaration of Human Rights in 29 Latin-script languages as controls (3 per cell, z from 8 nulls), the weakest control reaches z ≥ 8 with mean ≥ 12 for 28/29 languages at 120 runes (all but Tagalog) and 29/29 at 262 runes (weakest z 19.4); 20/29 at 66 runes. LP2 pages have median 263 runes; only 3 of 55 are shorter than 120. So the full-page KEYSKIP negatives above (E51, E52, E57, E61) also hold for those languages. A multilingual quadgram trained leave-one-language-out covers 28/29 as well and adds almost nothing.
Same test for the other instruments (cycle 34, §112–§113): the **V-BACK** scan (full pages) covers 27/29 languages at 120 runes and 29/29 at 262, so its negatives extend too. The **V-DELETE** (E56) and **V-SILENT** (E62, run on 64-rune page prefixes) scans cover only English and French; their negatives hold only for English and French plaintext. The test also found a small edge gap in the V-BACK scan: the last ≈ (back-steps + 4) offsets of each key (≈ 15 at 262 runes) are not examined (≈ 0.5–1.7 % of the offsets for the ~1,000-byte payloads, ≤ 0.15 % for streams of ≥ 10⁴ symbols; §113, G5).

**Plaintext language at the real scale of the `560.13` scans (cycle 37, E87, plan §136 preregistered).** UDHR text in 29 languages planted in the real 1.19·10⁸-symbol key (random offset and the very end of the key), family-wise p over L × N: KEYSKIP and V-BACK cover **29/29 languages on pages ≥ 200 runes** (46 of 55 pages; Latin included; weakest control z 11.6 / 17.1 at 262 runes); at 120 runes Welsh is missing (and for V-BACK Hungarian at 160, an isolated miss at the last offset). V-SILENT (120-rune prefixes, multilingual LM) covers 26/29 (not Hungarian, Polish, Welsh). So the `560.13` negatives §87, §120 and §117 hold at their real scale for those languages (§138).

**Round 55 / C31 — the ~19 % doublet leak as a pipeline fingerprint (cycle 37, E88, plan §139 preregistered).** A grid of 320 zero-parameter two-stage pipelines (uniform key in V ∈ {26 … 256}, mod/rejection reduction, collision check on the output rune, the pre-reduction sum, the key, prime mod 29 or the Latin letter, one redraw or redraw-until-clear, filter reset at printed word starts or not), 200 simulations each on LP2's real page and word geometry: without resets no pipeline matches D = 86 (D too high); with resets D matches but every pipeline puts all doublets at printed word starts, while LP2 has **63 of 86 inside words**. So no pipeline in the grid reproduces the leak with printed word boundaries taken at face value — REJECTED IN THE TESTED MODEL, in line with Dukotah's R51-T1; M3L with printed spaces that are not true word starts is not tested. The preregistered positive control did not pass in its stated form (the two-sided unigram window rejects ~10 % of true pipelines, and ~60 statistically equivalent pipelines make a top-5 rank meaningless); the conclusion rests on the D and within-word-D criteria, which the control confirms (§140).

**AN END hash (E89).** SHA-512, SHA3-512 and BLAKE2b-512 of 902 local corpus files (607 MB, incl. `560.13`) and 311 text forms of the Liber Primus: 5,949 tests, no match (§140).

**C26 — keystream reuse ("depth") under KEYSKIP, Phase 1 (cycle 37, E90, plan §141 preregistered).** Our reimplementation of Dukotah's book generator (120 books, 238 plants, 238 matched nulls). Calibration: the ceiling (true walk and location, one test) is reproduced (L ≥ 300: 0.99 vs his 1.00); "true walk + search over 8.4·10⁷ pairs" gives 0.30 [0.23–0.37] vs his 0.42 [0.32–0.53] (overlapping, not within CI; our threshold is a normal-tail approximation). Information per rune (plant − null): unigram difference 0.046 nats (his 0.026–0.046), joint bigram 0.055, trigram 0.064, quadgram 0.090 with the **true** walk; joint bigram with an **unknown** walk 0.010. Predicted recall at L ≥ 300 with search: at best 0.62 (quadgram, true walk; ≈ 675 aligned pairs needed for 0.8); unknown walk ≈ 0.04 (≈ 3,500 pairs needed). The Phase 1 criterion is not met, so no finder is built: the C26 result is a **measured bound** — with n-gram models up to order 4, reused keystream shorter than ≈ 3,000 runes is not detectable at false-win ≤ 0.05 when all offset pairs are searched (§142).

**Round 57 / C33 — word-indexed key rows under shuffled word lengths (b′), Phase 1 (cycle 37, E93, plan §143 preregistered).** Dukotah's ledger marks eight word-indexed rows as conditional: valid only if the printed word spacing is right; under b′ (word lengths shuffled within each sentence) his printed-length decoder recognises 0 plants. Our reimplementation (his LP1 word list and lexical tables used as data, his code not run) adds a semi-Markov segmentation decoder that knows only the number of words per sentence and searches the word boundaries itself (DP over plaintext position × word index × retries, keyskip chains included). Fidelity under known boundaries: 134 plants, recovery ≥ 0.988. Controls under b′: all **67 cells** (U2b 16 schedules × m 28/29 × ks1/ks2; U3 ρ1 A1/A2/A3; WORDNET, FREQRANK, SENSE × A1/A2/A3) recognise **17–20 of 20 plants (0.85–1.00)** at the LP2 decision threshold. LP2 (pages 0–2, conventions C0/CS/CE as in R47-L2, 240-rune window): 198,716 decodes, null of 4,000 random schedules per (group, unit), block-maxima Gumbel: best p × 105 = 1, best path unreadable — **REJECTED IN THE TESTED MODEL under b′**, so for these rows the conditional verdict becomes unconditional in the tested scope. Limits: English plaintext only; U3 ρ2/ρ3 not tested; Phase 2 (G3 cw, R14) and Phase 3 (R44 7-gram) follow (§144).

**Round 57 Phase 3 — the R44 7-gram under b′ (E95).** The only repeated 7-gram, DJUBEIAE (global 6555 = page 27:28 and 12950 = page 54:70, the 7th rune on page 55), shows the same printed word-start pattern at both sites (3 + 3 + head; at the second site the last gap is a sentence and page end). With word lengths shuffled within each sentence, each site reproduces its pattern with P = 0.015 and 0.045, and two independently shuffled patterns coincide with P = 0.022. If the 7-gram is a repeat of the same plaintext, the matching spacing is therefore ≈ 45 : 1 in favour of the printed spacing over b′ — POTENTIALLY INTERESTING, a single observation conditional on that reading. Dukotah's R44 Part 1 vocabulary (3-rune words) assumes the 3 + 3 + head structure, which holds under b′ only with those probabilities; a boundary-free restatement is not tested (§146).

The three within-word weak signals (lag-3, lag-5, lag-6 rule c[i+6] ≡ 24 − 2·c[i]) do not co-occur: a shared mechanism at word level is rejected (power 0.84), at page level the test is underpowered (§92).

## Methodological notes that may help others
1. **Instrument first:** decoders without the collision-retry rule read only 3.5–4.4 % of runes even with the true key (§33).
2. **Calibrate the maximum:** a standardized scan maximum has a Gumbel tail (P(z > 4) ≈ 0.33 %, max ≈ 7.5 for ~26,000 tests is noise; §72). Use ≥ 200 nulls of the same length and model, a Gumbel fit and a family-wise correction.
3. **Very long keys:** the null maximum over L offsets is Gumbel(loc + β·ln(L/L0), β) (max-stability), validated by extrapolation 2·10⁵ → 2·10⁶ (§87).
4. **Beam LM of a selected candidate** must be compared with the same procedure on random keys of the same length and segment: ≈ −7.4 … −8.2 for full pages (§84), ≈ −6.8 for 64 runes over 10⁸ offsets (§90) — not with −8.9 (random start).
5. **A negative holds only for the modelled mechanism:** KEYSKIP, V-DELETE, V-SILENT and V-TWOLAYER give the same printed statistics; a decoder for one does not read another (§81). Compositions are a further blind spot of plain scans (§88).
6. **Plant controls at the end of the key too**, not only in the middle: ours did not, and missed an off-by-range error (§107).

## Not tested (deliberately)
V-TWOLAYER for **any plaintext language other than English** (E84, §135: with the English quadgram the V-TWOLAYER decoder covers 1/29 UDHR languages, z ≈ 0 for the other 28 at 262 runes; a multilingual quadgram covers 9/29, not Latin), for pages under 262 runes and with the b5 mapping; V-TWOLAYER × `560.13` b5 is running (cycle 37, plan §134); V-DELETE/F-interrupters with the 328 local streams; other byte mappings of `560.13`; non-Latin scripts; V-DELETE for non-English plaintext only with reduced power (§119); running keys with other letter values (e.g. Gematria primes) or in non-Latin scripts; transformed sources (PCM audio, XOR of files, video). See `ZAKLJUCNI_SAZETAK.md` §7.

## Reproduce
```
pip install -r requirements.txt
python priprema_podataka.py                      # public sources at pinned commits → podaci/ (not in git)
python -X utf8 cicada_istrazivanje.py --ext podaci/ext data      # transcription check (sha256 of the 12,956 runes)
python -X utf8 cicada_istrazivanje.py --ext podaci/ext e51       # any analysis is a command: data, known, stats, e8 … e74
```
`560.13` is not redistributed: download `https://archive.org/download/3301.iso/3301.iso/DATA%2F560.13` to `podaci/dl560/560.13` (sha256 `db79072ce580efa54acf5f31f3ef0eb00aef867871a051d04e27ee5e7fbc112f`). The decoders have C kernels (compiled automatically with gcc/clang; numpy fallback; equality check: command `e69`). Long runs (`--full`) use checkpoints in `podaci/ckpt/`; run times are given in the ledger header.

## Files
| file | role |
|---|---|
| `cicada_istrazivanje.py` | the only executable; each analysis is a command |
| `priprema_podataka.py` | downloads public sources (sparse, pinned commits) and verifies the transcription |
| `research_ledger.md` | cumulative research log (Croatian), §0–§138 |
| `LIBER_PRIMUS_PREGLED.md` | all pages in one place: solved pages (runes, method, key, computed plaintext) and the 55 unsolved pages (Croatian; generated by the `pregled` command) |
| `ZAKLJUCNI_SAZETAK.md` | one-page summary (Croatian) |
| `arhiva/agenti_c23/` | reports of five review agents (code audit, generators, philosophy, known solutions, public state) |
| `arhiva/radni_skripti/` | historical scripts, run logs and JSON results |

## Licence
Code (`*.py`) under the MIT licence (`LICENSE`). Text and results (`*.md`, logs, JSON) under CC BY 4.0 (`LICENSE-docs`).
Third-party data (transcriptions, images, Cicada artefacts) are not included and remain under their own terms.
