# Plan de validation caméra — DartsLIP

## Limites actuelles, sans prétendre à la précision
Le code livré fait une différence d’image locale après référence, regroupe grossièrement des pixels modifiés et projette des candidats vers une géométrie de cible. Les résultats sont toujours explicitement incertains et une validation humaine est nécessaire. Il n’y a pas encore de détection robuste de fléchettes, d’exclusion de silhouette, de compensation d’ombres, ni de réglage interactif complet des quatre paramètres. Ne pas utiliser pour un score officiel. Aucun jeu d’images ni essai matériel n’a été fabriqué ou simulé.

## Protocole d’acquisition avant entraînement/mesure
- Téléphone fixé, objectif arrière, axe presque perpendiculaire au plan du plateau; documenter les écarts de côté et haut/bas en degrés. Ne pas bouger le support entre référence et volée.
- Distance de départ recommandée pour le protocole: 1,5 à 2,5 m, cadrage incluant bord complet et un peu de mur. Consigner distance et hauteur de caméra, modèle téléphone, résolution, exposition et focale si disponibles.
- Acquérir sous au moins trois régimes d’éclairage (diffus uniforme, éclairage latéral réaliste, faible luminosité), consigner ombres portées et scintillement. Éviter de confondre artifices de développement avec données réelles.
- Minimum visé: 500 photographies de volées réelles, réparties par téléphone, plateau, éclairage, angle, occupation du board et nombre de fléchettes. Ajouter des images successives avec fléchettes déjà présentes, mains/joueurs partiellement dans le champ, fléchettes retirées, reflets et ombres.
- Consentement des personnes visibles; cadrage minimisant les visages; stockage/export locaux chiffrés à l’échelle du téléphone si déployé en club. Séparer séries d’entraînement et de test par session/plateau, jamais image par image aléatoire seulement.

## Annotation
Chaque photographie image complète reçoit une annotation JSON avec identification anonyme de session, géométrie et points d’impact. Exemple de schéma (format attendu, pas un jeu de données):

```json
{"schema":"dartslip.annotation.v1","image":"images/session-001-vollee-001.jpg","board":{"center_px":[640,480],"radius_px":390,"rotation_rad":0.0,"confidence":"verified"},"camera":{"distance_m":2.0,"height_m":1.6,"yaw_deg":2,"pitch_deg":-1,"lighting":"diffus","device":"noter le modèle réel"},"darts":[{"tip_px":[610,250],"sector":20,"ring":"triple","score":60,"confidence":"human_verified"}],"sequence":{"previous_image":"session-001-reference.jpg","dart_count_before":3,"dart_count_after":4},"review":{"annotator":"pseudonyme","verified":true,"notes":"ombres/reflets/mouvement"}}
```

Inclure uniquement les pointes confirmées visuellement; les images ambiguës portent un statut `ambiguous`, pas une vérité forcée. Exporter photographies et `annotations.json` en ZIP sans dépendance distante; les enregistrements proviennent d’IndexedDB quand l’interface de collecte sera finalisée.

## Milestones de précision
1. **M0 instrumentation**: géométrie manuelle mesurée sur 20 secteurs et anneaux; créer les annotations réelles, couvrir les 20 numéros et les bull.
2. **M1 détection d’impact**: mesurer précision/rappel des nouveaux impacts par rapport à annotations de séquence, y compris ombres et fléchettes préexistantes.
3. **M2 géométrie**: comparer classe secteur/anneau et score; publier matrice de confusion, taux d’abstention et intervalles de confiance séparés par appareil/conditions.
4. **M3 robustesse**: joueurs traversant le champ, exposition automatique, mouvements de cible, angle et lumière; l’abstention doit être préférée à une classe erronée.

Seuils de passage à convenir après constitution du test réel; tant qu’ils ne sont pas préenregistrés et mesurés, ne pas annoncer un pourcentage de précision. Maintenir confirmation humaine pour chaque proposition douteuse.
