# TP 4 : interaction et données volumineuses

**Séance 4 · Data visualisation · M2 MBDS · 90 minutes · travail individuel, à votre rythme**

| Partie | Durée | Objectif |
|---|---|---|
| A | 40 min | Info-bulle, filtre par mois, transition, accessibilité au clavier |
| B | 50 min | Afficher 6000 points : transparence, agrégation, canevas |

Le **mini-projet** (dossier `mini-projet/`, consigne dans `consigne.md`) prolonge ce TP : il se prépare à la maison, après les quatre séances.

**Livrables** (dans un `.zip` nommé `TP4_<etu>_<NOM>_<Prenom>.zip`) : le dossier `depart/` complété, une capture d'écran de la page et `modeles/REPONSES.md` complété.

**Fichiers fournis** : `lib/d3.min.js` (D3 version 7, local), `depart/index.html` (squelette avec des `TODO`), `depart/donnees.js` (ventes, comme au TP 3), `depart/volumineuses.js` (6000 clients fictifs : âge et dépense mensuelle).

**Outils** : éditeur de texte et navigateur récent. Aucun serveur : ouvrir `depart/index.html` directement, console avec la touche F12.

---

## Partie A : un graphique qui répond au visiteur (40 min)

### A1. Choix du mois (10 min)
Remplir la liste déroulante `#choixMois` avec un mois par option (`selectAll("option").data(...).join("option")`).

### A2. Barres du mois choisi (10 min)
Reprendre les barres du TP 3. Le **domaine de l'axe vertical est fixe** (0 à 100) : sans cela, chaque mois aurait sa propre échelle et la comparaison entre mois serait trompeuse.

### A3. Info-bulle (10 min)
Au survol d'une barre, afficher « Catégorie : valeur » avec la fonction fournie `montrer(event, texte)`, et la cacher avec `cacher`.

### A4. Mise à jour, transition, accessibilité (10 min)
1. Écrire `mettreAJour(mois)` : filtrer les données, refaire le join avec une **clé** (`.data(donnees, d => d.categorie)`), puis animer la hauteur avec `.transition().duration(700)`.
2. Appeler `mettreAJour` à chaque changement du `<select>`.
3. Rendre les barres atteignables au clavier : `tabindex="0"`, `role="img"`, `aria-label` (« Boissons : 70 »). Tester avec la touche Tab.

---

## Partie B : 6000 points (50 min)

Chaque panneau représente les mêmes 6000 clients (âge en abscisse, dépense en ordonnée). La fonction `chrono` affiche le temps de dessin ; les durées dépendent de l'ordinateur, seules les comparaisons comptent.

| Étape | Durée | Technique | Question |
|---|---|---|---|
| B1 | 10 min | Un cercle SVG par client, opacité pleine | Que voit-on ? Où sont la plupart des clients ? |
| B2 | 10 min | Même chose, `fill-opacity` 0,12 | Que révèle la transparence ? |
| B3 | 15 min | Agrégation en cases (âge par 3, dépense par 20), couleur séquentielle | Quelle information gagne-t-on ? Laquelle perd-on ? |
| B4 | 15 min | Canevas (`ctx.arc`) | Quel est l'avantage du canevas ? Quel est son inconvénient ? |

**Test de montée en charge** (facultatif) : multiplier les points par 10 (`POINTS.flatMap(p => Array(10).fill(p))`) et comparer le temps de B2 (SVG) et de B4 (canevas).

---

## Rédaction et dépôt (REPONSES.md)

Répondre aux questions de `modeles/REPONSES.md`, puis déposer le `.zip` par le formulaire.

## Pour aller plus loin (facultatif)

- Ajouter une légende interactive : cliquer sur une catégorie pour la mettre en évidence.
- Zoom et déplacement avec `d3.zoom()` sur le nuage de points.
- Info-bulle sur les cases de la carte de densité (nombre de clients).
