# Veille Topo · Contrôle local du 24 décembre 2026

## Bilan local

Sur 47 sources configurées, 38 répondent avec du contenu exploitable ou un flux valide. Parmi elles, 37 fournissent 977 articles distincts, dont 974 datés. Les trois dates absentes concernent IGN Kiosque. Les 20 entrées du Collège de France ne contiennent aucun résultat retenu en IA.

| État | Nombre | Sources |
|---|---:|---|
| Opérationnelles | 38 | 31 flux RSS ou Atom, 5 pages HTML et 2 API de versions GitHub |
| À corriger | 3 | Topcon et Expertises Territoires demandent une rubrique éditoriale fiable. Le flux RSS.app de l’Observatoire national DT DICT renvoie HTTP 402. |
| Indisponibles pour cette collecte | 6 | INRAP et GPS World renvoient HTTP 403. IPGP dépasse le délai. Theia présente un problème de certificat. Les règles d’accès d’InfoTerre et Copernicus n’ont pas pu être lues. |

Les 977 URL ont été contrôlées syntaxiquement. Sur 37 sources avec articles, 34 ont un lien témoin qui répond en HTTP 200, après redirection éventuelle. Le contrôle automatique de Calaméo et Geospatial World est resté limité par les règles d’accès ou les délais. Le lien témoin DRONELIFE reste à contrôler. Les réponses HTTP du flux lui-même figurent séparément.

Les huit ajouts sont International Association of Geodesy, EAASI, GEODES du CNES, Mappemonde, Géodésie IGN, AirOps UAS, Planetary Research et GeoConnexion.

Les tests locaux couvrent le chargement, le passage de l’aperçu au fil complet, les neuf axes dans l’ordre prévu, les filtres, la recherche, le thème, les évaluations et les deux formats de copie. Edge a été vérifié en 1 366 × 850, 980 × 700, 768 × 1 024, 390 × 844, 320 × 568 et 844 × 390. Le test intercepte les écritures au presse-papiers dans un profil temporaire. Aucune note personnelle n’a été lue ou modifiée.

## Inventaire de départ

44 entrées, 42 URL distinctes. Les lignes 27 et 28 répétaient respectivement les lignes 25 et 26 (Theia Land et IGN Kiosque). Les deux répétitions ont été retirées. Les 14 chemins relatifs sont contrôlés sur la copie locale initiale, sans requête vers GitHub Pages. Les anciens XML du générateur portent la date de collecte sur chaque fiche. Aucune de ces dates n’est retenue. Les liens dénombrés sont distincts et de forme HTTP(S).

