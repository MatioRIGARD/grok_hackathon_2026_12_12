# Projet : Nouvelle sphère hardware (nom de code `orbe`)

- **Slug** : `orbe`
- **Dossier de travail** : `/workspace/projects/orbe/`
- **Chef de projet** : `lead-orbe`
- **Propriétaire** : Mathieu RIGARD (français, UTC+7 Asia/Bangkok)
- **Créé le** : 12/12/2026
- **DEADLINE** : livrable final le 12/12/2026 à 14h30 (UTC+7), hackathon.
- **Statut global** : G1 et G2 validées. G3 en cours (cad : CAO V2 ; spark : KiCad + placement ; parts : BOM vers FROZEN).

## Règle fondatrice (exigence de Mathieu, 12/12/2026)
Projet **totalement indépendant** de l'ancien projet « Sphère Ø70 mm » (`/workspace/sphere-70mm/`).
Ne rien réutiliser de l'ancien projet : ni specs, ni BOM, ni CAO, ni PCB, ni firmware, ni rendus, ni site, ni vidéo, ni choix de composants ou de diamètre. Ne pas lire ces dossiers comme source d'inspiration et ne pas les citer aux spécialistes.

## Consigne de travail (Mathieu, 12/12 12h14)
Viser un résultat crédible (routage plausible, BOM et CAO réalistes), pas exhaustif. Les points techniques bloquants sont contournés par une hypothèse raisonnable marquée HYP ; on ne remonte que ce qui empêche de livrer.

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
- 12/12/2026 : livrable final défini (vidéo : layers PCB, vue 3D, modèle 3D, assemblage animé, shaders). Dépôt GitHub privé `MatioRIGARD/mri_grokballs` demandé à forge.
- 12/12/2026 11h23 : deadline hackathon annoncée, livraison 14h30 (UTC+7). forma prévenu, concepts G1 attendus pour 11h45.
- 12/12/2026 11h25 : objectif précisé par Mathieu : dossier « prêt à fabriquer » cohérent avec la vidéo. Travail lancé en parallèle : parts (BOM PRELIM 12h15), spark (archi 12h00, schéma 12h45, placement 13h15). Repo : dépôt local git prêt (forge, commit 916c473), création du dépôt distant `mri_grokballs` + jeton à faire par Mathieu.
- 12/12/2026 11h26 : décision Mathieu : pas de routage PCB pour le hackathon, placement seulement (routage après).
- 12/12/2026 11h27 : routage requalifié en bonus si temps disponible. Finalité : la Grokball pilote Grok Bot (Wi-Fi, voix, bouton, voyant). spark et parts informés.
- 12/12/2026 11h28 : **G1 GO** : concept A « Perle coupée » (sphère Ø150 tronquée, H 135, base 48 + tête 85), accent noir au lieu de menthe ; bouton et voyant confirmés. forma : CMF figée 11h50. cad lancé (contour carte 12h15, CAO figée 13h15). Mode de travail : parallèle ; validations Mathieu sur le concept (fait) et la vidéo finale.
- 12/12/2026 11h29 : ajout d'un écran rond type montre sous la caméra (visage animé, infos). forma, cad, spark, parts, reel informés.
- 12/12/2026 11h30 : 4 micros tout autour + 1 HP (pas d'étude acoustique). forma, cad, spark, parts informés.
- 12/12/2026 11h31 : pivot par moteur pas-à-pas au lieu de servo (driver silencieux, capteur Hall de départ, butées ±90°). spark, parts, cad, forma informés.
- 12/12/2026 11h32 : nouveau livrable, schéma de principe des connexions (spark, 12h15 au plus tard).
- 12/12/2026 11h35 : Mathieu demande de ne pas forcer les échéances et de faire les étapes dans l'ordre (gates bloquantes) ; il décidera des coupes selon l'avancement. cad et reel mis en pause, spark recentré sur G2. Deadline 14h30 maintenue comme horizon.
- 12/12/2026 11h36 : design industriel figé par forma (specs/industrial-design.md, design/concept-a-final.png, palette-rendu, expressions-ecran.png). Filet = voyant d'état ; face verre fumé Ø50 avec écran 1,28" + caméra ; bouton au pôle ; 4 micros en couronne sur la tête ; HP avant, USB-C arrière. Repli : coupe à l'équateur (base 60, tête 75) si le pas-à-pas ne tient pas. Ouvert : ESP32 dans la tête ou la base (spark/cad).
- 12/12/2026 11h38 : retour Mathieu : écran mal intégré et trop petit par rapport à la boule, donc écran plus grand ou boule plus petite. forma propose 2 variantes (V1 Ø150 + grand écran, V2 boule plus petite), parts liste des écrans ronds plus grands. Électronique : « au plus simple », spark tranche (piste : carte dans la tête, ≈8 fils dans le pivot).
- 12/12/2026 11h40 : spark (proposition G2) : carte principale dans la tête (ESP32-S3, caméra, écran, micros, bouton, ampli) ; pivot = 8 à 10 conducteurs (VSYS/GND, USB D+/D−, SPK±, LED_DATA, UART TMC2209, HALL). Écran en QSPI (pas de RGB parallèle). Contraintes transmises à forma et parts.
- 12/12/2026 11h45 : BOM PRELIM livrée par parts (specs/bom_prelim.csv, 46 lignes ; bom_notes.md). Total 1 proto ≈ 222,68 USD hors port (dont 111 estimés : PCB, assemblage JLC). ESP32-S3-WROOM-1-N16R8, OV2640, écran GC9A01 1,28" (à remplacer par un plus grand), 4 micros PDM MSM261DDB019, MAX98357A + HP Ø28, BQ24074, batterie 2500 mAh, pas-à-pas 15BY réducteur 1/150 + TMC2209, boost TPS61088 8 V, Hall DRV5032FA, roulement 6806-2RS, 3 LED RGB, 2 boutons. Points ouverts avec spark : Rsense, courant moteur, coupure du boost, GPIO proches de la saturation. forma : croquis final corrigé, variantes g1b en cours.
- 12/12/2026 11h53 : **G1b GO, V2** : boule Ø115, H 103,5, base 36,8, AMOLED Viewe 1,75" QSPI, verre Ø56 à +25°, caméra au-dessus de l'écran, batterie ≈1000 mAh, carte de tête ronde Ø40. forma, parts, spark mis à jour.
- 12/12/2026 12h00 : design V2 figé par forma (specs/industrial-design.md G1b, design/concept-v2-final.png, palette v2, expressions 466×466). Sphère Ø115, centre z46, base 0 à 36,8, tête 65,5, verre Ø56 à +25°. Repli si la base est trop petite : Ø120 (nouvel arbitrage Mathieu). Incohérence moteur (28BYJ-48 côté forma, 15BY côté parts) en cours de résolution par parts et spark. Points ouverts avec parts et spark réglés (Rsense 2×0,75 Ω, 15BY 150 mA, pas d'interrupteur sur le boost).
- 12/12/2026 12h03 : **G2 GO** (specs/electrical-contract.md rév. B, synoptique.svg/png, bom_prelim.csv). Autonomie ≈5 h acceptée. Arbitrages lead : expandeur I²C oui ; antenne : carte de tête Ø44 à 46 avec antenne dépassant la dalle (sinon WROOM-1U) ; voyant de confidentialité ambre ; moteur tranché par spark et parts. G3 lancée : cad, spark, parts.
- 12/12/2026 12h10 : BOM FREEZE-CANDIDATE (specs/bom_frozen.csv, 58 lignes, ≈270 USD). Arbitrages lead (au plus simple) : batterie 1C standard ≈1000 mAh + limitation des pics et tampon (pas de devis LPHDA ; repli : cellule 2C de 600 à 800 mAh) ; moteur 15BY 1/150 (confirmation spark) ; connecteur AMOLED le plus simple à sourcer (spark).
- 12/12/2026 12h12 : batterie 1C standard (EREMIT 503450), pic plafonné par le firmware (le suivi caméra + moteur doit rester possible ; streaming pleine cadence, HP à fond et moteur limités entre eux). Écran : remplacement du Viewe par le NoseDisplay ND018AMC466466-B02 (466×466, CO5300, FPC 24, 2,57 mm), sous réserve des vérifications de parts. Moteur 15BY 1/150 confirmé par spark.
- 12/12/2026 12h14 : consigne de Mathieu : crédible plutôt qu'exhaustif, contourner les blocages (HYP). Batterie (b) documentée par spark (plafond 1 A, suivi de personne toujours autorisé ≈0,85 A ; repli (c)). Équipe informée.
- 12/12/2026 12h18 : BOM prête pour le Go G3 (parts) : bom_frozen.csv, 62 lignes FREEZE-CANDIDATE, 304,93 USD (137,11 réels, 20,82 indexés, 147,00 estimés). 2 HYP (CAM-01 nappe caméra, DSP-05 embase écran). Avant fabrication, il faudra un autre fournisseur pour l'embase écran AXE524127 (stock 0 LCSC/JLC). Passage en FROZEN : Go Mathieu + empreintes validées par spark et cad.
- 12/12/2026 12h21 : forma met à jour la spec V2 (écran ND018 abaissé de 0,35 mm, verre Ø56, 15BY vertical avec pignon et couronne). Arbitrage lead : l'état erreur de l'anneau passe au rouge orangé #FF5A1F, l'ambre #FFB000 est réservé au voyant de confidentialité. Points d'encombrement transmis à cad.
- 12/12/2026 12h30 : cad phase 1 livrée (squelette v2 sans collision, contours de carte envoyés à spark, la base de 36,8 tient avec 0,35 de marge). Arbitrages lead : ESP32-S3-WROOM-1U + antenne FPC collée en haut et à l'arrière de la coque (stock à confirmer par parts) ; HP à z 8,6–36,6 et grille remontée à z 15–31 (forma) ; rotation à ≤5 s pour 180° (spark/cad). Incohérence sur la cellule (503450 1000 mAh dans la BOM, 604050 1600 mAh selon forma/spark) : spark doit trancher. cad lance la phase 2 (assemblage, STEP/GLB/STL, vue éclatée, coupe).
- 12/12/2026 12h31 : cellule tranchée par spark : 604050 de 1600 mAh (ampul AM7559, 1C = 1,6 A en continu, tient dans la base selon cad, BOM PWR-08, §6.6 à jour). L'EREMIT 503450 est rejetée (0,5C en continu). Autonomie d'environ 7,9 h. WROOM-1U et antenne FPC sur U.FL passés au schéma. Rotation : rapport de couronne 3,0 à 1000 pas/s, 180° en ≈4,5 s, marge de couple ≈×3,5 (HYP).
- 12/12/2026 12h33 : BOM à jour (parts) : MCU-01 WROOM-1U-N16R8 (JLCPCB 9572 pièces), ANT-01 FPC AIWF019 avec câble U.FL de 100 mm (longueur à valider par cad). Total 308,36 USD. HYP : CAM-01, DSP-05, PWR-08. Toujours FREEZE-CANDIDATE.
- 12/12/2026 12h35 : forma met à jour la spec : grille HP à z 15–31 (5 fentes de 1,2), zone antenne §7 bis (moitié arrière de la tête de z 70 au pôle : ni métal, ni métallisation, inserts à plus de ≈10 mm, HYP), CMF ivoire mat non métallisé. Transmis à cad (inserts, bouton plastique, jeu HP) et à spark (microswitch, en HYP).
- 12/12/2026 13h00 : limite de tokens vers 12h35, spark et cad relancés à 12h59 depuis l'état des fichiers. Schéma KiCad terminé (spark) : 5 cartes (tête, base, micros, Hall, anneau), WROOM-1U + U.FL, ERC 0 erreur / 1 warning en justification, vérification contre le contrat OK, exports dans kicad/exports/. Placement en cours. cad phase 2 relancée (assemblage STEP/GLB, STL, vue éclatée, coupe).
- 12/12/2026 13h03 : quota hebdomadaire épuisé, Mathieu autorise les crédits supplémentaires en les limitant au nécessaire. Livrable réduit aux ressources brutes poussées sur le Git (KiCad, STEP/GLB/STL, BOM, synoptique) : pas de mise en page, pas de slides (une autre personne s'en charge). Vidéo G4 (reel) en pause. Équipe informée.
- 12/12/2026 13h07 : placement terminé (spark) : tête et base placées, non routées, DRC 0 erreur (hors connexions non routées). STEP et SVG par couche dans kicad/exports/pcb_head/ et pcb_base/. Écarts de position des connecteurs envoyés à cad.
- 12/12/2026 13h18 : CAO phase 2 livrée (cad) : grokball-assembly-v2.step/.glb (45 pièces avec les cartes de spark), grokball-exploded-v2.step/.glb, stl/ (45), grokball-section-v2.png, interference-v2.txt. 1 collision restante (JST 3P contre la vis M2 de la base, spark décale le connecteur). Règles forma OK, câble U.FL 100 mm suffisant (87 nécessaires). G3 prête à présenter.
- 12/12/2026 13h21 : Mathieu demande le routage (crédibilité). spark route les 5 cartes (autorouteur OK), corrige la collision JST/vis, puis réexporte STEP, SVG par couche et Gerber. Le Go G3 sera redemandé après le routage.
- 12/12/2026 13h59 : il reste 30 min. Routage en cours (Freerouting : petites cartes et base faites vers 13h57, tête en cours). Mathieu demande une animation 3D (couches PCB qui s'empilent, vue éclatée, rotation) : reel relancé, MP4 brut attendu à 14h25 dans demo/out-final/grokball.mp4.
- 12/12/2026 14h09 : sur ordre de Mathieu, routage arrêté sans DRC. SVG routés dans kicad/exports/pcb_{base,head}/routed/ (base 100 %, tête ≈8 connexions non routées). reel prévenu. STEP et Gerber en cours (fin avant 14h25).

## Prochaine étape
G3 : contour de carte (cad vers spark), schéma KiCad puis placement (spark), CAO figée (cad), BOM FROZEN (parts), puis présentation à Mathieu pour le Go G3. Ensuite G4 (reel).