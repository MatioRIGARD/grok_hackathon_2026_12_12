# orbe : notes BOM, G3 (12/12/2026, 12:32 heure de Bangkok ; MCU 1U + antenne)

## Résumé pour le Go G3

**Statut : FREEZE-CANDIDATE.** Le passage en FROZEN attend le Go explicite de Mathieu et la validation des empreintes par @spark et @cad. Aucune commande, aucun contact fournisseur.

| Fichier | Contenu |
|---|---|
| specs/bom_frozen.csv | 63 lignes + TOTAL, 29 colonnes, toutes FREEZE-CANDIDATE, sans OPTION ni VARIANTE. Colonnes ajoutées : confidence (VERIFIED/HYP), status, footprint, footprint_validated, recheck_date. |
| specs/bom_prelim.csv | 73 lignes + TOTAL, 25 colonnes (confidence ajoutée). Garde les OPTION et VARIANTE. |

**Total (1 prototype, hors port et taxes) : 308,36 USD** = réel 137,53 + indexé 23,83 + estimé 147,00 (PCB 20, PCBA 120, vis 6, lot passifs 1). Mise à jour 12:32 : MCU passé en ESP32-S3-WROOM-1U-N16R8 (5,3537 au lieu de 5,4889, soit −0,1352) + antenne ANT-01 AIWF019 (0,5555). Avant : 307,94 = réel 137,11 + indexé 23,83 + estimé 147,00. Relu après fermeture des deux fichiers. Hausse par rapport à 270,30 : écran ND018 compté au MOQ 3 (46,80), embase écran 5,38, tampons, câbles JST.

**MCU 1U + antenne externe (demande lead-orbe 12:30)**

| Ligne | Référence | Fournisseur, prix, stock (lus le 12/12/2026) | confidence |
|---|---|---|---|
| MCU-01 | Espressif **ESP32-S3-WROOM-1U-N16R8**, LCSC **C3013946** | LCSC 5,3537 USD, **stock 8** (confirmé) : https://www.lcsc.com/product-detail/C3013946.html ; 2e source **JLCPCB 9572** (overseasStockCount), prix initial 5,3044 USD : https://jlcpcb.com/partdetail/C3013946 ; DigiKey 0 en stock (650 attendus le 21/12/2026), 6,76 USD à l'unité | VERIFIED |
| ANT-01 (nouvelle) | MyAntenna **AIWF019**, LCSC **C22467677** : FPC dipôle 2,4 GHz adhésive 3M, 47,0 × 14,5 × 0,2 mm, câble Φ1,13 de **100 ±2 mm**, connecteur IPX1 (I-PEX/U.FL/MHF I) | LCSC 0,5555 USD (prix affiché ; remise affichée 0,5278 non retenue), stock 401 ; JLC 401 | VERIFIED |

- Empreinte : le WROOM-1U fait **18,0 × 19,2 × 3,2 mm** (datasheet v1.3, tableau 2), contre 25,5 × 18 × 3,1 pour le WROOM-1. Même brochage, sans zone Keepout (p.10). **Empreinte plus courte : à valider par @spark et @cad.**
- Connecteur d'antenne du module : 1re génération, compatible Hirose U.FL, I-PEX MHF I, Amphenol AMC (datasheet §7.3). L'AIWF019 est en IPX1 : compatible.
- Stock LCSC du 1U limité à 8 : suffisant pour 1 prototype, mais à revérifier avant toute série. JLC (9572) couvre l'assemblage.
- Câble antenne 100 mm : trajet module → coque à confirmer par @cad ; antenne à coller sur surface non conductrice.
- Dans bom_prelim, MCU-02-OPT et MCU-03-OPT restent en qty 0 (trace, hors total), marquées « devenue MCU-01 / ANT-01 ».
- Batterie PWR-08 non modifiée (ampul 604050 1600 mAh, validée par @spark).

**Décisions intégrées**

| Sujet | Choix | Ligne | confidence |
|---|---|---|---|
| Moteur | 15BY 1/150 bipolaire, à côté de la cellule (@spark) | MOT-01 | VERIFIED |
| Batterie | ampul 604050 1600 mAh, 50 × 40 × 6, 1C (1,6 A) d'après la page vendeur ; seuil PCM NON TROUVÉ ; sans NTC ni connecteur. EREMIT 503450 rejetée par @spark (0,5C continu) | PWR-08 | **HYP** |
| Tampons VSYS | Base : 2 × 220 µF polymère 6,3 V (6TPE220M, ESR 25 mΩ) + 22 µF 10 V 0805 ; tête : 100 µF 6,3 V polymère 1206 (T55A107M6R3C0070) | PWR-15, PWR-16, PWR-17 | VERIFIED |
| Écran | NoseDisplay ND018AMC466466-B02, QSPI, Ø actif 43,76 mm, tactile CST820, 24 contacts | DSP-04 | VERIFIED |
| Embase écran | Panasonic AXE524127, 24P pas 0,4 mm, équivalent HYP de OK-14F024-04 ; stock LCSC 0 | DSP-05 | **HYP** |
| Pivot | 4 embases SM06B-SRSS-TB (2 tête, 2 base) + 2 câbles JST A06SR06SR30K102A 6 fils, pré-sertis, inversés, 101,6 mm | MECH-02B, MECH-02 | VERIFIED |
| LED confidentialité | Ambre KT-0603O (Vf 1,8–2,4 V) + 470 Ω 0402 Basic | UI-03, UI-04 | VERIFIED |
| Pont boost 8 V | 560 kΩ / 100 kΩ validé par @spark : 7,95 V PWM, 8,0 V PFM | PAS-R05, PAS-R06 | VERIFIED |
| Caméra | OV2640 générique ; nappe 40 mm, contacts dessous, repris du dessin Heltec | CAM-01 | **HYP** |
| Expandeur | PCA9554PW,118 C17230 | IO-01 | VERIFIED |

