# Décisions de conception — DartsLIP

## Direction artistique
**DartsLIP** évoque le glissement sec d’une fléchette dans son lit, plutôt qu’une application d’entreprise. Le signe est une cible de câblage simplifiée, coupée par une fléchette oblique; l’accent rouge sert de repère de score. La composition s’inspire du tableau noir d’un pub anglais et des fiches de marqueur papier: chiffres dominants, petits libellés de contrôle, filets fins, rien de décoratif sans rôle. Impact / Arial Narrow donnent aux titres le caractère condensé des panneaux de score; Avenir Next / Segoe UI privilégient une lecture calme au toucher. Le rouge brique chaud, le noir brun et le blanc cassé évitent le noir électronique et le rouge pur omniprésent. Aucun sous-titre de marque, club ou ville n’est prérempli. Les noms et relais sont locaux et le bouton d’effacement supprime la clé de l’application.

Les cinq palettes sont centralisées dans `pwa/js/app.js`: Club rouge (accent `#F32B36`), Carbone (`#EF4444`), Pub Anglais (`#FFB627`), Néon Arcade (`#22D3EE`), Arène Classique (`#315F48`). Icônes SVG source et génération PNG locale dans `assets/`.

## Architecture et décisions fonctionnelles
- PWA portrait = interface, règles, persistance locale et accès caméra navigateur. Moteur isolé dans `pwa/js/engine.js`; stockage local versionné avec migration initiale dans `pwa/js/storage.js`.
- TV Tizen = affichage passif de points entrants, sans caméra ni moteur de règles. Le tableau TV doit être configuré au même relais/salle que le téléphone; la configuration correspondante n’est pas encore reliée de bout en bout.
- Code salle six caractères uniformes parmi `23456789ABCDEF`; caractère hexadécimal, exclusion explicite de `0` et `1` et donc des ambiguïtés visuelles 0/O et 1/I. QR compact codé en pur JS pour les codes courts.
- Relais choisi: Firebase Realtime Database REST/SSE de l’utilisateur, URL vide par défaut. Il faut créer/configurer son projet gratuit, définir règles adaptées et conserver la base sous HTTPS. Aucun serveur tiers, nom de club, URL d’exemple ou clé n’est fourni. Le flux SSE de ce prototype n’est pas validé contre un vrai projet; auth/configuration, protocole exact, resynchronisation d’état et outbox requièrent intégration réelle. Ne pas exposer une base en écriture publique en production.
- Local-first: historique et élément de file de sortie sont écrits localement avant l’envoi; aucune garantie de livraison en l’état, la reconnexion et le rejeu complet sont à compléter/valider. La version actuelle n’effectue pas de resynchronisation bidirectionnelle éprouvée.
- Détection caméra est volontairement présentée comme expérimentale. Il n’existe pas de détection de board automatisée ni de cadrage/calibration par poignées; le centre et rayon actuels sont des valeurs centrales approximatives, la rotation est manuelle par API. Aucune prédiction ne doit annoncer le score sans vérification.
- Collecte IndexedDB et export ZIP pur JS sont implémentés au niveau utilitaire mais les commandes d’interface de collecte/étiquetage et de téléchargement ne sont pas finalisées. L’utilisateur garde saisie manuelle en repli.
- L’annonce vocale n’est demandée qu’une fois pour le total de volée. Le chemin d’enregistrement interactif ne gère actuellement X01 dans la vue de partie, même si les moteurs de règles unitaires couvrent d’autres variantes: voir limites.

## Contrainte Tizen / livraison
`config.xml` utilise profil TV, version minimale 5.0, une application `com.dartslip.tv2.DartsLIP`, package `com.dartslip.tv2`, et `index.html` existant. L’identifiant est cohérent avec la marque. `internet` n’est pas déclaré en permission: le manifeste widget n’exige que des permissions sensibles selon l’usage; config.xml fourni est volontairement minimal. Le paquet `.wgt` ZIP est non signé; Samsung certificate/DUID et signature locale doivent venir du propriétaire, aucun certificat utilisateur n’est disponible.

Apps2Samsung et Tizen Studio ont des parcours d’import, signature et publication propres à la version du logiciel et au téléviseur. Le `.wgt` fourni est un paquet source non signé, pas une preuve d’installation; une clé Samsung valide et DUID du téléviseur sont obligatoires.

## QR et limites de plateforme
Le générateur compact émet une matrice de type QR version 1-L pour textes ASCII courts; la conformité au standard/scannabilité n’a pas été confirmée par décodeur indépendant et ne doit pas être considérée comme vérifiée. La TV n’inclut pas `BarcodeDetector` (celui-ci appartient au navigateur du téléphone) et le lien QR seul ne fournit ni relais ni association active. Alternative réellement disponible à ce stade: saisie du code. La reconnaissance de QR sur matériel doit être vérifiée séparément.

Les contraintes « test camera real », Firebase, parole Android et install TV ne sont pas satisfaites en sandbox et aucune ne sera prétendue. Le scan CSS/lint n’est pas un test de rendu. Données/images réelles absentes: aucun résultat de précision ou audit de caméra n’est présenté.
