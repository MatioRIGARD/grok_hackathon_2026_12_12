# demo/ — notes du pipeline vidéo (reel) — EN PAUSE

Pause demandée par lead-orbe le 12/12/2026 à 11h35 (UTC+7) : la G4 ne démarre qu'après le gel de la G3 (CAO + PCB). Aucun processus laissé en arrière-plan.
Projet indépendant de l'ancien projet Sphère Ø70 mm : rien n'en a été lu ni réutilisé.

## Où en est le pipeline
Choix : **Remotion 4 + @remotion/three** (react-three-fiber), rendu WebGL logiciel (`swangle`, pas de GPU sur la machine, 8 cœurs, 15 Go RAM).
Un seul fichier à modifier pour brancher les vrais assets : `video/assets.json` (chemins relatifs à `video/public/`).

Fait :
- `video/package.json` + `node_modules` installés : remotion 4.0.549, @remotion/cli, @remotion/three, three 0.171, @react-three/fiber 8, @react-three/drei 9, react 18, typescript.
- `video/remotion.config.ts` (h264, yuv420p, OpenGL swangle), `video/tsconfig.json`.
- `video/assets.json` : config produit (GLB, axe vertical, correspondance des nœuds base/tête/filet/fenêtre/écran, matériaux, vecteurs d'éclatement, légendes), PCB (couches, GLB carte), visuels fixes de repli, `mode: "3d" | "fallback"` et `forceFallbackShots` (repli plan par plan).
- `video/face-expressions.json` : jeu d'expressions paramétrables de l'écran (veille, éveil, sourire, curiosité, écoute, réflexion, joie), à remplacer ou compléter avec les idées de @forma.
- `video/src/index.ts`, `src/config.ts` (chargement config, détection placeholder, palette), `src/fonts.ts` (Space Grotesk, DM Sans, DM Mono en local).
- `video/tools/make_placeholders.py` (venv `work/venv` : trimesh, numpy, pillow, cadquery-ocp) → `video/public/assets/placeholder/` :
  - `grokball-placeholder.glb` : sphère tronquée Ø150/H135, coupe z=48, nœuds séparés PLACEHOLDER_base, _tete, _filet, _fenetre_camera, _ecran (disque d'écran sous la caméra), _pcb, _servo, _batterie, _haut_parleur (Y vers le haut, avant +Z) ;
  - `pcb-placeholder.glb`, `layer-{B_Cu,F_Cu,F_Courtyard,F_Silkscreen}.png` (marqués PLACEHOLDER), `still-*.png` (repli).
  Générés et vérifiés (fichiers écrits), pas encore affichés dans Remotion.

Pas fait / non testé :
- Composants React : `Root.tsx` (compositions Grokball 1800 f et GrokballTest ~8 s), traces PCB SVG animées, moteur de visage (canvas 2D → CanvasTexture sur le nœud écran, UV planaires recalculées, interpolation entre expressions + clignements déterministes), shader rim/fresnel + balayage, pile de couches PCB avec shader de révélation, plans de repli Ken Burns, filigrane PLACEHOLDER.
- `tools/step2glb.py` (OCP : STEPCAFControl_Reader → RWGltf_CafWriter, conserve noms et couleurs).
- `render-final.sh` (refuse le rendu si un chemin /placeholder/ reste dans assets.json).
- Aucun rendu test, aucune mesure du temps par frame, pas de planche contact.
- `design/expressions-ecran.png` de @forma : pas encore intégré.

## Prochaines étapes (au feu vert de lead-orbe, après gel G3)
1. Lire les sources G3 (CAO, PCB, BOM) + `design/expressions-ecran.png`, `palette-rendu.*` ; mettre à jour storyboard.md et face-expressions.json.
2. Écrire les composants ci-dessus, rendu test 8 s (`npx remotion render GrokballTest --gl=swangle`), mesurer ms/frame, planche `work/test-contact.jpg`.
3. Brancher les vrais assets dans assets.json, rendu final `npx remotion render Grokball out/grokball-demo.mp4 --gl=swangle --concurrency=6`.

## Fichiers attendus (proposition)
- @cad : `cad/export/grokball.glb` (ou `.step`, converti par step2glb.py), glTF Y vers le haut, avant vers +Z, un nœud par pièce nommé (base, tete, filet, fenetre_camera, ecran, pcb, moteur, batterie, haut_parleur…), écran = face plane séparée ; rendus fixes PNG 1920×1080 (héros, vue éclatée) pour le repli.
- @spark : exports KiCad par couche (`kicad-cli pcb export svg` ou PNG 2048 px, fond transparent, cadrage commun limité à la carte) : B.Cu, F.Cu, F.Courtyard ou F.Fab, F.Silkscreen, Edge.Cuts ; `kicad-cli pcb export glb` de la carte placée.

## Divers
- Gros dossiers non versionnables : `video/node_modules/`, `work/venv/` (voir `demo/.gitignore`).
