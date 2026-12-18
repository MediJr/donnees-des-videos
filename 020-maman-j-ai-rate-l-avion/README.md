# 020 · Maman, j'ai raté l'avion : pourquoi on le revoit chaque Noël ?

**La question** : un film de 1990 que tout le monde a déjà vu. Pourquoi revient-il chaque Noël, et pourquoi les chaînes le repassent-elles encore ?

## Sources

- **Vues Wikipédia par jour** : API officielle Wikimedia (*pageviews per-article*, utilisateurs humains). Articles « Home Alone » (anglais) et « Maman, j'ai raté l'avion ! » (français), du 1er juillet 2015 au 14 décembre 2026. Fichiers d'origine : `brut/wikipedia_en.json`, `brut/wikipedia_fr.json`.
  https://wikimedia.org/api/rest_v1/
- **Inflation** : indice des prix à la consommation américain CPIAUCSL (FRED, Réserve fédérale de Saint-Louis). Fichier d'origine : `brut/CPIAUCSL.csv`.
  https://fred.stlouisfed.org/series/CPIAUCSL
- **Recettes et budget** : Box Office Mojo, fiche du film (recettes mondiales 476,7 M$, budget 18 M$).
  https://www.boxofficemojo.com/title/tt0099785/
- **Audience télé du 16 décembre 2025** (cité dans la vidéo, pas recalculé ici) : Médiamétrie, reprise par Toutelatele et Puremédias. TF1 : 2,25 millions ; M6 (finale d'*Incroyable Talent*) : 3,04 millions.

## Refaire le calcul

Python 3.10 ou plus, avec `pandas` (`pip install pandas`).

```
python collecte.py      # télécharge les vues Wikipédia et l'indice des prix dans brut/
python analyse.py       # une ligne par année et par langue -> propre/vues_par_annee.csv
python inflation.py     # dollars de 1990 -> dollars de 2024 -> propre/recettes_en_dollars_2024.csv
```

`analyse_python_seul.py` fait le même calcul que `analyse.py` sans pandas, pour vérifier.

## Le tableau de bord Power BI

Le dossier `powerbi/` est un projet Power BI (format PBIP). Pour l'ouvrir :

1. ouvrir `powerbi/MamanJaiRateLAvion.pbip` dans Power BI Desktop ;
2. dans *Transformer les données > Modifier les paramètres*, mettre dans `DataFolder` le chemin de votre dossier `propre` ;
3. cliquer sur *Actualiser*.

## Résultats

| | Valeur |
|---|---|
| Recettes mondiales en 1990 | 476,7 millions de dollars |
| Les mêmes, en dollars de 2024 (× 2,40) | **1,14 milliard de dollars** |
| Part des vues de l'année tombant en décembre (Wikipédia anglais, 2016-2025) | **de 36 % à 50 %** |
| Jour le plus consulté de l'année | **le 25 décembre, chaque année de 2016 à 2025** |
| Exemple 2023 | 2,86 millions de vues dans l'année, dont 1,42 million en décembre (50 %) |

Le Wikipédia français n'est utilisé qu'à partir de 2020 : l'article ne porte son titre actuel que depuis 2019.

## Licences

- Données Wikimedia : CC0. FRED : données publiques du gouvernement américain.
- Scripts : licence MIT (voir `LICENSE` à la racine).