**Lignes HYP (3)** : CAM-01 (nappe), DSP-05 (équivalence et approvisionnement de l'embase), PWR-08 (seuil PCM de la 604050 ampul non documenté).

**Ce qui empêche vraiment de livrer** : rien de bloquant côté BOM. Deux points à confirmer avant PCBA : l'embase AXE524127 est à 0 chez LCSC et son accouplement avec OK-14GM024-04 est HYP ; le câble JST est inversé, donc les embases tête et base doivent être câblées en miroir (@spark), longueur à confirmer par @cad.

## Moteur : 15BY 1/150 retenu

15BY 1/150 retenu par @spark : bipolaire d'origine, stock 3085, 25,28 USD (RobotShop), décrochage 0,6 kg·cm, maintien 2,1 kg·cm, 150 mA/phase. Implantation à côté de la cellule : Ø15 + 40 = 55 mm < 69, OK.

**28BYJ-48 : alternative écartée.** Unipolaire (modification bipolaire nécessaire pour le TMC2209), 35 mm avec oreilles : 35 + 34 = 69, ne tient pas à côté d'une cellule de 34 mm de large sans marge, ni à côté d'une 40 × 50. Sources : plan StepperOnline A4661, RobotShop.

## Batterie (PWR-08) : ampul 604050 1600 mAh, HYP

Exigence @spark (12/12) : ≥ 1,0 A en décharge continue selon la fiche, PCM ≥ 2,5 A, environ 1000 mAh, 604050 ou 503450, tient dans la base 36,8 / Ø69 à côté du 15BY.

| Référence | Cotes | Continu | PCM | Prix / stock 12/12/2026 | Statut |
|---|---|---|---|---|---|
| **ampul 604050 1600 mAh (AM7559)**, retenue | 50 × 40 × 6 | 1C = 1,6 A (page vendeur) | puce de protection, seuil NON TROUVÉ | 8,53 € TTC → 9,23 USD indexé ; In stock | HYP |
| DNK604050 1400 mAh | 52 × 40 × 6,0 | 1C = 1,4 A (fiche) | surintensité 3–5 A (fiche) | prix et stock NON TROUVÉS (fabricant) | candidate de repli, non retenue faute de prix/stock |
| Akyga LP523450 1000 mAh 3C, PCM + NTC 10k, JST-PH 3P | pack 52,5 × 35 × 5,7 max | 3C = 3 A (fiche) | seuil NON TROUVÉ | Ropla AKY2945 : stock 0 | écartée (stock 0) |
| Akyga LP503450 1000 mAh 2C, PCM | 50,5 × 35 × 5,5 max | 2C = 2 A (fiche) | seuil NON TROUVÉ | Ropla AKY2244 : stock 0 | écartée (stock 0) |
| LaskaKit 604050 1500 mAh | 50 × 40 × 6 | 0,5C = 0,75 A | — | 5,23 € TTC, stock 73 | écartée (< 1 A) |
| **EREMIT 503450** | 50 × 34 × 5 | 0,5C = 0,5 A (fiche p.2) | ≈ 2,9 A (fiche p.4) | 5,75 €, en stock | **écartée par @spark** |

Retenue : ampul, seule référence en stock avec prix lu et 1C annoncé. Manques : seuil PCM non documenté, pas de NTC (TS BQ24074 sur 10 kΩ, PAS-R04), pas de connecteur (2 fils). Si le seuil PCM doit être prouvé ≥ 2,5 A, la DNK604050 est la candidate dont la fiche le donne (3–5 A), mais sans prix ni stock publics.

## Écran ND018AMC466466-B02 (DSP-04)

Source : fiche V03, texte extrait dans specs/datasheets/ND018AMC466466-B02_SPEC_V03_texte_extrait.md (le PDF https://www.nosedisplay.com/wp-content/uploads/2026/08/ND018AMC466466-B02-SPEC-V03.pdf répond HTTP 202 au téléchargement direct).
- 1,75", 466 × 466, QSPI, CO5300. **Ø actif 43,76 mm**. Module 45,93 × 46,35 × 0,80 mm ; avec dalle tactile 47,10 × 48,15 × 1,60 mm ; zone tactile Ø44,06.
- **Tactile : oui**, capacitif, contrôleur **CST820**.
- Connecteur : **OK-14GM024-04**, carte-à-carte mâle 24 broches, hauteur accouplée 0,8 mm. Pas : 0,4 mm (OK-14F024-04 décrit « 0.4MMspacing »), pas 0,5 mm.
- Embase côté PCB : OK-14F024-04 (OCN), non trouvée chez LCSC. Équivalent retenu **Panasonic AXE524127** C3644065 (24P, pas 0,4 mm, hauteur 0,8 mm, 5,38 USD, **stock LCSC 0 / JLC 0**). Équivalence HYP d'après le forum DigiKey : cotes identiques sauf la face de préhension. Approvisionnement DigiKey non vérifié.
- Rails : IO_VCC 1,8–3,3 V, VCC 2,8–3,3 V, TP_VCC 3,3 V. **ELVDD/ELVSS générés par le module** (broches 22/23). SWIRE broche 17.
- Consommation : affichage normal 75 mA typ, veille 400 µA.
- Prix échantillon 15,60 USD, MOQ 3, stock non affiché.
- Brochage :

| Broche | Signal | Broche | Signal |
|---|---|---|---|
| 1 | TP_VCC | 13 | SPI_IO1 |
| 2 | TP_INT | 14 | SPI_IO2 |
| 3 | TP_SDA | 15 | SPI_RST |
| 4 | TP_SCL | 16 | TE |
| 5 | TP_RST | 17 | SWIRE |
| 6 | GND | 18 | GND |
| 7 | SPI_CS | 19 | IO_VCC |
| 8 | SPI_IO0 | 20 | VCC |
| 9 | SPI_IO3 | 21 | NC |
| 10 | GND | 22 | ELVDD (généré par le module) |
| 11 | SPI_CLK | 23 | ELVSS (généré par le module) |
| 12 | GND | 24 | MTP_PWR (8 V, laisser ouvert ou GND) |

**Écartés** : Viewe ALL-UEOL018VG-RA31-A001A (31 contacts, embase OK-F302-31115 introuvable) et la fiche équivalente Tailorpixels TOH175XRT-01C, non validée par @spark. Gardés en VARIANTE qty 0 dans bom_prelim (DSP-04-VAR, DSP-05-VAR).

## Pivot JST-SH

- MECH-02 : 2 × **JST A06SR06SR30K102A**, 6 positions femelle-femelle, **inversé** (« Socket to Socket, Reversed » : pin 1 ↔ pin 6), 101,6 mm, 30 AWG, 0,7 A. DigiKey 455-3643-ND, 1,60 USD, stock 1422.
- Autres longueurs inversées : 152,4 mm A06SR06SR30K152A (DigiKey stock 0, réassort estimé 05/02/2027 ; Future 1000 mais en sac de 1000) ; 203,2 mm A06SR06SR30K203A (DigiKey 455-3645-ND, stock non relu). Longueur à confirmer par @cad.
- MECH-02B : 4 × SM06B-SRSS-TB(LF)(SN) C160405, 0,6841 USD, MOQ 5, LCSC 57690.
- Alternative OPTION : Pololu 5544, 16 cm, 3,61 USD (MECH-02-OPT).

## Alternatives stocks faibles (OPTION, bom_prelim, hors total)
- HP AUD-03 (LCSC 95) : **Visaton K 28 WP - 8 OHM**, Ø28,00 × 5,50 mm, 8 Ω 1 W, DigiKey 7,08 USD, stock 5353 (AUD-03-OPT).
- Câbles pivot : Pololu 5544 (MECH-02-OPT).

## Caméra
CAM-01 OV2640 roboter-bausatz. **HYP** : longueur totale 40 ±0,10 mm, FPC 24P pas 0,5, largeur 6 mm, contacts côté inférieur, d'après le dessin Heltec OV2640 (specs/datasheets/Heltec_OV2640_drawing_FPC.pdf). CAM-02 HC-FPC-0.5-24P-FHH20 à contacts double face : compatible quel que soit le côté.

## Points antérieurs toujours valables
- TPS61088 : VREF PWM 1,204 V typ, PFM 1,212 V (ZHCSDP8D rév. D, p.5). Inductance SWPA6045S1R0NT 1 µH adaptée.
- Rsense 2 × 0,75 Ω ; TPS61088 sans load switch ; buck-boost TPS63802 pour le 3V3.
- Base V2 : 36,8 mm, plat Ø69. Encombrement indicatif, validation finale @cad.


## Cellule PWR-08 — validation (12/12/2026 12:22)
- ampul AM7559 604050 1600 mAh (HYP) **validée par @spark** : 1,6 A en continu, en stock.
- Seuil du PCM : à mesurer au banc (contrat §6.6). ICHG reste à 0,5 A.
- Repli : DNK604050 1400 mAh (fiche : PCM de 3 à 5 A, sans prix ni stock).
