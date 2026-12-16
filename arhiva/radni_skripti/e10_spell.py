"""E10a: koliko je pravopis digrafskih runa u riješenom tekstu dosljedan?
Broji (unutar riječi) spojene digrafske rune i 'nespojene' parove slova koji su mogli biti digraf."""
import glob, re, collections
from lp import IDX, LAT, ALPHA
FILES = sorted(glob.glob("/home/claude/ext/relikd_LiberPrayground/pages/solved_*.txt"))
DIG = {"TH":2,"EO":12,"NG":21,"OE":22,"AE":25,"IA":27,"EA":28}
PAIRS = {("T","H"):"TH",("E","O"):"EO",("N","G"):"NG",("O","E"):"OE",("A","E"):"AE",("I","A"):"IA",("I","O"):"IA",("E","A"):"EA"}
merged, split, ctx = collections.Counter(), collections.Counter(), collections.defaultdict(list)
for f in FILES:
    t = open(f, encoding="utf-8").read().replace("\n", "")
    for w in re.split('[•⁚"\'⁘⁜\\s,.]', t):
        r = [IDX[c] for c in w if c in IDX]
        L = [LAT[i] for i in r]
        word = "".join(L)
        for i, x in enumerate(r):
            if x in DIG.values(): merged[LAT[x]] += 1; ctx["M"+LAT[x]].append(word)
        for a, b in zip(L, L[1:]):
            if (a, b) in PAIRS: split[a+b] += 1; ctx["S"+a+b].append(word)
print("spojeno (digraf runa):", dict(merged))
print("odvojeno (par slova):  ", dict(split))
for k, v in ctx.items():
    if k[0] == "S": print(k, collections.Counter(v).most_common(12))
for k in ("MNG", "MIA", "MEO", "MOE", "MAE"):
    print(k, collections.Counter(ctx[k]).most_common(15))
