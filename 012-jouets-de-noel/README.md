# 012 · Le pic de décembre

**La question** : est-ce que les magasins de jouets vendent vraiment beaucoup plus en décembre ?

## Source

Insee, indice de chiffre d'affaires du commerce de détail de jeux et jouets en magasin spécialisé (NAF 47.65Z), série brute, identifiant 010770904, téléchargée le 3 décembre 2026 :
https://www.insee.fr/fr/statistiques/serie/010770904

Le fichier SDMX est gardé dans `brut/2026-12-03/insee_010770904.xml` (les deux autres fichiers sont des séries voisines, gardées pour comparaison).

## Refaire le calcul

```
python jouets.py
```

## Résultats (`resultats.json`)

- Décembre est le mois le plus haut **chaque année** de 1999 à 2025.
- En 2025, décembre pèse **22,2 %** du chiffre d'affaires de l'année (somme des indices mensuels), soit **4,1 fois** février, le mois le plus bas.
