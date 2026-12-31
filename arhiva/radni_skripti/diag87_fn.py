def _e87_diag(job):
    """(instrument, jezik, n, c, sjemenka) → [v, 24 nule]: UDHR tekst šifriran ključem 560.13 (c = 0 slučajni pomak, c = 1 kraj ključa), sken prozora ±3000 oko
    posađenog mjesta (≤ max cijelog ključa → konzervativno), 24 nule na istom šifratu (slučajni ključ L0: 2·10⁶ KEYSKIP/V-BACK, 2·10⁵ V-SILENT, kao u skenovima)."""
    ins, lang, n, c, seed, D = job; rng = np.random.default_rng(seed); T = _udhr_texts(); sg = -1; W = 3000
    fam = lambda x: x.split("_")[0]
    def kp(o, m):                                             # komad ključa od o; iza kraja ključa slučajna dopuna (troši se samo nakon zadnje ispisane rune → provjera o + used ≤ L)
        x = np.asarray(K[o:o + m], np.int64); return np.concatenate([x, np.random.default_rng(seed + 2).integers(0, A, m - len(x))]) if len(x) < m else x
    if ins == "V-SILENT":
        key = ("LM62o", fam(lang))
        if key not in _E51: _E51[key] = _lm62_from(np.concatenate([_e68_runes(T[k], space=True) for k in T if fam(k) != fam(lang)]), 4)   # leave-one-out (E72)
        LM = _E51[key]; K = _e63_key("m36", 1); P0 = _e68_runes(T[lang], space=True); A = 36; L0 = 200000
        def enc(o):
            Pt = P0[o0:o0 + 2 * n]; Cc, idx, jj = _e62_enc(Pt, kp(o, 6 * n)); assert len(Cc) >= n; return Cc[:n], int(jj[n - 1]) + 1
        sc = lambda Cc, k: _e62_scan(Cc, k, LM, G=E62_G)[0]
    else:
        if "E" not in _E51: _E51["E"] = _e51_lm(4)
        LM = _E51["E"]; K = _e58_key(_e58_path(), "mod"); P0 = _e68_runes(T[lang]); A = 29; L0 = 2000000
        if ins == "KEYSKIP":
            enc = lambda o: _e70_enc(P0[o0:o0 + n], kp(o, 3 * n), sg, np.random.default_rng(seed + 1))
            sc = lambda Cc, k: _e51_scan(Cc, k, sg, LM)[0]
        else:
            enc = lambda o: _e71_back(P0[o0:o0 + n], kp(o, 3 * n), sg, rng=np.random.default_rng(seed + 1))
            sc = lambda Cc, k: _e65_scan(Cc, k, sg, LM, "back")[0]
    o0 = int(rng.integers(0, len(P0) - 3 * n)); L = len(K)
    if c == 0:
        o = int(rng.integers(10 ** 6, L - 10 ** 6)); Cc, used = enc(o)
    else:                                                     # kontrola na samom kraju ključa: najveći pomak za koji tekst stane u ključ
        o = L - 6 * n
        while o + 1 + enc(o + 1)[1] <= L: o += 1
        o -= D; Cc, used = enc(o)
    assert o + used <= L; a0 = max(0, o - W); v = sc(Cc, np.asarray(K[a0:min(L, o + used + W)], np.uint8))
    nl = [sc(Cc, np.random.default_rng(seed * 100 + t).integers(0, A, L0, dtype=np.uint8)) for t in range(24)]
    return job, np.array([v, o, L - o - used] + nl, float)
