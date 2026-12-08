"""Extrait la série mondiale des tables 1 et 2 du classeur ONU, sans dépendance."""
import json
from pathlib import Path
from string import ascii_uppercase
from xml.etree import ElementTree as ET
from zipfile import ZipFile

DOSSIER = Path(__file__).resolve().parent
SOURCE = DOSSIER / "brut/2026-12-03/undesa_ims2024_destination.xlsx"
NS = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def lire_serie(classeur, feuille, premiere_colonne, unite):
    table = ET.fromstring(classeur.read(f"xl/worksheets/sheet{feuille}.xml"))
    cellules = {
        cellule.attrib["r"]: cellule.findtext("x:v", namespaces=NS)
        for cellule in table.findall(".//x:c", NS)
    }
    libelles = ET.fromstring(classeur.read("xl/sharedStrings.xml"))
    libelle = "".join(libelles[int(cellules["B12"])].itertext())
    if libelle != "World":
        raise ValueError("La ligne 12 doit correspondre au Monde.")
    colonnes = ascii_uppercase[premiere_colonne:premiere_colonne + 8]
    return {
        int(cellules[f"{colonne}11"]): round(float(cellules[f"{colonne}12"]) * unite)
        for colonne in colonnes
    }


def main():
    with ZipFile(SOURCE) as classeur:
        migrants = lire_serie(classeur, 2, 5, 1)
        population = lire_serie(classeur, 3, 4, 1000)
    if migrants.keys() != population.keys():
        raise ValueError("Les deux tables doivent couvrir les mêmes années.")
    serie = [
        {
            "annee": annee,
            "migrants": effectif,
            "population": population[annee],
            "part_pct": round(100 * effectif / population[annee], 4),
        }
        for annee, effectif in sorted(migrants.items())
    ]
    (DOSSIER / "resultats.json").write_text(
        json.dumps(serie, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
