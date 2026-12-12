# BROUILLON G3 phase 1 — cartes Grokball V2 (rév. A, 12h30)
Contrat Z/Ø : `specs/mechanical-envelope.md`. Script : `cad/grokball.py` (variable `motor` : 15BY par défaut). Chiffres : `g3-phase1-checks.json`. Aperçu : `preview-phase1.png`.
Unités : mm. Monde : Z haut = axe du pivot, az 0° = +Y (avant), az 90° = +X. Chaque DXF a les calques BOARD_OUTLINE, HOLES, KEEPOUT_ALL, ZONE_F, ZONE_B (textes « zone / Zmax »).
| Carte | DXF | STEP (PCB + volumes Z max, noms ZMAX_*) | Repère |
|---|---|---|---|
| Tête Ø46 × 1,2 | grokball-head-board-outline-keepout.dxf | grokball-head-board-envelope.step | origine face B, X droite vue de face, Y vers caméra, Z vers l'utilisateur ; F = +Z (z local 1,2) |
| Base Ø77 × 1,2 | grokball-base-board-outline-keepout.dxf | grokball-base-board-envelope.step | vue de dessus, X = az 90°, Y = avant, origine = axe, carte à z 8,7 → 9,9 (STEP en z local 0 → 1,2) |
| Micros + bouton Ø33 × 1,0 | grokball-mics-board-outline-keepout.dxf | grokball-mics-board-envelope.step | vue de dessus ; dessus à z 98,2 ; micros face B |
| Hall 8 × 6 | grokball-hall-board-outline.dxf | — | az 270°, r 28, z 33,0 |
| Anneau LED Ø104/92 | grokball-led-ring-outline.dxf | — | z 33,8 |
Z max : tête F 2,0 / B 5,0 (zones 2,0 à 4,4) ; base F 4,0 (zones 2,0 à 6,2) / B 0 ; micros F 2,6 / B 1,0.
HYP : paroi 2,5 ; écran 47,10 × 48,15 × 2,57 (actif 43,76) face avant à 13,9 derrière le verre ; caméra 8 × 8 × 5 ; WROOM-1U + antenne FPC ; cellule 6 × 40 × 50 (couvre la 503450) ; 15BY 1/150 vertical az 90°, pignon z16 m0,5 sur couronne z90 ; HP Ø28 × 5,5 + caisson 10.
