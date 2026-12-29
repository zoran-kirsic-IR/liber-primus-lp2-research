# Preregistration record

## How plans are recorded (from 22 Dec 2026 on)
Each new test is planned before it is run: question, controls, null, decision criteria. **From cycle 35 (22 Dec 2026, plan §118) on, every plan is pushed to this public repository before the run starts**, so GitHub's server-side push time, not only the git commit date, shows that the plan came first. The plan text is also kept in the Croatian research log (`research_ledger.md`, sections named "Plan … (zapisan i commitan prije mjerenja)").

## Earlier plans (working repository, private)
The working repository is private. Its commit history contains personal data, so it is not published. The table lists, for each written plan, the commit that first contains the plan section, its UTC commit time and the first 16 hex digits of the SHA-256 of that section's text at that commit. These dates are **self-reported**. The hashes fix the plan texts, so they can be checked later against the published log text (`research_ledger.md`, same section) or against the history if it is ever disclosed.

| § | test | plan for | commit | UTC time | SHA-256 of plan section (16 hex) |
|---|---|---|---|---|---|
| 87 | E58 | 560.13 under KEYSKIP | `f205bcb` | 2026-12-10T13:24:00Z | `c77ef6ee5910801b` |
| 90 | E59 | 560.13 with compositions | `2f4b15e` | 2026-12-14T13:56:49Z | `b1b988f4419a2eac` |
| 96 | E62 | V-SILENT × payloads + 87 sources | `709fb11` | 2026-12-17T06:29:26Z | `a9fe4fbb3f658337` |
| 98 | E63 | V-SILENT × own LP image and × 560.13 | `c4c0c42` | 2026-12-18T06:40:45Z | `97f155cf549c81d2` |
| 100 | E64 | V-SILENT × bytes of 75 LP images | `62b7f33` | 2026-12-20T13:43:24Z | `22a1c52d508ff443` |
| 102 | E65/E66 | V-NULL / V-BACK instruments; running key under KEYSKIP | `3c3bc93` | 2026-12-21T07:42:42Z | `188b499d85338669` |
| 109 | E70 | plaintext-language power of the KEYSKIP scan | `d888114` | 2026-12-22T14:23:17Z | `186b8ec7af58ee52` |
| 112 | E71 | plaintext-language power of V-DELETE / V-BACK / V-SILENT | `7be188c` | 2026-12-22T14:33:01Z | `e3a887606152df1a` |
| 115 | G5 fix, E72 | V-BACK edge fix; multilingual LM for E56/E62 | `64cec64` | 2026-12-22T14:46:09Z | `2fc77b5d58c6a75e` |
| 116 | V-SILENT re-run | decision: multilingual LM, 120-rune prefixes | `ffbcdf8` | 2026-12-22T15:02:54Z | `0c6ec19728f843ed` |

Note on §87 (E58): the code and the first results of E58 predate the written plan (code 10 Dec 11:33, plan 13:24, first result 16:37 UTC); see issue Dukotah/cicada3301#62.

## Plan §118 — night of 22/23 Dec 2026 (pushed here before the runs)
1. **V-DELETE with a multilingual quadgram on full pages** (`E51_LM=multi`, `e56 --full`): payloads + 478 globally flat streams × ± × 55 pages; LM trained on all Latin-script UDHR languages. Reason: the leave-one-language-out power test (E72, §116) shows that this instrument covers 26/29 languages at 262 runes, Latin included (15/29 at 120 runes), so coverage holds for full-length pages (LP2 median 263 runes). Negative if max z ≈ Gumbel mode of noise and the top three candidates give p × N ≈ 1 with 200 same-length nulls; controls: the E56 power curve within the run.
2. **V-BACK × `560.13`** (new command `e74 --full`, English quadgram; V-BACK covers 27–29/29 languages, §113): mod/rej/b5 × ± × 55 full pages, any offset in 1.19·10⁸ = 330 tests. Controls: LP1 text enciphered with 560.13 under V-BACK from offset 12821, from a random offset and at the very end of the key; instrument criterion: control p < 10⁻³. Max-stability of the V-BACK null is checked first (5 pages, 48 nulls at 2·10⁵ and 48 at 2·10⁶; p of the nulls under the prediction ≈ uniform), otherwise the scan is not interpreted. Null: 48 × 2·10⁶ per page + max-stability to L; top three: p × 330.

