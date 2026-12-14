# DartsLIP — tableau de fléchettes

Projet bilingue techniquement? Non: interface et documentation sont en français. `pwa/` est la télécommande Android Chrome; `tv/` affiche le score. Version commune: **1.0.0**. Aucun service ou nom de club n’est configuré par défaut.

## Installation — ordre définitif
1. Obtenir le DUID du Samsung UE75RU7025 et créer/importer le certificat Samsung (certificat d’auteur et distributeur) dans Tizen Studio / Certificate Manager. Le test d’installation locale sur TV exige ce certificat Samsung et DUID avant tout paquet signé. En mode debug, le DUID est tout de même requis; pas d’approbation Samsung Store demandée.
2. Installer Git et GitHub Desktop; créer un dépôt pour le projet et publier les fichiers.
3. Créer un projet GitHub Pages HTTPS pour le dossier PWA (voir flux A). Le HTTPS est nécessaire à caméra et Service Worker.
4. (Optionnel pour la synchronisation) Créer votre propre projet Firebase Realtime Database, configurer une URL HTTPS et des règles d’accès adaptées; aucun projet partagé n’est fourni.
5. Installer Tizen Studio ou Apps2Samsung selon le processus Samsung disponible, importer le certificat déjà créé, puis empaqueter/signature en debug (flux B).
6. Sur téléphone, ouvrir la page PWA servie en HTTPS dans Android Chrome et ajouter à l’écran d’accueil si souhaité. Autoriser explicitement la caméra.

## Flux A — GitHub Desktop → GitHub Pages (téléphone)
1. Dans GitHub Desktop, ajouter/choisir la racine du projet, committer, publier vers un dépôt privé/public selon le besoin.
2. Pages: publier la branche choisie, dossier `/(root)`; ouvrir `pwa/index.html` sous l’URL du dépôt (`…/pwa/`). Vérifier la portée des chemins relatifs sous Pages.
3. Réglages → relais: saisir l’URL de votre Firebase Realtime Database. Le champ est vide initialement; protéger le relais avec les règles Firebase de votre choix. Cette version n’intègre pas encore l’authentification Firebase personnalisée et le protocole SSE/REST doit être validé sur le projet réel.
4. Ajouter des joueurs, choisir un format. Autoriser caméra si disponible; sinon conserver la saisie manuelle. Le code QR compact ne remplace pas la configuration du relais.

## Flux B — Apps2Samsung (TV)
1. Importer `tv/` dans votre outil/package manager compatible Samsung TV et sélectionner le profil TV/Tizen 5.0.
2. L’identifiant d’application widget est `com.dartslip.tv2.DartsLIP`, package `com.dartslip.tv2`; vérifier la cohérence avec la version installée du Certificate Manager.
3. Construire le paquet `.wgt`, le signer avec le certificat auteur/distributeur qui contient le DUID de ce téléviseur, puis installer en mode développeur/debug selon le flux Apps2Samsung/Tizen Studio disponible. L’absence d’approbation de distribution Samsung Store ne dispense pas du certificat de développement.
4. Le contenu de TV est exclusivement affichage: aucune caméra ni logique de partie. Pour une démo réelle, l’URL de relais doit être configurée dans `tv/tv.js` puis la même salle et le même protocole doivent être utilisés par le téléphone. Le jumelage TV/phone n’est pas entièrement intégré dans cette livraison.

Le ZIP `tv/dartslip-tv-1.0.0-unsigned.wgt` est non signé, prêt à être importé/inspecté; signer avec votre certificat. Il n’a pas été installé sur une TV réelle.

## Tests et vérifications locales
À la racine du dépôt:

```sh
node tests/run.js
node tests/check.js
python3 -c "import xml.etree.ElementTree as E; E.parse('tv/config.xml'); print('XML OK')"
```

Les vérifications ne constituent pas un test de caméra, de réseau ou de matériel. Détails et lacunes dans `DECISIONS.md` et `docs/PLAN-CAMERA.md`.
