import numpy as np, json, collections
from lp import segments, runes, LAT
Z = np.load("e43_data.npz"); y, pred, pg, li, ci, mg = Z["y"], Z["pred"], Z["pg"], Z["li"], Z["ci"], Z["margin"]
bad = pred != y
lines = collections.Counter(zip(pg[bad], li[bad]))
shift_lines = {k for k, v in lines.items() if v >= 3}
iso = [i for i in np.nonzero(bad)[0] if (pg[i], li[i]) not in shift_lines]
okmask = np.array([(p, l) not in shift_lines for p, l in zip(pg, li)])
print(f"retci s pomakom segmentacije (≥3 neslaganja): {sorted(shift_lines)}")
print(f"nakon isključenja tih redaka: glifova {okmask.sum()}, slaganje {np.mean(pred[okmask] == y[okmask]):.5f}, izolirana neslaganja {len(iso)}")
for i in iso: print(f"   str. {pg[i]}, redak {li[i]+1}, položaj {ci[i]+1}: transkripcija {LAT[y[i]]} → slika {LAT[pred[i]]} (margina {mg[i]:.0f})")
# dvojke: pozicije (stranica, redak, položaj) gdje je runa jednaka prethodnoj u istom retku
pos = {(int(p), int(l), int(c)): (int(t), int(q)) for p, l, c, t, q in zip(pg, li, ci, y, pred)}
dbl = [(k, v) for k, v in pos.items() if (k[0], k[1], k[2] - 1) in pos and pos[(k[0], k[1], k[2] - 1)][0] == v[0]]
conf = sum(1 for k, v in dbl if v[1] == v[0] and pos[(k[0], k[1], k[2] - 1)][1] == v[0])
print(f"dvojke unutar provjerenih redaka: {len(dbl)}; obje rune potvrđene slikom: {conf}")
