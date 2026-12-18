"""020 · Maman, j'ai raté l'avion — collecte des données ouvertes.
1) Vues Wikipédia par jour (API officielle Wikimedia), français et anglais.
2) Indice des prix américain CPIAUCSL (FRED, Réserve fédérale de Saint-Louis), pour convertir les dollars de 1990.
Usage : python collecte.py
"""
import json, urllib.request, urllib.parse, pathlib
BRUT = pathlib.Path(__file__).parent / "brut"
BRUT.mkdir(exist_ok=True)
UA = {"User-Agent": "medijr-data-videos/1.0 (projet pedagogique)"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()

PAGES = {"fr": "Maman,_j'ai_raté_l'avion_!", "en": "Home_Alone"}
for lang, titre in PAGES.items():
    t = urllib.parse.quote(titre, safe="")
    url = (f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/all-access/user/{t}/daily/20150701/20261214")
    (BRUT / f"wikipedia_{lang}.json").write_bytes(get(url))
    print("ok", lang)

(BRUT / "CPIAUCSL.csv").write_bytes(get("https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL"))
print("ok CPI")
