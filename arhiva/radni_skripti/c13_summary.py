import json, numpy as np, collections, os
from scipy.stats import norm
nl = json.load(open("c13_null.json")); P = np.array([r[0] for r in nl]); L = np.array([r[1] for r in nl])
print(f"NULL (300 slučajnih ključeva, retry-dekoder): prime {P.mean():.4f}±{P.std():.4f} (max {P.max():.3f}); LM {L.mean():.3f}±{L.std():.3f} (max {L.max():.3f})")
def summ(stage, keyf):
    if not os.path.exists(f"c13_{stage}.json"): return
    R = json.load(open(f"c13_{stage}.json")); G = collections.defaultdict(list)
    for r in R: G[keyf(r)].append(r)
    print(f"== {stage}: {len(R)} konf.")
    for k, rs in sorted(G.items()):
        bp = max(rs); bl = max(rs, key=lambda r: r[1])
        print(f"   {k:16s} n={len(rs):5d} max prime {bp[0]:.3f} (z={(bp[0]-P.mean())/P.std():+.2f}) | max LM {bl[1]:.3f} (z={(bl[1]-L.mean())/L.std():+.2f})")
    bp = max(R); bl = max(R, key=lambda r: r[1])
    print(f"   Bonferroni: prime p≈{min(1,len(R)*norm.sf((bp[0]-P.mean())/P.std())):.2f}, LM p≈{min(1,len(R)*norm.sf((bl[1]-L.mean())/L.std())):.2f}; najbolji LM {bl[2:]}")
summ("e27", lambda r: r[3]); summ("e28", lambda r: r[2] + ("/" + r[5] if r[2] == "hash" else "")); summ("r25", lambda r: r[5])
summ("r24", lambda r: r[3]); summ("r21", lambda r: r[3])
