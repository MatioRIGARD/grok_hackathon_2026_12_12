# Brief orbe (cadrage, 12/12/2026, Mathieu)

## Usage
Objet de bureau qui suit une personne avec une caméra pour surveiller sa santé : posture assise correcte, mouvements, rappel de pause toutes les deux heures.

## Finalité
La « Grokball » est reliée à Grok Bot et sert à le piloter (voix, présence, suivi de la personne). Impose : Wi-Fi fiable, audio de qualité voix, bouton (parler, muet), voyant d'état.

## Fonctions matérielles
- MCU : ESP32 (variante à définir, avec caméra)
- Caméra ; 4 micros répartis à 90° tout autour (façon Google Home ou Echo, sans étude acoustique) ; 1 seul haut-parleur (12/12 11h30)
- Écran rond AMOLED 1,75" QSPI (V2, 12/12 11h53 ; initialement ~1,3") dans la tête sous la caméra : visage de robot animé + affichage d'infos (ajout 12/12 11h29). Positionnement : assistant personnel expressif, pas caméra de surveillance.
- Tête (partie haute avec caméra) motorisée, pivot sur 180°

## Périmètre
- Inclus : électronique (schéma, choix composants, placement crédible des composants sur PCB), mécanique (étude mécanique, CAO).
- Routage PCB : bonus, seulement s'il reste du temps après le placement (décision 12/12 11h27).
- Exclu : logiciel/firmware applicatif (pris en charge par une autre personne).

## Priorités
Hardware léger, simple, rapide à faire.

## Décisions de cadrage (12/12/2026, Mathieu)
- Axes : rotation seule (pan) sur 180°, un seul moteur, pas-à-pas (changé 12/12 11h31, au lieu d'un servo) avec driver silencieux, capteur Hall de position de départ et butées ±90°
- Alimentation : batterie rechargeable par USB-C
- Taille : initialement 12 à 15 cm ; révisée 12/12 11h53 : boule Ø115, H 103,5 (V2)
- Quantité : un seul prototype de démo

## Livrable final (12/12/2026, Mathieu)
Une vidéo très visuelle, crédible et « cool » : couches du PCB (layers), vue 3D du PCB, modèle 3D du produit, assemblage animé (vue éclatée), shaders soignés. Les choix de G1 à G3 doivent produire des fichiers exploitables pour cette vidéo (rendus propres, modèle 3D exportable, PCB avec placement lisible couche par couche).

## Livrables complémentaires
- Schéma de principe des connexions entre composants (synoptique hardware), PNG/SVG + source éditable (ajout 12/12 11h32, spark).

## Partage
Dépôt GitHub privé `MatioRIGARD/mri_grokballs` pour partager avec l'équipe et sauvegarder toutes les ressources (création confiée à forge).

## Points ouverts
- Budget : non fixé (prototype unique, on privilégie simplicité et disponibilité des pièces)
