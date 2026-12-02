# TP 2 : réponses

**Nom** : Rasetrarinjanahary Zo Tina (ETU002597)

---

## Partie A

### A1. Familles de palettes

| Situation | Famille | Justification en une phrase |
|---|---|---|
| 1. Part de marché de cinq opérateurs | Qualitative | Ce sont des catégories sans ordre entre elles (Orange n'est pas "plus" qu'un autre opérateur), donc il faut des couleurs bien distinctes, pas un dégradé. |
| 2. Température moyenne par mois | Séquentielle | C'est une seule grandeur qui va du plus froid au plus chaud, un dégradé d'une seule teinte (clair → foncé) suffit à montrer l'intensité. |
| 3. Écart des résultats à l'objectif | Divergente | Il y a un vrai zéro au milieu (l'objectif atteint) et deux sens opposés (en dessous / au-dessus), donc deux teintes qui partent d'un centre neutre. |
| 4. Densité de population en cinq classes | Séquentielle | Les 5 classes sont ordonnées de la densité la plus faible à la plus forte, un dégradé d'une seule couleur montre bien la progression. |

### A2. Contraste

J'ai lancé le script sur les 6 couples, voilà ce que ça donne :

| N° | Rapport mesuré | Seuil 4,5 atteint (oui/non) | Correction proposée (code hexadécimal) |
|---|---|---|---|
| 1 | 12,21 | Oui | — (déjà bon) |
| 2 | 2,45 | Non | `#52801C` (vert plus foncé, rapport 4,71) |
| 3 | 2,85 | Non | `#6B6B6B` (gris plus foncé, rapport 5,33) |
| 4 | 4,71 | Oui | — (déjà bon) |
| 5 | 5,19 | Oui | — (déjà bon) |
| 6 | 2,25 | Non | `#8A5F00` (orange/marron plus foncé, rapport 5,65) |

Les couples 2, 3 et 6 sont tous trop clairs par rapport au fond blanc. Pour corriger j'ai juste assombri chaque couleur en gardant à peu près la même teinte, jusqu'à repasser au-dessus de 4,5.

### A3. Émulation de vision

- **Graphique du TP 1 choisi :** graphique-2.png (le camembert "Ventes par région", 8 régions).
- Comme je n'ai pas pu activer "Emulate vision deficiencies" directement dans les DevTools de Chrome pendant ce TP, j'ai simulé le même effet avec les matrices de transformation protanopie/deutéranopie/niveaux de gris en Python (même principe que l'outil de Chrome).
- **Catégories distinguables en protanopie / deutéranopie ?** Non, pas toutes. Région 1 et Région 2 (bleu et violet à l'origine) deviennent quasiment la même couleur bleu-violet. Région 6 et Région 7 (les teintes jaune/vert) se confondent aussi beaucoup.
- **Catégories distinguables en niveaux de gris ?** Encore pire : Région 1 et Région 8 (violet et rouge à l'origine) donnent presque le même gris foncé, et Région 2/Région 3 donnent un gris très proche aussi. Sans les étiquettes texte à côté de chaque part, ce graphique serait illisible.
- **Double codage à ajouter :** ajouter la valeur (ou le %) directement écrite sur chaque part, et/ou des motifs de remplissage différents (hachures, pointillés) en plus de la couleur. Ça confirme encore plus ce qu'on avait déjà noté au TP1 : avec 8 parts et des couleurs mal choisies, ce graphique pose vraiment problème, y compris pour les daltoniens.

---

## Partie B

### B1. Message et public

- **Message en une phrase** (titre du graphique) : La campagne d'été a fait décoller les Boissons, pas les autres catégories.
- **Public visé :** Direction commerciale (l'idée c'est de leur donner un élément pour décider de reconduire ou non la campagne l'an prochain).

J'ai d'abord tracé les 3 courbes vite fait pour voir ce qui ressortait : Snacks et Hygiène sont quasi plates toute l'année, alors que Boissons fait un vrai bond entre mai (43) et juin (70), puis continue de monter jusqu'à décembre (97). C'est clairement la rupture la plus nette du jeu de données, donc c'est elle qui devient le message.

### B2. Choix de conception

| Élément | Choix | Justification |
|---|---|---|
| Type de graphique | Courbe (line chart), une ligne par catégorie | On regarde une évolution dans le temps sur 12 mois, la courbe est ce qui montre le mieux une tendance/rupture |
| Série mise en avant et couleur | Boissons, en bleu foncé (#0072B2), trait épais | C'est la série qui porte le message, donc c'est elle qui doit sauter aux yeux en premier |
| Couleur et style des autres séries | Snacks et Hygiène en gris clair, traits plus fins, avec des styles différents (tirets pour Snacks, pointillés pour Hygiène) | Elles servent juste de contexte, pas besoin de couleur vive ; les styles de trait différents permettent de les distinguer même en niveaux de gris |
| Annotation | Flèche + texte "Campagne été : +63 % en un mois" pointant vers juin | Ça situe directement l'événement qui explique la rupture, sans obliger le lecteur à deviner |
| Axe vertical (départ, unité) | Commence à 0, unité "Ventes (milliers d'unités)", source indiquée en bas | Pour ne pas exagérer visuellement la hausse (même défaut que le graphique 1 du TP1 si on tronque l'axe) |

Pas de légende à part : j'ai mis le nom de chaque série directement au bout de sa courbe, ça évite d'avoir à faire des allers-retours entre le graphique et une légende.

### B3. Rédaction

- **Description textuelle** (deux phrases, pour un lecteur d'écran) : Entre janvier et mai 2025, les ventes de Boissons sont restées stables autour de 40 000 à 44 000 unités par mois, pendant que Snacks oscillait entre 30 et 35 et Hygiène entre 20 et 26. À partir de juin, les ventes de Boissons ont bondi de 63 % en un mois pour atteindre 97 000 unités en décembre, alors que Snacks et Hygiène n'ont presque pas changé sur la même période.
- **Recommandation d'action :** Reconduire la campagne d'été sur Boissons l'année prochaine vu l'impact, et regarder pourquoi elle n'a pas du tout profité à Snacks ou Hygiène (peut-être tester une offre croisée la prochaine fois).
- **Test en niveaux de gris :** Lisible, oui. Même sans couleur, Boissons reste reconnaissable grâce à son trait plus épais et continu, et les deux autres séries gardent des styles de trait différents (tirets vs pointillés), donc on ne les confond pas malgré le gris.

### Livrable image

Fichier joint : `graphique_tp2_ETU002597.png`
