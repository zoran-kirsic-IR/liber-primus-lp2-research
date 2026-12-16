import numpy as np, json, sys
from e50_local import local_min
from e50_streams import M
class A_: img = None; full = False
S = M._e48_streams(A_()); out = {}
for nm, b in S.items():
    if nm.startswith("LP slika"):
        for mp in ("mod", "rej", "b5"): out[f"[E48] {nm} {mp}"] = local_min(M._e48_map(b, mp))
json.dump(out, open("e50_local2.json", "w"))
ok = {k: v for k, v in out.items() if v and v[0] < 45 and v[1] < 60}; print(f"LP JPEG bajtovi: {len(out)} tokova, lokalno ravnih {len(ok)}")
