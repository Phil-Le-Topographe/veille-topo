# veille-topo

Le site lit `veille.json`, produit par `scraper.py` à partir de `feeds.opml`. L’attribut `category` détermine l’axe. Les sources HTML et les API de versions ont une règle dans `configuration_scraping.json`, indexée par le nom exact du XML à produire. Les anciens XML non référencés ne sont plus lus. Le fichier `sites.json` répertorie les pages demandées pour l’audit. Voir [le bilan](AUDIT.md).

Pour consulter la dernière collecte en local, lancer `python -m http.server 8000 --bind 127.0.0.1` puis ouvrir [Veille Topo](http://127.0.0.1:8000/). Les étoiles dépendent de l’origine du site et de l’URL d’article. Une prévisualisation locale possède son propre stockage.

Pour renouveler les données avec Python 3.10 ou plus récent, installer les dépendances avec `python -m pip install -r requirements.txt`, puis lancer `python scraper.py`. Le script respecte les délais de robots.txt, qui peuvent atteindre plusieurs minutes. Il n’effectue aucune publication. La tâche GitHub Actions existante automatise séparément la collecte et l’enregistrement sur le dépôt.

Les tests de collecte se lancent avec `python -m unittest discover -s tests -v`. Les tests d’interface utilisent Playwright et Edge via `node tests/interface.cjs`. Ils simulent le presse-papiers et bloquent les requêtes externes.
