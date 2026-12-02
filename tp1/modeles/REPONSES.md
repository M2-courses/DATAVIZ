# Réponses — TP 1

**Nom :** Rasetrarinjanahary Zo Tina (ETU002597)  **Date :** 02/12/2026

## Partie A — Lecture critique

### Graphique 1
- **Question traitée :** Est-ce que les ventes ont augmenté entre T1 et T4 ?
- **Défaut(s) :** L'axe Y ne commence pas à 0, il démarre à 495. Du coup une différence de quelques unités (on passe de ~498 à ~512, genre 3%) a l'air énorme sur le graphique. En plus le titre "Les ventes explosent" en rajoute une couche, c'est clairement pas neutre.
- **Correction :** Remettre l'axe Y à partir de 0, et changer le titre pour un truc plus factuel du genre "Ventes par trimestre".

### Graphique 2
- **Question traitée :** Comment se répartissent les ventes entre les 8 régions ?
- **Défaut(s) :** Un camembert avec 8 parts c'est trop, on n'arrive pas vraiment à comparer les angles entre eux (par ex Région 1 vs Région 2, difficile de dire laquelle est plus grande au premier coup d'œil). Les couleurs sont choisies un peu n'importe comment (arc-en-ciel) alors qu'elles ne servent à rien de plus que l'étiquette déjà écrite à côté. Et les parts ne sont même pas triées.
- **Correction :** Un bar chart horizontal, trié du plus grand au plus petit, serait beaucoup plus lisible. Une seule couleur suffit puisqu'on n'a pas besoin de coder autre chose.

### Graphique 3
- **Question traitée :** Quel est le chiffre d'affaires des agences A à E, et laquelle fait le mieux ?
- **Défaut(s) :** Le 3D, ici, ça sert à rien à part faire joli — en vrai ça complique la lecture parce que la perspective fausse la perception des hauteurs (les barres du fond paraissent plus petites). Il y a même un axe de "profondeur" (0.0 à 0.6) qui ne correspond à aucune vraie variable.
- **Correction :** Un bar chart classique en 2D, vu de face, barres triées par valeur décroissante. Pas besoin de 3D pour comparer 5 valeurs.

### Graphique 4
- **Question traitée :** Est-ce que les ventes suivent la température au cours de l'année ?
- **Défaut(s) :** Il y a deux axes Y différents (ventes à gauche, température à droite) et les échelles ont visiblement été choisies pour que les deux courbes se superposent bien. C'est le problème classique du double axe : en changeant l'échelle de droite on peut faire dire ce qu'on veut au graphique, "coller" ou "décoller" les courbes à volonté, alors que ça ne prouve rien sur une vraie corrélation.
- **Correction :** Faire un nuage de points ventes/température pour vraiment regarder s'il y a une relation. Si on veut garder la vue par mois, mieux vaut deux graphiques séparés l'un en dessous de l'autre (même axe des mois) plutôt qu'un double axe sur le même graphique.

### Graphique 5
- **Question traitée :** Comment ont évolué les ventes des 12 villes sur l'année ?
- **Défaut(s) :** Avec 12 courbes en même temps, c'est un vrai plat de spaghettis, impossible de suivre une ville en particulier. En plus certaines couleurs se ressemblent trop (plusieurs verts/cyans/bleus), donc même avec la légende on galère à savoir quelle courbe correspond à quelle ville, surtout là où elles se croisent.
- **Correction 1 :** Faire des petits multiples : un petit graphique par ville (12 mini-graphiques côte à côte, même échelle). Chaque tendance devient super lisible individuellement.
- **Correction 2 :** Garder un seul graphique mais ne mettre en couleur que les villes intéressantes pour la question (par ex la ville 10 qui performe le mieux et la ville 1 qui performe le moins bien), et passer toutes les autres en gris clair en arrière-plan.
- **Comparaison :** Les petits multiples sont top pour voir la forme de chaque courbe sans confusion, mais c'est plus dur de comparer les niveaux absolus entre les villes (les yeux doivent sauter d'un panneau à l'autre). La mise en avant garde tout sur un seul graphique donc on compare plus facilement les courbes importantes entre elles, mais il faut choisir à l'avance quelles villes mettre en avant, donc on risque de rater une info si la question change.

### Graphique 6
- **Question traitée :** On dirait une comparaison entre 4 catégories, mais... de quoi exactement ?
- **Défaut(s) :** C'est justement le problème : pas de titre, pas de légende sur l'axe Y (on ne sait pas ce qui est mesuré ni l'unité), et même pas de noms sous les barres sur l'axe X. Impossible de savoir ce que représente le graphique. En plus chaque barre a sa propre couleur sans raison, alors que la position suffit déjà à distinguer les catégories.
- **Correction :** Ajouter un titre, un label sur l'axe Y avec l'unité, les noms des catégories sous chaque barre, et mettre toutes les barres dans la même couleur.

## Partie B — Choix du type de graphique

| N° | Types des variables | Variable en position | Type de graphique | Défaut à éviter |
|---|---|---|---|---|
| 1 | Mois : ordinale ; Ventes : quantitative | Ventes en Y (c'est ce qu'on veut suivre), Mois en X dans l'ordre chronologique | Courbe (line chart) | Tronquer l'axe Y, ça ferait croire à une évolution plus forte qu'en réalité |
| 2 | Ville : nominale ; CA : quantitative | Le CA, via la longueur des barres | Bar chart horizontal, trié par CA décroissant | Trier par ordre alphabétique au lieu de trier par valeur, ou faire un camembert (dur à classer) |
| 3 | Prix : quantitative ; Quantité : quantitative | Les deux, une par axe | Nuage de points | Relier les points avec une ligne, ça n'a pas de sens ici (pas d'ordre temporel) |
| 4 | Âge : quantitative | Âge regroupé en tranches en X, nombre de clients en Y | Histogramme | Mal choisir la taille des classes (trop large ou trop fine), ça change complètement l'allure de la distribution |
| 5 | Mode de paiement : nominale ; Part : quantitative (en %, total = 100%) | La part en %, par la longueur des barres (le camembert passe aussi vu qu'il n'y a que 3 catégories) | Bar chart (camembert acceptable ici) | Faire un camembert en 3D, ou ne pas afficher les % |
| 6 | Satisfaction : ordinale ; Agence : nominale | Le nombre/proportion de clients par niveau, empilé par agence | Barres empilées, avec les niveaux de satisfaction toujours dans le même ordre (faible → élevée) | Utiliser des couleurs qui ne respectent pas l'ordre de la variable (ex : des couleurs au hasard pour faible/moyenne/élevée) |
| 7 | Mois : ordinale ; Température : quantitative ; Précipitations : quantitative | Chaque variable garde sa propre échelle, pas de partage d'axe | Deux graphiques côte à côte ou l'un sous l'autre, partageant l'axe des mois (ex. courbe pour la température, barres pour les précipitations) | Le double axe sur le même graphique (comme dans le graphique 4), qui peut faire croire à un lien qui n'existe pas forcément |
| 8 | Mois : ordinale ; Catégorie de produit : nominale ; Ventes : quantitative | Ventes en Y, Mois en X, catégorie encodée par la couleur | Plusieurs courbes (une par catégorie) avec légende claire | Mettre trop de courbes avec des couleurs trop proches (effet spaghetti comme dans le graphique 5) |
