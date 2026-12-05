# TP 4 : réponses

**Nom** : Rasetrarinjanahary Zo Tina (ETU002597)

---

## Partie A

**A2.** Pourquoi le domaine de l'axe vertical est-il fixe d'un mois à l'autre ?

Si on laissait `d3.scaleLinear().domain(d3.extent(...))` recalculer le max à chaque changement de mois, un mois à faibles ventes (par exemple Hygiène en décembre, autour de 20) donnerait une barre aussi haute visuellement qu'un mois à fortes ventes (Boissons en septembre, autour de 90), simplement parce que l'échelle se réajuste. On perdrait la possibilité de comparer les mois entre eux d'un simple coup d'œil sur la hauteur des barres. En fixant le domaine à `[0, 100]` une bonne fois pour toutes, la même hauteur de barre représente toujours la même valeur, quel que soit le mois affiché.

**A4.** Rôle de la clé `d => d.categorie` dans `.data(donnees, cle)` :

Sans clé, D3 associe les éléments du tableau aux rectangles existants uniquement par leur position dans le tableau (le 1er élément au 1er rect, etc.). Avec la clé, D3 associe chaque donnée au rectangle qui porte déjà la même catégorie, peu importe l'ordre. Ça change tout pour la transition : quand on change de mois, la barre "Boissons" reste la même barre DOM, elle anime juste sa hauteur vers la nouvelle valeur, au lieu d'être supprimée et recréée d'un coup (ce qui casserait l'animation et, accessoirement, ferait perdre le focus clavier posé dessus).

**A4.** Comment une personne qui navigue au clavier atteint-elle une barre, et quel texte lit un lecteur d'écran pour cette barre ?

