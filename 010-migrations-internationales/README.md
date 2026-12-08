# 304 millions de migrants, quelle place ?

**Question.** Combien de personnes vivent dans un autre pays que celui où elles sont nées, et quelle place ont-elles dans le pays où elles vivent ?

## Les sources

- **ONU DESA, International Migrant Stock 2024**, tables 1 et 2 (nombre de migrants et part dans la population, monde, 1990 à 2024). Fichier : `brut/2026-12-03/undesa_ims2024_destination.xlsx`.
  Page : https://www.un.org/development/desa/pd/content/international-migrant-stock
- **Insee Analyses Île-de-France n° 160** (2022), figure 2 : part des immigrés parmi les personnes en emploi, par métier (recensement 2018). Fichier : `brut/2026-12-03/if_ina_160.xlsx`.
  Page : https://www.insee.fr/fr/statistiques/6546101

Lues le 3 décembre 2026.

## Les fichiers

- `migrations.py` lit le classeur de l'ONU, sans aucune bibliothèque à installer, et écrit `resultats.json`.
- `contribution_idf.json` contient les valeurs Insee utilisées, contrôlées une à une dans la colonne E du classeur.

## Ce qu'on y lit

- 1990 : environ 154 millions de migrants internationaux, soit 2,9 % de la population mondiale.
- 2024 : environ 304 millions, soit 3,7 %. Leur nombre a presque doublé, mais leur part a peu bougé.
- En Île-de-France, 22 % des emplois sont occupés par des immigrés. C'est plus de 6 sur 10 chez les aides à domicile, 1 sur 2 chez les cuisiniers et presque 1 sur 2 chez les agents de sécurité.
