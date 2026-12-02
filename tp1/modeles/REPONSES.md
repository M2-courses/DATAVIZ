# Réponses — TP 1

**Nom :** Zotina  **Date :** 02/12/2026

## Partie A — Lecture critique

### Graphique 1
- **Question traitée :** Comment les ventes ont-elles évolué entre les quatre trimestres (T1 à T4) ?
- **Défaut(s) :** L'axe des ordonnées est tronqué (il commence à 495 et non à 0), ce qui exagère fortement des écarts en réalité minimes (environ +3 % entre T1 et T4). Le titre « Les ventes explosent » est orienté et trompeur, il interprète la donnée au lieu de la décrire.
- **Correction :** Faire démarrer l'axe des ventes à 0 pour restituer l'ampleur réelle de la progression, et remplacer le titre par une formulation neutre et descriptive, par exemple « Ventes par trimestre ».

### Graphique 2
- **Question traitée :** Comment les ventes se répartissent-elles entre les 8 régions ?
- **Défaut(s) :** Un camembert à 8 parts est difficile à lire : l'œil compare mal des angles, surtout quand plusieurs parts sont proches en taille. Les couleurs utilisées sont des teintes arc-en-ciel non ordonnées qui n'apportent aucune information (la couleur n'encode rien de plus que la catégorie déjà présente dans l'étiquette) et les parts ne sont pas triées par valeur, ce qui complique le classement des régions.
- **Correction :** Remplacer par un diagramme en barres horizontales, trié par valeur décroissante, avec une seule teinte (ou une teinte qui se dégrade), pour permettre une comparaison précise par longueur plutôt que par angle.

### Graphique 3
- **Question traitée :** Comment le chiffre d'affaires se compare-t-il entre les 5 agences (A à E) ?
- **Défaut(s) :** L'effet 3D déforme la perception des hauteurs à cause de la perspective : les barres du fond paraissent plus petites que celles de même valeur au premier plan, et certaines bases sont partiellement masquées. L'axe de profondeur (0.0 à 0.6) ne représente aucune variable réelle, il est purement décoratif et ajoute du bruit visuel sans information.
- **Correction :** Utiliser un diagramme en barres 2D classique, agences triées par chiffre d'affaires décroissant, vu de face, sans perspective ni profondeur artificielle.

### Graphique 4
- **Question traitée :** Les ventes évoluent-elles en lien avec la température au fil des mois ?
- **Défaut(s) :** Le graphique superpose deux échelles différentes (ventes à gauche, température à droite) choisies arbitrairement pour faire coïncider visuellement les deux courbes. Ce double axe est un procédé classique pour suggérer une corrélation qui n'est pas démontrée statistiquement : en changeant l'échelle de droite, on pourrait faire « coller » ou au contraire diverger les deux courbes à volonté.
- **Correction :** Remplacer par un nuage de points (ventes en fonction de la température) pour évaluer visuellement l'existence d'une relation, éventuellement complété par un coefficient de corrélation. Si l'on veut garder la lecture temporelle, préférer deux graphiques distincts empilés verticalement, partageant l'axe des mois, chacun avec sa propre échelle démarrant à une valeur cohérente (si possible à 0).

### Graphique 5
- **Question traitée :** Comment les ventes de 12 villes ont-elles évolué sur 12 mois ?
- **Défaut(s) :** C'est un « spaghetti chart » : 12 courbes superposées sont impossibles à suivre individuellement. Plusieurs couleurs se ressemblent fortement (plusieurs verts, plusieurs bleus/cyans), ce qui rend l'association courbe/légende peu fiable, surtout aux points de croisement.
- **Correction 1 :** Passer à des petits multiples (« small multiples ») : un mini-graphique par ville (12 panneaux avec la même échelle), ce qui permet de voir clairement la tendance propre à chaque ville.
- **Correction 2 :** Garder un graphique unique mais mettre en avant seulement les villes pertinentes pour la question (par exemple la meilleure et la moins bonne, ou le top 3), en grisant les autres courbes en arrière-plan ; ajouter des étiquettes directement au bout de chaque courbe mise en avant plutôt qu'une légende séparée.
- **Comparaison :** Les petits multiples offrent une lecture individuelle très claire de chaque tendance mais rendent la comparaison fine des niveaux absolus entre villes plus difficile (échelles séparées visuellement même si identiques). La mise en avant sélective conserve le contexte global et facilite la comparaison des courbes importantes entre elles, mais elle impose de choisir à l'avance quelles villes sont « intéressantes », au risque de masquer une information utile pour d'autres questions.

