"""Part des femmes parmi les diplômés de licence (bachelor's) en informatique aux États-Unis, 1964-65 à 2020-21.

Source : NCES, Digest of Education Statistics 2022, table 325.35
https://nces.ed.gov/programs/digest/d22/tables/dt22_325.35.asp

Usage : outils\\.venv\\Scripts\\python.exe donnees\\diplomes.py
Écrit donnees\\brut\\dt22_325.35.html (page d'origine, environ 100 Ko) et donnees\\resultats.json.
"""
import html, json, re, urllib.request
from pathlib import Path

URL = "https://nces.ed.gov/programs/digest/d22/tables/dt22_325.35.asp"
ICI = Path(__file__).parent
BRUT = ICI / "brut" / "dt22_325.35.html"


def lire():
    if not BRUT.exists():
        BRUT.parent.mkdir(exist_ok=True)
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data-video research script)"})
        BRUT.write_bytes(urllib.request.urlopen(req, timeout=60).read())
    return BRUT.read_text(encoding="utf-8", errors="replace")


def nombre(x):
    x = re.sub(r"<[^>]+>", "", html.unescape(x)).replace(",", "").replace("\xa0", "").strip()
    return float(x) if re.fullmatch(r"-?\d+(\.\d+)?", x) else None


def main():
    page = lire()
    serie = []
    for ligne in re.findall(r"<tr[^>]*>(.*?)</tr>", page, flags=re.S):
        cases = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", ligne, flags=re.S)
        if not cases:
            continue
        annee = re.sub(r"<[^>]+>", "", html.unescape(cases[0])).strip()
        m = re.match(r"^(\d{4})-(\d{2})", annee)
        if not m:
            continue
        # Les premières colonnes de la table sont celles du bachelor's : total, % de variation, hommes, femmes, % femmes.
        v = [nombre(c) for c in cases[1:6]]
        if v[0] is None or v[3] is None:
            continue
        an = int(m.group(1)) + 1                    # 1984-85 -> 1985 (année de remise des diplômes)
        if serie and an <= serie[-1]["annee"]:
            break                                   # fin du bloc bachelor's (la table enchaîne master's, doctorat)
        serie.append({"annee_universitaire": annee[:7], "annee": an, "total": int(v[0]), "femmes": int(v[3]),
                      "part_femmes": round(v[3] / v[0] * 100, 1)})
    pic = max(serie, key=lambda x: x["part_femmes"])
    res = {
        "source": "NCES, Digest of Education Statistics 2022, table 325.35 (bachelor's degrees, computer and information sciences)",
        "url": URL,
        "serie": serie,
        "premiere": serie[0], "pic": pic, "derniere": serie[-1],
    }
    (ICI / "resultats.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(serie)} années ; début {serie[0]} ; pic {pic} ; fin {serie[-1]}")


if __name__ == "__main__":
    main()
