"""E35: 2048-bitni podaci (LP2 str. 49–51; Dukotah payload_resolved.bin, SHA-256 3b9b07d9…).
(a) statistika naspram slučajnih 256-bajtnih uzoraka; (b) kao cijeli broj: paritet, mali faktori, prostost, gcd s Cicadinim RSA modulom;
(c) kao RSA potpis Cicadinim javnim ključem: s^e mod n → PKCS#1 v1.5 struktura?; (d) kao ključ za LP2 (retry-dekoder)."""
import numpy as np, hashlib, base64, re, math, sympy, sys, json
B = open("/home/claude/ext/Dukotah_cicada3301/liber-primus/analysis/round18/L5-payload/payload_resolved.bin", "rb").read()
print(f"duljina {len(B)} B, SHA-256 {hashlib.sha256(B).hexdigest()[:16]}…")
a = np.frombuffer(B, dtype=np.uint8).astype(int)
def st(x):
    c = np.bincount(x, minlength=256); p = c[c > 0] / len(x)
    ent = -(p * np.log2(p)).sum(); ser = np.corrcoef(x[:-1], x[1:])[0, 1]
    bits = np.unpackbits(np.array(x, dtype=np.uint8)); ones = bits.mean()
    return len(np.unique(x)), ent, ser, ones, np.mean(x)
o = st(a); rng = np.random.default_rng(1); R = np.array([st(rng.integers(0, 256, 256)) for _ in range(20000)])
for i, n in enumerate(["različitih vrijednosti", "entropija (bit/bajt)", "serijska korelacija", "udio jedinica (bitovi)", "srednja vrijednost"]):
    p = min(np.mean(R[:, i] <= o[i]), np.mean(R[:, i] >= o[i])) * 2
    print(f"  {n:24s} {o[i]:8.4f}   slučajni 256 B: {R[:, i].mean():.4f} ± {R[:, i].std():.4f}   p(dvostrano) = {min(p,1):.3f}")
# (b)
for name, x in (("big-endian", int.from_bytes(B, "big")), ("little-endian", int.from_bytes(B, "little"))):
    sf = [p for p in sympy.primerange(2, 200000) if x % p == 0]
    print(f"  {name}: bitova {x.bit_length()}, paritet {'paran' if x % 2 == 0 else 'neparan'}, mali faktori < 2·10⁵: {sf[:12]}{'…' if len(sf) > 12 else ''}, vjerojatno prost: {sympy.isprime(x)}")
# Cicadin javni ključ (OpenPGP, tag 6 v4 RSA)
arm = open("/home/claude/ext/Dukotah_cicada3301/corpus/A-primary-artifacts/pgp/keys/cicada-3301-pubkey.keyserver.ubuntu.com.asc").read()
body = "".join(l for l in arm.split("-----BEGIN PGP PUBLIC KEY BLOCK-----")[1].split("-----END")[0].strip().splitlines() if l and ":" not in l and not l.startswith("="))
raw = base64.b64decode(body); i = 0; keys = []
while i < len(raw):
    h = raw[i]; i += 1
    if h & 0x40: tag = h & 0x3f; l = raw[i]; i += 1
    else:
        tag = (h >> 2) & 0xf; lt = h & 3; ln = [1, 2, 4][lt]; l = int.from_bytes(raw[i:i+ln], "big"); i += ln
        if h & 0x40 == 0 and lt == 0: pass
    if h & 0x40 and l >= 192 and l < 224: l = ((l - 192) << 8) + raw[i] + 192; i += 1
    pkt = raw[i:i+l]; i += l
    if tag in (6, 14) and pkt[0] == 4 and pkt[5] in (1, 2, 3):
        j = 6; bl = int.from_bytes(pkt[j:j+2], "big"); n = int.from_bytes(pkt[j+2:j+2+(bl+7)//8], "big"); j += 2 + (bl+7)//8
        bl2 = int.from_bytes(pkt[j:j+2], "big"); e = int.from_bytes(pkt[j+2:j+2+(bl2+7)//8], "big")
        keys.append((tag, n, e))
for tag, n, e in keys:
    x = int.from_bytes(B, "big")
    print(f"  ključ tag {tag}: n {n.bit_length()} bita, e = {e}; gcd(payload, n) = {math.gcd(x, n)}; gcd(payload_LE, n) = {math.gcd(int.from_bytes(B,'little'), n)}")
    for nm, s in (("BE", x), ("LE", int.from_bytes(B, "little"))):
        m = pow(s, e, n); mb = m.to_bytes((n.bit_length() + 7) // 8, "big")
        print(f"    s^e mod n ({nm}): prvih 8 bajtova {mb[:8].hex()} | PKCS#1 v1.5 (00 01 FF…)? {mb[:2] == b'\\x00\\x01' and mb[2] == 0xff}")
np.save("payload_bytes.npy", a)
