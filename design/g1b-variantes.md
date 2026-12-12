# orbe — G1b : variantes de face avant (écran plus grand)

**Statut : propositions à arbitrer par Mathieu** (le choix final lui revient). La spec figée specs/industrial-design.md n'est pas modifiée : ce fichier est une étude parallèle.  
Rendus : [g1b-v1.png](g1b-v1.png) · [g1b-v2.png](g1b-v2.png) · [g1b-comparatif.png](g1b-comparatif.png) · script _gen_g1b.py. Cotes en mm, rendus à la même échelle. HYP = hypothèse. Contraintes de @spark : carte principale dans la tête, 8 à 10 conducteurs dans le pivot, écran QSPI ou SPI uniquement (pas de RGB).  
Rien de l'ancien projet Sphère Ø70 mm n'est utilisé.

## 1. Les deux variantes

| | Concept A (référence figée) | **V1** — même boule Ø150 | **V2** — boule Ø115 |
|---|---|---|---|
| Module écran | 1,28" GC9A01, SPI (réf. BOM) | **D** iFuture GC9B72 2,1", SPI 4 fils ; repli premium **C** | **C** Viewe AMOLED 1,75" CO5300, QSPI |
| Ø actif écran | 32,4 | **53,3** (repli C : 43,8) | **43,8** |
| **Rapport Ø actif / Ø boule** | 0,216 | **0,355** (×1,65) ; repli C : 0,292 | **0,381** (×1,76) |
| Rapport des surfaces vues de face (écran / silhouette) | 4,7 % | **12,6 %** (×2,7) ; repli C : 8,5 % | **14,5 %** (×3,1) |
| Ø boule / centre de la sphère / H | 150 / z 60 / 135 | 150 / z 60 / 135 | 115 / z 46 / 103,5 |
| Plat de pose, base, fente, tête | Ø90, 48, 1,6, 85 | Ø90, 48, 1,6, 85 | Ø69, 36,8, 1,2, 65,5 (homothétie ×0,767 ; fente ramenée à 1,2) |
| Bouton, couronne micros | Ø14, Ø40 | Ø14, Ø40 | Ø11, Ø30 (trous Ø1,0 et cuvettes Ø3 inchangés : acoustique) |
| Verre noir fumé | Ø50 plat, +20° | **Ø68 en calotte R75**, inclinaison +23° | **Ø56 en calotte R57,5**, inclinaison +25° |
| Rapport Ø verre / Ø boule | 0,33 | 0,45 | 0,49 |
| Centre du verre (z) ; bas du verre (z) | 88,0 ; 63,2 | 89,3 ; 54,8 | 70,3 ; 41,8 |
| **Marge bord du verre → haut de la fente** (3 mm minimum) | 13,6 | **5,2** | **3,8** |
| Caméra Ø4 : position sur la face ; z | +20 ; 107 (spec figée) | +28,3 ; z 114,9 : dans la bordure noire, 3,7 mm jusqu'à l'écran actif, 3,7 mm jusqu'au bord du verre | +23,4 ; z 91,0 : 2,6 mm jusqu'à l'écran, 2,6 mm jusqu'au bord du verre |
| LED de confidentialité Ø1,5 | 4,2 mm de l'objectif | 7 mm à droite, même ligne | 6 mm à droite, même ligne |
| Coupe à z 48 (36,8 en V2) | oui | **oui**, marge 5,2 mm | **oui**, marge 3,8 mm |
| Repli équateur (base 60 en V1 ; 46 en V2) | n/a | possible seulement si la face monte à **+30°** (verre trop bas sinon) : à éviter | possible seulement à **+33°** : à éviter |

Le verre est dessiné comme un arc qui suit la sphère : face extérieure à R+0,5 (dépassement 0,5 mm, limite 1 mm). Le module écran, lui, est plat : voir le creux optique au §4.

### Point signalé par @cad (bas de l'écran à ≈ 2 mm de la coupe z 48)
Vérifié dans ma géométrie. Dans la spec figée (caméra à +20 sur la face, z ≈ 107, écran en dessous), le bas du module Ø35,6 est à z ≈ 66,8, soit 18,8 mm au-dessus de z 48 : pas de conflit. Le chiffre de @cad se retrouve si la caméra descend au centre de la face (z ≈ 88) avec l'écran dessous : bas du module à z ≈ 48,1 (écart objectif → écran 7 mm) ou 49,9 (5 mm), soit 0 à 2 mm de z 48. Cette disposition est donc à proscrire. Dans V1 et V2 la caméra passe au-dessus de l'écran, dans la bordure : bas du module à z 55,8 (V1) et z 42,6 (V2), soit 6,2 et 4,6 mm au-dessus du haut de la fente.

