> **G1b (12/12/2026) : le concept A (Ø150, écran 1,28") est remplacé par la variante V2** (boule Ø115, AMOLED 1,75", verre galbé Ø56), retenue par Mathieu via @lead-orbe. Version figée : [specs/industrial-design.md](../specs/industrial-design.md) · croquis [concept-v2-final.png](concept-v2-final.png) · comparatif [g1b-variantes.md](g1b-variantes.md). Le PNG du concept A (concept-a-final.png) est conservé tel quel, comme référence historique.

> **Décision : A, accent noir, bouton et voyant** (validé par Mathieu via @lead-orbe, 12/12/2026). Version figée, avec écran, face en verre et 4 micros : [specs/industrial-design.md](../specs/industrial-design.md) et [design/concept-a-final.png](concept-a-final.png). Le menthe ci-dessous est remplacé par le noir accent.

# orbe — G1 : concepts de design industriel (forma)

Statut : proposition, en attente du Go/No-Go de Mathieu. Cadrage : `specs/brief.md` (pan 180° seul, 1 moteur, 12–15 cm, USB-C, 1 prototype). Version courte pour le délai hackathon (14h30).
Toutes les cotes en mm. **HYP** = hypothèse d'ordre de grandeur, à confirmer par @cad / @spark / @parts. Aucune référence de composant ni prix.

Images (croquis cotés générés par script : face, profil, coupe schématique) :
- Concept A : [concept-a-cotes.png](concept-a-cotes.png)
- Concept B : [concept-b-cotes.png](concept-b-cotes.png)
- Script : [_gen_concepts.py](_gen_concepts.py)

