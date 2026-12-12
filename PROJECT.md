# Projet : Nouvelle sphère hardware (nom de code `orbe`)

- **Slug** : `orbe`
- **Dossier de travail** : `/workspace/projects/orbe/`
- **Chef de projet** : `lead-orbe`
- **Propriétaire** : Mathieu RIGARD (français, UTC+7 Asia/Bangkok)
- **Créé le** : 12/12/2026
- **Statut global** : G1 en cours (concepts de forme demandés à forma).

## Règle fondatrice (exigence de Mathieu, 12/12/2026)
Projet **totalement indépendant** de l'ancien projet « Sphère Ø70 mm » (`/workspace/sphere-70mm/`).
Ne rien réutiliser de l'ancien projet : ni specs, ni BOM, ni CAO, ni PCB, ni firmware, ni rendus, ni site, ni vidéo, ni choix de composants ou de diamètre. Ne pas lire ces dossiers comme source d'inspiration et ne pas les citer aux spécialistes.

## Gates (bloquantes par défaut)
- **G1** Concept & facteur de forme
- **G2** Architecture & composants clés / BOM PRELIM
- **G3** CAO 3D gelée + PCB KiCad + BOM FROZEN
- **G4** Storytelling & livrables de démo
À chaque gate : options, risques et arbitrages présentés à Mathieu, puis Go/No-Go explicite avant d'enchaîner (sauf si Mathieu débloque le mode autonome).

## Arborescence
- `specs/` cahier des charges, décisions, BOM
- `design/` design industriel (forma)
- `cad/` CAO 3D (cad)
- `kicad/` schémas et PCB (spark)
- `firmware/` logiciel embarqué (forge)
- `demo/` site, slides, vidéo (reel, prism)

## Journal des décisions
- 12/12/2026 : création du projet et du chef de projet `lead-orbe`.
- 12/12/2026 : cadrage initial (voir `specs/brief.md`) : ESP32 + caméra + micro + haut-parleur, tête pivotante 180° pour suivi de personne (posture, pauses). Périmètre = électronique + mécanique, placement PCB sans routage ; soft hors périmètre.

- 12/12/2026 : cadrage figé : pan seul 180° (1 moteur), batterie rechargeable USB-C, hauteur 12-15 cm, 1 prototype de démo. G1 lancée auprès de forma.
- 12/12/2026 : livrable final défini (vidéo : layers PCB, vue 3D, modèle 3D, assemblage animé, shaders). Dépôt GitHub privé `MatioRIGARD/orbe` demandé à forge.

## Prochaine étape
G1 : recevoir les concepts de forma, les présenter à Mathieu, attendre son Go/No-Go.