## 2. Écrans ronds réels (QSPI ou SPI uniquement)

Ordre : liste de @parts (A à D, bom_notes.md), puis écrans que j'ai lus moi-même (E à G). **Tout est à confirmer par @parts** ; prix et stocks relevés le 12/12/2026. Rapport = Ø actif / Ø boule.

| Réf. | Ø actif | Module (mm) | Résolution | Contrôleur | Interface | Rapport sur Ø150 | Rapport sur Ø115 | Prix | Source |
|---|---|---|---|---|---|---|---|---|---|
| 1,28" BuyDisplay ER-TFT1.28-3 (référence BOM) | 32,4 | 35,59 × 37,74 × 1,6 (nappe repliée) | 240×240 | GC9A01 | SPI 4 fils | 0,216 | 0,282 | Adafruit 6178 : 17,50 USD (https://www.adafruit.com/product/6178) | BOM @parts (bom_notes.md) ; fiche Waveshare 1.28inch LCD Module : https://www.waveshare.net/shop/1.28inch-LCD-Module.htm (Ø actif 32,4, module Ø37,5) — *lu par forma (Waveshare, Adafruit)* |
| A. BuyDisplay ER-TFT016-2, 1,6" IPS | 39,84 | 42,94 × 45,89 × 2,0 | 400×400 | ST77903 | QSPI | 0,266 | 0,346 | 7,16 USD, en stock | https://www.buydisplay.com/qspi-1-6-inch-400x400-round-circle-screen-ips-tft-display-panel-st77903 — *@parts (bom_notes.md), non relu par forma ; GRAM interne à confirmer (@spark)* |
| B. Waveshare 1.85inch Touch LCD Module | 45,68 | 55 × 55 sur PCB ; épaisseur non trouvée | 360×360 | ST77916 + CST816S (tactile I2C) | QSPI | 0,305 | 0,397 | ≈17,3–17,6 USD ; stock non lu | https://www.waveshare.com/1.85inch-touch-lcd-module.htm — *@parts (bom_notes.md), non relu par forma* |
| C. Viewe ALL-UEOL018VG-RA31-A001A, AMOLED 1,75" | 43,76 | 45,93 × 46,35 × 0,8 (dalle) ; nappe non trouvée | 466×466 | CO5300 + CST9217 (tactile) | QSPI (la fiche annonce aussi MIPI : commander la version QSPI) | 0,292 | 0,381 | 14,99 USD ; stock non affiché | https://viewedisplay.com/product/1-75-inch-466x466-round-amoled-display-with-touch-screen/ — *@parts (bom_notes.md), non relu par forma* |
| C'. NoseDisplay ND018AMC466466-B02, AMOLED 1,75" (variante de C) | 43,76 | 48,15 × 47,10 × 2,57 (avec verre) | 466×466 | CO5300 + CST9217 | QSPI (la A02 est en MIPI : commander la B02) | 0,292 | 0,381 | échantillon 15,60 USD | https://www.nosedisplay.com/products/amoled-1-75-inch-round-display-466x466-resolution-700nits-qspi-interface/ — *lu par forma (page produit)* |
| D. iFuture GC9B72 2,1" | 53,34 | ≈ Ø56,0 × 2,5 (cotes ≈ vendeur) | 360×360 | GC9B72 | SPI 4 fils | 0,356 | 0,464 | 599 INR ≈ 6,48 USD ; stock non confirmé | https://ifuturetech.org/product/gc9b72-10p-360x360-spi-2-1-inch-round-display-module/ — *@parts (bom_notes.md) ; pas de datasheet, cotes approximatives* |
| E. DisplayModule DMKDI0180F5NA, 1,8" | 45,68 | 48,08 × 49,95 × 1,94 | 360×360 | ST77916 | SPI / QSPI / MCU 8 bits | 0,305 | 0,397 | 19,00 USD (prix soldé) | https://www.displaymodule.com/products/1-8inch-round-tft-lcd-360x360-dmkdi0180f5na — *lu par forma (page produit)* |
| F. TDO TS021WVC02NP-B1323B, 2,1" (carte d'adaptation) | 53,28 | 56,18 × 59,71 ; épaisseur à lire sur le plan p.16 | 480×480 | TR230S | QSPI ou SPI 4 fils | 0,355 | 0,463 | prix non trouvé (liste similaire 10,45–14,26 USD sur china-lcdmodule.com, même référence non confirmée) | https://www.panelook.com/upload/product/89418/202511195625.pdf — *lu par forma (fiche PDF). Pilote TR230S non vérifié, à contrôler par @spark* |
| G. BuyDisplay / EastRising ER-TFT021-2-6318, 2,1" | 53,28 | 59,26 × 61,27 (visible Ø52,88) | 480×480 | LT7683 (pont graphique) | SPI 3 ou 4 fils | 0,355 | 0,463 | 36,13 USD | https://www.buydisplay.com/round-2-1-inch-480x480-tft-module-w-capacitive-touch-spi-i2c-opt-for-arduino-shield — *lu par forma (page produit)* |