## Plan §122 — V-DELETE × `560.13` (pushed here before the run, 23 Dec 2026)
Question: is `560.13` the key of any LP2 page under V-DELETE (strict skip + deletion δ = 0.187, with LP1 F-interrupters), key restarting on every page at any offset? Instrument: E56 (`_e51_scan(..., fint=True, dl=2)`, C kernel) with the **English** quadgram, because the multilingual one has reduced power (§119). Language coverage (§113): English and French at 120 runes, 7/29 languages at 262 runes. Full pages; mod/rej/b5 × ± × 55 = 330 tests (new command `e75 --full`).
- Controls: LP1 text (263 runes after deletion) enciphered under V-DELETE with 560.13 mod from offset 12821, from a random offset and at the very end of the key. Instrument criterion: control p < 10⁻³.
- Null: max-stability for E56 is checked first (5 pages, 48 nulls at 2·10⁵ and 48 at 2·10⁶; p of the nulls under the prediction ≈ uniform, otherwise the scan is not interpreted). Then 48 × 2·10⁶ per page + max-stability to L.
- Decision: negative if min p × 330 ≳ 0.05 and the top three candidates (decoded with the E56 path) are unreadable. Any candidate with p × 330 < 0.05 gets a second check: 200 same-length nulls of the same model, decoding, and the full page with a different null.

## Plan §123 — night of 23/24 Dec 2026 (pushed here before the runs)
1. **V-BACK × 328 locally flat streams** (pixels 21, artefact streams 216, files 91; ≈ 212 M symbols), per page, any offset, full pages, ± (`e76 --full`). Null: the E65 V-BACK grid. Controls: LP1 text enciphered with a real non-stationary stream (in its locally flat window) and one at the very end of the stream; criterion z ≥ 10. Decision: max z vs Gumbel mode of noise; top three with 200 same-length nulls, p × N and text decoded with the V-BACK path; if the z distribution is shifted (mean > +0.3), candidates also get a key-specific null.
2. **V-SILENT × locally flat streams** (raw bytes of the artefact streams and files from (1), pixels already done), m36/r36, ±, first 120 runes, multilingual quadgram (28/29 languages) (`e77 --full`). Controls on a real stream and at its end. Decision as (1), with a key-specific null for non-uniform keys.
3. **V-TWOLAYER: power test before any scan** (`e78`): A = strict(P, K, 29), C = A + s, the shift s jumps to a new uniform value with probability 0.186 per rune. Decoder: Viterbi over (key alignment × shift 0..28), strict rule, quadgram. Controls: LP1 text, keys of 10⁴ and 10⁵, planted mid-key and at the end, n = 120 / 262; z from 8 nulls on the same ciphertext. Power criterion: at 262 runes with a 10⁵ key, weakest of 3 controls z ≥ 8 and mean ≥ 12. If met, a scan plan follows in a separate section; if not, V-TWOLAYER is recorded as NOT TESTED (no instrument with power), with the measured numbers.

## Plan §126 — V-TWOLAYER scan (pushed here before the scan, 23 Dec 2026)
The V-TWOLAYER power test E78 passed the criterion of §123: at 262 runes with a 10⁵ key, controls z 35.4 / 26.9 / 53.1, weakest 26.9. It was reproduced to the digit on a second computer (Windows). At 120 runes one control has z 1.7, so the scan uses full pages only.
1. Tonight: **payloads** (3 payloads × mod/rej/b5 × ± × 55 full pages = 990 tests; command `e79`). Null: 40 random keys of length 1,100 per page; top three get 200 nulls of exact length on that page, a Gumbel fit and p × 990. Control in the run: LP1 text (262 runes) planted at the very end of a random 1,100-symbol key. Negative if max z ≈ or below the Gumbel mode of noise and p × 990 ≳ 0.05. No path function yet, so candidate text is not printed.
2. A C kernel for V-TWOLAYER, checked equal to the numpy version on random inputs, and a measured run time for the 87 flat sources and `560.13`. Those scans (≥ 1 day even with C) only after the owner's decision.

