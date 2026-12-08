"""Ventes des magasins de jeux et jouets en France, mois par mois (Insee, série brute 010770904).

Lit le fichier SDMX archivé dans brut/<date>/ et écrit resultats.json :
- la série mensuelle complète ;
- pour chaque année complète : décembre, le mois le plus bas, le rapport décembre / mois le plus bas,
  et la part de décembre dans le chiffre d'affaires de l'année (somme des indices mensuels).

Usage (depuis le dossier de la vidéo) : python donnees/jouets.py
"""
import json
import xml.etree.ElementTree as ET
from pathlib import Path

ici = Path(__file__).resolve().parent
source = sorted(ici.glob("brut/*/insee_010770904.xml"))[-1]
serie = ET.parse(source).getroot().iter()
mois = {}
for el in serie:
    if el.tag.endswith("Obs") and el.get("OBS_VALUE"):
        mois[el.get("TIME_PERIOD")] = float(el.get("OBS_VALUE"))

NOMS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
annees = []
for an in sorted({p[:4] for p in mois}):
    valeurs = [mois.get(f"{an}-{m:02d}") for m in range(1, 13)]
    if None in valeurs:
        continue
    bas = min(range(12), key=lambda i: valeurs[i])
    annees.append({
        "annee": int(an),
        "decembre": valeurs[11],
        "mois_bas": NOMS[bas],
        "valeur_bas": valeurs[bas],
        "rapport_dec_bas": round(valeurs[11] / valeurs[bas], 2),
        "part_decembre_pct": round(valeurs[11] / sum(valeurs) * 100, 1),
    })

resultat = {
    "source": "Insee, indice de chiffre d'affaires, commerce de détail de jeux et jouets en magasin spécialisé (47.65Z), série brute, idbank 010770904",
    "fichier": str(source.relative_to(ici)),
    "mensuel": [{"periode": p, "indice": v} for p, v in sorted(mois.items())],
    "annees": annees,
}
(ici / "resultats.json").write_text(json.dumps(resultat, ensure_ascii=False, indent=1), encoding="utf-8")
for a in annees[-8:]:
    print(a)