Écartés (interface) :
- 2,1" 480×480 ST7701S, Waveshare ESP32-S3-Touch-LCD-2.1 / Adafruit 5792 (39,95 USD) : RGB parallèle 16 bits + SPI de configuration : interdit (incompatible avec la caméra sur ESP32-S3).
- 2,8" 480×480 ST7701, Waveshare ESP32-S3-Touch-LCD-2.8C : RGB parallèle : interdit. Aucun rond de 2,8" en SPI/QSPI trouvé.
- 1,6" 400×400 ST7797, Winstar (Ø actif 39,84 ; 42,94 × 45,89 × 1,94) : MIPI DSI : l'ESP32-S3 n'a pas de port DSI. Le 1,6" QSPI équivalent est l'option A.

Aucun rond AMOLED de 2,1" en QSPI/SPI trouvé ; le plus grand rond SPI/QSPI est le 2,1" LCD (D, F, G), le plus grand AMOLED est le 1,75" (C). Aucun 2,8" en SPI/QSPI.

**Ce que l'interface implique sur ESP32-S3** (images RGB565 pleine trame, bus à 40 MHz, protocole non compté) :
- 240×240 SPI : 115 kB, ≈ 23 ms par image ; 360×360 SPI 1 bit (D) : 259 kB, ≈ 52 ms, soit ≈ 19 images/s en pleine trame (suffisant pour des yeux animés en mise à jour partielle) ;
- QSPI à 40 MHz : 360×360 (B, E) ≈ 13 ms ; 400×400 (A) ≈ 16 ms ; 466×466 AMOLED (C) ≈ 22 ms ; 480×480 (F) ≈ 23 ms ;
- le tampon pleine trame (434 kB pour C) va en PSRAM 8 Mo ; le DMA demande des tampons partiels en SRAM interne. Le ST77903 (A) n'aurait pas de RAM graphique : rafraîchissement continu par le MCU, à confirmer par @spark ;
- GPIO : SPI 6 ; QSPI 6 à 7 (pas de rétroéclairage sur l'AMOLED) ; tactile I2C +2 à 4. Le tactile n'est pas prévu dans la spec d'orbe : prendre la version sans tactile si elle existe.

**LCD ou AMOLED derrière du verre fumé.** Un LCD rétroéclairé (D) garde un fond gris sombre allumé : sous un verre à 25 % de transmission (HYP de rendu), le cadre de l'écran peut rester visible et l'écran « éteint » ne disparaît pas complètement. L'AMOLED (C) est vraiment noir : il disparaît et seuls les yeux flottent. C'est le meilleur argument visuel pour C.
Finesse : D donne 360 px sur Ø53,3 (pas 0,148 mm, ≈ 172 ppi) ; C donne 466 px sur Ø43,8 (pas 0,094 mm, ≈ 270 ppi).

## 3. Encombrement (calcul dans _gen_g1b.py, coque 2,5 mm HYP)

**Carte principale dans la tête** (spark : ≈ 40×40×8 avec composants), dans un plan parallèle à la face, derrière le module écran. Marge = distance entre le coin le plus éloigné de la carte et la paroi intérieure de la tête.

| | V1 | V2 |
|---|---|---|
| Empilement derrière le verre | verre 2,5 + creux 7,7 + module 2,5 + réserve 3,0 | verre 2,5 + creux 6,9 + module 0,8 + réserve 2,5 |
| Marge, carte **carrée** 40×40 | **6,8 mm** | **2,0 mm** |
| Marge, carte **ronde** Ø40 (ou carrée à coins coupés) | 10,0 mm | 6,0 mm |
| Bas de la carte (z) ; haut de la fente (z) | 64,7 ; 49,6 | 46,8 ; 38,0 |
| Verdict | tient, large | tient en limite avec une carte carrée (marge sous 3 mm) : prévoir une carte ronde Ø40 ou à coins coupés |

Autres éléments de la tête : module caméra ≈ 8×8×5 derrière la bordure (il ne doit pas chevaucher le contour du module écran : le haut du module est à 1 à 3 mm de l'objectif, à vérifier par @cad) ; carte micros + bouton au pôle, reliée à la carte principale par un flex ; antenne de l'ESP32-S3 à dégager de tout métal (cadre du module écran), position de la carte à régler avec @spark.

**Base : pas-à-pas, batterie, HP, USB-C.**

| | V1 (base 48) | V2 (base 36,8) |
|---|---|---|
| Pas-à-pas | 28BYJ-48 : corps Ø28 × 19, arbre Ø5 sur ≈ 9,5, pattes à 35 mm (HYP). Alternative NEMA 8 : 20×20, corps 28 à 38 mm, trop long pour V2. | idem |
| Batterie | LiPo 2500 mAh 50×60×7,3 (Adafruit 328, BOM) | LiPo plat 40×50×6 ≈ 1000–1200 mAh (type 604050, HYP) : capacité divisée par 2 environ |
| Lest acier | Ø70 × 3,3 ≈ 100 g | Ø56 × 2,5 ≈ 50 g |
| Empilement : moteur z → bout d'arbre z | 14,1 → 42,6 | 11,5 → 40,0 |
| Bout d'arbre vs fente (z 48 / 36,8) | **5,4 mm de marge** | **dépasse de 3,2 mm** : le moyeu de la tête descend dans la base (manchon), faisable mais à dessiner |
| HP Ø28 × 5 + volume arrière ≈ 10, devant le moteur | tient | tient, plus serré |
| Roulement de pivot 6806-2RS Ø42, alésage Ø30 (BOM MECH-01) | tient | tient, mais n'est plus concentrique avec le moteur Ø28 : arbre central ou moteur décalé avec courroie, à trancher par @cad |

Si V2 ne tient pas en base 36,8 : la coupe à l'équateur (base 46) donne l'air manquant, mais impose une face à +33° (trop cabrée) ou un verre plus petit. L'autre sortie est Ø120 (rapport 0,365 avec C, base 38,4, soit +1,6 mm).

## 4. Risques

- **Creux optique (V1 et V2)** : le module est plat, le verre est une calotte. Pour que le bord du module ne touche pas le verre, le centre de l'écran est à **7,7 mm** (V1) et **6,9 mm** (V2) derrière le verre. Les yeux flottent derrière une bulle et la parallaxe se voit de côté. Remèdes : verre moins bombé (rayon 2R : creux 3,8 / 3,4 mm, mais la face est alors creusée de 4,2 / 3,8 mm sous la sphère au centre) ou collage optique par résine (à tester). **À valider en premier par un prototype imprimé avec son verre.**
- **V1, écran D** : aucune datasheet, cotes « ≈ » du vendeur, stock non confirmé, contrôleur GC9B72 peu documenté (pilote ESP-IDF à vérifier). LCD : fond non noir derrière le verre fumé. Repli : C (rapport 0,29, soit ×1,35 par rapport à A).
- **V2, écran C** : épaisseur 0,8 = dalle nue (la version Nose avec verre fait 2,57) ; nappe non cotée ; version QSPI à commander. Autonomie divisée par 2 environ : à chiffrer par @spark. AMOLED : risque de marquage sur des yeux fixes, prévoir un léger mouvement.
- **V2, fabrication** : coque Ø115 à parois fines, moins de place autour du moteur ; le verre Ø56 sur R57,5 est plus galbé (flèche 7,3 mm contre 8,2 pour V1 avec Ø68).
- **Face en verre** : calotte à fabriquer (PMMA thermoformé ou usiné), plus cher qu'un disque plat.

## 5. Recommandation

Je recommande **V2** (Ø115 avec C, AMOLED 1,75"). Rapport écran/boule 0,38 contre 0,36 pour V1 (surface vue de face ×1,15), noir parfait derrière le verre fumé, 466 px, QSPI. V1 ne se justifie que si Mathieu tient à la boule Ø150 : D donne le plus grand écran (Ø53,3) mais sans datasheet et en LCD, et il n'apporte que ×1,65 le rapport de A contre ×1,76 pour V2, sur une boule dont le volume est 0,45 fois celui de V1. Le point dur de V2 est la base de 36,8 (arbre qui entre dans la fente, batterie ≈ 1000 mAh) : si @cad ne tient pas, passer à Ø120 plutôt que remonter la coupe. **Choix final : Mathieu**, après validation des modules par @parts, de l'interface par @spark et de l'empilement par @cad.

## 6. À confirmer
- @parts : cotes réelles des modules retenus (épaisseur et nappe de C, datasheet de D), version QSPI de C, avec ou sans tactile, prix et stock.
- @spark : pilote ESP-IDF pour GC9B72 (D) et CO5300 (C), GPIO, antenne et carte ronde Ø40, autonomie avec ≈ 1000 mAh en V2.
- @cad : creux optique et forme du verre (calotte ou plus plat), moyeu qui descend dans la base en V2, chevauchement module caméra / module écran, roulement et moteur.
