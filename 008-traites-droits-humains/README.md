# 008 · 196 pays, un seul refus

**La question** : combien de pays ont ratifié les grands traités des droits humains de l'ONU, et à quel rythme ?

## Source

Collection des traités des Nations unies, chapitre IV (droits de l'homme), pages « état » de chaque traité, lues le 3 décembre 2026 :
https://treaties.un.org/Pages/Treaties.aspx?id=4&subid=A&clang=_en

Les cinq pages sont gardées telles quelles dans `brut/2026-12-03/` (IV-3, IV-4, IV-8, IV-11, IV-13).

## Refaire le calcul

```
python traites.py brut/2026-12-03
```

Pour chaque pays, le script lit la colonne « ratification, adhésion (a), succession (d) ». Un pays qui a seulement signé n'est pas compté comme partie.

## Résultats (`resultats.json`)

| Traité | Pays parties |
|---|---|
| Droits de l'enfant (1989) | 196 (signé sans ratifier : les États-Unis) |
| Femmes, CEDAW (1979) | 189 |
| Droits civils et politiques (1966) | 175 |
| Droits économiques, sociaux et culturels (1966) | 174 |
| Travailleurs migrants (1990) | 60 (la RDC n'en fait pas partie) |

Droits de l'enfant : 63 pays fin 1990, 184 fin 1995, 196 depuis 2015.
