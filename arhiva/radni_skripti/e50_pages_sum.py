import numpy as np, json
R = json.load(open("e50_pages.json"))
nul = [(L, np.array(v)) for j, L, v in R if j[0] == "null"]; obs = [(j, L, np.array(v)) for j, L, v in R if j[0] == "obs"]
Ls = sorted(set(L for L, _ in nul)); mus = {L: np.mean([v for l, v in nul if l == L], 0) for L in Ls}
X = np.log(Ls); Y = np.array([mus[L] for L in Ls])           # po stranici: pravac u ln L
B = np.polyfit(X, Y, 1)                                       # (2, 55)
mu = lambda L: B[0] * np.log(L) + B[1]; sd = np.std(np.concatenate([v - mu(L) for L, v in nul]))
print(f"nula: {len(nul)} replika, {len(Ls)} duljine; nagib {B[0].mean():.2f}/ln L; skupni sd {sd:.2f}")
Z = sorted(((((v - mu(L)) / sd).max(), int(((v - mu(L)) / sd).argmax()), j[1], j[2], j[3], L) for j, L, v in obs), reverse=True)
allz = np.concatenate([(v - mu(L)) / sd for j, L, v in obs]); print(f"opaženo: {len(obs)} tokova × 55 str. = {allz.size} testova; z sredina {allz.mean():+.2f} sd {allz.std():.2f}; max {allz.max():.2f}; očekivani max ≈ {np.sqrt(2*np.log(allz.size)):.2f}")
for z in Z[:6]: print(f"   z {z[0]:+.2f} str. {z[1]:2d} {z[2][:55]} {z[3]} {z[4]:+d} L={z[5]}")
print("udio z > 4:", np.mean(allz > 4), " (normalno 3e-5)")
json.dump([list(z) for z in Z[:10]], open("e50_pages_top.json", "w"), ensure_ascii=False)
