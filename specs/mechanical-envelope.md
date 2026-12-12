# orbe — enveloppe mécanique et contrat Z/Ø (G3, V2) — @cad

**Statut : contrat PHASE 1, rév. A, 12/12/2026 12h30 (UTC+7). Figé pour le placement KiCad ; toute modification passe par une rév. B.** HYP = hypothèse, à ajuster sans bloquer. Aucune fabrication lancée.
Sources : specs/industrial-design.md (forma V2), electrical-contract.md rév. B, bom_prelim.csv, bom_notes.md. Rien de l'ancien projet Sphère. Fichiers : `cad/grokball.py` (paramétrique, une variable `motor`), `cad/board/*` (DXF, STEP, README), `cad/board/g3-phase1-checks.json` (tous les chiffres), `cad/grokball-skeleton-v2.step`.

## 1. Repères
- Monde : z = 0 au plan de pose, Z haut = axe du pivot, az 0° = avant = +Y, az 90° = +X (moteur), sens horaire vu de dessus.
- Carte de tête : origine = centre de la face B, X = droite vue de face (= −X monde), Y = vers la caméra (haut de la face, u = (0 ; −0,423 ; 0,906)), Z = n = (0 ; 0,906 ; 0,423) vers l'utilisateur (+25°). Face F = +Z (côté écran). Épaisseur 1,2 : F à z local +1,2, B à 0. Origine B en monde : (0 ; 32,29 ; 61,06).
- Cartes base et micros : vue de dessus, X = +X monde, Y = avant, face F = dessus, origine = axe.

## 2. Coque V2 (forma, figée)
Sphère Ø115 (R 57,5), centre z 46, tronquée : pied Ø69,0, sommet z 103,5, plan de séparation z 36,8, fente 1,2 (z 36,8 → 38,0), paroi HYP 2,5 (R int. 55,0).
Ø intérieur disponible : z 0 : 60,3 · 2,5 : 67,3 · 3,5 : 69,8 · 8,7 : 80,8 · 10 : 83,2 · 20 : 96,9 · 30 : 105,2 · 36,8 : 108,5. **Le Ø69 n'est que le pied** : la base s'élargit vite (Ø81 à z 8,7).
Verre Ø56 en calotte (extérieur R 58,0, intérieur R 55,5), centre à n·57,5, inclinaison +25°.