Avec `tabindex="0"`, chaque `<rect>` entre dans l'ordre de tabulation de la page : en appuyant sur Tab depuis le `<select>`, le focus se déplace barre après barre (un contour orange apparaît grâce au CSS `rect.barre:focus`). Grâce à `role="img"` et `aria-label="Boissons : 70"` (par exemple), un lecteur d'écran annonce directement "Boissons : 70, image" quand la barre reçoit le focus, sans que la personne ait besoin de voir le graphique. J'ai aussi branché l'info-bulle visuelle sur les évènements `focus`/`blur` en plus de `mouseover`/`mouseout`, pour qu'une personne qui voit l'écran mais navigue au clavier (plutôt qu'à la souris) ait elle aussi le repère visuel.

---

## Partie B

| Panneau | Temps mesuré (ms) | Observation |
|---|---|---|
| B1. SVG, opacité pleine | 67 | Le nuage a la bonne forme générale (la dépense augmente avec l'âge) mais le centre est une tache bleue uniforme : impossible de voir où sont vraiment concentrés les 6000 points. |
| B2. SVG, transparence | 58 | On voit nettement une zone plus sombre vers 35-50 ans / 100-150 de dépense : c'est là que les points se superposent le plus, donc là qu'il y a le plus de clients. |
| B3. Cases agrégées | 10 | La densité devient lisible tout de suite grâce au dégradé de bleu, et c'est beaucoup plus rapide à dessiner (quelques dizaines de cases au lieu de 6000 cercles). |
| B4. Canevas | 5 | Le plus rapide des quatre, et visuellement identique à B1 (mêmes 6000 points en opacité pleine). |

*(Les temps varient d'une exécution à l'autre selon la machine ; seul l'ordre entre les panneaux est resté stable chez moi : SVG > SVG transparent > cases > canevas.)*

**B1.** Quel défaut de lecture apparaît (indice : zone la plus dense) ?

Du sur-tracé ("overplotting") : des milliers de points tombent aux mêmes coordonnées ou tout près, et en opacité pleine un cercle en cache complètement un autre. Résultat : la zone la plus dense (le centre du nuage) ressort comme un simple bloc bleu plein, qui a exactement la même apparence qu'une zone à 50 clients superposés ou à 500. On voit la forme globale du nuage mais on perd toute information sur la concentration réelle.

**B3.** Information gagnée, information perdue :

Gagnée : la densité par zone devient immédiatement lisible par la couleur (plus c'est bleu foncé, plus il y a de clients dans cette case d'âge/dépense), ce qu'aucune des deux versions en points ne montrait clairement. Perdue : les clients individuels disparaissent, remplacés par un compteur de zone ; un client un peu atypique au milieu d'une case dense devient invisible, noyé dans le total de la case. On perd aussi un peu de précision à cause du découpage arbitraire (pas de 3 ans, pas de 20) : un client de 29 ans et un de 32 ans tombent dans des cases différentes alors qu'ils sont très proches.

**B4.** Avantage et inconvénient du canevas par rapport au SVG :

Avantage : la vitesse. Le canevas ne crée aucun élément DOM (pas de `<circle>` par client), il dessine directement des pixels dans une image bitmap, donc le navigateur n'a ni à créer, ni à garder en mémoire, ni à mettre en page 6000 nœuds — d'où le temps le plus court du tableau. Inconvénient : on perd l'interactivité "gratuite" du DOM. Un `<circle>` SVG peut recevoir directement un `.on("mouseover", ...)` ou un `tabindex`, pas un pixel dessiné sur un canevas ; pour une info-bulle ou un graphique accessible au clavier sur le canevas, il faudrait recalculer soi-même quel point est sous la souris (ou superposer une couche SVG invisible par-dessus), ce que je n'ai pas fait ici faute de temps.

**Choix.** Pour 6000 points, quelle technique recommandez-vous et pourquoi ? Et pour 600 000 points ?

Pour 6000 points, je recommande B3 (l'agrégation en cases) : le temps de dessin est déjà très correct en SVG classique, mais surtout c'est la seule des quatre versions qui répond vraiment à la question "où sont les clients ?" sans sur-tracé, tout en gardant des éléments DOM interactifs (une info-bulle sur chaque case resterait facile à ajouter). Pour 600 000 points, je passerais au canevas (B4) : à ce volume, créer un élément SVG par point deviendrait bien trop lent et finirait par saturer la mémoire du navigateur, alors que le canevas resterait rapide ; je garderais quand même l'agrégation en cases par-dessus (dessinée sur un canevas plutôt qu'en SVG) pour que le résultat reste lisible et pas juste un nuage de pixels compact.

---

## Difficultés rencontrées

- Au début, je recalculais l'ordre des catégories à chaque appel de `mettreAJour` à partir du tableau filtré (`donneesMois.map(d => d.categorie)`), et comme cet ordre dépendait de l'ordre d'apparition dans les données, les barres changeaient parfois de place au lieu de juste changer de hauteur pendant la transition. Corrigé en fixant une bonne fois pour toutes `const categories = ["Boissons", "Snacks", "Hygiène"]` en dehors de la fonction.
- Pour les nouvelles barres (au tout premier affichage), je les faisais d'abord apparaître directement à leur hauteur finale : ça marchait, mais aucune transition n'était visible au chargement. J'ai changé la partie `enter` du `.join()` pour démarrer les barres à `height = 0` sur la ligne de base, et laisser la transition les faire "pousser" vers le haut — plus cohérent avec l'esprit de la partie A4.
- En B3, j'ai mis du temps à placer correctement le coin des cases : comme l'axe Y est inversé (les grandes valeurs sont en haut, donc à un petit y en pixels), j'avais d'abord mis `y = yB(caseDepense)`, ce qui décalait chaque case d'un cran vers le bas par rapport à sa vraie plage de valeurs. Il fallait prendre `y = yB(caseDepense + pasDepense)` : le haut de la case correspond à la borne haute de la plage de dépense, pas à sa borne basse.
- Le panneau B4 (canevas) n'a pas d'axes contrairement aux trois autres : `habillerB()` fait des `.append()` sur une sélection D3, ce qui fonctionne pour un `<svg>` mais pas pour un `<canvas>` (il aurait fallu superposer un second SVG transparent par-dessus pour dessiner les axes, ce que l'énoncé ne demandait pas explicitement). Je l'ai laissé sans axes, en comparant juste visuellement sa forme à celle de B1 pour vérifier que les points étaient bien aux mêmes endroits.
