# 016 · Les femmes en informatique : la courbe qui a fait demi-tour

**La question** : la part des femmes parmi les diplômés en informatique a-t-elle toujours été basse ?

## Source

NCES (National Center for Education Statistics, ministère de l'Éducation des États-Unis), *Digest of Education Statistics 2022*, table 325.35 : diplômes de licence (*bachelor's degrees*) en informatique, par sexe, de 1964-65 à 2020-21.
https://nces.ed.gov/programs/digest/d22/tables/dt22_325.35.asp

La page d'origine est gardée dans `brut/dt22_325.35.html`.

## Refaire le calcul

```
python diplomes.py
```

Le script relit la page gardée (il ne la télécharge que si elle manque).

## Résultats (`resultats.json`)

| Année | Diplômés | Dont femmes | Part des femmes |
|---|---|---|---|
| 1965 | 87 | 4 | 4,6 % |
| 1984 (**sommet**) | 32 439 | 12 023 | **37,1 %** |
| 2021 | 104 874 | 22 953 | 21,9 % |
