# orbe — design industriel

**Version G1b figée — 12/12/2026 — V2 retenue par Mathieu via @lead-orbe.**  
**Rév. composants via @spark/@lead-orbe — 12/12/2026** : écran NoseDisplay ND018AMC466466-B02 (remplace le Viewe), moteur 15BY 1/150 + TMC2209 (remplace le 28BYJ-48), voyant de confidentialité ambre.
**Rév. G3 via @lead-orbe — 12/12/2026** : grille HP remontée à z 15 → 31 (HP remonté par @cad à z 8,6 → 36,6) ; antenne FPC collée en haut et à l'arrière de la coque de tête, règle « zone antenne » (§ 7 bis).
Remplace le concept A : l'écran est plus grand par rapport à la boule, et la boule est plus petite.
Décisions de Mathieu : concept « Perle coupée » ; accent **noir** ; bouton physique **oui** ; anneau d'état **oui** ; écran rond dans la tête, sous la caméra, visage de robot ; **4 micros** en couronne au sommet ; **un seul** haut-parleur ; variante **V2** (boule Ø115, écran AMOLED 1,75").
Croquis : [design/concept-v2-final.png](../design/concept-v2-final.png) · Comparatif des variantes : [design/g1b-variantes.md](../design/g1b-variantes.md) · Palette : [design/palette-rendu.md](../design/palette-rendu.md) · Expressions : [design/expressions-ecran.png](../design/expressions-ecran.png) · Historique : [design/g1-concepts.md](../design/g1-concepts.md).

Cotes en mm. **HYP** = hypothèse d'ordre de grandeur, à confirmer par @cad / @spark / @parts.
Repère : z = 0 au plan de pose ; axe vertical = axe du pivot. Azimut 0° = avant (face vers la personne), sens horaire vu de dessus ; 90° = droite vue de face ; 180° = arrière.
Les cotes sont homothétiques à celles du concept A (facteur 0,767), sauf : fente 1,2, trous et cuvettes des micros, écran et verre.

## 1. Dimensions principales
| Élément | Valeur |
|---|---|
| Forme | sphère Ø115 (R 57,5), centre à z = 46, tronquée à plat dessous |
| Hauteur totale | 103,5 |
| Pied (méplat inférieur) | Ø69 |
| Base fixe | z 0 → 36,8, graphite |
| Fente de séparation | z 36,8 → 38,0 (1,2), filet noir fumé |
| Tête mobile (pan ±90°, soit 180°) | z 38,0 → 103,5 (65,5), ivoire |
| Diamètre au plan de séparation | ≈ 113,7 |
| Face en verre | Ø56 (corde), calotte qui suit la sphère R 57,5, centre à az 0° z ≈ 70,3, inclinée de +25° vers le haut ; bord bas z ≈ 41,85, bord haut z ≈ 92,6 |
| Marge bord du verre → haut de la fente | ≈ 3,85 (3 minimum) |
| Dépassement du verre sur la sphère | 0,5 au plus (limite 1) |

