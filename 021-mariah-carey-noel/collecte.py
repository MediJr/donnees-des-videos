"""021 · Mariah Carey — collecte des données ouvertes.
Vues Wikipédia par jour (API officielle Wikimedia) de la chanson, en anglais et en français.
Usage : python collecte.py
"""
import urllib.request, urllib.parse, pathlib
BRUT = pathlib.Path(__file__).parent / "brut"; BRUT.mkdir(exist_ok=True)
UA = {"User-Agent": "medijr-data-videos/1.0 (projet pedagogique)"}
PAGES = {"en": "All_I_Want_for_Christmas_Is_You", "fr": "All_I_Want_for_Christmas_Is_You"}
for lang, titre in PAGES.items():
    url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
           f"{lang}.wikipedia/all-access/user/{urllib.parse.quote(titre, safe='')}/daily/20150701/20261214")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        (BRUT / f"wikipedia_{lang}.json").write_bytes(r.read())
    print("ok", lang)
