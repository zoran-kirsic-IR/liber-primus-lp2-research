#!/usr/bin/env python3
"""
Priprema podataka za CICADA 3301 / Liber Primus istraživanje (cicada_istrazivanje.py).

Preuzima samo potrebne dijelove javnih GitHub repozitorija (sparse checkout, samo čitanje),
na točno onim commitima na kojima su ciklusi 1–21 izvedeni, pa provjerava transkripciju.
Ništa se ne objavljuje i nijedan preuzeti program se ne pokreće.

Pokretanje (iz mape projekta):   python priprema_podataka.py
Opcije:  --bez-cij        preskoči slike/artefakte (≈ 600 MB; trebaju za img, e40–e45, e48–e50)
         --bez-pip        ne instaliraj Python pakete
Ukupno ≈ 1 GB na disku. Treba: git ≥ 2.27, Python ≥ 3.10.
"""
import argparse, hashlib, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PODACI = os.path.join(ROOT, "podaci")

# (mapa, URL, commit, način, putanje)
REPOS = [
    ("ext/krisyotam_cicada3301", "https://github.com/krisyotam/cicada3301", "76d3ee8c762f60025822c8c05edbf31351636469",
     "no-cone", ["/liber-primus/runes-text.txt"]),
    ("ext/scream314_cicada3301", "https://github.com/scream314/cicada3301", "10733feb487bb8beb9966d534727ee5897aa54fc",
     "no-cone", ["/liber_primus.md"]),
    ("ext/relikd_LiberPrayground", "https://github.com/relikd/LiberPrayground", "719380ebee0523ad7f2fbf389c6f960d51bea5a4",
     "cone", ["data", "pages"]),
    ("ext/Dukotah_cicada3301", "https://github.com/Dukotah/cicada3301", "c8745c1961a6bdbf44a740550a987e607f056621",
     "cone", ["corpus/A-primary-artifacts", "liber-primus/data", "liber-primus/analysis/round18/L5-payload"]),
    ("ext3/cij", "https://github.com/cijhho123/cicada3301", "cca4ef7a5c06e62b87a3f6507dfa69ab2c26658a",
     "cone", ["2014/Liber Primus/liber primus images full", "2012/additional media", "2012/MIDI puzzle",
              "2013/additional files", "2013/additional images", "2014/additional images", "2015/images",
              "2016/2016", "2017/additional images", "EXTRA WIKI PAGES/Instar emergence (mp3 and hidden poem)"]),
]
PAKETI = ["numpy", "sympy", "scipy", "pillow"]
OPCIJSKI = ["whirlpool"]          # samo za e25/e28; na Windowsu možda treba C prevoditelj
SHA_TRANSKRIPCIJE = "023312066d"  # početak SHA-256 indeksa runa seg 0–54 (provjerava naredba 'data')


UDHR = ("https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/udhr2.zip",      # za e68 (tekstovi na drugim jezicima)
        "0796c314b09a930c989c6f9d93d226af9af13feccd88496e196c743dd266c7f3")


def udhr():
    import urllib.request
    cilj = os.path.join(PODACI, "udhr", "udhr2.zip")
    if not os.path.exists(cilj):
        os.makedirs(os.path.dirname(cilj), exist_ok=True); urllib.request.urlretrieve(UDHR[0], cilj)
    ok = hashlib.sha256(open(cilj, "rb").read()).hexdigest() == UDHR[1]
    print("✔ udhr2.zip" if ok else "⚠ udhr2.zip ima drugi SHA-256 (izvor promijenjen?) — e68 može dati druge brojke")


def git(*args, cwd=None):
    print("   $ git " + " ".join(args), flush=True)
    subprocess.run(["git", *args], cwd=cwd, check=True)


def pripremi(mapa, url, commit, nacin, putanje):
    cilj = os.path.join(PODACI, mapa)
    if os.path.isdir(os.path.join(cilj, ".git")):
        glava = subprocess.run(["git", "rev-parse", "HEAD"], cwd=cilj, capture_output=True, text=True).stdout.strip()
        if glava == commit:
            print(f"✔ {mapa} već postoji na {commit[:10]}"); return
        print(f"… {mapa} postoji na {glava[:10]}, prebacujem na {commit[:10]}")
    else:
        os.makedirs(os.path.dirname(cilj), exist_ok=True)
        git("clone", "--filter=blob:none", "--no-checkout", "--sparse", url, cilj)
    git("config", "core.longpaths", "true", cwd=cilj)            # Windows: duge putanje
    if nacin == "no-cone":
        git("sparse-checkout", "set", "--no-cone", *putanje, cwd=cilj)
    else:
        git("sparse-checkout", "set", *putanje, cwd=cilj)
    git("checkout", "--quiet", commit, cwd=cilj)
    print(f"✔ {mapa} → {commit[:10]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bez-cij", action="store_true"); ap.add_argument("--bez-pip", action="store_true")
    a = ap.parse_args()
    if shutil.which("git") is None:
        sys.exit("Nema git-a u PATH-u. Instaliraj Git (https://git-scm.com) pa pokreni ponovno.")
    if sys.version_info < (3, 10):
        sys.exit("Treba Python ≥ 3.10.")
    if not a.bez_pip:
        print("1/3 Python paketi"); subprocess.run([sys.executable, "-m", "pip", "install", *PAKETI], check=True)
        for p in OPCIJSKI:
            r = subprocess.run([sys.executable, "-m", "pip", "install", p])
            if r.returncode: print(f"   ⚠ {p} se nije instalirao — e25/e28 neće raditi, ostalo hoće")
    print("2/3 Repozitoriji (sparse, fiksni commiti)")
    for r in REPOS:
        if a.bez_cij and r[0].startswith("ext3"): print("   preskačem ext3/cij (--bez-cij)"); continue
        pripremi(*r)
    udhr()
    print("3/3 Provjera transkripcije")
    tx = os.path.join(PODACI, "ext", "krisyotam_cicada3301", "liber-primus", "runes-text.txt")
    print(f"   runes-text.txt SHA-256 datoteke: {hashlib.sha256(open(tx, 'rb').read()).hexdigest()[:16]}…")
    env = dict(os.environ, PYTHONUTF8="1")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "cicada_istrazivanje.py"), "--ext", os.path.join(PODACI, "ext"), "data"],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    print(r.stdout[-800:]); print(r.stderr[-800:])
    ok = SHA_TRANSKRIPCIJE in r.stdout and "OK" in r.stdout
    print("✔ GOTOVO — podaci su na mjestu i transkripcija je provjerena." if ok else "✘ Provjera transkripcije nije prošla — pogledaj ispis iznad.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
