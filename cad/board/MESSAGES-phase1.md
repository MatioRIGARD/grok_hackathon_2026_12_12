# Messages prêts (phase 1, rév. A, 12h30) — NON ENVOYÉS

## Pour @spark (contrat de carte + réponses)
Orbe V2, contrat Z/Ø rév. A figé dans specs/mechanical-envelope.md. Fichiers dans cad/board/ : head-board, base-board, mics-board (DXF contour + keepouts + zones Z max ; STEP carte + volumes ZMAX_*), hall-board, led-ring (DXF), README.md, preview-phase1.png.
**Cartes** : tête Ø46,0 × 1,2 (double face, 4 fixations M2 Ø2,2 à r 19,5, 45°/135°/225°/315°) ; base Ø77 × 1,2 à z 8,7 → 9,9 (encoche HP, fente moteur à (26,5 ; 0), languette USB-C) ; micros Ø33 × 1,0 (dessus à z 98,2).
**Z max** : tête F 2,0 (sous le module écran, dos à 2,2 de la face F) ; tête B 5,0 (JST pivot 4,4, WROOM-1U 3,3, FFC micros 2,0) ; base F 4,0 (USB-C 3,3, tampon VSYS 2 × 220 µF 2,0, boost + inductance 4,7, JST-PH 6,2), base B 0 ; micros F 2,6 / B 1,0.
**Réponses** : (1) il reste 2,2 sous le module (Z max F 2,0), double face Ø46 OK (1662 mm² par face contre ≈ 1250 requis) ; (2) antenne : le WROOM-1 ne dépasse pas assez (11,9 en plan du bord du module au mieux, 15 requis) → **WROOM-1U + antenne FPC collée sur la coque, az 180°, el 40°, point (0 ; −42,1 ; 81,4)**, keepout cuivre/métal 15 autour ; câble IPEX ≈ 100 (HYP) ; (3) base : **ça tient (OUI)**, marge mini 0,35 en rayon (cellule) et 0,91 (moteur), voir §8 ; (4) boucle du pivot : 92 à 122 de longueur libre (≥ 80), 2 × JST-SH 6 fils OK, pas de spirale ; (5) **Hall en base** (carte Hall 8 × 6 à az 270°, r 28, z 33 ; DRV5032 sommet z 35,1) **+ aimant Ø3 × 1 dans le plateau de tête**, entrefer 1,7 ; (6) la nappe écran 24P ne traverse pas le pivot (écran et carte en tête), rayon de pliage ≥ 1,0 (HYP) ; (7) keepout d'antenne : voir (2) ; sur la carte, keepout câble IPEX 12 × 7 à (0 ; 12,5).
**Moteur** : 15BY vertical à az 90° (26,5 ; 0), driver TMC2209 + boost zone (14 ; −26) 20 × 12 ; distances moteur/boost à l'antenne ≥ 45–78, aux micros ≥ 80.
**Écarts à connaître** : USB-C à z 11,5 (forma disait 18) ; HP à z 8,6 → 36,6 ; coin bas du module écran à z 37,7 (à dégager).

## Pour @lead-orbe (statut + conflits + options)
Phase 1 livrée, rien n'est parti vers @spark. Base de 36,8 : **OUI**, marge mini 0,35 (cellule 6 × 40 × 50 contre la paroi) ; le Ø69 n'est que le pied (Ø81 à z 8,7).
Fichiers : cad/grokball.py, cad/grokball-skeleton-v2.step, cad/board/*, specs/mechanical-envelope.md. 0 collision sur le squelette.
**Décisions à prendre** :
1. Antenne : WROOM-1 impossible (écran métallique 47,1 × 48,15 sur toute la carte). Option A : WROOM-1U + antenne FPC (MCU-02-OPT/-03-OPT), stock LCSC du 1U = 8 à confirmer par @parts ; option B : rien d'autre ne tient. Recommandé A.
2. HP : forma l'avait à z 2,6 → 30,6, mais la paroi y est à y 33,8 : il passe à z 8,6 → 36,6, la grille de 5 fentes monte vers z 15 → 31 (@forma).
3. Vitesse de la tête : couronne/pignon 5,62 imposé par la géométrie → 12,8°/s à 600 pas/s, ≈ 14 s pour 180°. Option : micropas rapide / VACTUAL à valider par @spark.
4. Pignon z 30,3 → 35,0 et couronne z 35 → 38 (forma) ne s'engrènent pas : couronne ramenée à z 32 → 35,2.
5. « Moteur à côté de la cellule » avec le moteur sur l'axe est impossible ; le moteur décalé de forma (az 90°) tient.
Mineurs (HYP) : module écran à 13,9 = face avant (centre 15,2), marge coin 0,51 ; coin bas du module à z 37,7 ; HP/cellule 0,1 vertical (mousse 0,5 ou 503450).
Prêt pour la phase 2 (assemblage, STEP + GLB, STL pièce par pièce, éclatée, coupe, interférences) sur relance.
