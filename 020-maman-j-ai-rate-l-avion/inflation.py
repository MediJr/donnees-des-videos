"""Convertir les recettes de 1990 en dollars de 2024 avec l'indice des prix américain (FRED, CPIAUCSL).
Usage : python inflation.py
"""
import pathlib
import pandas as pd

ICI = pathlib.Path(__file__).parent
cpi = pd.read_csv(ICI / "brut" / "CPIAUCSL.csv", parse_dates=["observation_date"]).dropna()
moyenne = cpi.groupby(cpi["observation_date"].dt.year)["CPIAUCSL"].mean()
coef = moyenne[2024] / moyenne[1990]          # 2024 : dernière année complète (un mois manque en 2025)

film = pd.DataFrame({"poste": ["recettes mondiales", "budget"],
                     "dollars_1990": [476_684_675, 18_000_000]})   # Box Office Mojo
film["dollars_2024"] = (film["dollars_1990"] * coef).round(-5)
film.to_csv(ICI / "propre" / "recettes_en_dollars_2024.csv", index=False)
print(f"coefficient 1990 -> 2024 : x{coef:.2f}")
print(film.to_string(index=False))