| Entrée et axe retenu | URL initiale | Accès et contenu avant correction |
|---|---|---|
|EU Agency for the Space Programme · gnss|https://www.euspa.europa.eu/rss.xml|200 · rss20 · 10 liens, 10 datés|
|InfoTerre · geodesie|https://infoterre.brgm.fr/flux-rss|robots.txt HTTP 200 non exploitable|
|Agisoft PhotoScan · materiel|https://www.agisoft.com/forum/index.php?type=rss;action=.xml|200 · rss092 · 5 liens, 5 datés|
|Institut de Physique du Globe de Paris · geodesie|https://www.ipgp.fr/feed/|Délai de connexion dépassé|
|Copernicus · gnss|https://www.copernicus.eu/en/rss.xml|robots.txt HTTP 200 non exploitable|
|Theia · dd|https://www.theia-land.fr/feed/|Certificat TLS non vérifié|
|Release notes from WebODM · drone|https://github.com/OpenDroneMap/WebODM/releases.atom|robots.txt interdit|
|DRONELIFE · drone|https://dronelife.com/feed/|200 · rss20 · 10 liens, 10 datés|
|Release notes from CloudCompare · materiel|https://github.com/CloudCompare/CloudCompare/releases.atom|robots.txt interdit|
|LiDAR News · drone|https://lidarnews.com/feed/|200 · rss20 · 10 liens, 10 datés|
|Geospatial World · gnss|https://www.geospatialworld.net/feed/|301 → 200 vers https://geospatialworld.net/feed/ · rss20 · 10 liens, 10 datés|
|News - GIM International · geodesie|https://www.gim-international.com/content/rss/news|301 → 200 vers https://www.gim-international.com/rss/news.xml · rss20 · 100 liens, 100 datés|
|GPS World · gnss|https://www.gpsworld.com/feed/|HTTP 403|
|arcOrama · carto|https://www.arcorama.fr/feeds/posts/default|200 · atom10 · 25 liens, 25 datés|
|QGIS.org blog · carto|https://blog.qgis.org/feed/|HTTP 404|
|Epos-France · geodesie|https://www.epos-france.fr/feed/|200 · rss20 · 6 liens, 6 datés|
|Cerema - Actualité · institution|https://www.cerema.fr/rss/news/feed|301 → 200 vers https://www.cerema.fr/fr/rss/news/feed · rss20 · 10 liens, 10 datés|
|ESA France · gnss|https://www.esa.int/rss/France.xml|301 → 301 → 200 vers https://www.esa.int/fr/rss/france.rss · rss20 · 15 liens, 15 datés|
|EASA Press Releases · drone|https://www.easa.europa.eu/newsroom-and-events/press-releases/feed.xml|301 → 200 vers https://www.easa.europa.eu/en/newsroom-and-events/press-releases/feed.xml · rss20 · 50 liens, 50 datés|
|NASA · gnss|https://www.nasa.gov/news-release/feed/|200 · rss20 · 10 liens, 10 datés|
|Collège de France - Google Actualités · ia|https://news.google.com/rss/search?q=Coll%C3%A8ge+de+France&hl=fr&gl=FR&ceid=FR:fr|robots.txt interdit|
|Ministère de la Transition écologique · dd|https://www.ecologie.gouv.fr/rss-actualites.xml|200 · rss20 · 10 liens, 10 datés|
|Flux RSS des actualités IGN · institution|https://www.ign.fr/actualites/rss.xml|200 · rss20 · 131 liens, 131 datés|
|CNIG - Actualités · institution|https://cnig.gouv.fr/spip.php?page=backend&id_rubrique=1|200 · rss20 · 10 liens, 10 datés|
|Theia Land · dd|theia_land.xml|RSS local · 5 liens, 0 datés · extraction à reprendre|
|IGN Kiosque · geodesie|ign_kiosque.xml|RSS local · 1 liens, 0 datés · extraction à reprendre|
|Afigeo · carto|afigeo.xml|RSS local · 5 liens, 0 datés · extraction à reprendre|
|Leica Geosystems · materiel|leica_geosystems.xml|RSS local · diagnostic ou titre générique, rejeté|
|Trimble Geospatial · materiel|trimble_geospatial.xml|RSS local · diagnostic ou titre générique, rejeté|
|Topcon Positioning · materiel|topcon_positioning.xml|RSS local · diagnostic ou titre générique, rejeté|
|Réseau Orphéon · gnss|reseau_orpheon.xml|Absent · ancienne page HTTP 404|
|Réseau Teria · gnss|reseau_teria.xml|Absent · fichier réseau_teria.xml · diagnostic ou titre générique, rejeté|
|EUSPA Pressroom · gnss|euspa_pressroom.xml|RSS local · 1 liens, 0 datés · extraction à reprendre|
|Expertises Territoires · institution|expertises_territoires.xml|RSS local · diagnostic ou titre générique, rejeté|
|PréventionBTP · institution|preventionbtp.xml|Absent · fichier préventionbtp.xml · diagnostic ou titre générique, rejeté|
|INRAP · archeo|inrap.xml|Absent · page et flux HTTP 403|
|Ordre des Géomètres-Experts · institution|ordre_des_géomètres-experts.xml|RSS local · 5 liens, 0 datés · extraction à reprendre|
|Techniques de l'Ingénieur · materiel|techniques_de_l_ingénieur.xml|RSS local · diagnostic ou titre générique, rejeté|
|Helicomicro · drone|https://www.helicomicro.com/feed/|200 · rss20 · 48 liens, 48 datés|
|Observatoire national DT DICT · materiel|https://rss.app/feeds/Qp0A1WnjbPQ8YJJk.xml|HTTP 402|
|OpenStreetMap · carto|https://rss.app/feeds/qB2eV3tDU38oKAGT.xml|HTTP 402|
|INRAP · archeo|https://www.inrap.fr/rss.xml|HTTP 403|

