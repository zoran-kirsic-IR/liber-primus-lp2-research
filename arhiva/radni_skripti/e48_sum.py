import json, numpy as np
from collections import defaultdict
import e27_all as E
from e48_scan import scan
from lp import segments
R = json.load(open("e48_results.json")); N = json.load(open("c13_null.json"))
pn = np.array([r[0] for r in N]); ln = np.array([r[1] for r in N])
print(f"null (slučajni ključevi, n={len(N)}): prosti {pn.mean():.3f}±{pn.std():.3f}, LM {ln.mean():.3f}±{ln.std():.3f}")
p = np.array([r[0] for r in R]); l = np.array([r[1] for r in R])
zp = (p - pn.mean()) / pn.std(); zl = (l - ln.mean()) / ln.std()
print(f"E48 beam: {len(R)} dekodiranja; max prosti {p.max():.3f} (z={zp.max():.2f}), max LM {l.max():.3f} (z={zl.max():.2f}); ispravan ključ ≈ 0,44 / −4,7")
for i in np.argsort(-zl)[:4]: print("  top LM:", R[i])
for i in np.argsort(-zp)[:4]: print("  top prosti:", R[i])
# empirijski max-z očekivan za n testova
rng = np.random.default_rng(0); print("očekivani max z (normalno) za n =", len(R), ":", np.round(np.mean([rng.standard_normal(len(R)).max() for _ in range(200)]), 2))
S = json.load(open("e48_scan.json"))
for model in ("G", "S"):
    m = np.array([r[-1] for r in S if r[0] == model]); print(f"sken {model}: {len(m)} testova, margina max {m.max():+.1f}, medijan {np.median(m):+.1f} (pozitivna kontrola ≈ +290)")
P = [r for r in S if r[0] == "P"]; G = defaultdict(list)
for r in P: G[(r[1], r[4])].append(r[5])
# null za stranice: slučajni tok iste duljine kao PGP (28k) i GIF; MP3: zamjenjivost (4 konfiguracije)
best = []
for (name, page), v in G.items():
    v = np.array(v); best.append((v.max() - np.median(v), name, page))
best.sort(reverse=True); print("sken P (svaka stranica neovisno, bilo koji pomak): najveći višak nad medijanom konfiguracija istog toka/stranice:")
for b in best[:5]: print(f"   {b[0]:+6.1f}  {b[1][:40]}  stranica {b[2]}")
