"""Nettoyage et analyse des vues Wikipédia avec pandas : une ligne par année et par langue.
Sortie : propre/vues_par_annee.csv
Usage : python analyse.py
"""
import json, pathlib
import pandas as pd

ICI = pathlib.Path(__file__).parent
(ICI / "propre").mkdir(exist_ok=True)

# 1. Lire les fichiers bruts de l'API Wikimedia
morceaux = []
for f in sorted((ICI / "brut").glob("wikipedia_*.json")):
    jours = pd.DataFrame(json.loads(f.read_text(encoding="utf-8"))["items"])
    jours["langue"] = f.stem.split("_")[1]
    morceaux.append(jours)
df = pd.concat(morceaux, ignore_index=True)

# 2. Nettoyer : vraies dates, garder seulement les années complètes
df["date"] = pd.to_datetime(df["timestamp"].str[:8], format="%Y%m%d")
df["annee"], df["mois"] = df["date"].dt.year, df["date"].dt.month
df = df[df["annee"].between(2016, 2025)]
# Wikipédia français : l'article porte ce titre seulement depuis 2019 (avant, quasi vide) -> on garde 2020-2025
df = df[~((df["langue"] == "fr") & (df["annee"] < 2020))]

# 3. Analyser : vues de l'année, de décembre, de juillet, jour du pic
par_annee = df.groupby(["annee", "langue"]).agg(vues_annee=("views", "sum"))
par_annee["vues_decembre"] = df[df["mois"] == 12].groupby(["annee", "langue"])["views"].sum()
par_annee["vues_juillet"] = df[df["mois"] == 7].groupby(["annee", "langue"])["views"].sum()
par_annee["part_decembre_pct"] = (100 * par_annee["vues_decembre"] / par_annee["vues_annee"]).round(1)
pics = df.sort_values("views").groupby(["annee", "langue"]).tail(1).set_index(["annee", "langue"])
par_annee["jour_du_pic"] = pics["date"].dt.strftime("%Y-%m-%d")
par_annee["vues_du_pic"] = pics["views"]

# 4. Sortie pour Power BI
par_annee.reset_index().sort_values(["langue", "annee"]).to_csv(ICI / "propre" / "vues_par_annee.csv", index=False)
print(par_annee.reset_index().sort_values(["langue", "annee"]).to_string(index=False))
