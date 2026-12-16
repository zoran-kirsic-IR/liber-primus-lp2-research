# Ciklus 27: javno stanje (9.–16. 12. 2026.) i definicije konstrukcija (Dukotah/cicada3301)

Izvor: javne GitHub stranice pročitane 16. 12. 2026. (samo čitanje, tuđi kod nije pokretan). X, Reddit, cicadasolvers.com i uranometria.pages.dev nisu bili dostupni iz sesije.

## Novo od 9. 12.
- **Dukotah/cicada3301** (≈ 70 commitova 9.–15. 12.):
  - C9 obitelji ključeva na početcima sekcija pod V-NULL i V-BACK: 22/22 negativno, snaga 1,00 (PR #42, 13. 12.);
  - C11 pod V-DELETE i V-SILENT: 22/22 negativno, snaga ≥ 0,85 (issue #29);
  - Round 49: PHP `mt_rand` svih 2³², 84/99 knjiga kao tekući ključ na svakom pomaku — 0 pogodaka;
  - mak777uh „lanes”: V-DELETE / V-SILENT protiv LP2 negativno uz snagu, V-TWOLAYER kao granica, periodički ključevi ≤ 200 isključeni;
  - „per-page keystream reset” (isti ključ od pomaka 0 na svakoj stranici) isključen za obitelj „ladder” i model-free (p 0,155; snaga mjerena samo za ladder) — naš model S (bilo koji pomak po stranici) to ne dira;
  - C18: 28 preregistriranih ortogonalnih statistika, 0/28 izdvaja LP2 od prihvaćenog modela (osim dvojki i T7);
  - C22: T7 se ne poravnava ni s jednim tipom granice (0/8);
  - issue #51: preslikavanje c → 24 − 2c (lag-6 pravilo, naš §82) = fiksna točka H + 28-ciklus (neparna permutacija) → ne može biti šesta potencija neke permutacije; Dukotah potvrdio;
  - runa 9877: zadržan ᛞ (D) — naša transkripcija također ima D;
  - novi izazovi C19–C27 (metodološki).
- **gahitchi/cicada_3301** (15.–16. 12.): T410 lag-6 manjak ≠ afino pravilo (različiti parovi), T412–T415 snaga nula, „s5 mirror weak hint”; bez dešifriranja.
- **FlareZ123/liber-primus**: zadnje 30. 11.; Reddit tvrdnja „5 novih stranica” (7. 10.) bez preslikavanja šifrat → tekst, nepotvrđena.
- Stariji, dosad neevidentirani: Leo-Y-Zhang/LiberPrimusAnalysis (rujan–listopad; „lančana šifra” c_i = c_{i−1} + s_i kao objašnjenje dvojki), pnotisdev/cicada3301 (listopad; „phase 57”, lag-6 z +5,3). Nijedan ne tvrdi dešifriranje.

## Definicije konstrukcija (Dukotah: `challenges/c11_alt_constructions.py`, `challenges/c9_rejection_loops.py`, `liber-primus/analysis/campaign18_skip/skipdecode.py`)
- **KEYSKIP** (naš collision-retry): c = (p + K[j]) mod 29; ako c = c_prev, s vjerojatnošću supp preskoči K[j] i pokušaj ponovno; supp ≈ 0,807–0,813.
- **strict(P, K, mod)**: dok (p + K[j]) mod M = prethodni → j += 1 (uvijek, vjerojatnost 1).
- **V-DELETE**: A = strict(P, K, 29); svaka runa A obrisana neovisno s δ = 0,187 (s pripadnim p i K).
- **V-SILENT**: K uniforman na 0..35; A = strict(P36, K, 36) (otvoreni tekst s razmakom kao simbolom 29); ispisuju se samo c < 29; tihi simboli 29..35 troše ključ i vrijede kao „prethodni” za strict pravilo. Nema parametra osim M = 36. Dekoder mora pratiti nevidljive simbole mod 36 (referentni beam 0/40; Carcey 80/80 sa „hidden-step” beamom).
- **V-TWOLAYER**: A = strict(P, K, 29), zatim pomak s (početno uniforman) koji s vjerojatnošću 0,186 po runi skoči na novu vrijednost; C = A + s; pri L = 240 neidentificirano (C13).
- **V-NULL**: na koliziju s vjerojatnošću supp ispiše se nula (uniformna ≠ prethodnoj, bez ključa), ključ napreduje po ispisanoj runi.
- **V-BACK**: na koliziju s vjerojatnošću supp pokazivač ključa se vraća (j −= 1).
- Svi daju isti zakon na ispisanim runama: neovisni prirasti, 0 s vjerojatnošću p0, inače uniformno na 28 vrijednosti (M1 RESULTS).