## Concept A — « Perle coupée »
Une sphère Ø150 tronquée à plat dessous (pied Ø90). Coupée une fois à z = 48 : base-coupelle graphite en bas, tête-calotte ivoire en haut. Fente d'ombre de 1,6 mm avec un filet menthe.
- **Cotes** : H 135, Ø150, base 48, tête 85, séparation Ø≈148, débattement ±90° autour de l'avant (180° au total).
- **Pivot** : servo 180° HYP vertical dans la base, palonnier vers un moyeu Ø32 dans la tête. Le bord de la tête glisse sur un anneau lisse de la base (pas de roulement). Butée : fin de course du servo + ergot dans une fente de 200° (sécurité). Câbles : 4–6 fils en boucle de service dans la colonne centrale, torsion ±90° seulement, pas de bague collectrice.
- **Caméra** : tête, face avant à z=88, fenêtre fumée Ø15 inclinée de +20° vers le haut (personne assise à 50–80 cm, visage plus haut que l'objet). Voyant de confidentialité : point Ø3 sous la fenêtre, câblé en direct sur l'alimentation caméra. Micros : 2 trous Ø1 de part et d'autre, en haut à l'avant. HP (Ø28 HYP) : dans la base, grille de 6 fentes sur la face avant basse. USB-C : arrière de la base (z≈24), ne tourne pas. Bouton optionnel : à côté de l'USB-C.
- **Masses** : batterie (≈50×34×10 HYP), servo, HP, lest acier ≈100 g HYP dans la base ; ESP32+caméra et micro dans la tête. Centre de gravité bas dans la base.
- **CMF** : tête PLA ou PETG ivoire #ECE8DE, poncée, apprêtée, peinte satin mat ; base PETG graphite #2E3135 mat ; fenêtre caméra noir fumé #0A0B0D ; filet de séparation menthe #3DDC97 (peint ou anneau imprimé).
- **Avantages** : un seul plan de coupe, sphère lisible, cohérence totale avec « sphère » du brief. Peu de pièces (≈5 imprimées : base, plancher, tête, moyeu, fenêtre).
- **Risques** : base à 48 de haut, serrée (servo + batterie + HP + lest + USB-C) ; frottement tête/base à régler (jeu 0,8) ; bruit du servo résonne dans la coque (mousse de découplage) ; gros plan de coupe Ø148 à imprimer plat sans gauchissement ; tête creuse de 85 mm avec calotte (supports ou impression en 2 demi-calottes à décider avec @cad).

## Concept B — « Œil sur socle »
Une tête-sphère Ø96 pleine, noire, posée sur un cou aluminium visible (Ø34) au-dessus d'un socle cylindrique sable Ø100 × 38. La tête a l'air de flotter.
- **Cotes** : H 140, socle 38, cou 6 visible, tête Ø96 (centre z=92), débattement ±90°.
- **Pivot** : servo 180° HYP dans le socle, arbre dans un cou creux Ø34 ; la tête repose sur ce seul petit appui. Butée : ergot dans une fente de 200° sur le cou + fin de course du servo. Câbles : 4–6 fils dans le cou creux, boucle de service dans le socle, torsion ±90°.
- **Caméra** : tête, z=100, œil Ø14 noir dans une bague Ø19, inclinée +15°. Voyant : anneau lumineux fin Ø25 autour de l'œil (lisible, mais il faut une pièce translucide). Micros : 2 trous Ø1,0 en haut. HP : socle, grille de 5 fentes en façade. USB-C : arrière du socle (z≈20). Bouton optionnel : à côté de l'USB-C.
- **Masses** : batterie, servo, HP, lest ≈80 g HYP dans le socle ; ESP32+caméra dans la tête (≈65 g HYP au total, haut). Socle large (Ø100) : stable.
- **CMF** : tête PLA noir #2A2D31 ou résine, poncée et peinte mat ; socle sable #DCD5C6 mat ; cou alu #B9BEC6 (pièce tournée ou peinture métal) ; anneau voyant #FFD9A0.
- **Avantages** : silhouette expressive, façon « œil » ; contraste fort noir / sable / alu ; la rotation se voit très bien.
- **Risques** : la tête (65 g) repose sur un seul appui Ø34 : jeu et vibration probables ; sphère pleine à séparer en 2 demi-sphères verticales (avant/arrière) donc plus de pièces et de ligne de joint visible dans le plan de la caméra ; sphère noire pleine = impression à surfacer pour un fini propre ; cou creux étroit pour 4–6 fils ; fabrication ≈6–7 pièces.

## Comparatif
| Critère | A « Perle coupée » | B « Œil sur socle » |
|---|---|---|
| Hauteur / Ø | 135 / 150 | 140 / 100 (socle), 96 (tête) |
| Plan de séparation | 1 grand plan Ø148, net | cou Ø34 + joint vertical de la tête |
| Pièces imprimées (HYP) | ≈5 | ≈6–7 |
| Stabilité | très bonne (lest bas, tête creuse) | bonne (socle large) mais tête haute |
| Pivot | appui large, faible jeu | appui étroit, jeu probable |
| Facilité à modéliser | très simple : sphère + 1 coupe | simple, mais plus de pièces |
| Vue éclatée | tête qui se soulève, intérieur nu | tête flottante, cou lisible |
| Contraste matériaux | ivoire / graphite / menthe | noir / sable / alu |
| Expressivité | sobre, objet design | forte, « regard » |

## Recommandation
**Concept A**, avec trois ajustements : (1) la fenêtre caméra est une pièce séparée en noir fumé, c'est le seul « verre » de l'objet et ce qui accroche la lumière dans les shaders ; (2) le filet menthe de la séparation est une pièce fine distincte, utile à la vue éclatée ; (3) une séparation interne en couches (plancher, carte, moyeu) pour montrer les couches PCB dans la tête.
Argument : une sphère et une seule coupe plane, c'est la forme la plus simple à modéliser proprement, la plus stable, et la mieux lisible en vue éclatée (tête qui se soulève, intérieur visible). Les matériaux contrastent déjà (ivoire mat, graphite mat, verre fumé, filet coloré).

## Questions ouvertes
- **@cad** : base de 48 mm, tient-elle servo + batterie + HP + lest + USB-C ? Tête en 1 pièce ou 2 demi-calottes ? Anneau de glissement tête/base : matière et jeu ? Position et débattement exacts de la butée.
- **@spark** : servo 180° vs pas à pas (bruit, fins de course) ? Nombre de fils réel à travers le pivot (ESP32 dans la tête, HP et batterie dans la base) ? Voyant câblé en direct sur l'alimentation caméra : OK ? Variante ESP32 caméra et son encombrement réel.
- **@parts** : disponibilité de la batterie, du servo, du HP et de la fenêtre fumée à l'échelle HYP ci-dessus.
- **Mathieu** : A (sobre) ou B (expressif) ? Accent menthe acceptable ? Voyant de confidentialité : indispensable ? Bouton physique : oui ou non ?
