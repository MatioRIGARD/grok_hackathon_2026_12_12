# Brief orbe (cadrage, 12/12/2026, Mathieu)

## Usage
Objet de bureau qui suit une personne avec une caméra pour surveiller sa santé : posture assise correcte, mouvements, rappel de pause toutes les deux heures.

## Fonctions matérielles
- MCU : ESP32 (variante à définir, avec caméra)
- Caméra, micro, haut-parleur
- Tête (partie haute avec caméra) motorisée, pivot sur 180°

## Périmètre
- Inclus : électronique (schéma, choix composants, placement crédible des composants sur PCB), mécanique (étude mécanique, CAO).
- Exclu pour l'instant : routage PCB.
- Exclu : logiciel/firmware applicatif (pris en charge par une autre personne).

## Priorités
Hardware léger, simple, rapide à faire.

## Décisions de cadrage (12/12/2026, Mathieu)
- Axes : rotation seule (pan) sur 180°, un seul moteur
- Alimentation : batterie rechargeable par USB-C
- Taille : moyenne, environ 12 à 15 cm de haut
- Quantité : un seul prototype de démo

## Livrable final (12/12/2026, Mathieu)
Une vidéo très visuelle, crédible et « cool » : couches du PCB (layers), vue 3D du PCB, modèle 3D du produit, assemblage animé (vue éclatée), shaders soignés. Les choix de G1 à G3 doivent produire des fichiers exploitables pour cette vidéo (rendus propres, modèle 3D exportable, PCB avec placement lisible couche par couche).

## Partage
Dépôt GitHub privé `MatioRIGARD/orbe` pour partager avec l'équipe et sauvegarder toutes les ressources (création confiée à forge).

## Points ouverts
- Budget : non fixé (prototype unique, on privilégie simplicité et disponibilité des pièces)