## Plan §127 — V-TWOLAYER × own LP images and pixel streams (pushed here before the run, 23 Dec 2026)
C kernel for V-TWOLAYER: equal to the numpy decoder on 120/120 random inputs, ≈ 7× faster. Estimates: 87 flat sources ≈ 14 h, `560.13` ≈ 3 days, bytes of the 75 LP images ≈ 20 h; those only after the owner's decision.
Tonight (`e81 --full`, full pages): (a) page ↔ bytes of its own LP image, 55 pages × mod/rej/b5 × ± = 330 tests; (b) 21 LP-image pixel streams × ± × 55 pages = 2,310 tests. Null: a V-TWOLAYER grid by page and key length (40 × 2·10³, 24 × 2·10⁴, 16 × 2·10⁵, 8 × 2·10⁶). Top three in (a) get 200 nulls of exact length; in (b) a key-specific null (the same key over 200 random ciphertexts with the anti-doublet rule, plus the other pages), because pixel streams are non-uniform. Control: LP1 text (262 runes) planted at the very end of a real pixel stream; criterion z ≥ 10. Negative if max z is near or below the Gumbel mode of noise and p × N ≳ 0.05.

## Plan §128 — large V-TWOLAYER scans (approved by the owner; pushed here before the runs, 23 Dec 2026)
After `e81`, in order (`e82 --full`, C kernel, full pages, ±, key restarting on every page, any offset):
1. **87 globally flat sources**, mod and rej mappings (158 keys, ≈ 67 M symbols; b5 not included), ≈ 17,000 tests, ≈ 15 h. Null: the V-TWOLAYER grid (2·10³ … 2·10⁶).
2. **75 LP images**, mod and rej (150 keys, ≈ 99 M symbols), 16,500 tests, ≈ 22 h. Same null.
3. **`560.13`**, mod and rej, 220 tests, ≈ 2.5 days. First a max-stability check for V-TWOLAYER (5 pages, 24 nulls at 2·10⁵ and 24 at 2·10⁶; p of the nulls under the prediction ≈ uniform), then 24 nulls at 2·10⁶ per page + max-stability to L.
- Controls: LP1 text (262 runes) planted at the very end of the largest key of each set (for `560.13` also from offset 12821); criterion z ≥ 10 (`560.13`: p < 10⁻³).
- Candidates: top three per set get 48 nulls at min(L, 2·10⁵) on that page + max-stability to L, and p × N. No decoded text (no V-TWOLAYER path function).
- Negative if max z is near or below the Gumbel mode of noise and p × N ≳ 0.05; any candidate below 0.05 gets an extra check before any conclusion.


## Plan §132 — extra check of the best V-TWOLAYER × LP-images candidate (pushed here before the run, 25 Dec 2026)
The LP-images scan (16,500 tests) gave max z 10.63 (page 38, `LP slika 54.jpg` mod, −1; L = 500,790) against a Gumbel noise mode of 7.12; 48 nulls + max-stability give p 3.6·10⁻⁵ × 16,500 = 0.60. That is not a signal under §128, but the maximum is 3.5 above the mode and page 38 already scored high for non-uniform keys (§129). Extra checks, all three must be negative for a rejection: **A** z on page 38 for all 300 keys of the set (is page 38 shifted in general; rank of the candidate); **B** the same key on the other 54 pages (rank of page 38); **C** a key-specific null: the same key over 200 random ciphertexts of page-38 length with the anti-doublet rule, Gumbel p × 16,500. A signal would need C p × N < 0.05 and the candidate standing out both among keys (A) and among pages (B).

