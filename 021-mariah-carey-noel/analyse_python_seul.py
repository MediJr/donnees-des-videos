"""Nettoyage et analyse des vues Wikipédia : une ligne par année.
Sortie : propre/vues_par_annee.csv (année, langue, vues de l'année, vues de décembre, part de décembre, jour du pic).
Usage : python analyse.py
"""
import json, csv, collections, pathlib
ICI = pathlib.Path(__file__).parent
(ICI / "propre").mkdir(exist_ok=True)
lignes = []
for f in sorted((ICI / "brut").glob("wikipedia_*.json")):
    langue = f.stem.split("_")[1]
    jours = json.loads(f.read_text(encoding="utf-8"))["items"]
    an, dec, juil, pic = collections.Counter(), collections.Counter(), collections.Counter(), {}
    for j in jours:
        y, m, v = int(j["timestamp"][:4]), int(j["timestamp"][4:6]), j["views"]
        an[y] += v
        if m == 12: dec[y] += v
        if m == 7: juil[y] += v
        if y not in pic or v > pic[y][1]: pic[y] = (j["timestamp"][:8], v)
    for y in sorted(an):
        if y in (2015, 2026):  # années incomplètes (début juillet 2015, fin au 14 déc. 2026) : écartées
            continue
        lignes.append([y, langue, an[y], dec[y], round(100 * dec[y] / an[y], 1), juil[y], pic[y][0], pic[y][1]])
with open(ICI / "propre" / "vues_par_annee.csv", "w", newline="", encoding="utf-8") as s:
    w = csv.writer(s)
    w.writerow(["annee", "langue", "vues_annee", "vues_decembre", "part_decembre_pct", "vues_juillet", "jour_du_pic", "vues_du_pic"])
    w.writerows(lignes)
print(len(lignes), "lignes ->", ICI / "propre" / "vues_par_annee.csv")