## Catalogue révisé

Les doublons de contenu Theia, INRAP et EUSPA ont été regroupés en privilégiant le flux officiel. Huit sources nouvelles ont été intégrées. Les notes existantes restent associées aux URL d’origine. Un article dont l’éditeur change le lien ne récupère pas automatiquement l’ancienne note.

Le contrôle de forme porte sur chaque lien retenu. La dernière colonne indique un essai HTTP sur un lien témoin par source lorsque disponible. Un HTTP 200 ne garantit ni l’accès au texte complet ni l’absence d’un écran de consentement. Les redirections figurent dans les résultats. Les liens non testés ou soumis à des restrictions ne sont pas déclarés valides par défaut.

| Source | Axe | Origine interrogée | État, articles et dates | Lien témoin |
|---|---|---|---|---|
|EU Agency for the Space Programme|gnss|https://www.euspa.europa.eu/rss.xml|rss20 · 10 liens, 10 datés|[Article](https://www.euspa.europa.eu/opportunities/procurement-grants/procurements/euspaop0626-provision-technical-and-business-support) · 200|
|InfoTerre|geodesie|https://infoterre.brgm.fr/flux-rss|robots.txt HTTP 200 non exploitable|—|
|Agisoft PhotoScan|materiel|https://www.agisoft.com/forum/index.php?type=rss;action=.xml|rss092 · 5 liens, 5 datés|[Article](https://www.agisoft.com/forum/index.php?topic=17603.msg75372#msg75372) · 200|
|Institut de Physique du Globe de Paris|geodesie|https://www.ipgp.fr/feed/|Délai de connexion dépassé|—|
|Copernicus|gnss|https://www.copernicus.eu/en/rss.xml|robots.txt HTTP 200 non exploitable|—|
|Theia|dd|https://www.theia-land.fr/feed/|Certificat TLS non vérifié|—|
|Release notes from WebODM|drone|https://api.github.com/repos/WebODM/WebODM/releases|API GitHub · 30 liens, 30 datés|[Article](https://github.com/WebODM/WebODM/releases/tag/v4.1.2) · 200|
|DRONELIFE|drone|https://dronelife.com/feed/|rss20 · 10 liens, 10 datés|[Article](https://dronelife.com/2026/12/24/faa-part-108-bvlos-white-house-review/) · non testé|
|Release notes from CloudCompare|materiel|https://api.github.com/repos/CloudCompare/CloudCompare/releases|API GitHub · 30 liens, 30 datés|[Article](https://github.com/CloudCompare/CloudCompare/releases/tag/v2.14.0) · 200|
|LiDAR News|drone|https://lidarnews.com/feed/|rss20 · 10 liens, 10 datés|[Article](https://lidarnews.com/global-canopy-atlas-airborne-lidar-surveys/) · 200|
|Geospatial World|gnss|https://www.geospatialworld.net/feed/|rss20 · 10 liens, 10 datés|[Article](https://geospatialworld.net/videos/the-most-observed-planet-is-our-earth-from-space/) · Délai robots trop long pour cette session|
|News - GIM International|geodesie|https://www.gim-international.com/content/rss/news|rss20 · 100 liens, 100 datés|[Article](https://www.gim-international.com/news/lidar-drones-help-to-protect-aboriginal-heritage-in-the-blue-mountains) · 200|
|GPS World|gnss|https://www.gpsworld.com/feed/|HTTP 403|—|
|arcOrama|carto|https://www.arcorama.fr/feeds/posts/default|atom10 · 25 liens, 25 datés|[Article](https://www.arcorama.fr/2026/12/mise-jour-darcgis-experience-builder.html) · 200|
|QGIS.org blog|carto|https://blog.qgis.org/index.xml|rss20 · 213 liens, 213 datés · un doublon de lien écarté|[Article](https://blog.qgis.org/2026/11/04/where-is-qgis-4.4.0/) · 200|
|Epos-France|geodesie|https://www.epos-france.fr/feed/|rss20 · 6 liens, 6 datés|[Article](https://www.epos-france.fr/blog/2026/12/02/la-lettre-dinformation-epos-france-n7-est-parue/) · 200|
|Cerema - Actualité|institution|https://www.cerema.fr/rss/news/feed|rss20 · 10 liens, 10 datés|[Article](https://www.cerema.fr/fr/actualites/gestion-milieux-aquatiques-prevention-inondations-fiches-0) · 200|
|ESA France|gnss|https://www.esa.int/rss/France.xml|rss20 · 15 liens, 15 datés|[Article](https://www.esa.int/fr/articles/esa-member-states-make-historic-decision-for-europe-s-future-in-space-exploration) · 200|
|EASA Press Releases|drone|https://www.easa.europa.eu/newsroom-and-events/press-releases/feed.xml|rss20 · 50 liens, 50 datés|[Article](https://www.easa.europa.eu/newsroom-and-events/press-releases/easa-publishes-new-european-plan-aviation-safety-strengthening-link-between-strategy-risks-and) · 301 → 200|
|NASA|gnss|https://www.nasa.gov/news-release/feed/|rss20 · 10 liens, 10 datés|[Article](https://science.nasa.gov/missions/hubble/nasas-hubble-telescope-spots-host-star-stripping-planets-atmosphere/) · 200|
|Collège de France|ia|https://www.college-de-france.fr/fr/news.xml|rss20 · 0 liens, 0 datés · 20 entrées examinées, filtre IA sur titre et extrait|—|
|Ministère de la Transition écologique|dd|https://www.ecologie.gouv.fr/rss-actualites.xml|rss20 · 10 liens, 10 datés|[Article](https://www.ecologie.gouv.fr/actualites/tarbes-conseil-national-montagne-prepare-lavenir-massifs) · 200|
|Flux RSS des actualités IGN|institution|https://www.ign.fr/actualites/rss.xml|rss20 · 131 liens, 131 datés|[Article](https://www.ign.fr/mag/ronds-points-piscines-et-bars-tabacs-la-pop-geographie-de-jean-laurent-cassely) · 200|
|CNIG - Actualités|institution|https://cnig.gouv.fr/spip.php?page=backend&id_rubrique=1|rss20 · 10 liens, 10 datés|[Article](https://cnig.gouv.fr/appel-a-commentaires-standard-plantation-de-haies-a30311.html#pk_campaign=flux-RSS) · 200|
|IGN Kiosque|geodesie|https://www.ign.fr/institut/kiosque|HTML · 3 liens, 0 datés|[Article](https://www.calameo.com/read/00118858230f720ca7379) · robots.txt HTTP 403 non exploitable|
|Afigeo|carto|https://www.afigeo.asso.fr/feed/|rss20 · 12 liens, 12 datés|[Article](https://www.afigeo.asso.fr/retour-la-5%e1%b5%89-rencontre-regionale-de-la-donnee-du-grand-est-du-3-dec-2026/) · 200|
|Leica Geosystems|materiel|https://leica-geosystems.com/fr-fr/about-us/news-room/news-overview|HTML · 10 liens, 10 datés|[Article](https://leica-geosystems.com/fr-fr/about-us/news-room/news-overview/2026/07/hyundai-construction-equipment-leica-geosystems-hd130a-dozers-3d-machine-control) · 200|
|Trimble Geospatial|materiel|https://geospatial.trimble.com/blog/geospatial/en-US|HTML · 4 liens, 4 datés|[Article](https://geospatial.trimble.com/blog/geospatial/en-US/article/the-evolution-of-trimble-connect) · 200|
|Topcon Positioning|materiel|https://www.topconpositioning.com/solutions/infrastructure/surveying?product=&_page=1|Page sans rubrique d’actualités identifiée|—|
|Réseau Orphéon|gnss|https://reseau-orpheon.fr/feed/|rss20 · 10 liens, 10 datés|[Article](https://reseau-orpheon.fr/liberty-10/) · 200|
|Réseau Teria|gnss|https://www.reseau-teria.com/feed/|rss20 · 10 liens, 10 datés|[Article](https://www.reseau-teria.com/lengagement-de-teria-dans-la-protection-des-animaux-marins-et-des-mammiferes/) · 200|
|Expertises Territoires|institution|https://www.expertises-territoires.fr/|Page sans rubrique d’actualités identifiée|—|
|PréventionBTP|institution|https://www.preventionbtp.fr/actualites|HTML · 11 liens, 11 datés · une date future écartée|[Article](https://www.preventionbtp.fr/actualites/risques/chutes-de-plain-pied-comprendre-leurs-causes-pour-mieux-les-prevenir_Wa6LKJYFyRRTtLW3xVUxc8) · 200|
|Ordre des Géomètres-Experts|institution|https://www.geometre-expert.fr/feed/|rss20 · 10 liens, 10 datés|[Article](https://www.geometre-expert.fr/actualite/la-francophonie-terre-de-cooperation-pour-les-geometres-experts/) · 200|
|Techniques de l'Ingénieur|materiel|https://www.techniques-ingenieur.fr/actualite/|HTML · 3 liens, 3 datés|[Article](https://www.techniques-ingenieur.fr/actualite/articles/france-2050-le-successeur-de-france-2030-est-en-preparation-167395/) · 200|
|Helicomicro|drone|https://www.helicomicro.com/feed/|rss20 · 48 liens, 48 datés|[Article](https://www.helicomicro.com/2026/11/30/test-dji-romo-p2/) · 200|
|Observatoire national DT DICT|materiel|https://rss.app/feeds/Qp0A1WnjbPQ8YJJk.xml|HTTP 402|—|
|OpenStreetMap|carto|https://www.openstreetmap.fr/feed/|rss20 · 10 liens, 10 datés|[Article](https://www.openstreetmap.fr/du-cote-des-groupes-locaux-cartographie-des-chemins-pietons-a-nantes-pour-les-deficients-visuels/) · 200|
|INRAP|archeo|https://www.inrap.fr/rss.xml|HTTP 403|—|
|International Association of Geodesy|geodesie|https://geodesy.science/feed/|rss20 · 10 liens, 10 datés|[Article](https://geodesy.science/2026/iag-member-free-journal-access/) · 200|
|EAASI|drone|https://www.eaasi.eu/blog-feed.xml|rss20 · 20 liens, 20 datés|[Article](https://www.eaasi.eu/post/eaasi-european-lidar-atlas) · 200|
|GEODES – CNES|gnss|https://geodes.cnes.fr/feed/|rss20 · 9 liens, 9 datés|[Article](https://geodes.cnes.fr/earth-intelligence-de-la-donnee-copernicus-a-la-decision-operationnelle/) · 200|
|Mappemonde|carto|https://journals.openedition.org/mappemonde/backend?format=rssnumeros|rss10 · 10 liens, 10 datés|[Article](https://journals.openedition.org/mappemonde/12247) · 200|
|Géodésie IGN|geodesie|https://geodesie.ign.fr/actualites/rss.xml|rss20 · 34 liens, 34 datés|[Article](https://geodesie.ign.fr/actualites/premiere-mesure-de-la-pesanteur-au-sommet-du-mont-blanc) · 200|
|AirOps UAS|drone|https://www.airops-uas.fr/blog-feed.xml|rss20 · 20 liens, 20 datés|[Article](https://www.airops-uas.fr/post/collision-drone-vs-h%C3%A9licopt%C3%A8re-les-compl%C3%A9ments-du-rapport-du-bea-focalis%C3%A9s-sur-le-drone) · 200|
|Planetary Research|gnss|https://planetary-research.org/gateway/plugin/WebFeedGatewayPlugin/atom|atom10 · 8 liens, 8 datés|[Article](https://planetary-research.org/article/view/382) · 200|
|GeoConnexion|gnss|https://www.geoconnexion.com/news/feed.rss|rss20 · 50 liens, 50 datés|[Article](https://www.geoconnexion.com/news/christmas-break) · 200|