## 3. Carte de tête — Ø46,0 × 1,2 (4 couches, double face)
- Contour : cercle Ø46,0 centré sur l'axe de la face (s = 0), soit 2,0 sous le centre du module écran. Faces à d = 36,83 (F) et 35,63 (B) du centre de la sphère ; bord de carte à 43,4 du centre : 11,6 de marge à la paroi. Point le plus bas (B) z = 40,21, soit 2,21 au-dessus du plateau (z 38,0).
- Fixations : 4 × Ø2,2 (vis M2 sur inserts) à r 19,5, angles 45°/135°/225°/315° ; keepout Ø5,5 (pas de cuivre ni de pièce).
- **Z max F (côté écran) : 2,0 partout** sous le module : le dos du module est à 2,2 de la face F (embase FPC H2,0 + 0,2). Module écran 47,10 × 48,15 × 2,57, face avant à 13,9 derrière la face intérieure du verre ; centre à y local −3,35.
- Zones F : FPC écran 24P OK-14GM024-04 à (0 ; −16,8), 16,0 × 4,6, H 2,0 ; FPC caméra 24P (HC-FPC-0.5-24P-FHH20) à (0 ; +16,4), 16,0 × 4,6, H 2,0, nappe qui arrive par le haut sous le bord du module.
- **Z max B (côté arrière) : 5,0 général** ; 4,4 pour les 2 JST-SH pivot (SM06B-SRSS, 8,6 × 4,6, à (±8,5 ; −18,2), ouverture vers −Y, câbles vers l'axe : pas de pièce plus haute près du bord bas, il reste 0,9 sous le plateau) ; FFC micros 6P H 2,0 à (0 ; +18,0) 8,0 × 3,6 ; WROOM-1U 19,2 × 18,0 × 3,3 en (−1 ; 1,5), connecteur IPEX côté +Y ; keepout câble IPEX 12,0 × 7,0 à (0 ; 12,5).
- Caméra : module 8 × 8 × 5 (HYP) **hors carte**, centre y local +23,4, devant le plan de la carte (lentille à d = 50,3, dos à 45,3) : jeu de 3,73 devant le module écran (face avant à d = 41,6) ; recouvrement en plan 1,3 avec le haut du module, sans contact. Ouverture Ø4,0, jeu actif → ouverture 2,87.
- Bouton : au pôle (carte micros), pas sur cette carte.

## 4. Antenne : WROOM-1 NON, WROOM-1U + antenne FPC OUI (chiffres)
Le module écran (47,10 × 48,15, métal) recouvre toute la carte Ø46 à 3,4 de profondeur. Même avec une languette de carte de 18 mm qui sortirait de la projection du module, l'antenne PCB reste à 11,9 en plan du bord du module, contre 15 requis (sans languette : sous le module). **Recommandation : ESP32-S3-WROOM-1U (MCU-02-OPT) + antenne FPC 2,4 GHz (MCU-03-OPT, AIWF019) collée à l'intérieur de la coque de tête, az 180° (arrière), élévation 40°, point (0 ; −42,1 ; 81,4).** Distances : 81,9 à l'écran, 37,3 au micro le plus proche, ≥ 78 au moteur, ≥ 45 au boost (base). Risque : stock LCSC du 1U = 8 (bom_notes), à confirmer par @parts. Câble IPEX ≈ 100 mm (HYP).

## 5. Carte micros + bouton — Ø33,0 × 1,0 au pôle
- Dessus (face F, vers la coque) à z = 98,2, dessous (B) à 97,2. Rayon max 16,5 (la carte toucherait la coque à r 17,33 : 0,83 de marge).
- 4 MEMS MSM261DDB019 (3,50 × 2,65 × 0,98, port au dos) **sur la face B**, centres r 14,3, az 45°/135°/225°/315°, grand côté tangentiel ; perçage carte Ø0,8 au centre de chaque micro.
- Coque : trou Ø1,0 au centre d'une cuvette Ø3,0 × 0,3, perpendiculaire à la surface (inclinaison 15,1°), sortie extérieure à r 15,0 (z 101,5), entrée intérieure ≈ r 14,3. Joint mousse/silicone Ø ext. 3,0 / int. 1,2, 1,0 libre, **0,9 comprimé** (distance carte → coque 99,11 − 98,2). Chambre = le trou carte + le joint.
- Bouton : tact 5,1 × 5,1 (TS-1187A) au centre côté F, Z max F 2,6 (zone Ø8,0) ; coque à 101,0 au centre ; bouton Ø11 affleurant z 103,5.
- Zone F : mousse/joint et pions de bouton seulement. Zone B : Z max 1,0 (micros), FFC 6P à (0 ; +9,0) 8,0 × 3,6 H 2,0, sortie vers −Y puis nappe FFC 6P vers la carte de tête (≈ 29 de trajet, FFC 100 mm raccourcie).
- Fixations : 3 × Ø1,6 à r 11,0, az 90°/180°/270° (keepout Ø4,0).

## 6. Carte de base — Ø77,0 × 1,2 (2 couches), z 8,7 → 9,9
- Contour : cercle R 38,5 (2,4 de marge à la paroi en z 8,7), moins : encoche HP |x| < 17, y > 22 ; fente moteur R 8,75 centrée (26,5 ; 0) ouverte vers +X ; plus languette USB-C |x| < 7 jusqu'à y = −39,8.
- Elle est au-dessus de la cellule (z 2,5 → 8,5) : **face B sans pièce (Z max B = 0)**, jeu 0,2 sur la cellule. Fixations : 4 × Ø2,2 à r 35,5, az 55°/125°/235°/305° (bossages sur la coque), keepout Ø5,5.
- **Z max F : 4,0 général** (plafond réel libre bien au-delà) ; USB-C mid-mount TYPE-C-31-M-12 en zone (0 ; −36,6) 9,5 × 8,0, Z 3,3, centre z monde 11,53, face avant y = −40,6 ; tampon VSYS 2 × 220 µF (7,3 × 4,3 × 2,0) à (−30 ; 12) 8,0 × 10,5, Z 2,0 ; zone TMC2209 + boost + inductance 6 × 6 à (14 ; −26) 20 × 12, Z 4,7 ; JST-SH pivot ×2 à (−21 ; ±9) 4,6 × 8,6, Z 4,4, ouverture +X vers l'axe ; JST-SH 3P Hall à (−31 ; −12) Z 4,3 ; JST-PH batterie à (−22 ; 22) 7,0 × 6,0, Z 6,2 ; JST moteur 4P à (14 ; −12) Z 4,3 ; JST anneau LED 3P à (26 ; 18) Z 4,3.
- **Keepout boucle du pivot : cylindre r 17 autour de l'axe, de la face F jusqu'au roulement** (aucune pièce) ; keepout moteur : cercle r 10,5 centré (26,5 ; 0).
- USB-C : ouverture coque 9,6 × 3,4 avec lamage du plug sur un méplat (HYP, à dessiner avec @forma) ; z 11,5 au lieu de 18 (forma, HYP).

## 7. Autres cartes
- **Carte Hall** 8 × 6 × 0,8, à az 270°, r 28, z 33,0 → 33,8, sur le bras du roulement ; DRV5032FA (SOT-23) face dessus (sommet z 35,1) ; câble 3P vers la base. **Aimant Ø3 × 1 dans le plateau de tête, même r 28 / az tête 270°, z 36,8 → 37,8 : entrefer 1,7 (≤ 3)**. Choix : Hall base + aimant tête (forma §7), 1 seul fil dans le pivot. Distance au moteur : 54,5 (≥ 20).
- **Anneau LED** annulaire Ø104 / Ø92, z 33,8 → 34,6, 8 LED à az 22,5° + 45°·k, r 49, 3 encoches (12 × 9) aux bras du roulement (az 135°/225°/315°). HYP.

## 8. Base 36,8 — empilement et verdict : OUI (marge mini 0,1 sur HP/cellule, 0,35 cellule/coque)
| Élément | Position | Marge |
|---|---|---|
| Plancher lesté Ø56 × 2,5 | z 0 → 2,5 | — |
| Cellule 6 × 40 × 50 (enveloppe 604050 ; 503450 = 5 × 34 × 50 y tient aussi) | x −22 → +18, y ±25, z 2,5 → 8,5 | 0,35 en rayon (coin r 33,3 / paroi 33,66) ; 503450 : 2,85 |
| Carte base | z 8,7 → 9,9 | 2,4 radial |
| Moteur 15BY vertical (Ø15 × 11 + réducteur 12 × 10 × 9 + arbre Ø3 × 10 = 30) | centre (26,5 ; 0), z 3,5 → 33,5 | 0,91 à la paroi, 1,0 à la cellule |
| Pignon z16 m0,5 (Ø8) / couronne z90 (Ø45) | pignon z 30,3 → 35,0, couronne z 32,0 → 35,2 (recouvrement 2,7 ; forma l'avait de 35 à 38 : pas de recouvrement) | entraxe 26,5 |
| Roulement 6806-2RS 30 × 42 × 7 | axe, z 29,8 → 36,8 | corps moteur z ≤ 23,5, 6,3 sous le roulement |
| HP Ø28 × 5,5 + caisson 10 | **z 8,6 → 36,6 (centre 22,6)**, y 34,5 → 40,0, caisson jusqu'à y 24,5 | 3,5 au roulement ; 0,1 au-dessus de la cellule |
| USB-C | y −40,6 → −33,3, z 9,9 → 13,2 | 2,3 à la paroi |
Le HP Ø28 ne peut pas rester à z 2,6 → 30,6 (forma) : à z 2,6 la paroi est à y = 33,8 contre 44,3 prévus. **Grille HP à remonter vers z 15 → 31** (@forma).
« Moteur à côté de la cellule » **avec le moteur sur l'axe : impossible** (coin de cellule à r 54,6 contre 52,6 de paroi à z 30). Résolu par le moteur décalé de forma (az 90°).

## 9. Pivot
- Rapport couronne/pignon 5,62 imposé par la géométrie (couronne ≥ 22,2 autour du roulement, moteur à ≤ 26,5 de l'axe) : à 600 pas/s, la tête tourne à 12,8°/s, soit ≈ 14 s pour 180° (HYP : à valider par @spark, microstep/VACTUAL plus rapide ou moteur plus rapide).
- Butées mécaniques ±100° (ergot du plateau dans une fente de la base), course logicielle ±90°, repère Hall à 0°.
- **Boucle de câbles** : hauteur libre 26,9 (z 9,9 → 36,8) dans l'alésage Ø30 ; hélice r 10–12, 1 à 1,25 tour : **longueur libre 92 à 122 (≥ 80) : 2 × JST-SH 6 fils en proto OK, FPC spirale non nécessaire**. Côté tête, les JST sont à (0 ; 38,0 ; 43,6) monde, soit 39 de trajet horizontal au-dessus du plateau (jeu 1,9).
- Nappe écran 24P (largeur ≈ 9–10 HYP) : elle ne traverse **pas** le pivot (écran et carte en tête).

## 10. Points ouverts (HYP, non bloquants)
1. Coin bas du module écran à z 37,7 (0,3 sous le bas de la tête), r 52,6 : dégager (module remonté de 0,5 ou coin chanfreiné).
2. Module écran à 13,9 = face avant du module derrière le verre (centre à 15,2) ; marge au coin 0,51, au bord bas du verre 0,57.
3. HP/cellule 0,1 vertical : prévoir une mousse de 0,5 en abaissant la cellule ou en utilisant la 503450 (jeu 1,1).
4. Épaisseurs de PCB et de pièces à valider par @spark/@parts ; coque PETG paroi 2,5 (R int. 55,0).

## 11. Assemblage G3
Phase 2 (12/12 13h20 UTC+7) : voir cad/grokball_asm_v2.py, cad/interference-v2.txt (HYP + contrôles) et cad/DRAFT-STATUS.md.
