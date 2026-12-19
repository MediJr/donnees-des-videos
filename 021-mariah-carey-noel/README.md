# 021 · Mariah Carey : la chanson qui revient chaque Noël

**La question** : *All I Want for Christmas Is You* est sortie en 1994. Comment peut-elle redevenir n°1 chaque mois de décembre ?

## Sources

- **Vues Wikipédia par jour** : API officielle Wikimedia (*pageviews per-article*, utilisateurs humains). Article « All I Want for Christmas Is You » en anglais et en français, du 1er juillet 2015 au 14 décembre 2026. Fichiers d'origine : `brut/wikipedia_en.json`, `brut/wikipedia_fr.json`.
  https://wikimedia.org/api/rest_v1/
- **Classement** (cité dans la vidéo, pas recalculé ici) : NPR, 11 décembre 2025 (top 10 du Hot 100 pour la première fois en 2017, n°1 pour la première fois en décembre 2019, puis à chaque Noël) ; Billboard, décembre 2026 (plus de 20 semaines n°1 au total).

## Refaire le calcul

Python 3.10 ou plus, avec `pandas` (`pip install pandas`).

```
python collecte.py        # télécharge les vues Wikipédia dans brut/
python analyse.py         # une ligne par année et par langue -> propre/vues_par_annee.csv
python vues_par_mois.py   # vues par mois (le graphique « montagne de décembre ») -> propre/vues_par_mois.csv
```

`analyse_python_seul.py` fait le même calcul que `analyse.py` sans pandas, pour vérifier.

## Le tableau de bord Power BI

Le dossier `powerbi/` est un projet Power BI (format PBIP). Pour l'ouvrir :

1. ouvrir `powerbi/MariahCareyNoel.pbip` dans Power BI Desktop ;
2. dans *Transformer les données > Modifier les paramètres*, mettre dans `DataFolder` le chemin de votre dossier `propre` ;
3. cliquer sur *Actualiser*.

## Résultats

| | Valeur |
|---|---|
| Décembre 2024 contre juillet 2024 (Wikipédia anglais) | 422 258 vues contre 12 026 : **35 fois plus** |
| Part des vues de l'année tombant en décembre (Wikipédia anglais, 2016-2025) | **de 48 % à 69 %** |
| Jour le plus consulté (anglais) | **le 25 décembre**, 9 années sur 10 (2019 : le 17 décembre) |
| Jour le plus consulté (français) | **le 24 décembre**, 9 années sur 10 (2017 : le 6 janvier) |

## Licences

- Données Wikimedia : CC0.
- Scripts : licence MIT (voir `LICENSE` à la racine).