### Graphique 6
- **Question traitée :** Comment une mesure (chiffre d'affaires, effectif...) se compare-t-elle entre 4 catégories ?
- **Défaut(s) :** Il n'y a ni titre, ni étiquette d'axe (on ignore ce que mesure l'axe vertical et quelle est son unité), ni étiquettes de catégories sur l'axe horizontal (impossible de savoir à quoi correspond chaque barre). Chaque barre a une couleur différente sans légende alors que la catégorie est déjà encodée par la position : la couleur est redondante et n'ajoute aucune information.
- **Correction :** Ajouter un titre explicite, une légende/unité sur l'axe des ordonnées, les noms des catégories sur l'axe des abscisses, et utiliser une seule couleur uniforme pour toutes les barres (la position suffit à distinguer les catégories).

## Partie B — Choix du type de graphique

| N° | Types des variables | Variable en position | Type de graphique | Défaut à éviter |
|---|---|---|---|---|
| 1 | Mois : ordinale (temporelle) ; Ventes : quantitative | Ventes (en ordonnée), car c'est la mesure dont on suit l'évolution ; Mois en abscisse dans l'ordre chronologique | Courbe (line chart) | Tronquer l'axe des ventes ou espacer les mois de façon non régulière, ce qui déformerait la perception de la tendance |
| 2 | Ville : nominale ; Chiffre d'affaires : quantitative | Chiffre d'affaires, encodé par la longueur des barres | Diagramme en barres horizontales, trié par CA décroissant | Classer les villes par ordre alphabétique au lieu de l'ordre des valeurs, ou utiliser un camembert qui rend le classement difficile à lire |
| 3 | Prix : quantitative ; Quantité vendue : quantitative | Les deux variables reçoivent la position (une sur chaque axe) | Nuage de points (scatter plot) | Relier les points par une ligne (ce qui suggérerait un ordre/une continuité inexistante) ou ignorer la surimpression de points sans transparence |
| 4 | Âge : quantitative (continue) | Âge regroupé en classes en abscisse, effectif/fréquence en ordonnée | Histogramme | Choisir des classes (bins) trop larges ou trop étroites, ce qui peut masquer ou exagérer la forme réelle de la distribution |
| 5 | Mode de paiement : nominale ; Part : quantitative (proportion d'un tout = 100 %) | La part (%), idéalement par la longueur d'une barre ; le camembert reste acceptable ici vu le petit nombre de catégories (3) sommant à 100 % | Diagramme en barres (ou camembert à 3 parts à défaut), trié par valeur décroissante, avec les pourcentages affichés | Utiliser un effet 3D, ou ne pas trier/afficher les valeurs exactes, ce qui complique la lecture des parts |
| 6 | Satisfaction : ordinale (faible/moyenne/élevée) ; Agence : nominale | L'effectif ou la proportion de chaque niveau reçoit la position, empilée par agence, en respectant l'ordre de la variable ordinale | Barres empilées (stacked bar chart) par agence, segments ordonnés du plus faible au plus élevé niveau de satisfaction | Utiliser une palette de couleurs qualitative non ordonnée pour une variable ordinale (elle doit suivre un dégradé cohérent avec l'ordre), ou multiplier les camemberts (un par agence), peu comparables entre eux |
| 7 | Mois : ordinale (temporelle) ; Température : quantitative ; Précipitations : quantitative | Chaque variable quantitative reçoit sa propre position/échelle plutôt que de partager un même axe trompeur | Deux graphiques juxtaposés ou empilés partageant l'axe des mois (température en courbe, précipitations en barres), chacun avec sa propre échelle démarrant à une valeur cohérente | Le double axe superposé sur un même graphique (cf. graphique 4), où le choix arbitraire des échelles peut suggérer une corrélation qui n'existe pas forcément |
| 8 | Mois : ordinale (temporelle) ; Catégorie de produit : nominale ; Ventes : quantitative | Ventes en ordonnée, Mois en abscisse ; la catégorie encodée par la couleur | Courbes multiples (une par catégorie), avec légende claire, ou petits multiples si les courbes se chevauchent trop | Superposer trop de courbes aux couleurs proches (effet spaghetti, cf. graphique 5), rendant chaque catégorie difficile à suivre individuellement |
