"""Vues Wikipédia par mois (pour la « montagne de décembre » de la vidéo), avec pandas.
Même source et même nettoyage que analyse.py (années complètes 2016-2025).
Sortie : propre/vues_par_mois.csv
Usage : python vues_par_mois.py
"""
import json, pathlib
import pandas as pd

ICI = pathlib.Path(__file__).parent
morceaux = []
for f in sorted((ICI / "brut").glob("wikipedia_*.json")):
    jours = pd.DataFrame(json.loads(f.read_text(encoding="utf-8"))["items"])
    jours["langue"] = f.stem.split("_")[1]
    morceaux.append(jours)
df = pd.concat(morceaux, ignore_index=True)
df["date"] = pd.to_datetime(df["timestamp"].str[:8], format="%Y%m%d")
df = df[df["date"].dt.year.between(2016, 2025)]
df["mois"] = df["date"].dt.strftime("%Y-%m")
par_mois = df.groupby(["langue", "mois"], as_index=False)["views"].sum().rename(columns={"views": "vues"})
par_mois.to_csv(ICI / "propre" / "vues_par_mois.csv", index=False)
print(par_mois.groupby("langue")["vues"].describe())
