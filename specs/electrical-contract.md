# orbe — contrat électrique (G2, proposition)

**Statut : G2 PROPOSITION, non figée** (validation Mathieu requise avant G3 : schéma KiCad, placement). Rév. B (V2), 12/12/2026 ~12h05 (UTC+7, Bangkok). V2 décidée par Mathieu (11h53–11h54) : boule Ø115, base 36,8, AMOLED 1,75" QSPI, batterie ≈ 1000 mAh, carte tête ronde Ø40.
Propriétaire : @spark. Lecture seule : `bom_prelim.csv` / `bom_notes.md` (@parts), `industrial-design.md` et `design/g1b-variantes.md` (@forma). @cad : `mechanical-envelope.md` pas encore livré.
Projet indépendant de « Sphère Ø70 » : rien n'en est lu ni repris.
Convention : **HYP** = hypothèse non sourcée, à mesurer ou à confirmer. **[fiche]** = valeur lue en ligne le 12/12 (extrait de datasheet ou page vendeur ; les PDF TI/Espressif n'ont pas été relus en entier). **[BOM]** = `bom_notes.md`. Validateur composants : **@parts** (MPN ci-dessous = lignes de `bom_prelim.csv` sauf mention « à ajouter »).

## 0. Proposition G2 — à valider par Mathieu

**V2** : boule Ø115 (H 103,5), base 36,8, AMOLED Viewe 1,75" 466×466 QSPI (CO5300 à confirmer), batterie ≈ 1000 mAh, carte tête ronde Ø40.

| Décision | Proposition |
|---|---|
| Carte principale | **dans la tête** (ESP32-S3-WROOM-1-N16R8, caméra, AMOLED, ampli) ; base = charge, batterie, HP, anneau, moteur |
| Pivot | **10 conducteurs actifs + 4 GND = 14 contacts** (prototype : 2 × JST-SH 6 fils = 12 fils) ; inchangé en V2 |
| Écran | AMOLED QSPI : SCK, CS, D0–D3 ; RST lié à EN ; TE optionnel sur IO46 ; pas de rétroéclairage (AO3400A et 39 Ω retirés, en variante LCD seulement) |
| GPIO | **marge 1 sans TE, 0 avec TE** ; D3 sur IO3 (strapping, pull-up 10 kΩ sur CS, dalle désélectionnée au reset) ; IO46 libre ou TE ; tactile non câblé (INT/RST possibles sur l'expandeur) |
| Alimentation | BQ24074 ICHG 0,5 A (= 0,5 C) ; 3V3 tête par buck-boost 2 A ; VMOT 8 V par TPS61088 sans interrupteur de charge ; expandeur I²C ; Rsense 2 × 0,75 Ω ; moteur 15BY 1/150 |

**Autonomie V2** (3145 mWh utilisables, visage sombre, HYP) : veille **24 h**, écoute **6,2 h**, streaming **2,4 h**, audio **2,9 h**, mouvement **1,6 h**, profil pondéré **≈ 4,9 h** (rév. A, 2500 mAh : 11,0 h).

**Risques principaux**
1. **Pic ≈ 2,0 A à 3,0 V = 2 C** sur 1000 mAh : une cellule 604050 standard est donnée pour 1 C continu [fiche LNC604050]. Spécification minimale recommandée en 6.1.
2. **Base 36,8 mm** : moteur 15BY ≈ 30 mm, arbre qui dépasse de 3,2 mm dans la fente (moyeu de tête dans la base), cellule ≈ 6 mm, carte base, HP, USB-C : encombrement serré ; longueur libre de la boucle du pivot réduite.
3. **Carte Ø40** : simple face impossible (≈ 80 % de la surface avant passifs) ; double face nécessaire ; antenne PCB derrière une dalle AMOLED de 46 mm.
4. Rails AMOLED du module Viewe non lus (fiche derrière un captcha) : ELVDD/ELVSS générés par le module selon le module équivalent NoseDisplay, à confirmer.

**À valider** : carte dans la tête ; 14 contacts ; expandeur I²C ; AMOLED QSPI sans tactile ; couleur du voyant de confidentialité (blanc ou ambre) ; spécification de décharge de la cellule ; carte tête double face.

## 1. Décisions G2 (résumé)

| # | Décision | Justification |
|---|---|---|
| D1 | **Carte principale dans la TÊTE** : ESP32-S3, caméra, écran, couronne de 4 micros, bouton, voyant de confidentialité, ampli MAX98357A | Les bus rapides et nombreux (DVP, écran, PDM) restent sur une seule carte ; le pivot ne passe que l'alimentation et des signaux lents (arbitrage Mathieu 11h37). |
| D2 | **Base** : BQ24074 + batterie + USB-C + HP + anneau LED + moteur + TMC2209 + boost VMOT + Hall | Masse basse, bruit de commutation (boost, moteur) loin de l'antenne et des micros. |
| D3 | **Pivot : 10 conducteurs actifs + 4 retours/gardes = 14 contacts** (section 4) | Leviers a, b, d retenus ; levier c (Hall via le TMC) invalide. |
| D4 | Moteur **15BY 1/150** (30 Ω, 150 mA/phase) + **TMC2209-LA-T en UART seul** + **boost TPS61088 8 V** | VM min du TMC 4,75 V > Li-ion 3,0–4,2 V. |
| D5 | **3V3 tête : buck-boost classe TPS63802 (2 A)**, pas d'AP2112K | AP2112K : dropout et dissipation hors budget (section 6.2). |
| D6 | Écran V2 : **AMOLED Viewe 1,75" 466×466 QSPI** (ALL-UEOL018VG-RA31-A001A, CO5300 à confirmer) ; pas de rétroéclairage ; GC9A01 SPI = variante LCD ; RGB parallèle exclu | Choix Mathieu 11h53 ; bilan GPIO (section 9). |
| D7 | Audio : **4 × MSM261DDB019 PDM** sur I2S0, ampli MAX98357A sur I2S1, **AEC logiciel** (ESP-SR) | Décision Mathieu 11h29. |
| D8 | **Expandeur I²C 8 bits** (classe PCA9554) dans la tête | Sans lui, le WROOM-1 est saturé (section 9). |
| D9 | Anneau d'état : **N = 8 LED adressables dans la base**, VDD = VSYS, tampon 74AHCT1G125 | Section 6.5. |
| D10 | **V2** : boule Ø115, base 36,8, batterie **≈ 1000 mAh**, carte tête **ronde Ø40 double face** | `design/g1b-variantes.md` ; sections 5.1, 6.1, 10. |

## 2. Choix SoC

**ESP32-S3-WROOM-1-N16R8** (C2913202, MCU-01) : Wi-Fi 4 + BLE 5, PSRAM octale 8 Mo (tampons caméra, framebuffer, ESP-SR), interface DVP (LCD_CAM), I2S PDM RX multi-lignes, USB natif (GPIO19/20), antenne PCB. Suit le choix de @parts. Alternatives écartées : WROOM-1U (antenne externe, option BOM, stock LCSC 8) ; ESP32-P4 (MIPI-CSI/DSI, sans Wi-Fi : il faudrait un compagnon C6, seule porte de sortie si l'écran passe en RGB parallèle, section 9).
Courants **[fiche ESP32-S3]**, alim 3,3 V : pic TX 340 mA (802.11b 1 Mb/s, +21 dBm), 291 mA (g 54 Mb/s), 283 mA (n HT20 MCS7) ; RX 95 mA ; modem-sleep 240 MHz, deux cœurs en WAITI : 32,9 mA (périphériques coupés) à 47,6 mA (tous actifs) ; light-sleep 240 µA (hors PSRAM). @parts cite 355 mA (attribut LCSC) : on dimensionne sur 450 mA avec CPU et PSRAM (HYP).

## 3. Synoptique (source Mermaid)

Le synoptique visuel est `specs/synoptique.svg` / `.png` (régénéré à 11h56 : 14 contacts, AMOLED QSPI). La source Mermaid ci-dessous fait foi pour les liaisons.

```mermaid
flowchart LR
  subgraph BASE["BASE FIXE (z 0-36,8 en V2)"]
    USBC["USB-C CC 5,1k + USBLC6"] -->|"VBUS 5 V"| CHG["BQ24074 power-path ICHG 0,5 A ILIM 1 A TS 10k"]
    BAT["LiPo ~1000 mAh + PCM"] <-->|"VBAT 3,0-4,2 V"| CHG
    CHG -->|"VSYS 3,0-4,4 V"| BOOST["TPS61088 VMOT 8 V"]
    CHG -->|"VSYS"| LDOB["LDO 3V3_B"]
    CHG -->|"VSYS"| RING["Anneau 8 x WS2812B + 74AHCT1G125"]
    BOOST -->|"VM 8 V"| TMC["TMC2209 Rsense 0,75 ohm x2"]
    TMC -->|"2 phases 150 mA"| MOT["Moteur 15BY 1/150"]
    LDOB -->|"3V3_B"| TMC
    LDOB -->|"3V3_B"| HALL["DRV5032FA + aimant"]
    AMPOUT["HP 28 mm 8 ohm"]
  end
  subgraph PIVOT["PIVOT +/-90 deg : 2 x JST-SH 6 fils (12) ou FPC 14 contacts"]
    FLEX["VSYS x2, GND, SPK+/-, USB D+/D-, UART, HALL, VMOT_EN, RING"]
  end
  subgraph TETE["TETE PIVOTANTE"]
    BB["TPS63802 3V3 2 A"] -->|"3V3"| ESP["ESP32-S3-WROOM-1-N16R8"]
    EXP["Expandeur I2C"] <-->|"I2C"| ESP
    ESP -->|"DVP 8 bits + XCLK + SCCB"| CAM["OV2640 FPC 24"]
    ESP -->|"QSPI SCK CS D0-D3 + TE"| LCD["AMOLED 1,75 pouce CO5300 FPC 24"]
    MICS["4 x MSM261DDB019 couronne"] -->|"PDM CLK + 2 DATA"| ESP
    ESP -->|"I2S1 BCLK LRCLK DOUT"| AMP["MAX98357A"]
    BTN["Bouton pole + BOOT"] -->|"GPIO0"| ESP
    PRIV["LED confidentialite sur 3V3_CAM"] --- CAM
  end
  CHG ==>|"VSYS"| FLEX
  FLEX ==>|"VSYS"| BB
  AMP ==>|"SPK+ SPK- 8 ohm"| FLEX
  FLEX ==>|"SPK+ SPK-"| AMPOUT
  USBC -.->|"USB D+ D-"| FLEX
  FLEX -.->|"USB D+ D- GPIO19/20"| ESP
  ESP -.->|"UART 1 fil"| FLEX
  FLEX -.->|"UART"| TMC
  ESP -.->|"VMOT_EN"| FLEX
  FLEX -.->|"EN"| BOOST
  HALL -.->|"HALL 3V3_B"| FLEX
  FLEX -.->|"HALL"| EXP
  ESP -.->|"RING 3V3"| FLEX
  FLEX -.->|"RING"| RING
```

## 4. DÉCISION G2 : ESP32 dans la tête ou dans la base

### 4.1 Comparaison

| Critère | **A. ESP32 dans la TÊTE (recommandé)** | B. ESP32 dans la BASE |
|---|---|---|
| Caméra DVP | sur place (carte tête) | 14 fils DVP + 2 alim dans le pivot (XCLK/PCLK 20 MHz sur ~200 mm : CEM, intégrité) |
| Écran | sur place | 4–7 fils SPI/QSPI + BL + RST dans le pivot |
| 4 micros PDM + bouton | sur place (couronne) | CLK 2,4 MHz + 2 DATA + 3V3_MIC + BTN dans le pivot |
| Antenne Wi-Fi | tête, en haut, loin batterie/moteur/HP | collée à la batterie, au moteur et au HP : à proscrire |
| Contacts de pivot | **14** (10 actifs + 4 GND) | ≈ 14 DVP/SCCB + 6 écran + 5 micros/bouton + 4 alim/GND ≈ **30 à 34** |
| Signaux rapides dans le flex | USB FS 12 Mb/s, PDM non (reste en tête), sortie classe D | DVP 20 MHz, SPI 40 MHz, PDM 2,4 MHz |
| Complexité de câblage | faible | impraticable avec un câble souple |

**Conclusion : A.** B est écarté (≈ 2,3 × plus de conducteurs, bus rapides dans un câble en torsion, antenne à côté de la batterie).

### 4.2 Liste des fils du pivot (ESP32 tête, levier par levier) — inchangée en V2

Leviers : **(a) retenu** : MAX98357A dans la tête, 2 fils SPK± au lieu de 3 fils I2S. **(b) retenu** : TMC2209 piloté en UART seul (VACTUAL pour le mouvement, TOFF=0 / IHOLD_IRUN pour couper), donc ni STEP, ni DIR, ni ENN dans le pivot (MS1/MS2 à GND = adresse 0). **(c) invalidé** : le TMC2209 n'a aucune entrée libre lisible (MS1/MS2 sont l'adresse UART échantillonnée à la mise sous tension, SPREAD inverse le mode de hachage, DIAG/INDEX sont des sorties) ; Hall = 1 fil, ou 0 fil si le Hall passe côté tête avec un aimant fixe dans la base (demande @cad, section 12). **(d) retenu** : USB D+/D− de l'USB-C de la base vers GPIO19/20 pour flasher et CDC.

| N° | Signal | Sens | Niveau / courant | Remarque |
|---|---|---|---|---|
| 1 | GND | – | retour | garde USB, bord du câble |
| 2 | VSYS | base → tête | 3,0–4,4 V, pic **812 mA** à 3,7 V (**939 mA** à 3,2 V) | doublé (courant) |
| 3 | VSYS | base → tête | idem | doublé |
| 4 | GND | – | retour | |
| 5 | SPK+ | tête → base | classe D BTL, 0,35 A RMS à 1 W / 8 Ω | paire torsadée avec SPK− |
| 6 | SPK− | tête → base | idem | |
| 7 | USB_DP | USB-C → tête | FS 12 Mb/s, 3,3 V | paire torsadée |
| 8 | USB_DN | USB-C → tête | idem | |
| 9 | UART_TMC | bidirectionnel | 3,3 V, 115,2–500 kb/s HYP | TX et RX sur le même fil, 1 kΩ série côté TMC |
| 10 | HALL | base → tête | 3V3_B push-pull, 1,6 µA | lu par l'expandeur |
| 11 | VMOT_EN | tête → base | 3,3 V, EN du TPS61088 (pull-down 100 kΩ en base) | |
| 12 | RING_DATA | tête → base | 800 kb/s, 3,3 V | tamponné en base |
| 13 | GND | – | retour | |
| 14 | GND | – | retour/garde | |

Récapitulatif : **10 conducteurs actifs** (VSYS ×2, SPK ×2, USB ×2, UART, HALL, VMOT_EN, RING) **+ 4 GND = 14 contacts.** Objectif Mathieu/@cad (≈ 8–10 actifs) atteint ; en dessous : −1 si le Hall passe en tête, −2 si l'USB ne traverse pas (flash par pastilles de service + OTA, déconseillé).
Chute dans le pivot (HYP, 2 conducteurs VSYS et 2 GND en parallèle, 32 AWG 0,54 Ω/m × 0,2 m = 0,11 Ω par fil) : ≈ 0,10 V au pic à 3,2 V. Négligeable.

**Câbles proto (12h19)** : JST A06SR06SR30K102A, 101,6 mm, **inversés (broche 1 ↔ broche 6)** : les embases côté tête sont câblées en miroir de celles de la base, pour que chaque signal arrive sur le même net.

### 4.3 Type de liaison et durée de vie

| Option | Contacts | Avis |
|---|---|---|
| **A. 2 × câbles JST-SH 6 fils, 200 mm (MECH-02, 41015488)** + 2 × SM06B-SRSS (MECH-02B) | 12 fils = les 10 actifs + 2 GND | **Prototype : recommandé** (déjà en BOM, refaisable à la main, torsion tolérée). Paires SPK et USB torsadées, boucle de service ≥ 80 mm de fil libre autour de l'axe (**V2 : à revérifier, volume réduit, section 5.1**), passage dans l'alésage Ø30 du roulement 6806. 1 A max par contact JST-SH [BOM]. |
| B. FPC polyimide 14 contacts, pas 0,5, **spirale (clock-spring) ~1,5 tour** | 14 | Amélioration (CEM : 4 GND, rendu vidéo). Pas de FFC PET standard (fatigue). Cu **35 µm** minimum pour 0,47 A par conducteur VSYS (0,35 mm de large) ; longueur développée ~200 mm. Cu de 18 µm : densité de courant trop haute (HYP). |
| C. Micro-coax | 10+ | Rigide, cher, brasure manuelle : écarté. |

Un FPC droit en torsion est mauvais : déformation de bord ε ≈ w²θ²/(8L²) = 0,24 % pour w = 7,5 mm, θ = 90°, L = 80 mm (limite fatigue du cuivre ED ≈ 0,2 %, HYP) ; la spirale travaille en flexion. Fil souple torsadé (option A, w ≈ 6 mm) : ε ≈ 0,17 %, faible pour un toron.
**Durée de vie visée : ≥ 100 000 cycles ±90°** (suivi de personne : ~2 000 mouvements/jour HYP → ~50 jours) ; spirale FPC > 10⁶ cycles (HYP, à valider par essai). Rotation limitée par butées mécaniques @cad à ±100° (fente 200°) et logiciel ±90°.

### 4.4 Risques CEM et alim du pivot
- **Sortie classe D filterless sur ~200 mm** (levier a) : ferrite 600 Ω@100 MHz (≥ 1 A) en série sur SPK+ et SPK− + 1 nF vers GND, côté ampli (dans la tête), sur les deux sorties ; paire torsadée flanquée de GND. Fréquence de commutation et spread-spectrum du MAX98357A : HYP, à relever sur fiche. Mesure d'émissions à faire sur prototype.
- **USB FS dans le fil** : 12 Mb/s, stub court devant la longueur d'onde ; ESD USBLC6-2SC6 (PWR-03) au connecteur ; 2e TVS USB côté tête recommandée (à ajouter).
- **PDM 2,4 MHz** reste dans la tête (aucun signal d'horloge audio dans le pivot).
- **Bruit moteur/boost vers micros** : boost et moteur en base ; micros coupés pendant le mouvement (firmware) ; micros alimentés par 3V3_MIC filtré.
- Tous les signaux lents du pivot ont un 100 Ω série côté émetteur (HYP).

## 5. Partition base / tête

| Bloc | Lieu | Référence | Note |
|---|---|---|---|
| ESP32-S3 + antenne PCB | tête | MCU-01 | antenne en **bord de carte, en haut/arrière** (az 180°), keepout cuivre/composants conforme au guide Espressif (cote non lue, **NON TROUVÉE** [BOM], à relever en G3) ; le plus loin possible de la batterie, du HP, du moteur (Ø115 : distances réduites) ; pas de vis/insert/métal près de l'antenne ; **pas de dalle ni de couronne micros devant ou sous l'antenne** (@cad) |
| Caméra | tête | CAM-01/02 | az 0°, +20 mm au-dessus de l'écran (@forma) |
| Écran | tête | V2 : AMOLED Viewe 1,75" (C) + connecteur FPC 24 contacts (à ajouter) ; variante LCD : DSP-01/02/03 | sous la caméra, **hors de la zone d'antenne** ; module 45,93 × 46,35 × 0,8, plus grand que la carte Ø40 |
| 4 micros + bouton pôle | tête (carte couronne séparée ; Ø30 en V2) | AUD-01/05/06 | liaison couronne ↔ carte tête : FFC 6 contacts (3V3_MIC, GND, CLK, DATA0, DATA1, GND) ; le bouton du pôle est câblé par 2 fils/pastilles séparés (GPIO0 + GND, voir section 9) |
| Ampli + sorties filtrées | tête | AUD-02 | alimenté par VSYS_AMP (ferrite + 22 µF + 100 nF), isolé du boost VMOT |
| Voyant de confidentialité | tête | à ajouter | sur 3V3_CAM, section 6.3 |
| HP Ø28 8 Ω, avant az 0° | **base** | AUD-03/04 | base V2 36,8 : position à revoir (@cad) |
| USB-C, arrière az 180° | **base** | PWR-02/03 | |
| Chargeur, batterie ≈ 1000 mAh | **base** | PWR-01/09 ; cellule V2 à sourcer (PWR-08 = Adafruit 328 2500 mAh, 50 × 60 × 7,3, trop grande) | plancher lesté |
| Moteur 15BY, TMC2209, TPS61088, Hall | **base** | MOT-01…07 | moteur et boost à l'opposé de l'USB-C ; Hall + aimant Ø3×1 au zéro |
| Anneau d'état 8 LED, filet au-dessus de la coupe (z 36,8 en V2) | **base** (fixe) | UI-01 | pas de fil de puissance dans le pivot |

Fixation Hall : aimant sur le moyeu de tête, Hall (DRV5032FADBZR, push-pull, ±4,8 mT) sur la carte de base à ≤ 6 mm HYP.

### 5.1 V2 : encombrement base 36,8 mm (risque)
Cotes V2 [`design/g1b-variantes.md`] : base **36,8**, plat de pose Ø69, fente 1,2, tête 65,5 ; le moyeu de la tête descend dans la base.
- **Moteur 15BY 1/150** : ≈ 30 mm de haut, arbre compris [BOM] ; @forma calcule un bout d'arbre à z 40,0, soit **3,2 mm au-dessus de la fente** : le moyeu descend dans la base. Le moteur reste le 15BY (décision acquise), mais l'empilement vertical est saturé.
- **Cellule ≈ 1000 mAh** : type 604050, ≈ 40 × 50 × 6 (HYP @forma ; une 604050 relevée fait 6,2 × 50,5 × 52 PCM compris [fiche LNC604050]). À poser à plat sur le fond, hors de la zone du moyeu et du moteur.
- **Carte base** (BQ24074, TPS61088 + inductance 6 × 6, TMC2209, 2 × JST-SH, USB-C) : à placer en périphérie, composants bas (≤ 3 mm HYP) sous ou à côté de la cellule ; USB-C mid-mount.
- **Boucle du pivot** : la longueur libre ≥ 80 mm était posée pour la boule Ø150. En V2, l'espace autour de l'axe est réduit par le moyeu descendant : longueur libre disponible **à chiffrer par @cad**. Si < 60 mm HYP, la torsion se concentre : passer à la spirale FPC (option B) ou raccourcir la course utile.
- Roulement 6806-2RS (Ø42) : tient, mais n'est plus concentrique avec le moteur (moteur décalé ou arbre central, choix @cad).

### 5.2 V2 : carte tête ronde Ø40 (faisabilité)
Surface Ø40 = **1257 mm² par face**, 2513 mm² en double face. Contour final : @cad (contrat Z/Ø non reçu). Surfaces des composants principaux, courtyards compris (HYP, cotes boîtiers + 0,5 mm) :

| Composant | Surface (mm²) | Face proposée |
|---|---|---|
| ESP32-S3-WROOM-1 (25,5 × 18) | 459 | dessus, antenne au bord arrière/haut |
| Buck-boost 3V3 + L + condensateurs | 80 | dessous |
| MAX98357A + ferrites + condensateurs | 96 | dessous |
| FPC caméra 24P | 68 | dessus, bord avant |
| FPC AMOLED 24P | 68 | dessus, bord avant |
| FPC couronne micros 6P | 28 | bord |
| 2 × JST-SH 6P pivot (SM06B-SRSS) | 108 | dessous, bord bas |
| Expandeur I²C | 30 | dessous |
| 2 LDO caméra + interrupteur de charge | 36 | dessous |
| ME6211 micros + ferrite, TVS USB | 24 | dessous |
| **Total principaux** | **≈ 996** | **≈ 79 % d'une face avant passifs** |

Avec passifs, boutons BOOT/RESET, points de test et dégagements (≈ +250 mm² HYP), le total ≈ 1250 mm² remplit une face : **simple face impossible ; double face faisable** (≈ 50 % des deux faces).
- **Antenne** : la dalle AMOLED (45,9 × 46,4) couvre toute la carte Ø40 placée derrière elle. L'antenne PCB doit dépasser du contour de la dalle vers l'arrière/haut, ou être déportée. À trancher avec @cad sur la position relative carte/dalle.
- Options si Ø40 double face ne tient pas :

| Option | Gain / coût | Avis |
|---|---|---|
| Ø40 double face, WROOM-1 | référence | **recommandée** |
| Carte Ø44–46 (encore sous la dalle de 46, mais +20 à 30 % de surface) | +330 à 400 mm² | si @cad confirme la marge coque (Ø40 rond : marge 6,0 mm [`g1b-variantes.md`]) |
| WROOM-1U (19,2 × 18) + antenne déportée | −113 mm², antenne placée hors de la dalle | option antenne ; stock LCSC 8 [BOM] |
| ESP32-S3-MINI-1 (15,4 × 20,5) | −143 mm² | **écarté** : PSRAM 2 Mo quad max, flash 8 Mo max [fiche MINI-1], insuffisant pour caméra + framebuffer 434 Ko + ESP-SR |
| Carte fille (alim ou connecteurs) | libère ≈ 200 mm² | dernier recours : un connecteur et un flex de plus |

## 6. Chaîne d'alimentation

### 6.1 Charge et protection (base)
- **BQ24074RGTR** (PWR-01) : power-path, VOUT_REG 4,4 V [fiche], charge linéaire. **ICHG = 0,5 A (0,5 C sur 1000 mAh en V2 ; 0,2 C sur 2500 mAh en rév. A)** : R_ISET = K_ISET/I = 890 AΩ / 0,5 A = **1,78 kΩ** (K_ISET déduit des bornes fiche RISET 590–8900 Ω pour 1,5–0,1 A). **ILIM = 1,0 A** : R_ILIM = K_ILIM/I = 1610 AΩ / 1,0 A = **1,62 kΩ** (K_ILIM typ. 1610 AΩ [fiche] ; R_ILIM ≥ 1100 Ω). Mode EN2 = H, EN1 = L (limite programmée par R_ILIM).
- **TS = 10 kΩ fixe** (décision 11h46, pack sans NTC) : charge sans supervision de température, compensée par ICHG ≤ 0,5 C. Recommandé : NTC 10 kΩ collé sur la cellule (2 fils, base seulement) à la place de la résistance fixe.
- **Protection** : PCM intégré du pack ; pas de DW01A sur carte (empreinte DNP possible si cellule nue).
- **V2, cellule ≈ 1000 mAh** : pic ≈ **2,0 A à 3,0 V**, soit **2 C** (section 10). Une 604050 standard est donnée pour **1 C continu** max [fiche LNC604050, exemple relevé] : insuffisant si le pic dure. **Spécification minimale recommandée pour @parts** : décharge continue ≥ 2 A (2 C), impulsion ≥ 3 A pendant 10 ms (pics Wi-Fi TX) ; PCM : surintensité ≥ 3 A en continu, ≥ 4 A en impulsion, tenue en tension inverse et court-circuit ; idéalement NTC. Si la cellule retenue ne tient que 1 C : gros condensateur de maintien sur VSYS (≥ 470 µF HYP) et sérialisation firmware des pics (pas de TX + moteur + HP simultanés), à valider au banc par la chute de VBAT. **→ Décision 12/12 : cellule 1C retenue, règles en 6.6.**
- USB-C : CC1/CC2 5,1 kΩ ×2 (PAS-R03), USBLC6-2SC6, VBUS vers BQ24074 (tolère 28 V, OVP 10,5 V [fiche]).
- Charge : P_IN ≈ 3,2 W (0,635 A à 5 V), dissipation chargeur ≈ 0,73 W (HYP), durée ≈ 2,4 h pour 1000 mAh en V2 (≈ 5,5 h pour 2500 mAh) (HYP). **Pas de DPPM profond** : si la source USB ne donne que 500 mA, VSYS s'effondre au pic ; à tester (ILIM 1 A suppose une source ≥ 1,5 A).

### 6.2 Rails
| Rail | Source | Charges | Dimensionnement |
|---|---|---|---|
| VSYS 3,0–4,4 V | sortie BQ24074 (4,4 V USB branché, VBAT sinon) | tout | pic batterie 1610 mA à 3,7 V, 1986 mA à 3,0 V (V2) (tous pics coïncidents : HYP, section 10) ; PCM : voir spécification 6.1 |
| **3V3 tête** | **buck-boost classe TPS63802** (2 A, à ajouter par @parts ; remplace PWR-04 AP2112K) | ESP32, caméra, AMOLED, micros, LED | charge max ≈ 540 mA (HYP), marge ×3,8 ; η 0,90 ; **AP2112K écarté** : à VSYS = 4,4 V (USB), 1,1 V × 0,5 A = 0,55 W dans un SOT-23-5, et dropout 250 mV > VSYS − 3,3 V sous 3,55 V |
| 3V3_MIC | ME6211C33 (PWR-05), EN = MIC_EN, ferrite GZ2012D601TF (PWR-06) en entrée | 4 micros, 4 × 0,75 mA [BOM] | 10 µF + 100 nF par micro |
| 3V3_CAM | interrupteur de charge (EN = CAM_EN) sur 3V3 | LDO 2V8 (AVDD), LDO 1V3 (DVDD), LED de confidentialité | AVDD/DVDD : 2 LDO 200 mA classe TLV700xx (à ajouter) ; DOVDD **toujours sur 3V3** (évite le blocage du bus SCCB partagé quand la caméra est coupée) |
| 3V3_B (base) | ME6211C33 (2e exemplaire, à ajouter) depuis VSYS | VIO du TMC2209, Hall | < 5 mA |
| VMOT 8 V | **TPS61088RHLR** (MOT-03) depuis VSYS | TMC2209 (VM) | section 7 |
| **3V3_DISP** (VCI + IOVCC AMOLED) | 3V3 tête par interrupteur de charge (DISP_EN = expandeur P4, pull-down) + 10 µF + 100 nF | dalle AMOLED | coupure complète en veille ; séquence d'allumage/extinction CO5300 à respecter (@forge) ; section 6.4 |
| VSYS_AMP | VSYS par ferrite GZ2012D601TF + 22 µF + 100 nF | MAX98357A | séparé du boost VMOT ; Pout max ≈ 0,8 W à VSYS = 3,7 V (limite Vpk ≈ VDD), 1 W seulement si VSYS ≥ 4,0 V |

### 6.3 Voyant de confidentialité (matériel)
LED blanc chaud + R sur **3V3_CAM**, après l'interrupteur de charge piloté par CAM_EN (sortie d'expandeur, pull-down 10 kΩ : caméra coupée au démarrage). Les LDO AVDD et DVDD n'ont d'entrée que sur 3V3_CAM : **aucun firmware ne peut alimenter le capteur avec la LED éteinte**. Limites : LED ouverte non détectée ; le sensing du courant LED (ADC) est optionnel. Vf d'une LED blanche (2,8–3,6 V) laisse 0–0,5 V sous 3,3 V : @parts doit choisir une LED à Vf max ≤ 3,0 V ; R = (3,3 − Vf)/3 mA ≈ 100–150 Ω (HYP, à régler à l'essai). **Décision 12/12 (lead-orbe) : LED AMBRE, Vf ≈ 2,0 V, R ≈ 430–470 Ω pour ≈ 3 mA** (remplace la LED blanche ci-dessus).

### 6.4 Écran AMOLED V2 : rails et consommation
Module **Viewe ALL-UEOL018VG-RA31-A001A**, 1,75", 466×466, CO5300 + tactile CST9217, 700 cd/m², 45,93 × 46,35 × 0,8, interface MIPI/QSPI (commander la version QSPI) [page Viewe, lue le 12/12]. **La fiche Viewe n'a pas pu être téléchargée (captcha)** : brochage et rails vérifiés sur des modules équivalents.

**Rails**
| Rail | Valeur | Source | Dans orbe |
|---|---|---|---|
| VCI (VCC analogique) | 2,7–3,6 V pour le CO5300 [fiche CO5300 V0.00] ; 2,8–3,3 V sur module [NoseDisplay B02] | entrée | **3V3_DISP** |
| IOVCC (VDDI logique) | 1,65–3,3 V [fiche CO5300] ; 1,8–3,3 V [NoseDisplay B02] | entrée | **3V3_DISP** (même niveau que l'ESP32) |
| ELVDD / ELVSS | +3,3 V / −3,3 V côté dalle [fiche module AMOLED CO5300 2,06"] | **générés par le module** : le CO5300 a des élévateurs internes et des LDO BVP3D (I_ELVDD) et BVN3D (I_ELVSS) [fiche CO5300] ; broches 22/23 « generated by the module » [NoseDisplay B02] | pas de génération externe prévue ; **HYP pour le module Viewe**, à confirmer par @parts |
| VBAT + VCI_EN (PMIC) | certains modules CO5300 ont une entrée VBAT pour un PMIC et VCI_EN [fiches Tailorpixels 1,75" et module 2,06"] | selon module | si le Viewe a ce PMIC, VBAT = VSYS ou 3V3 selon fiche ; **à vérifier** |
| SWIRE | broche de réglage d'un circuit d'alimentation [NoseDisplay B02] | selon module | à laisser selon fiche |
| MTP_PWR | 8 V, programmation | – | ouvert ou à GND |
| TP_VCC (tactile) | 2,8–3,3 V | – | non alimenté si tactile non utilisé (HYP) |

**Consommation** (dépend du contenu : chaque pixel émet sa propre lumière)
| État | Courant sur 3V3 | Source |
|---|---|---|
| Veille profonde | ≤ 6 µA | [fiche module AMOLED CO5300 2,06"] |
| Veille (standby) | 60 µA | [fiche Tailorpixels 1,75" CO5300] |
| Affichage normal | 30 mA typ. (contenu et luminosité non précisés) | [fiche Tailorpixels 1,75" CO5300] |
| Blanc 100 %, 600 nits | IELVDD 39,5 mA (ELVDD/ELVSS fournis) + IVCI 5,8 + IVDDIO 5,5 mA | [fiche module AMOLED CO5300 2,06"] ; ramené à 1,75" par la surface (×0,72) ≈ 28 mA ELVDD |
| **Visage sombre** (fond noir, yeux ≈ 10–15 % de la surface, luminosité réduite) | **15 mA** | **HYP** |
| Interface claire / infos | **25 mA** | **HYP** |
| Blanc plein, pic | **40 mA** | **HYP** (30–70 mA selon que ELVDD est généré en interne depuis 3V3) |

Règle firmware : visage sur fond noir, luminosité ≤ 50 % par défaut (commande 51h), extinction ou veille de la dalle en veille produit. Léger mouvement des yeux contre le marquage AMOLED [`g1b-variantes.md`]. À mesurer sur module.

**Variante LCD (GC9A01, ER-TFT1.28-3)** : rétroéclairage LEDA sur VSYS, LEDK → AO3400A (DSP-03) en PWM, R série 39 Ω. If max 38,5 mA ; If = 10–13 mA à 3,4 V, 18–21 mA à 3,7 V, 26–28 mA à 4,0 V, 33–38 mA à 4,4 V (Vf 2,9–3,1 V) : variation × 3,5, à compenser par PWM selon VSYS. **Non monté en V2.**

### 6.5 Anneau d'état (base)
**N = 8 LED XL-1615RGBC-2812B (UI-01, qty 3 → 8, à corriger par @parts)**, une tous les 45° sous le filet translucide. VDD = **VSYS (3,0–4,4 V)** ; WS2812B : 3,7–5,3 V [fiche], donc **sous 3,7 V** (≈ 15 % de capacité restante) le comportement est hors spécification : firmware éteint l'anneau sous VSYS < 3,6 V et signale la batterie faible à l'écran. Data via **74AHCT1G125** (à ajouter) alimenté par VSYS, 100 Ω série. Courant : repos ≈ 1 mA/LED = 8 mA (**HYP**, fiche LED non lue), animation limitée par firmware à 15 mA/LED (25 %) = 120 mA max ; pire cas matériel 8 × 60 mA = 480 mA : **limiteur de courant 250 mA classe TPS2553 sur VSYS_RING recommandé** (à ajouter, ~0,5 USD). Alternative 5 V : un boost dédié, écarté (au plus simple).

### 6.6 Cellule 1C : plafond de courant et règles de partage (décision 12/12, Mathieu via lead-orbe)
**Décision** : cellule standard **1C ≈ 1000 mAh (40 × 50 × 6 visé)** + PCM du pack, sans cellule 2C. **Exigence cellule : ≥ 1,0 A en décharge CONTINUE** (fiche) et PCM ≥ 2,5 A. **EREMIT 503450 rejetée** (12h19 : 0,5C continu, 1C seulement en impulsion < 10 s, PCM ≈ 2,9 A [fiche EREMIT V1.1 p. 4]) : le suivi (≈ 0,85 A pendant les mouvements) dépasserait 0,5C. **Retenue en HYP (12h21) : 604050 de 1600 mAh ampul.eu AM7559 (PWR-08)**, 50 × 40 × 6 mm, 1C = 1,6 A en continu, protection intégrée avec un seuil non publié (à mesurer au banc : déclenchement ≥ 2,5 A exigé ; repli DNK604050 1400 mAh, protection 3–5 A [fiche]). Pas de NTC (TS = 10 kΩ). Effet : ≈ 5030 mWh utilisables, soit **≈ 7,9 h** au profil pondéré (au lieu de ≈ 4,9 h à 1000 mAh) ; ICHG 0,5 A = 0,31C, charge ≈ 3,8 h (HYP). Conséquence : plafond **continu ≤ 1,0 A à la cellule** (≈ 3,0 W à VBAT = 3,0 V ; 3,7 W à 3,7 V) ; les pointes courtes (Wi-Fi TX, démarrage moteur) sont absorbées par un tampon sur VSYS.

**Tampon VSYS (matériel)** : ≥ 470 µF faible ESR côté base (2 × 220 µF polymère 6,3 V + 22 µF MLCC, près de OUT du BQ24074) + 100 µF côté tête après le pivot (HYP : dimensionné pour 0,5 A pendant 2 ms avec ΔV ≤ 0,2 V ; à valider au banc ; vérifier le démarrage du BQ24074 avec cette capacité). Mesure VSYS sur l'ADC ESP32 (pont diviseur, déjà au bilan GPIO) pour le délestage.

**Budgets par mode (P batterie, section 10 ; I à 3,0 V pire cas)** :
| Combinaison | P batterie | I cellule à 3,0 V | Statut |
|---|---|---|---|
| **Suivi de personne** : caméra active (QVGA ≤ 15 i/s, traitement local, Wi-Fi léger), moteur en mouvement 150 mA, visage sombre, anneau ≤ 30 mA, HP coupé | ≈ 2,55 W (HYP : 3V3 ≈ 230 mA) | ≈ 0,85 A | **toujours autorisé** (exigence Mathieu) |
| Streaming caméra pleine cadence + moteur | ≈ 3,0 W | ≈ 1,0 A | limite : interdit en continu |
| HP à fond (0,8 W) + moteur | ≈ 2,9 W | ≈ 0,97 A | limite : interdit en continu |
| Streaming pleine cadence + HP à fond | ≈ 2,3 W | ≈ 0,77 A | autorisé |
| Tout coïncident (pic absolu section 10) | 5,96 W | 1,99 A | **interdit** |

**Règles firmware (pour @forge)** :
1. Le suivi (caméra active + moteur) n'est jamais bridé.
2. Parmi **streaming pleine cadence**, **HP à fond** et **moteur**, deux au plus en même temps : si le moteur bouge, le streaming tombe à la cadence de suivi (≤ 15 i/s, QVGA) **ou** le HP est plafonné à 0,3 W ; jamais les trois.
3. Démarrage moteur décalé : pas de démarrage pendant une rafale Wi-Fi TX connue ni pendant l'allumage de 3V3_CAM / 3V3_DISP ; rampe d'accélération VACTUAL ≥ 100 ms ; maintien IHOLD ≤ 30 %.
4. Pendant un mouvement : AMOLED ≤ 25 mA (visage sombre, luminosité plafonnée), anneau ≤ 30 mA total.
5. Charge : ICHG reste 0,5 A (0,5 C, n'empiète pas sur la décharge) ; sur USB, VSYS = 4,4 V et ILIM 1 A : les règles 2 à 4 restent valables (source USB faible).
6. Délestage sous tension : VSYS < 3,4 V en charge → HP plafonné 0,3 W et anneau éteint ; VSYS < 3,3 V → moteur à l'arrêt (maintien coupé, VMOT_EN = 0) et streaming arrêté ; VSYS < 3,6 V → anneau éteint (6.5).
7. Validation banc : chute VBAT ≤ 0,3 V et aucun reset brown-out ESP32 sur les combinaisons « autorisé », à 20 % de capacité.

**Repli (c)** si le banc invalide (b) : cellule 2C plus petite 600–800 mAh ; autonomie au profil pondéré ≈ 2,9 h (600 mAh) à 3,9 h (800 mAh), contre ≈ 4,9 h.

## 7. Moteur de pivot

- **Moteur 15BY 1/150 (RobotShop, MOT-01)** : Ø15 × 11 mm, 30 Ω ±7 %, 150 mA/phase, 18°/pas → **0,12° par pas en sortie** [BOM]. Écart avec la spec 200–350 mA : accepté (couple de maintien 2,1 kg·cm, décrochage 0,6 kg·cm) ; alternative GM12-15BY 500 mA (lot de 20, 199,80 USD) écartée.
- **TMC2209-LA-T (MOT-02, C2150710)** : UART adresse 0 (MS1 = MS2 = GND), StealthChop, **Rsense 2 × 0,75 Ω** (@parts : MOT-05 passe de 0,22 Ω à 0,75 Ω). I_RMS = (CS+1)/32 × V_FS/(R_sense + 0,02 Ω)/√2 avec V_FS = 0,325 V (vsense = 0) : **CS = 15 → 149 mA ; CS = 31 → 0,298 A** (pleine échelle ; formule TMC2209 à reconfirmer sur fiche). Avec 0,22 Ω la pleine échelle serait 0,96 A (6 × le courant du moteur) : écarté. **Firmware : CS ≤ 20** (limite dure à documenter, 0,298 A = 2 × le courant nominal du moteur).
- **VM = 8 V** : 150 mA × 30 Ω = 4,5 V ; marge pour la f.c.e.m. et le hachage.
- **Mouvement** : VACTUAL (vitesse continue ; le pas interne est généré par le TMC), position estimée par intégration + recalage par le Hall ; vitesse limite 15BY ≈ 600 pas/s HYP, soit ≈ 72°/s en sortie (180° en ≈ 2,5 s). Coupure : TOFF = 0 ou IHOLD = 0, puis VMOT_EN = 0 (boost coupé). **Pas de maintien** (réducteur 1/150 non réversible, HYP) ; variante IHOLD 30 % : +0,17 W.
- **Homing** : DRV5032FA au zéro (aimant N52 Ø3 × 1, MOT-07) ; recherche lente ; repli sans capteur par StallGuard (SG_RESULT lu en UART, sans fil DIAG) contre les butées ±100° ; limites logicielles ±90° après homing ; butées mécaniques @cad.
- **Boost TPS61088RHLR (MOT-03)** : VOUT = VREF × (1 + R1/R2) ; VREF = **1,204 V typ. en PWM (1,186–1,222 V), 1,212 V en PFM** [extrait de fiche TI, PDF non relu]. Diviseur **R1 = 560 kΩ, R2 = 100 kΩ** (E24, 1 %) : 7,95 V (PWM) / 8,00 V (PFM), ± 2,5 % avec les tolérances (7,75–8,15 V) ; courant de pont 12 µA. Inductance SWPA6045S1R0NT 1 µH (Isat 9,85 A) : **à valider sur la fiche TI** (valeur recommandée à vérifier), C_IN 2 × 10 µF 25 V, C_OUT 2 × 10 µF 25 V + 100 µF 16 V à l'entrée VM du TMC + 100 nF. TVS unidirectionnelle 9 V de tenue (classe SMAJ9.0A, à ajouter) en VM. Courant d'entrée à 3,0 V : 2,5 W/(0,88 × 3,0) ≈ 0,95 A au pic (marge large pour 10 A de commutation).
- **À l'arrêt, pas d'interrupteur de charge (décision)** : le TPS61088 ne déconnecte pas la charge, VOUT ≈ VBAT − Vf de diode (≈ 2,7–3,9 V). Cette tension reste **sous le seuil de 4,75 V du TMC2209 : le driver est hors tension logique et le moteur inerte** (TMC en sous-tension, sorties haute impédance, HYP à confirmer au banc). Fuites estimées sur VOUT : pont diviseur 3,5 V/660 kΩ ≈ 5 µA ; TVS < 1 µA ; VM du TMC en sous-tension : **inconnu, HYP ≤ 100 µA, à mesurer** ; total ≈ 0,1 mA (0,4 mW). Séquence de mise en route : VMOT_EN = 1, attente 2 ms, configuration UART (IHOLD_IRUN **avant** tout mouvement ; **risque** : à la montée de VM le TMC applique ses valeurs OTP pendant quelques ms, secousse possible : à observer au premier démarrage).

## 8. Audio
- **4 × MSM261DDB019** PDM (C51928210), SNR 66 dB(A) @ 2,4 MHz (≥ 65 dB exigé : OK), VDD 1,6–3,6 V, 0,75 mA chacun [BOM]. Couronne Ø40, azimuts 45/135/225/315° (@forma). Deux paires L/R (broche SEL à GND ou VDD) : **1 CLK commun + 2 DATA** sur **I2S0 en PDM RX**. L'API ESP-IDF a des broches DATA multiples (`dins[SOC_I2S_PDM_MAX_RX_LINES]`, vérifié) ; **`SOC_I2S_PDM_MAX_RX_LINES = 4` pour le S3 [source esp-idf master, `soc/esp32s3/include/soc/soc_caps.h`, confirmé par @forge le 12/12] : 2 lignes de marge**. PDM→PCM matériel uniquement sur I2S0 RX (c'est notre cas) ; comportement du filtre PCM sur 4 slots à valider au banc (sans impact schéma). Plan B ES7210 retiré du chemin critique (C365743, sans ligne BOM).
- CLK : 22–33 Ω série côté ESP ; 100 nF + 10 µF par micro ; 3V3_MIC par ME6211 + ferrite ; garde GND entre CLK et DATA (FFC 6 contacts, AUD-06).
- **Micros coupés** : MIC_EN (expandeur) coupe 3V3_MIC (« muet » matériel : appui long) ; coupure et AEC arrêtés pendant le mouvement moteur ; AEC logiciel ESP-SR avec référence interne ; HP et micros distants d'environ 90 mm en hauteur (rév. A ; moins en V2, H 103,5).
- **MAX98357A** (AUD-02, I2S1) : 2,4 mA de repos à 3,7 V (2,85 max), arrêt 0,6 µA [fiche], η 92 % à 1 W/8 Ω, 3,2 W sous 4 Ω à 5 V. SD_MODE **câblé en dur** (diviseur, mono) pour économiser un GPIO ; mute = silence I2S puis arrêt des horloges. HP 28 mm 8 Ω 1 W (AUD-03) : f0 700 Hz, volume arrière clos requis.

## 9. Écran et bilan GPIO

### 9.1 Pinout provisoire (ESP32-S3-WROOM-1-N16R8, AMOLED QSPI V2)
Broches caméra = ESP32-S3-EYE **[source esp-bsp `bsp/esp32_s3_eye/include/bsp/esp32_s3_eye.h`, vérifié par @forge le 12/12]** (XCLK 15, SIOD 4, SIOC 5, D0–D7 = 11, 9, 8, 10, 12, 18, 17, 16, VSYNC 6, HREF 7, PCLK 13 ; PDM CLK 41 / DATA 2 identiques au S3-EYE), sans conflit PSRAM ni USB ; toutes réaffectables via la matrice GPIO, sauf contraintes S3 : ADC1 = IO1–10, USB = IO19/20, PSRAM octale = IO35–37.

| Fonction | GPIO | Fonction | GPIO |
|---|---|---|---|
| CAM XCLK | IO15 | PDM CLK | IO41 |
| CAM SIOD / SIOC (+ I²C expandeur) | IO4 / IO5 | PDM DATA0 / DATA1 | IO2 / IO42 |
| CAM D0…D7 | IO11, 9, 8, 10, 12, 18, 17, 16 | I2S1 BCLK / LRCLK / DOUT | IO38 / IO39 / IO40 |
| CAM VSYNC / HREF / PCLK | IO6 / IO7 / IO13 | UART TMC (TX et RX sur la même broche) | IO44 |
| AMOLED QSPI SCK / CS | IO21 / IO47 | RING_DATA | IO45 (strapping, pull-down) |
| AMOLED QSPI D0 / D1 / D2 / D3 | IO48 / IO14 / IO43 / **IO3** (strapping) | VSYS ADC (diviseur) | IO1 (ADC1) |
| Bouton pôle ‖ BOOT | IO0 (strapping) | USB D− / D+ | IO19 / IO20 |
| AMOLED TE (entrée, optionnel) | IO46 (strapping) | PSRAM | IO35–37 (interdits) |

Expandeur I²C 8 bits (classe PCA9554, sur SIOD/SIOC) : P0 **CAM_EN** (pull-down 10 kΩ), P1 **MIC_EN**, P2 **VMOT_EN**, P3 **HALL** (entrée), P4 **DISP_EN** (pull-down 10 kΩ), P5–P7 libres (TP_INT, TP_RST si tactile). CS AMOLED piloté (pull-up 10 kΩ : dalle désélectionnée au reset), RST AMOLED sur le réseau EN de l'ESP32, PWDN caméra à GND, RESET caméra par RC vers 3V3, SD_MODE en dur, tous câblés sans GPIO.
Le bouton du pôle est en parallèle du bouton BOOT de service : appui maintenu **au démarrage** = mode téléchargement. Appui court = parler ; appui long = muet (CAM_EN et MIC_EN à 0).
Console : USB-Serial-JTAG uniquement (IO43 = D2 QSPI en V2, plus de plot console TXD0) ; flash par l'USB natif.
Note QSPI : D3 sur IO3, TE sur IO46. Les deux sont en haute impédance pendant le reset côté ESP32 ; **pull-up CS 10 kΩ** et dalle maintenue désélectionnée : elle ne pilote pas D3. TE est une sortie de la dalle : vérifier sur la fiche qu'elle reste inactive tant que la dalle est en reset (RST lié à EN) ; sinon TE sur IO46 est à proscrire et on reste sans TE.

**Contraintes firmware GPIO (@forge, 12/12)** :
- IO44 = U0RXD (UART TMC) : console en USB-Serial-JTAG obligatoire (`CONFIG_ESP_CONSOLE_USB_SERIAL_JTAG`) ; la ROM écoute IO44 au boot, le TMC ne parle que s'il est interrogé, donc OK. Pull-up 10 kΩ sur la ligne au repos.
- IO3 (source JTAG) et IO46 (log ROM / mode boot avec IO0) sont des broches de strapping : aucun pull externe fort et aucun pilotage pendant le reset ; usage en entrées tardives ou en LED uniquement. En QSPI : aucune dalle ne doit les piloter au reset (déjà noté).
- IO41/IO42 = MTDI/MTMS : sans effet avec le débogage par l'USB-JTAG intégré.

### 9.2 Signaux AMOLED et bilan GPIO V2

**Décision 12/12 (Mathieu via lead-orbe) : module NoseDisplay ND018AMC466466-B02 (QSPI, CO5300, 466×466, FPC 24, connecteur OK-14GM024-04), 48,15 × 47,10 × 2,57 mm avec verre**, en remplacement du Viewe, sous réserve des vérifications @parts (diagonale ou zone active, tactile CST820B non câblé, embase sourçable). ELVDD/ELVSS générés par le module ; SWIRE non utilisé. Connecteur 24 broches au **pas de 0,4 mm** ; embase HYP AXE524127 (stock nul chez LCSC/JLC) ; Ø actif **43,76 mm** ; tactile CST820 non câblé. Brochage : specs/datasheets/ND018AMC466466-B02_SPEC_V03_texte_extrait.md.

Signaux du module (brochage 24 contacts du module équivalent NoseDisplay B02 [page NoseDisplay] ; brochage Viewe non lu) : QSPI **SCK, CS, D0–D3** (6), **RST** (lié à EN), **TE** (optionnel), tactile **TP_SDA, TP_SCL, TP_INT, TP_RST** (optionnel). Le tactile n'est pas prévu dans la spec d'orbe [`g1b-variantes.md`] : **non câblé** ; s'il est retenu, SDA/SCL sur le bus I²C partagé (SCCB + expandeur), INT et RST sur P5/P6 de l'expandeur, sans GPIO ESP32.

| Cas écran | GPIO écran | Total utilisé | Disponibles | **Marge** | Faisabilité |
|---|---|---|---|---|---|
| SPI GC9A01 240×240 (variante LCD, rév. A) | 4 (SCK, MOSI, DC, BL) | 28 | 31 | 3 | variante |
| QSPI LCD 1,6–1,85" avec BL (rév. A) | 7 (SCK, CS, D0–D3, BL) | 31 | 31 | 0 | variante |
| **AMOLED QSPI V2, sans TE** | **6** (SCK, CS, D0–D3) | **30** | 31 (25 propres + IO43/44 + IO3/45/46 stap. + IO0) | **1** (IO46) | **retenu par défaut** ; IO3 = D3, non piloté au reset |
| **AMOLED QSPI V2, avec TE** | **7** (SCK, CS, D0–D3, TE) | **31** | 31 | **0** | possible ; TE en entrée sur IO46, sous réserve que la dalle ne pilote pas TE en reset |
| AMOLED QSPI + tactile sur GPIO ESP32 | 9 | 33 | 31 | −2 | non ; tactile seulement via I²C partagé + expandeur |
| RGB parallèle | ≈ 20 + init | ≈ 44 | 31 | −13 | impossible avec la DVP |

Bilan V2 sans TE : caméra 14 + écran 6 + PDM 3 + I2S 3 + UART 1 + RING 1 + bouton 1 + ADC 1 = **30**. La ligne BL disparaît (−1 par rapport au QSPI LCD), mais le CS doit être piloté en QSPI (+1 par rapport au SPI où CS était à GND) : net **+2** par rapport au SPI rév. A.
**Pourquoi IO3** : sans IO3 ni IO46, seules 5 broches sont libres pour l'écran (IO21, IO47, IO48, IO14, IO43) alors que le QSPI en demande 6. Il faut donc une broche de strapping pour D3. IO3 est choisie plutôt qu'IO46, qui reste en réserve ou sert d'entrée TE. Condition : CS avec pull-up 10 kΩ, aucun pull sur D3.
**Leviers retenus** : UART seul (−3), RST sur EN (−1), PWDN/RESET caméra en dur (−2), SD_MODE en dur (−1), bouton partagé avec BOOT (−1), expandeur (−5 avec DISP_EN). **Secours** si la marge devient négative : TE et tactile abandonnés (déjà le cas par défaut) ; lecture VSYS sur l'expandeur impossible (pas d'ADC) ; déplacer RING_DATA est impossible sans GPIO.
Framebuffer 466×466 RGB565 = 434 Ko, en PSRAM ; tampons partiels DMA en SRAM interne. QSPI 40 MHz ≈ 22 ms par image pleine [`g1b-variantes.md`]. Pilote ESP-IDF CO5300 : composant `esp_lcd_co5300` existant (HYP, à confirmer par @forge).

## 10. Budget d'alimentation (V2)

Hypothèses : Vcell 3,7 V ; η 3V3 = 0,90 (0,85 sous 50 mA), η boost 8 V = 0,88, η ampli = 0,88 ; capacité V2 **1000 mAh × 3,7 V × 85 % = 3145 mWh utilisables** (HYP : arrêt à ~3,3 V, vieillissement). Courants **ESP32** sourcés [fiche] (TX 340 mA, RX 95 mA, WAITI 240 MHz 33–48 mA) ; le reste est HYP : ESP32 en veille 25 mA (modem-sleep DTIM), écoute 110 mA (AFE + wake word), streaming 260 mA moyens, audio 150 mA, mouvement 60 mA ; caméra 60 mA (OV2640 : 125–140 mW actif [fiche]) ; micros 3 mA [BOM] ; LED privacy 3 mA ; divers 1 mA ; anneau 8 mA de repos + 12 mA d'animation ; base 0,2 mA ; moteur : 2 × (0,15 A)² × 30 Ω = 1,35 W + TMC/Rsense/logique ≈ 0,09 W = 1,44 W sur VM.
**AMOLED** (sur 3V3, remplace la logique LCD 8 mA et le rétroéclairage 30 mA sur VSYS de la rév. A) : 0 en veille (3V3_DISP coupé), **15 mA** visage sombre (écoute, streaming, mouvement), **25 mA** interface claire (audio), 40 mA blanc plein (pic) ; HYP, section 6.4.

| Mode | I 3V3 (mA) | P 3V3 amont (mW) | Anneau + base (mW) | Ampli (mW) | Moteur amont (mW) | **P batterie (mW)** | I cellule 3,7 V (mA) | **Autonomie V2 (h)** | Rév. A 2500 mAh (h) |
|---|---|---|---|---|---|---|---|---|---|
| Veille (Wi-Fi DTIM, écran/micros/caméra off) | 26 | 101 | 30 | 0 | 0 | **131** | 35 | **24,0** | 59,9 |
| Écoute (wake word local, visage sombre) | 129 | 473 | 38 | 0 | 0 | **511** | 138 | **6,2** | 13,2 |
| Caméra + Wi-Fi streaming (visage sombre) | 342 | 1254 | 75 | 0 | 0 | **1329** | 359 | **2,4** | 5,6 |
| Audio HP (réponse vocale, 0,3 W, interface claire) | 179 | 656 | 75 | 350 | 0 | **1081** | 292 | **2,9** | 7,0 |
| Moteur en mouvement (150 mA RMS/phase) | 76 | 279 | 75 | 0 | 1636 | **1990** | 538 | **1,6** | 3,8 |
| Maintien moteur IHOLD 30 % (en plus) | – | – | – | – | 170 | +170 | +46 | – | – |
| Charge USB (ICHG 0,5 A) | – | – | – | – | – | 3 200 en entrée 5 V | 0,635 A à 5 V | ≈ 2,4 h de charge | ≈ 5,5 h |

Sensibilité écoute au contenu AMOLED : 8 mA → 6,5 h ; 15 mA → 6,2 h ; 25 mA → 5,7 h ; 40 mA (blanc) → 5,2 h.

**Pic absolu V2** (Wi-Fi TX 450 mA + caméra + AMOLED blanc 40 mA + ampli 0,8 W + moteur 2,5 W amont + anneau 30 mA, tout coïncident, HYP) : **5957 mW**, soit **1610 mA à 3,7 V, 1986 mA à 3,0 V ≈ 2,0 C** sur 1000 mAh. Pic sur le pivot (tête seule) : **812 mA à 3,7 V, 939 mA à 3,2 V**. En pratique le firmware sérialise : micros et AEC coupés pendant le mouvement, pas de streaming + HP + moteur simultanés.
**Autonomie V2** : profil HYP (veille 7 %, écoute 75 %, streaming 10 %, audio 5 %, mouvement 3 %) : **639 mW moyens, ≈ 4,9 h** (rév. A : 716 mW, 11,0 h). Une journée de bureau de 8 h demande donc une recharge, ou un profil plus économe (écran éteint hors interaction, light-sleep entre deux détections : gain non chiffré).
**Dimensionnement** : 3V3 tête 2 A pour ≈ 0,54 A max ; boost VMOT 10 A de commutation pour 0,95 A d'entrée ; BQ24074 : décharge jusqu'à 4,5 A [fiche] ; cellule et PCM : spécification minimale en 6.1.

## 11. Thermique (rapide)
- BQ24074 : ≈ 0,73 W en charge à 0,5 A, QFN 3×3 avec plan thermique ; ICHG = 0,5 A = 0,5 C en V2 (limite haute visée) ; base plus petite (36,8) et fermée : échauffement à vérifier.
- TMC2209 : pertes ≈ 0,05 W à 150 mA ; boost : ≈ 0,2 W au pic ; moteur 1,35 W (dissipé dans le moteur, 15BY de Ø15 : température de bobine à vérifier à 150 mA).
- Buck-boost 3V3 : ≈ 0,19 W au pic ; ESP32 ≈ 0,4 W en streaming ; AMOLED ≤ 0,13 W (blanc, HYP), dans la dalle. Pas de ventilation : plastique ; surveillance de température (NTC batterie) en G3.
- Batterie loin de l'ESP32 et du boost (@cad).

## 12. Points ouverts

**Points @parts déjà tranchés et reflétés dans ce contrat** : Rsense 2 × 0,75 Ω (section 7) ; moteur 15BY 1/150 à 150 mA (section 7) ; TPS61088 sans interrupteur de charge, TMC2209 coupé par sa sous-tension (section 7) ; expandeur I²C (sections 1, 9). La BOM (`bom_notes.md`, `bom_prelim.csv`, 11h44) ne les reflète pas encore : MOT-05 toujours en 0,22 Ω, PWR-04 toujours AP2112K.

| À | Question |
|---|---|
| **@parts** | (1) **AMOLED Viewe** : fiche et brochage du module QSPI ; ELVDD/ELVSS générés par le module ou non ; présence d'un PMIC (VBAT, VCI_EN, SWIRE) ; nombre de contacts et référence du connecteur FPC (24 ?) ; version sans tactile disponible ? (2) **Cellule ≈ 1000 mAh** avec PCM : décharge continue ≥ 2 A, impulsion ≥ 3 A, PCM ≥ 3 A continu / ≥ 4 A impulsion, NTC si possible, cotes compatibles base 36,8. (3) AP2112K (PWR-04) → buck-boost classe TPS63802. (4) MOT-05 → 0,75 Ω ×2. (5) À ajouter : expandeur PCA9554, interrupteur de charge 3V3_DISP, connecteur FPC AMOLED, 74AHCT1G125, 2 LDO caméra, interrupteur caméra, 2e ME6211, TVS 9 V, limiteur anneau, 2e TVS USB, LED confidentialité Vf max ≤ 3,0 V, ferrites SPK, 1 nF. (6) UI-01 : 3 → 8 LED. (7) AO3400A et connecteur 15P : variante LCD seulement. (8) Inductance TPS61088 à valider TI ; fuite à l'arrêt. (9) Nappe caméra : contacts et longueur. |
| **@cad** | Contrat Z/Ø (contour carte tête, hauteurs, keepouts) ; **base 36,8** : implantation moteur 15BY, cellule ≈ 1000 mAh, carte base, HP, USB-C, moyeu descendant ; **longueur libre de la boucle du pivot** disponible en V2 ; carte tête Ø40 **double face** (composants dessous : hauteur sous la dalle) ou Ø44–46 ; **antenne** : dépassement par rapport à la dalle AMOLED de 46 mm, ou WROOM-1U ; position Hall/aimant ; couronne micros Ø30. |
| **@forma** | LED de confidentialité : blanche ou ambre (Vf) ; anneau : 8 LED sous le filet. |
| **@forge** | Console USB-Serial-JTAG (IO43 = D2 QSPI) ; TE et état des sorties CO5300 en reset ; séquence d'alimentation 3V3_DISP / RST ; pilote `esp_lcd_co5300` ; luminosité AMOLED et fond noir ; VACTUAL/StallGuard/TOFF=0 ; anneau coupé sous 3,6 V ; CS TMC ≤ 20 ; bouton sur GPIO0. |
| **Mathieu** | Voir section 0. |


## 13. Intégration du contrat Z/Ø @cad rév. A (12h30)
Source : specs/mechanical-envelope.md et cad/board/*.dxf (fichiers de référence pour le placement).
- **Module radio : ESP32-S3-WROOM-1U-N16R8** (remplace le WROOM-1 : antenne PCB à 11,9 mm du bord de l'écran pour 15 exigés). Brochage identique, GPIO inchangés. **Antenne FPC 2,4 GHz collée sur la coque** (az 180°, él. 40°), câble IPEX/U.FL d'environ 100 mm (HYP), keepout cuivre/métal de 15 mm autour de l'antenne ; keepout câble de 12 × 7 mm sur la carte tête à (0 ; 12,5).
- **Cartes** : tête Ø46 × 1,2, double face, 4 × M2 à r 19,5 (45/135/225/315°), Z F ≤ 2,0 / B ≤ 5,0 ; base Ø77 × 1,2, composants en face F seulement, Z ≤ 4,0 (zones locales jusqu'à 6,2) ; couronne micros + bouton Ø33 × 1,0 (micros en face B) ; **carte Hall 8 × 6** (az 270°, r 28, z 33), DRV5032 + 100 nF, reliée à la base par JST-SH 3 broches (3V3_B, HALL, GND) ; **carte anneau LED** annulaire Ø104/92 (8 WS2812B à r 49), reliée à la base par JST-SH 3 broches (VSYS_RING, RING_DIN, GND). Le limiteur 250 mA et le 74AHCT1G125 restent sur la base.
- **Bouton parler/muet sur la carte micros** : la FFC 6 contacts porte 3V3_MIC, GND, PDM_CLK, PDM_DATA0, PDM_DATA1 et BTN (HYP, brochage figé par le schéma).
- **Bouton du pôle (microswitch, contacts métalliques) près de l'antenne FPC** : HYP impact négligeable (objet métallique de quelques mm, hors keepout de 15 mm de l'antenne si @cad le respecte), à vérifier au banc (RSSI tête tournée à ±90°).
- **Pivot** : boucle libre de 92 à 122 mm, donc **2 × JST-SH 6 fils retenus aussi en cible** (pas de FPC spirale). Nappe écran 24P hors pivot.
- **Vitesse tête (révisé 12h31, exigence lead-orbe ≤ 5 s pour 180°)** : réducteur 15BY 1/150 conservé, **rapport couronne/pignon 3,0 (HYP @cad)**, **1000 pas/s** en VACTUAL avec rampe ≥ 100 ms → ≈ 40 °/s, 180° en ≈ 4,5 s. Couple estimé (HYP) : 0,6 kg·cm en décrochage [@parts], ≈ 50 % à 1000 pas/s, soit ≈ 29 mN·m à la sortie du réducteur → ≈ 88 mN·m sur la tête, pour un besoin d'environ 25 mN·m (frottement roulement + boucle de câbles ≈ 10–20, accélération ≈ 2–3) : marge ≈ ×3,5. Arbre de sortie à 20 tr/min. À valider au banc à VMOT 8 V. Repli : 1/100 + 5,62 (≈ 5,6 s).

## 12b. Hypothèses principales (HYP)
Courants ESP32 hors fiche, caméra, anneau, écran, TMC (VM sous-tension), efficacités, 100 000 cycles, 85 % de capacité, courant de pic PCM, Vf LED privacy, valeurs de fiche TI/TMC non relues en entier (VREF vient d'un extrait), 600 pas/s ; V2 : consommation AMOLED selon contenu, rails du module Viewe (fiche non lue), courtyards carte Ø40, cotes cellule 1000 mAh, longueur libre de boucle en V2. Mapping caméra et PDM 4 lignes : confirmés par @forge (plus HYP).
