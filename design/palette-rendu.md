# orbe — palette de rendu (v2, G1b figée, 12/12/2026)

**v2, rév. composants 12/12 :** voyant de confidentialité ambre #FFB000 ; écran NoseDisplay ND018AMC466466-B02 (Ø actif 43,76, confirmé par @parts).  
**v2 :** boule Ø115 ; écran AMOLED rond 1,75" (noir écran = pixel éteint, émission 0) ; pas-à-pas à la place du servo ; échelle de scène en mm. Le reste de la palette G1 est inchangé.

Données machine : [palette-rendu.json](palette-rendu.json) · Planche : [palette-rendu.png](palette-rendu.png) · Expressions : [expressions-ecran.png](expressions-ecran.png).
Couleurs en hex sRGB ; le JSON donne aussi les valeurs linéarisées. Rugosité / métal = PBR metallic-roughness (Blender Principled BSDF, three.js MeshStandardMaterial, MeshPhysicalMaterial pour la transmission).

| Matériau | Base | Rugosité | Métal | Transmission / IOR |
|---|---|---|---|---|
| Tête ivoire, mat | #ECE8DE | 0,55 | 0 | — |
| Base graphite, mat | #2E3135 | 0,65 | 0 | — |
| Noir accent, satiné (bouton) | #0B0C0E | 0,30 | 0 | — |
| Filet noir fumé translucide | #1A1B1E | 0,35 | 0 | T 0,55 · IOR 1,49 |
| Face verre noir fumé, brillant | #141518 | 0,05 | 0 | T 0,25 (HYP) · IOR 1,49 |
| Écran AMOLED, fond noir (pixel éteint, émission 0) | #000000 | 0,10 | 0 | **émission 0** |
| PCB, masque noir mat | #141414 | 0,60 | 0 | — |
| PCB, cuivre / ENIG | #C9A55B | 0,30 | 1 | — |
| Pas-à-pas 15BY, acier (si visible) | #B8BCC2 | 0,40 | 1 | — |

## Émissions
| Élément / état | Émission | Intensité |
|---|---|---|
| Anneau d'état, veille | #FFE6C4 | 0,10 |
| Anneau d'état, écoute | #E8F4FF | 1,0 |
| Anneau d'état, réflexion | #E8F4FF | 0,8 |
| Anneau d'état, erreur / batterie faible | #FF5A1F | 0,9 |
| Voyant confidentialité caméra | **#FFB000** (ambre 590 nm) | 0,8 |
| Yeux de l'écran | #FFE6C4 | 1,2 |
| Fond de l'écran (AMOLED) | #000000 | 0 |

Luminance maximale de l'AMOLED ≈ 700 cd/m² (fiche NoseDisplay de la variante C'). Derrière le verre à 25 % de transmission : ≈ 175 cd/m² visibles (calcul, HYP). Régler l'intensité des yeux sur image.

## Échelle de scène (mm, HYP)
- Unité : mm ; origine au plan de pose ; objet = sphère Ø115 centrée à z 46, hauteur 103,5, pied Ø69.
- Caméra de rendu (plein format, 50 mm) : plan large à 420 mm (champ horizontal ≈ 300, soit ≈ 2,6 × Ø115), gros plan à 220 mm, plan écran à 120 mm.
- Lumière clé : softbox 300 à 400 mm de l'objet, azimut 45°, élévation 35°. Lumière de contour : 500 mm, derrière l'objet.
- Un cadrage du concept A (Ø150) se réutilise en multipliant les distances par 0,767.

## Éclairage vidéo
- Fond gris neutre clair (#D9D9D6) ou dégradé sombre (#1C1D20) selon le plan, jamais coloré.
- HDRI studio neutre, orienté pour un reflet doux sur la face en verre.
- Lumière de contour froide et faible derrière l'objet, pour détacher la tête ivoire et l'anneau d'état du fond.

Couleur, arbitré le 12/12 via @lead-orbe : l'état erreur / batterie faible de l'anneau passe au rouge orangé #FF5A1F ; l'ambre #FFB000 reste réservé au voyant de confidentialité.
