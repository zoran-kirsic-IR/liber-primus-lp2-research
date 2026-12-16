import numpy as np
from e32 import hits, G0
from lp import segments, runes
U = np.concatenate([runes(s) for s in segments()[:55]])
rng = np.random.default_rng(7)
for L in (5, 6):
    real = hits(G0, L)[0]
    win = [hits(U[o:o+729].reshape(27, 27), L)[0] for o in range(729, 729*17, 729)]
    shf = [hits(rng.permutation(G0.ravel()).reshape(27, 27), L)[0] for _ in range(20)]
    print(f"L={L}: str. 0–2 = {real}; 16 drugih isječaka LP2 (729 runa) {np.mean(win):.0f} ± {np.std(win):.0f} (max {max(win)}); 20 permutacija {np.mean(shf):.0f} ± {np.std(shf):.0f}; "
          f"rang stvarne među isječcima {int(np.sum(np.array(win) >= real))+1}/17")