## 2. Pièces séparées
| Pièce | Groupe | Matériau (HYP) | Couleur | Finition | Impression / réalisation |
|---|---|---|---|---|---|
| Coque de tête (calotte) | tête, tourne | PLA ou PETG, paroi 2,5 | ivoire #ECE8DE | poncée, apprêt, peinture mate (rugosité rendu ≈ 0,55) | ouverture vers le bas, supports internes à limiter |
| Coque de base (coupelle) | base, fixe | PETG, paroi 2,5 | graphite #2E3135 | mate (rugosité ≈ 0,65) | ouverture vers le haut |
| Plancher lesté | base | PETG + lest acier ≈ 50 g HYP (Ø56 × 2,5) | graphite ou noir | — | à plat |
| Bouton | tête, tourne | PLA/PETG | noir accent #0B0C0E | satiné (rugosité ≈ 0,30) | pièce séparée, disque Ø11 |
| Filet lumineux (anneau d'état) | base, **fixe** | PETG ou PMMA noir fumé translucide | base #1A1B1E | diffusant | anneau séparé, logé dans la fente de 1,2 |
| Face en verre | tête, tourne | PMMA ou résine noir fumé, épaisseur 2,5 HYP | #141518 | brillant (rugosité ≈ 0,05) | pièce séparée Ø56, **galbée** en calotte R 57,5, extérieur à R + 0,5 |
| Masque arrière de la face | tête | film ou peinture noire opaque | noir | opaque | ouverture pour l'objectif et point dead-front du voyant |
| Carte principale | tête | PCB rond Ø40 × 8 avec composants | noir | — | derrière le module écran, parallèle à la face |
| Carte micros + bouton | tête | PCB ou flex | — | — | au pôle, reliée à la carte principale par un flex |
| Plateau de tête / moyeu | tête | PETG | noir | — | porte la **couronne dentée** entraînée par le pignon du moteur décalé ; ne descend plus dans la base |

## 3. Implantation (azimut, hauteur)
| Élément | Position | Détail |
|---|---|---|
| **Face en verre** | az 0°, centre z ≈ 70,3 | Ø56, calotte R 57,5, inclinée de +25° vers le haut (personne assise à 50–80 cm). Pièce unique qui couvre l'écran et la caméra. |
| **Écran** | az 0°, centre décalé de **−3,35** le long de la face (z ≈ 67) | **AMOLED rond 1,75″ NoseDisplay ND018AMC466466-B02** (version QSPI ; la A02 est en MIPI), contrôleur **CO5300** (HYP), **QSPI**, 466 × 466, zone active **Ø43,76** (confirmé par @parts). Module **48,15 × 47,10 × 2,57, verre compris**. Plat, derrière le verre ; monté avec le côté 48,15 le long de la face (HYP d'orientation). Éteint, il est vraiment noir et disparaît derrière le verre fumé. |
| **Caméra** | az 0°, au-dessus de l'écran, dans la bordure noire, centre à +23,4 le long de la face (z ≈ 91) | Ouverture claire Ø4,0 ; **2,74** de bordure jusqu'à la zone active et 2,74 jusqu'au bord du verre (écran décalé de −3,35, conservé : il donne 2,74 avec Ø43,76). Même inclinaison +25°. Corps du module caméra ≈ 8 × 8 × 5 (HYP) : il descend jusqu'à 0,9 sous le haut du module écran, à placer derrière la bordure sans le toucher (@cad). |
| **Voyant de confidentialité** | sous la face, à 6 à droite de l'objectif, même ligne (z ≈ 91) | Point Ø1,5 **dead-front**, LED **ambre 590 nm** (rendu #FFB000), **câblé en matériel sur l'alimentation caméra** (exigence @spark). Doublé à l'écran par un petit point, mais **non fusionné** avec l'écran (logiciel, non garant). |
| **Bouton** | pôle supérieur, z = 103,5 | Disque Ø11 affleurant, légèrement concave (0,5), noir accent satiné. Course courte, microswitch (HYP). Appui = parler à Grok Bot ; appui long = couper caméra et micros. |
| **4 micros** | couronne Ø30 centrée sur le bouton, azimuts **45°, 135°, 225°, 315°** de la tête, z ≈ 101,5 | Chaque port : trou Ø1,0 au centre d'une cuvette gravée Ø3,0 × 0,3, perpendiculaire à la surface (inclinée de ≈ 15° à ce rayon). Aucun sur l'axe avant. Tournent avec la tête, donc restent orientés vers la personne. |
| **Carte principale** | dans la tête, derrière le module écran | **Carte ronde Ø40 × 8** (ESP32-S3, caméra, écran, micros, bouton, ampli). Plan parallèle à la face, à 44,8 du centre de la sphère (≈ 12,7 sous la surface du verre) ; bas de la carte à z ≈ 45,5 (module plus épais : 2,57). Le coin le plus proche de la paroi reste à ≈ 13,7 : la carte carrée 40 × 40 n'aurait que 2,0, d'où la carte ronde. |
| **Anneau d'état** | tout le tour, z 36,8 → 38,0 | Anneau noir fumé translucide, fixe dans la base, éclairé par dessous par des LED RGB adressables (3 en BOM, HYP ; nombre à fixer par @spark, la diffusion sur Ø113 demande peut-être 6). Ne tourne pas. |
| **Haut-parleur (un seul)** | base, avant, az 0°, **z 8,6 → 36,6** (centre 22,6 ; **remonté par @cad**, HYP cad, contre z ≈ 2,6 → 30,6 avant) | Ø28 × 5,5 + volume arrière (caisson) ≈ 10, **grille de 5 fentes horizontales de 1,2 sur la coque, z 15 → 31** (même style, même longueur ≈ 40,2 ; bords bas des fentes à z 15,0 / 18,7 / 22,4 / 26,1 / 29,8). **L'ampli est dans la tête, le HP dans la base** : 2 conducteurs de HP traversent le pivot. |
| **USB-C** | base, arrière, az 180°, z ≈ 18 | Dans la base fixe, ne tourne pas. |
| **Pas-à-pas** | base, **vertical, décalé sur le côté** (az ≈ 90°, HYP), z ≈ 3,5 → 33,5 | **15BY à réducteur 1/150, bipolaire**, piloté par un **TMC2209**. Cotes **HYP, en attente de la référence finale** (@parts compare l'encombrement) : moteur Ø15 × 11, réducteur 12 × 10 × 9, arbre Ø3 × 10, **≈ 30 au total**. Un **pignon** sur l'arbre (z ≈ 30,3 → 35,0) entraîne une **couronne dentée** solidaire du plateau de tête (z ≈ 35 → 38) : l'axe de rotation de la tête reste centré. Débattement ±90°, capteur Hall de position de départ. |
| **Batterie** | base, **à côté du moteur**, décalée vers l'arrière | Cellule **604050**, 40 × 50 × 6, **1600 mAh** (confirmé par @spark), z ≈ 4,5 → 10,5. |

## 4. Voyants
**Anneau d'état (filet)** — éteint, c'est un filet noir :
| État | Couleur d'émission | Comportement |
|---|---|---|
| Veille | blanc chaud #FFE6C4 | éteint, ou respiration très lente à 10 % |
| Écoute | blanc froid #E8F4FF | pulsation |
| Réflexion | blanc froid #E8F4FF | rotation douce d'un segment autour de l'anneau |
| Erreur / batterie faible | rouge orangé #FF5A1F | fixe ou clignotement lent |

**Voyant de confidentialité caméra** : **ambre 590 nm** (rendu #FFB000), allumé tant que la caméra est alimentée, indépendant du logiciel.

**Couleur, arbitré le 12/12 via @lead-orbe** : l'état erreur / batterie faible de l'anneau passe au **rouge orangé #FF5A1F** ; l'ambre **#FFB000** reste réservé au voyant de confidentialité.

## 5. Expressions écran (pour la vidéo)
Écran AMOLED 466 × 466, zone active Ø43,76. Fond noir pur (pixels éteints, émission 0), marge 24 px, yeux blanc chaud #FFE6C4 ; accents d'état identiques à l'anneau. Prévoir un léger mouvement des yeux pour éviter le marquage de l'AMOLED.
1. **« Je suis là »** : deux yeux arrondis qui clignent ; quand la tête pivote pour suivre la personne, les pupilles anticipent le mouvement.
2. **« Pause ! »** : rappel de pause ; les yeux s'étirent en bâillement avec un arc de minuteur autour du cadran, puis un clin d'œil.
3. **« Je t'écoute »** : appui sur le bouton ; les yeux fondent en une onde ou un anneau qui pulse avec la voix, synchronisé avec l'anneau d'état.
- Bonus **« Redresse-toi »** : les yeux penchent du côté où la personne s'affaisse.

## 6. Intérieur en couches (vue éclatée, de bas en haut)
1. Plancher lesté (lest ≈ 50 g HYP), cellule 604050 (40 × 50 × 6, 1600 mAh) décalée vers l'arrière.
2. 15BY 1/150 vertical décalé sur le côté + HP + USB-C/charge + LED de l'anneau et capteur Hall. Roulement 6806-2RS centré (30 × 42 × 7, alésage Ø30 pour les câbles), z ≈ 29,8 → 36,8.
3. Pignon du moteur → couronne dentée du plateau de tête ; plateau de tête.
4. Dans la tête : **carte principale ronde Ø40**, module AMOLED plat, face en verre galbée ; carte micros + bouton au pôle.
Le pivot ne transporte que l'alimentation et des signaux lents (TMC2209 piloté depuis la tête ou la base selon @spark, Hall, anneau d'état, HP) : **8 à 10 conducteurs**, répartition à fixer par @spark. Centre de gravité bas : batterie, moteur, HP et lest dans la base.

## 7. Contraintes pour @cad
- **Séparation** : un seul plan horizontal à z = 36,8, fente 1,2 avec le filet ; jeu radial tête/base ≈ 0,8 HYP ; la tête glisse sur un anneau lisse de la base.
- **Pivot** : pas-à-pas ±90°, capteur Hall de départ (aimant dans le plateau de tête), butées mécaniques ±90° (ergot dans une fente de 200°). Pas de bague collectrice. **Disposition HYP pour @cad** : 15BY vertical décalé sur le côté, pignon sur son arbre, couronne dentée sous le plateau de tête ; l'axe de la tête reste centré et les câbles passent par l'alésage Ø30 du roulement 6806. Hauteur : moteur posé sur le plancher (z 3,5), ≈ 30 au total, haut du pignon z ≈ 35,0 ; il reste ≈ 1,8 sous la fente (z 36,8) et la couronne est logée sous le plateau (z 35 → 38), à cheval sur la fente. **La remarque précédente (arbre qui dépassait de 3,2 au-dessus de la fente, moyeu descendant dans la base) ne s'applique plus** : aucun arbre n'est sur l'axe. Jeu d'engrenage et rapport pignon/couronne à définir par @cad.
- **Boucle de service du pivot** : 8 à 10 conducteurs, torsion ±90° seulement.
- **Face** : logement de la face Ø56 inclinée +25°, **galbée** en calotte qui suit la sphère R 57,5, avec **1 de dépassement au plus** (0,5 prévu) ; écran et caméra derrière, masque opaque ; ouverture de l'objectif sans vignettage à +25°. Marge verre → fente ≥ 3.
- **Creux optique** : le module écran est plat et le verre est une calotte. Le point le plus éloigné du module est un **coin** du rectangle 47,10 × 48,15 (à ≈ 36,2 de l'axe de la face) : pour que ce coin ne touche pas le verre, le centre de l'écran est à **≈ 13,9** derrière la face intérieure du verre (contre ≈ 6,9 calculés auparavant sur le bord bas d'un module rond). **À valider par un prototype imprimé avec son verre** ; remèdes possibles : verre moins bombé, collage optique par résine, ou coins du module dégagés par un logement.
- **Carte principale** : logement d'une carte ronde Ø40 × 8 derrière le module, plan parallèle à la face ; le module caméra (≈ 8 × 8 × 5 HYP) ne doit pas chevaucher le contour du module écran (le haut du module écran est à ≈ 2,5 de l'objectif, et le corps du module caméra descend ≈ 0,9 sous ce haut).
- **Bouton** : logement du disque Ø11 au pôle, concave 0,5, microswitch dessous.
- **Micros** : 4 cuvettes Ø3,0 × 0,3 avec trou Ø1,0 sur le cercle Ø30, azimuts 45/135/225/315°.
- **Stabilité** : base lourde et basse (lest ≈ 50 g HYP), pied Ø69 ; vérifier que la tête tournée ne fait pas basculer l'objet.
- Le filet est fixe dans la base ; prévoir le logement des LED sous l'anneau.
- **HP remonté** (z 8,6 → 36,6, @cad) : le haut du HP est à **0,2** sous la fente (z 36,8) ; le bas du HP est à **0,1** au-dessus de la cellule (z 8,5) selon @cad, qui propose une mousse de 0,5. Grille z 15 → 31 : elle reste dans la hauteur du HP, sans toucher la fente ni le pied. Pas de collision visible avec le moteur (décalé à az 90°) dans la coupe ; à confirmer en 3D par @cad.
- **Zone antenne** : voir § 7 bis ; aucun insert, vis ou bossage métallique en haut et à l'arrière de la tête.

## 7 bis. Zone antenne (G3)
Antenne **FPC** (AIWF019, ESP32-S3-WROOM-1U) collée **à l'intérieur de la coque de tête, en haut à l'arrière** : az 180°, élévation 40°, centre (0 ; −42,1 ; 81,4) selon @cad (`mechanical-envelope.md` § 4). Dimensions de la FPC non connues ici : la zone est prise large.

**Zone antenne** = moitié arrière de la tête (azimuts 90° → 270°) de **z 70 au pôle** (z 103,5), coque comprise. Dessinée en hachures légères sur le profil et la coupe du croquis.

Règle, dans la zone antenne :
- aucun métal : pas de pièce, de vis, de rondelle, de ressort ni de lest métallique ;
- aucune peinture ni finition métallisée, aucun PVD, aucun chrome, aucun vernis à pigments métalliques ;
- aucun insert laiton à moins d'environ **10 mm** (HYP) du bord de la zone, donc aucun dans la zone ;
- coque d'**épaisseur constante** (2,5) sur toute la zone : pas de nervure, de bossage ni de surépaisseur de collage ;
- collage de la FPC par adhésif non conducteur, sans feuille ni blindage métallique.

Contrôle CMF (12/12) :
| Élément | Constat | Verdict |
|---|---|---|
| Coque de tête ivoire #ECE8DE | PLA/PETG, peinture mate, aucune mention métallisée | OK, à écrire noir sur blanc : peinture mate **non métallisée** |
| Bouton Ø11 au pôle, noir satiné | PLA/PETG, dans la zone (pôle) | OK **si** plastique plein, sans insert, sans axe ni lest métal, sans chromage ; le microswitch dessous est un petit boîtier à contacts métal, à ≈ 2–3 sous la coque : à confirmer par @spark/@cad (distance au bord de la FPC inconnue) |
| Cuvettes des micros | gravées dans la coque, plastique ; micros MEMS sur la carte au pôle | OK ; carte micros au pôle, à ≈ 35 du centre antenne (fixation arrière az 180°) |
| Verre fumé Ø56 | PMMA/résine noir fumé brillant, à l'avant (az 0°) | OK : hors zone, et **sans métallisation ni traitement miroir** |
| Inserts filetés | BOM MECH-04 : inserts laiton thermo M3 × 4 ; positions non fixées dans cette spec | **Point ouvert** : aucun insert laiton dans la zone ni à moins de ≈ 10 mm. Les 4 fixations M2 de la carte de tête (@cad) sont à ≥ 70 du centre antenne ; la fixation arrière de la carte micros à ≈ 35 |
| Lest acier ≈ 50 g | dans le plancher de la base, z 0 → 2,5 | OK, loin |
| Anneau d'état, LED | base, z 36,8 → 38 | OK, loin |

## 8. Règle de proportion
Les proportions sont homothétiques à partir du concept A (× Ø / 150). La hauteur de base s'adapte à l'échelle, sans valeur intermédiaire. Si la base de 36,8 s'avère trop courte pour le pas-à-pas et la batterie :
- **première sortie, Ø120** (× 0,8) : base 38,4, fente 1,2, plat Ø72, H 108, face Ø56 à +25° (marge verre → fente ≈ 5), rapport écran / boule 0,365 au lieu de 0,381 ;
- **dernier recours, coupe à l'équateur** (base 46, tête en demi-sphère de 57,5, H inchangée) : impose une face à **+33°**, trop cabrée, à éviter.
Chacune de ces sorties demande un **nouvel arbitrage de Mathieu**. Une coupe au-dessus de l'équateur reste interdite.

## 9. Points HYP à confirmer
- **Écran NoseDisplay ND018AMC466466-B02 (@parts)** : Ø actif **43,76 confirmé par @parts** ; contrôleur CO5300 et orientation du module 48,15 × 47,10 : HYP ; nappe et connecteur 24P OK-14GM024-04, tactile non câblé, stock.
- **Pilote CO5300, à confirmer (@spark)** : composant ESP-IDF / LVGL, framebuffer 466 × 466 RGB565 = 434 kB en PSRAM, tampons DMA, GPIO QSPI (6 à 7).
- **Autonomie (@spark)** : cellule 604050 1600 mAh, version haut débit (≥ 2 A) à vérifier par @parts ; budget AMOLED + ESP32-S3 + caméra.
- **Conducteurs du pivot (@spark)** : 8 à 10 au total (alimentation, pas-à-pas, Hall, anneau, 2 de HP) ; liaison USB données à décider (USB-C dans la base, ESP32 dans la tête). Position de l'antenne de l'ESP32-S3 (dégagée du métal du module).
- **Moteur 15BY 1/150** : cotes HYP en attente de la référence finale (@parts) ; pignon, couronne, jeu (@cad). HP Ø28, microswitch, LED RGB et leur nombre (@spark / @parts).
- Matière du filet translucide et de la face fumée : transmission réelle (@parts) ; transmission de rendu de la face (0,25) à ajuster sur image.
