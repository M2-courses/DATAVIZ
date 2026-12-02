# TP 2 : choisir les couleurs, puis raconter avec un graphique

**Séance 2 · Data visualisation · M2 MBDS · 90 minutes · travail individuel, à votre rythme**

| Partie | Durée | Objectif |
|---|---|---|
| A | 40 min | Choisir des palettes et tester les contrastes |
| B | 50 min | Raconter une histoire avec un graphique annoté |

**Livrables** : `modeles/REPONSES.md` complété et une image du graphique de la partie B (PNG), déposés par le formulaire avant la date limite.

**Fichiers fournis** : `donnees/ventes-mensuelles.csv` (données fictives), `outils/contraste.py`.

**Outil libre pour la partie B** : Excel, Python (matplotlib), Datawrapper, ou une esquisse sur papier photographiée.

---

## Partie A : couleur et accessibilité (40 min)

### A1. Choisir la famille de palette (10 min)

Pour chaque situation, indiquer la famille adaptée (qualitative, séquentielle ou divergente) et justifier en une phrase.

1. Part de marché de cinq opérateurs mobiles.
2. Température moyenne par mois, de janvier à décembre.
3. Écart des résultats à l'objectif, par agence (positif ou négatif).
4. Densité de population par région, en cinq classes.

### A2. Mesurer le contraste (15 min)

Le script `outils/contraste.py` calcule le rapport de contraste WCAG entre une couleur de texte et une couleur de fond.

```bash
python outils/contraste.py 222E76 FFFFFF
```

Tester les six couples ci-dessous, relever le rapport et indiquer s'il atteint le seuil de 4,5 pour le texte courant.

| N° | Texte | Fond | Usage |
|---|---|---|---|
| 1 | `222E76` | `FFFFFF` | Titre bleu marine |
| 2 | `76B729` | `FFFFFF` | Texte vert |
| 3 | `999999` | `FFFFFF` | Gris clair |
| 4 | `6E7385` | `FFFFFF` | Gris des légendes |
| 5 | `FFFFFF` | `0072B2` | Texte blanc sur bleu |
| 6 | `E69F00` | `FFFFFF` | Texte orange |

Proposer ensuite une correction pour chaque couple qui échoue (couleur de texte plus foncée).

### A3. Tester la vision des couleurs (15 min)

1. Ouvrir dans Chrome l'un des graphiques du TP 1 (`tp1/images/`).
2. Ouvrir les outils de développement, puis l'onglet **Rendu** (Rendering), et activer **Emulate vision deficiencies** : protanopie, deutéranopie, tritanopie, puis niveaux de gris.
3. Pour le graphique choisi, répondre dans `REPONSES.md` : les catégories restent-elles distinguables ? Quel double codage ajouter ?

---

## Partie B : raconter avec un graphique (50 min)

À partir de `donnees/ventes-mensuelles.csv` : trois catégories de produits, douze mois, ventes en milliers d'unités (données fictives).

### B1. Explorer et formuler le message (10 min)

1. Tracer rapidement les trois séries et repérer la rupture ou la tendance la plus nette.
2. Formuler le message en **une phrase** (le titre du futur graphique).
3. Désigner le public : direction commerciale, client ou étudiants.

### B2. Construire le graphique (25 min)

Cahier des charges :

- Un **titre qui conclut**, pas une étiquette de sujet.
- Une **annotation** qui situe l'événement explicatif.
- Une **couleur forte** pour la série clé, des gris pour les autres.
- Aucun quadrillage appuyé, pas de légende redondante : noms de séries au bout des courbes.
- Lisible **en niveaux de gris** (différencier aussi par le style de trait).
- Axe vertical qui commence à zéro, unité indiquée, source indiquée.

### B3. Vérifier et rédiger (10 min)

1. Tester le graphique avec l'émulation de vision de Chrome ou en niveaux de gris.
2. Rédiger dans `REPONSES.md` : le message, le public, la description textuelle du graphique (deux phrases, pour un lecteur d'écran) et la recommandation d'action.

---

## Pour aller plus loin (facultatif)

- Reproduire le graphique avec une palette divergente sur l'écart mensuel à la moyenne.
- Ajouter le tableau des données sous le graphique, comme alternative textuelle.
- Comparer deux titres pour le même graphique et dire quelle décision chacun appelle.
