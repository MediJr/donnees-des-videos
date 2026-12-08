# Les données de mes vidéos

Chaque chiffre de mes vidéos de data analyse vient d'une source publique. Ce dépôt la montre : le fichier d'origine tel que je l'ai téléchargé, le petit script qui le lit, et le résultat qui a servi aux graphiques. Rien n'est tapé à la main.

| Dossier | La vidéo | Source |
|---|---|---|
| [`008-traites-droits-humains`](008-traites-droits-humains) | 196 pays, un seul refus | Collection des traités de l'ONU |
| [`010-migrations-internationales`](010-migrations-internationales) | 304 millions de migrants, quelle place ? | ONU (International Migrant Stock 2024) et Insee |
| [`012-jouets-de-noel`](012-jouets-de-noel) | Le pic de décembre | Insee, série 010770904 |
| [`014-naissances-jour-de-l-an`](014-naissances-jour-de-l-an) | Le jour où il naît le moins de bébés | Insee Focus n° 360 |
| [`016-femmes-en-informatique`](016-femmes-en-informatique) | Les femmes en informatique | NCES, Digest 2022, table 325.35 |

## Comment refaire le calcul

Python 3.10 ou plus. Depuis le dossier d'une vidéo :

```
python <script>.py
```

Le script lit `brut/<date>/` (les fichiers d'origine, datés du jour où je les ai lus) et écrit `resultats.json`. La 014 a besoin d'`openpyxl` (`pip install openpyxl`) ; les autres n'utilisent que la bibliothèque standard.

## Sources et licences

Les fichiers de `brut/` appartiennent à leurs producteurs. Je les garde ici pour que chacun puisse vérifier.

- **ONU, Collection des traités** : pages publiques de treaties.un.org.
- **ONU DESA, International Migrant Stock 2024** : licence CC BY 3.0 IGO.
- **Insee** : Licence Ouverte / Etalab 2.0.
- **NCES** (ministère de l'Éducation des États-Unis) : domaine public.

Les scripts sont sous licence MIT.
