"""Écart au nombre moyen de naissances par jour de l'année, France, 2015-2024 (Insee Focus n° 360, figure 1a).

Lit brut/<date>/IF360.xlsx et écrit resultats.json : les 366 jours, les jours les plus bas et le plus haut,
et les jours fériés de fin et de début d'année.
Usage (depuis le dossier de la vidéo, avec un Python qui a openpyxl) : python donnees/naissances.py
"""
import json
from pathlib import Path

import openpyxl

ici = Path(__file__).resolve().parent
source = sorted(ici.glob("brut/*/IF360.xlsx"))[-1]
ws = openpyxl.load_workbook(source, data_only=True)["Figure 1a"]

MOIS = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
jours, mois_courant = [], None
for ligne in ws.iter_rows(min_row=4, values_only=True):
    m, j, ecart = ligne[0], ligne[1], ligne[2]
    if m in MOIS:
        mois_courant = MOIS.index(m) + 1
    if isinstance(j, (int, float)) and isinstance(ecart, (int, float)) and mois_courant:
        jours.append({"mois": mois_courant, "jour": int(j), "ecart_pct": float(ecart)})

assert len(jours) == 366, f"{len(jours)} jours lus au lieu de 366"
tri = sorted(jours, key=lambda x: x["ecart_pct"])
cle = lambda mo, jo: next(x for x in jours if x["mois"] == mo and x["jour"] == jo)
resultat = {
    "source": "Insee Focus n° 360, « Quel jour naît-on le plus en France ? », 18/09/2025, figure 1a (France, 2015-2024)",
    "fichier": str(source.relative_to(ici)),
    "moyenne_par_jour": 2030,
    "jours": jours,
    "plus_bas": tri[:6],
    "plus_haut": tri[-1],
    "fetes": {"24 déc.": cle(12, 24), "25 déc.": cle(12, 25), "31 déc.": cle(12, 31), "1er janv.": cle(1, 1), "2 janv.": cle(1, 2)},
}
(ici / "resultats.json").write_text(json.dumps(resultat, ensure_ascii=False, indent=1), encoding="utf-8")
print("plus bas :", tri[:6])
print("plus haut :", tri[-1])
print("fêtes :", resultat["fetes"])