## Plan §134 — cycle 37: V-TWOLAYER language coverage, locally flat streams and `560.13` b5 (pushed here before the runs, 28 Dec 2026)
Starts automatically when the `560.13` mod/rej V-TWOLAYER scan finishes; in order, C kernel, checkpoints (≈ 3–3.5 days in all):
1. **E84, V-TWOLAYER power for other languages** (≈ 1 h): UDHR in 29 languages (as E70/E71), V-TWOLAYER as E78, 10⁵ key, 3 controls (2 mid-key, 1 at the end), n = 120 / 262, z from 8 nulls; English LM (the one used in all V-TWOLAYER scans so far) and a multilingual leave-one-out LM. Coverage criterion (as §123): at 262 runes weakest z ≥ 8 and mean ≥ 12. This sets the languages for which the V-TWOLAYER negatives hold. **Disclosure:** before this plan was written, a code check ran one job for two languages: English, English LM, 262 runes z 72.2 / 18.9 / 33.9; Latin, English LM, 262 runes z 0.6 / 0.8 / −0.4; multilingual LM 21.4 / 4.7 / 8.5. If confirmed, the V-TWOLAYER negatives so far hold essentially for English only; rescans with a multilingual LM (new null) would be a proposal for cycle 38, not part of this plan.
2. **E85, V-TWOLAYER × locally flat streams** (≈ 30–34 h): 183 streams (pixels 21, artefact bytes b5 71, files 91; ≈ 115.6 M symbols), i.e. the 328 streams of earlier cycles minus the 145 LP-image byte streams in mod/rej already scanned in the LP-images set. ± × 55 full pages = 20,130 tests; key restarting on every page, any offset; English LM. Null for z: the V-TWOLAYER grid. Controls: LP1 text (262 runes) enciphered with a real non-stationary stream (in its locally flat window and at its very end); criterion z ≥ 10. Top five candidates get a **key-specific null** (random ciphertexts of page length with the anti-doublet rule; 200 for L ≤ 2·10⁶, else 48), Gumbel p × N and the rank of the same key across the 55 pages. Negative if max z is near or below the Gumbel noise mode or, if the z distribution is shifted, if none of the five has p × N < 0.05 under the key-specific null; anything below 0.05 gets an extra check before any conclusion.
3. **V-TWOLAYER × `560.13` b5** (≈ 45–48 h): key 172.3 M symbols, ± × 55 = 110 tests. Controls as §128 (end of key and offset 12821; p < 10⁻³); null and max-stability check reused from the mod/rej run; candidates as §128. Because the max-stability extrapolation was found slightly anticonservative in the mod/rej run, any candidate with p × N < 0.5 gets an extra check (2·10⁶ nulls on that page).
- Common limits: English LM in the scans (languages per E84); shift modelled as a jump to a uniform value; key skip under the same shift (approximation); no path function (no decoded text).

## Plan §133 (addendum) — extra check of the best `560.13` V-TWOLAYER candidate (written before measuring, 29 Dec 2026)

Scan result (E82, `560.13` mod/rej, 220 tests): controls z 18.7 (end of key) and 34.2 (offset 12821); max z 7.31 (page 44, `rej`, −1, L = 107,677,654) vs. Gumbel noise mode 3.76. Plan §128 procedure (48 nulls at 2·10⁵ + max-stability) gives p 1.14·10⁻³ × 220 = 0.251 (not a signal by the pre-registered rule). The scan's own null (24 × 2·10⁶ per page) gives p × 220 = 0.0105 for the same candidate (computed from existing checkpoints before this addendum). Because the two extrapolations disagree 24× and max-stability was slightly anticonservative in validation, the candidate gets an extra check (E86):
- D1: 200 uniform-key nulls of length 2·10⁶ on page 44 → Gumbel → max-stability to L → p × 220.
- D2 (decisive): 24 nulls of length 2·10⁷ on page 44 → check of the 2·10⁶ → 2·10⁷ extrapolation; p extrapolated from 2·10⁷ (factor 5.4) × 220.
- D3: locate the maximum in the key and decode it with a new V-TWOLAYER path function (validated: same score as the scan; LP1 control at offset 12821 ≥ 80 % runes correct); print the plaintext.
- Decision: REJECTED IN THE TESTED MODEL if D2 p × 220 ≥ 0.05 and the D3 text is unreadable; UNCONFIRMED (further check) if D2 p × 220 < 0.05 and the text is unreadable; POTENTIALLY INTERESTING if the text is readable.
