# TP 3 : construire un graphique avec D3.js

**Séance 3 · Data visualisation · M2 MBDS · 90 minutes · travail individuel, à votre rythme**

| Partie | Durée | Objectif |
|---|---|---|
| A | 40 min | Sélections, liaison de données, échelles et axes |
| B | 50 min | Un diagramme en barres, puis un graphique en courbes annoté |

**Livrables** (dans un `.zip` nommé `TP3_<etu>_<NOM>_<Prenom>.zip`) : votre dossier `depart/` complété (`index.html`, `donnees.js`), une capture d'écran du graphique B2 (PNG) et `modeles/REPONSES.md` complété.

**Fichiers fournis** : `lib/d3.min.js` (D3 version 7, local : aucune connexion nécessaire), `depart/index.html` (squelette avec des `TODO`), `depart/donnees.js` (données fictives, variable `VENTES`).

**Outils** : un éditeur de texte (VS Code ou autre) et un navigateur récent. **Aucun serveur** : ouvrez `depart/index.html` directement dans le navigateur, et utilisez la console (touche F12) pour lire les erreurs.

> Conseil : après chaque `TODO`, enregistrez et rechargez la page. Une erreur affichée dans la console indique le numéro de ligne.

---

## Partie A : les bases de D3 (40 min)

### A1. Sélection (10 min)

1. Dans la console, tester `d3.select("#titre")` et `d3.selectAll("h2")`.
2. Dans le script, sélectionner `#titre`, remplacer son texte et lui donner la couleur `#222E76` avec `.text()` et `.style()`.

*Question pour REPONSES.md* : quelle différence entre `select` et `selectAll` ?

### A2. Liaison de données (15 min)

1. Lier le tableau `valeurs` à des rectangles : `d3.select("#a2").selectAll("rect").data(valeurs).join("rect")`.
2. Fixer les attributs avec des fonctions `(d, i) => ...` : `x` dépend de l'indice, `height` de la valeur.
3. Constater que les barres sont dessinées **à l'envers** : l'origine du SVG est en haut à gauche. Corriger avec `y = 110 - hauteur`.

*Question* : à quoi servent `d` et `i` dans `(d, i) => ...` ?

### A3. Échelles et axes (15 min)

1. Créer `x = d3.scaleBand().domain(noms).range([...]).padding(0.25)` et `y = d3.scaleLinear().domain([0, 50]).range([bas, haut])`.
2. Redessiner les barres avec `x(nom)`, `x.bandwidth()` et `y(valeur)`.
3. Ajouter les axes : `d3.axisBottom(x)` et `d3.axisLeft(y)`, appelés par `svg.append("g").attr("transform", ...).call(axe)`.
4. Définir les marges (haut, droite, bas, gauche) dans un objet et s'en servir pour les plages.

*Question* : pourquoi le domaine de `y` commence-t-il à 0 pour des barres ?

---

## Partie B : deux graphiques complets (50 min)

### B1. Barres des ventes de décembre (20 min)

Dans `#b1`, représenter `decembre` (une barre par catégorie) avec : marges, échelles, axes, **valeur écrite au bout de chaque barre**, une seule couleur. Pas de quadrillage, pas de légende.

### B2. Courbes annotées (30 min)

Dans `#b2`, représenter les trois séries mensuelles :

1. Regrouper avec `d3.group(donnees, d => d.categorie)` et convertir `mois` en date avec `d3.timeParse("%Y-%m")`.
2. Échelle `d3.scaleTime()` pour l'axe horizontal, `d3.line()` pour tracer chaque série.
3. Appliquer le cahier des charges du TP 2 : **Boissons en bleu marine et trait épais**, autres séries en gris avec un style de trait différent (tirets, pointillés), **nom de la série au bout de la courbe**, pas de légende.
4. Ajouter un **titre qui conclut**, un sous-titre, la **ligne verticale** et l'annotation « Campagne de juin », un axe vertical qui commence à 0 et son unité.

*Test final* : la page reste-t-elle lisible en niveaux de gris (émulation de vision de Chrome) ?

### Rédaction (5 min dans REPONSES.md)

Répondre aux questions de `modeles/REPONSES.md`, puis déposer le `.zip` par le formulaire.

---

## Pour aller plus loin (facultatif)

- Traduire les mois en français avec `d3.timeFormatLocale`.
- Ajouter une transition d'apparition des barres : `.transition().duration(800)`.
- Ajouter une info-bulle au survol (préparation à la séance 4).
