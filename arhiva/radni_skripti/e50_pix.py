import numpy as np, json
from e50_streams import pix_streams, filt
res = {}
for n in range(75):
    for nm, k in pix_streams(n).items():
        if len(k) < 1500: res.setdefault(nm, []).append((n, len(k), None, None)); continue
        xu, xd = filt(k); res.setdefault(nm, []).append((n, len(k), xu, xd))
json.dump(res, open("e50_pix.json", "w"))
print(f"{'preslikavanje':14s} {'min unigram':>11s} {'medijan':>8s} {'min Δ':>7s}  prolazi (<45 i <60)")
for nm, v in res.items():
    u = [x[2] for x in v if x[2] is not None]; d = [x[3] for x in v if x[3] is not None]
    ok = sum(1 for x in v if x[2] is not None and x[2] < 45 and x[3] < 60)
    print(f"{nm:14s} {min(u):11.1f} {np.median(u):8.1f} {min(d):7.1f}  {ok}/75  (prekratko: {sum(1 for x in v if x[2] is None)})")