## Les 30 pages demandées

Les sites de l’audit restent distincts des sources activées. La présence d’une page n’implique pas que sa collecte est autorisée ou qu’un flux spécialisé est disponible.

| Page | Axe | Accès | Décision |
|---|---|---|---|
|https://www.theia-land.fr/actualites/|dd|Certificat TLS non vérifié|Flux Theia existant, certificat à vérifier|
|https://www.ign.fr/institut/kiosque|geodesie|200|Sélection de publications Calaméo, dates absentes|
|https://www.afigeo.asso.fr/actualites/|carto|200|RSS officiel|
|https://leica-geosystems.com/fr-fr/about-us/news-room/news-overview|materiel|200|Actualités HTML et dates dans la liste|
|https://geospatial.trimble.com/blog/geospatial/en-US|materiel|200|Blog HTML et métadonnées de publication|
|https://www.topconpositioning.com/solutions/infrastructure/surveying?product=&_page=1|materiel|200|Catalogue de produits, chercher une rubrique presse|
|https://reseau-orpheon.fr/News/|gnss|200|Ancienne URL en 404, RSS officiel trouvé sur /News/|
|https://www.reseau-teria.com/|gnss|200|RSS officiel, classement chronologique côté site|
|https://www.euspa.europa.eu/pressroom|gnss|200|Flux EUSPA existant, couverture générale|
|https://www.expertises-territoires.fr/|institution|200|Page de communautés, pas de sélection éditoriale fiable|
|https://www.preventionbtp.fr/actualites|institution|200|Articles HTML et dates françaises|
|https://www.inrap.fr/actualites/recherche|archeo|HTTP 403|RSS officiel|
|https://www.geometre-expert.fr/actus-infos/|institution|200|Deux RSS vides, actualités datées de la page|
|https://www.techniques-ingenieur.fr/actualite/|materiel|200|Accès refusé, conserver le RSS en erreur|
|https://www.epos-france.fr/actualites/categories/lettres/|geodesie|200|RSS général existant, flux Lettres testé sans ajout en double|
|https://www.hexadrone.fr/|drone|200|Pas de flux annoncé, /feed/ interdit par robots.txt|
|https://www.youtube.com/user/IGNcommunication|institution|302 → 303 → 200 vers https://www.youtube.com/user/IGNcommunication?cbrd=1&ucbcb=1|Atom annoncé, collecte interdite par robots.txt|
|https://cnig.gouv.fr/info-cnig-la-lettre-d-information-du-cnig-a25957.html#H_La-lettre-d-information-du-CNIG|institution|200|RSS CNIG existant, lettre spécifique à isoler|
|https://geodesy.science/news/|geodesie|200|RSS officiel|
|https://earthobservatory.nasa.gov/|gnss|robots.txt HTTP 200 non exploitable|Ancienne adresse non exploitable. Nouvelle page science.nasa.gov accessible, flux général uniquement. Le flux NASA existant reste distinct|
|https://www.esa.int/|gnss|200|ESA France déjà suivie, couverture partielle|
|https://eu-space.europa.eu/|gnss|200|Page accessible, aucun flux spécialisé confirmé|
|https://www.ipgp.fr/|geodesie|Délai de connexion dépassé|Flux existant, connexion expirée|
|https://www.eaasi.eu/|drone|200|RSS officiel|
|https://geodes.cnes.fr/actualites/|gnss|200|RSS officiel|
|https://journals.openedition.org/mappemonde/|carto|200|RSS des numéros|
|https://geodesie.ign.fr/actualites|geodesie|200|RSS dédié aux actualités géodésiques|
|https://www.airops-uas.fr/|drone|200|RSS officiel|
|https://planetary-research.org/|gnss|200|Atom officiel|
|https://www.geoconnexion.com/|gnss|200|RSS News|

## Lecture du bilan

- Le flux officiel [Collège de France](https://www.college-de-france.fr/fr/news.xml) remplace la recherche Google généraliste. Seuls les titres et extraits citant des termes liés à l’IA sont retenus. Cette sélection peut manquer des articles spécialisés.
- Les deux flux Atom GitHub sont interdits au robot. Les API publiques des versions de WebODM et CloudCompare fournissent les liens et dates de publication. Les pages de produits et de communautés ne sont pas assimilées à des articles.
- Un refus ou une erreur de lecture de robots.txt suspend la collecte. Un problème de certificat ou de connexion est un constat depuis ce poste. Les règles et réponses peuvent différer sur le serveur de collecte.
- Le bouton Actualiser relit le dernier fichier de collecte. La tâche existante reste quotidienne à 03 h UTC. Un échec conserve les derniers articles valides et leur horodatage distinct.
