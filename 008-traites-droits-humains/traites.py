"""Combien de pays ont ratifié les grands traités des droits humains de l'ONU, et à quel rythme ?

Source : Collection des traités des Nations unies, chapitre IV (droits de l'homme), pages « état » :
https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=<n>&chapter=4&clang=_en
Pages enregistrées telles quelles dans donnees\\brut\\<date>\\<n>.html

Pour chaque pays : la 2e colonne du tableau des participants (ratification, adhésion « a »
ou succession « d »). Un pays qui a seulement signé n'est pas partie.

Usage : python traites.py brut\\2026-12-03  ->  resultats.json + affichage
"""
import collections, html, json, re, sys
from datetime import datetime
from pathlib import Path

TRAITES = {
    "IV-11": "Droits de l'enfant (1989)",
    "IV-8": "Femmes, CEDAW (1979)",
    "IV-3": "Droits économiques et sociaux (1966)",
    "IV-4": "Droits civils et politiques (1966)",
    "IV-13": "Travailleurs migrants (1990)",
}


def participants(page: str):
    """Renvoie {pays: (date de signature ou None, date de ratification ou None)} pour le 1er tableau."""
    res = {}
    for ligne in re.findall(r"<tr[^>]*>(.*?)</tr>", page, flags=re.S | re.I):
        cases = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).strip()
                 for c in re.findall(r"<td[^>]*>(.*?)</td>", ligne, flags=re.S | re.I)]
        if len(cases) < 2 or not re.match(r"^[A-Z]", cases[0]):
            continue
        pays = re.sub(r"(\s*\d+\s*,?)+$", "", cases[0]).strip()   # retire les renvois de notes « 5 , 6 »
        dates = []
        for c in cases[1:3]:
            m = re.match(r"(\d{1,2} \w{3} \d{4})", c)
            dates.append(datetime.strptime(m.group(1), "%d %b %Y").date() if m else None)
        if not any(dates) or pays in res:      # seules les premières lignes (tableau des participants) comptent
            continue
        res[pays] = (dates[0], dates[1] if len(dates) > 1 else None)
    return res


def main(dossier: Path):
    sortie = {}
    for code, nom in TRAITES.items():
        p = participants((dossier / f"{code}.html").read_text(encoding="utf-8", errors="ignore"))
        parties = {k: v[1] for k, v in p.items() if v[1]}
        signataires = sorted(k for k, v in p.items() if not v[1])
        annees = collections.Counter(d.year for d in parties.values())
        cumul, courbe = 0, []
        for a in range(min(annees), 2027):
            cumul += annees.get(a, 0)
            courbe.append([a, cumul])
        sortie[code] = {"nom": nom, "parties": len(parties), "signe_sans_ratifier": signataires,
                        "premier": min(parties, key=parties.get), "premier_date": str(min(parties.values())),
                        "rdc": str(parties.get("Democratic Republic of the Congo")), "courbe": courbe}
        print(f"{code:6} {nom:40} parties {len(parties):3}  signé sans ratifier : {', '.join(signataires) or '—'}")
    (dossier.parent.parent / "resultats.json").write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    return sortie


if __name__ == "__main__":
    main(Path(sys.argv[1]))
