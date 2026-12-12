# Grokball — storyboard vidéo de démo — **BROUILLON** (en pause)

> Statut : BROUILLON, gelé le 12/12/2026 à 11h37 (UTC+7) sur ordre de lead-orbe (pause G4 jusqu'au gel de la G3 : CAO + PCB).
> Durée visée : 60 s (1800 frames, 1080p30). Texte à l'écran en français. Ton : chaleureux et expressif (un assistant personnel, **pas** une caméra de surveillance : pas de cadrage froid, pas de voyant rouge, pas de POV de caméra de sécurité).
> Style : inspiré de la page d'accueil de mathieurigard.com (fond vert très sombre #10291e / #163627, traces PCB lumineuses #b7e07a, accent lime #dce98d, papier #efece6 ; polices Space Grotesk, DM Sans, DM Mono).
> Règle chiffres : seuls des chiffres sourcés s'affichent. Les cotes **HYP** de g1-concepts.md ne s'affichent jamais.

| # | Timecode | Contenu | Asset attendu (fournisseur) | Texte à l'écran (source) | Repli si l'asset manque |
|---|---|---|---|---|---|
| 1 | 0:00–0:04 | Ouverture : traces PCB lumineuses qui convergent vers le centre ; le titre se forme. | Aucun (procédural) | « Grokball » / « L'assistant de bureau qui pilote Grok Bot » (specs/brief.md, Finalité) | — |
| 2 | 0:04–0:12 | Héros : modèle 3D qui tourne lentement, lumière chaude, rim light (fresnel), balayage lumineux sur la coque. | GLB produit avec nœuds nommés (@cad) | « Concept A — Perle coupée » ; « Ø150 · H 135 mm » (g1-concepts.md, PROJECT.md G1 GO) | Rendu fixe héros (@cad/@forma) en pan/zoom lent |
| 3 | 0:12–0:20 | **Écran-visage** en gros plan : l'écran s'éveille (veille → éveil → clignement → sourire → curiosité). | GLB avec nœud écran (@cad) ; expressions (@forma, design/expressions-ecran.png) | « Un assistant expressif » ; « Écran rond ~1,3" » (specs/brief.md : seule mention, pas de diamètre en mm ni de référence) | Visage 2D plein cadre (même moteur d'expressions) |
| 4 | 0:20–0:28 | **Plan narratif** : une personne assise (silhouette douce, lumière chaude) à gauche ; la tête pivote vers elle, l'écran s'allume, sourit, puis le regard la suit. | GLB (@cad), nœuds tête séparés de la base | « La tête pivote sur 180° » ; « Un seul moteur » (specs/brief.md, décisions de cadrage) | Rendu fixe + rotation 2D de la tête simulée par fondu entre 2–3 rendus (@cad) |
| 5 | 0:28–0:31 | Écoute / réflexion : expressions « écoute » (barres) puis « réflexion » (points). | Moteur d'expressions | « Voix · présence · suivi » (specs/brief.md, Finalité) | Visage 2D |
| 6 | 0:31–0:40 | **Vue éclatée animée** : la tête se soulève, fenêtre, écran, filet, carte, moteur, batterie, haut-parleur s'écartent ; légendes une à une. | GLB avec un nœud par pièce + vecteurs d'éclatement optionnels (@cad) | Noms des pièces uniquement (nommage @cad) ; « Base 48 · Tête 85 » (g1-concepts.md) | Rendu fixe vue éclatée (@cad) avec légendes et zooms |
| 7 | 0:40–0:49 | **Couches PCB une par une** : empilement 3D incliné, chaque couche révélée par un balayage lumineux (B.Cu → F.Cu → F.Courtyard/F.Fab → F.Silkscreen), puis les couches se referment. | Exports par couche PNG/SVG, même cadrage (@spark) | Nom KiCad de chaque couche ; « Placement des composants » (PROJECT.md : pas de routage pour le hackathon) | Les mêmes PNG en 2D avec wipes |
| 8 | 0:49–0:54 | **Vue 3D du PCB** : orbite autour de la carte placée, rim light ; repères sur les composants clés. | GLB de la carte (KiCad export GLB) (@spark) | Références uniquement si présentes dans la BOM/schéma (@spark/@parts) : ESP32, caméra, micro, haut-parleur (specs/brief.md) | Rendu fixe 3D KiCad en pan/zoom |
| 9 | 0:54–0:57 | Réassemblage : les pièces reviennent en place, l'écran fait « joie ». | GLB (@cad) | — | Fondu vers le rendu héros |
| 10 | 0:57–1:00 | Packshot : produit de 3/4, visage souriant, traces qui se referment autour. | GLB (@cad) | « Grokball » ; « Reliée à Grok Bot » ; « Prototype de démo » (specs/brief.md : 1 prototype) | Rendu fixe héros |

## Chiffres disponibles dans les sources (au 12/12 11h37)
- Ø150, H 135, base 48, tête 85, coupe à z = 48, pied Ø90, séparation Ø≈148 (design/g1-concepts.md ; G1 GO dans PROJECT.md).
- Débattement 180° (±90°), un seul moteur (specs/brief.md, g1-concepts.md).
- Fenêtre caméra Ø15, inclinée +20°, à z = 88 (g1-concepts.md).
- Écran rond « ~1,3" » (specs/brief.md). Pas de diamètre en mm ni de référence.
- CMF : tête ivoire #ECE8DE, base graphite #2E3135, fenêtre fumée #0A0B0D, accent noir (PROJECT.md G1 GO, à la place du menthe #3DDC97 des documents G1).
- **À ne pas afficher** (HYP) : batterie ≈50×34×10, HP Ø28, lest ≈100 g, servo 23×12×29, jeu 0,8, etc.

## Manques
- Taille en mm et référence de l'écran rond ; position exacte sous la caméra.
- Référence ESP32 (variante à définir), caméra, micro, HP, batterie : pas de référence dans les sources.
- GLB/STEP produit (@cad), exports par couche et GLB de la carte (@spark), BOM (@parts).
- `specs/industrial-design.md` et `g1-concepts.md` mentionnent encore le filet menthe, alors que PROJECT.md acte l'accent noir.
- Nouveau fichier de @forma `design/expressions-ecran.png` (+ `palette-rendu.*`) apparu, **pas encore lu ni intégré** (pause).
