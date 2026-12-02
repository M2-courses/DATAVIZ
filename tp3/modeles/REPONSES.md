# TP 3 : réponses

**Nom** : Rasetrarinjanahary Zo Tina (ETU002597)

---

## Partie A

**A1.** Différence entre `select` et `selectAll` :

`select` renvoie seulement le premier élément qui correspond (ex: le premier `#titre` trouvé). `selectAll` renvoie tous les éléments qui correspondent, sous forme d'une sélection avec plusieurs éléments dedans — c'est celle-là qu'on utilise pour lier un tableau de données à plusieurs éléments avec `.data()`.

**A2.** Rôle de `d` et de `i` dans `(d, i) => ...` :

`d` c'est la valeur du tableau associée à l'élément en cours (le datum), `i` c'est sa position/index dans le tableau. Par exemple pour `valeurs = [42, 35, 28, 21]`, sur le 2e rectangle, `d` vaut 35 et `i` vaut 1.

**A2.** Pourquoi les barres apparaissent-elles à l'envers au premier essai ?

Parce que dans un SVG l'origine (0,0) est en haut à gauche, pas en bas à gauche comme un repère "normal". Du coup si on met `y = 0` et qu'on augmente la hauteur, le rectangle grandit vers le bas, donc les barres hautes "pendent" du haut au lieu de partir d'une ligne de base en bas. Il faut calculer `y = 110 - hauteur` pour que le bas du rectangle reste collé à 110 et que la barre pousse vers le haut.

**A3.** Pourquoi le domaine de `y` commence-t-il à 0 pour des barres ?

Parce que dans un bar chart c'est la longueur de la barre qui porte l'information (comme pour le graphique 1 du TP1). Si l'axe ne partait pas de 0, deux barres de tailles différentes n'auraient plus un rapport de longueur proportionnel au rapport réel des valeurs, et ça fausserait la lecture.

**A3.** Différence entre `scaleBand` et `scaleLinear` :

`scaleBand` sert pour des catégories (des valeurs discrètes, du texte), elle découpe l'espace disponible en bandes égales, une par catégorie. `scaleLinear` sert pour des nombres continus, elle fait une interpolation proportionnelle entre le domaine (les valeurs des données) et le range (les pixels à l'écran).

---

## Partie B

**B1.** Choix de conception (couleur, étiquettes, absence de quadrillage) :

Une seule couleur bleue pour toutes les barres, vu qu'il n'y a qu'une seule série (pas besoin de coder autre chose que la position). La valeur exacte est écrite au-dessus de chaque barre pour que le lecteur n'ait pas à lire précisément sur l'axe Y. Pas de quadrillage ni de légende, ça n'aurait rien apporté de plus pour 3 catégories seulement.

**B2.** Titre choisi :

« La campagne d'été a fait décoller les Boissons, pas les autres catégories » — le même message qu'au TP2, pour rester cohérent sur ce jeu de données.

**B2.** Annotation et justification :

Une ligne verticale pointillée en juin, avec le texte « Campagne de juin » au-dessus. Je l'ai mise exactement au mois où la courbe des Boissons décolle (entre mai à 43 et juin à 70), pour que le lecteur voie tout de suite à quel endroit regarder sans avoir à deviner où se situe la rupture.

**B2.** Lisible en niveaux de gris (oui/non) et pourquoi :

Oui. J'ai testé en convertissant la capture en niveaux de gris : Boissons reste identifiable grâce à son trait plus épais et continu, Snacks garde ses tirets et Hygiène ses pointillés, donc les trois courbes restent différenciables même sans la couleur.

---

## Difficultés rencontrées

- Comme prévu par l'énoncé, mes premières barres en A2 étaient bien à l'envers (pendues du haut du SVG) avant que je corrige avec `y = 110 - hauteur`.
- En B1, j'avais oublié `.nice()` sur l'échelle Y : l'axe s'arrêtait pile à 97 avec des graduations moches. Ajouter `.nice()` a arrondi ça proprement.
- Première version de B1 : la marge du bas était trop petite et le nom "Hygiène" se faisait couper par le bord du SVG. Augmenté `margeB1.bas` à 40 pour que les étiquettes de l'axe X aient la place.
- Les mois de l'axe de B2 s'affichent en anglais (February, March, ...) parce que `d3.timeFormat`/`scaleTime` utilise l'anglais par défaut et que je n'ai pas ajouté la locale française (`d3.timeFormatLocale`) proposée dans le "pour aller plus loin" facultatif — je l'ai laissé tel quel faute de temps.
