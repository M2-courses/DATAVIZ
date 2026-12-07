# Mini-projet : note d'intention

**Nom** : Rasetrarinjanahary Zo Tina (ETU002597)

## Public visé

Le service achats / logistique du magasin, qui prépare dès maintenant les commandes et les niveaux de stock pour l'année 2026. Contrairement au TP2 et au TP3, où le graphique s'adressait à la direction commerciale pour juger de l'efficacité de la campagne, ici le public doit décider d'une action opérationnelle concrète : combien commander, et pour quel rayon.

## Message en une phrase

Les Boissons vont encore tirer la demande cet été : il faut sécuriser leur réapprovisionnement dès maintenant, pendant que Snacks et Hygiène ne demandent pas d'ajustement urgent.

## Nouvelle question posée sur les données fournies

Le TP2 et le TP3 répondaient à « quelle rupture explique les ventes 2025, et à partir de quand ? ». Le mini-projet pose une question différente, tournée vers la décision : **de combien chaque rayon a-t-il progressé depuis janvier, et quel est l'ordre de grandeur à prévoir pour la commande 2026 ?** C'est pour répondre à cette question que la vue détaillée calcule, pour le mois choisi, la variation en % par rapport à janvier (donnée qui n'existait dans aucun graphique des TP précédents).

## Structure en quatre temps

1. **Contexte** : le magasin suit ses ventes mensuelles 2025 sur trois rayons (Boissons, Snacks, Hygiène) ; le service achats doit arbitrer ses commandes pour 2026 avant la prochaine saison d'été.
2. **Constat** : les Boissons sont passées de 40 à 97 (milliers d'unités) entre janvier et décembre, soit +143 %, pendant que Snacks progresse à peine (+27 %) et qu'Hygiène recule (-16 %) sur la même période.
3. **Cause (hypothèse)** : la rupture coïncide avec le lancement d'une campagne promotionnelle d'été en juin (déjà identifiée au TP2/TP3). Le jeu de données ne prouve pas ce lien de causalité, il ne fait que situer la date de la rupture ; c'est une hypothèse à vérifier avec le service marketing.
4. **Action** : prévoir dès juin 2026 un niveau de stock de Boissons au moins égal au pic de décembre 2025 (environ 97), et ouvrir une investigation séparée sur le recul d'Hygiène, qui n'a pas d'explication dans ce jeu de données.

## Choix de graphique et de couleur

| Élément | Choix | Justification |
|---|---|---|
| Graphique principal | Courbes, une par rayon, annotées | Montre en un coup d'œil la tendance et le point de rupture sur les 12 mois, comme au TP3 |
| Vue détaillée | Barres du mois choisi, domaine vertical fixe (0–100) | Permet de comparer un mois précis entre rayons sans que l'échelle ne change d'un mois à l'autre (même principe qu'au TP4, A2) |
| Couleur de Boissons | Bleu marine foncé (`#0C2D6B`), trait épais, pas de pointillé | C'est le rayon qui porte le message, il doit sauter aux yeux y compris en niveaux de gris |
| Couleur de Snacks / Hygiène | Deux gris (`#8A8A8A`, `#B5B5B5`), tirets différents | Contexte secondaire ; les styles de trait distincts évitent la confusion même sans couleur |
| Légende | Noms au bout des courbes, pas de légende séparée | Évite l'aller-retour entre le graphique et une légende ; en plus, survoler un nom isole sa courbe (interaction) |
| Barres par rayon | Même couleur que la courbe correspondante | Le lecteur relie immédiatement la barre du mois choisi à sa courbe dans la vue d'ensemble |

## Interactions

- **Info-bulle** au survol (et au focus clavier) d'un point de la courbe ou d'une barre : valeur exacte et variation depuis janvier.
- **Survol lié** : passer la souris sur le nom d'un rayon (ou sur sa courbe) isole cette série dans le graphique du haut et atténue les deux autres.
- **Sélection du mois** : cliquer sur un point de la courbe (ou appuyer sur Entrée une fois le point atteint au clavier avec Tab), ou choisir un mois dans la liste déroulante, met à jour la vue détaillée avec une transition et déplace un curseur orange dans le graphique du haut. Les deux commandes (clic et liste déroulante) pilotent le même état, donc elles restent toujours synchronisées.

## Limites des données

- Données fictives fournies pour le cours (mêmes valeurs qu'au TP2/TP3) : les volumes, l'ampleur de la hausse et jusqu'à l'existence de la « campagne d'été » ne sont pas vérifiés sur un vrai magasin.
- Une seule année (2025) : impossible de savoir si la hausse de Boissons est saisonnière (se répétera chaque été) ou ponctuelle (un seul événement) — l'action proposée suppose une répétition, ce qui reste à confirmer.
- Seulement trois rayons : aucune indication sur les autres rayons du magasin ni sur la marge (les ventes sont en volume, pas en valeur), donc la recommandation ne tient pas compte de la rentabilité.
- Pas de données de stock ni de ruptures passées : le graphique dit « la demande a augmenté », pas « le stock a manqué » ; l'action proposée (prévoir un niveau de commande) est donc une hypothèse de bon sens, pas une optimisation chiffrée.

## Test en niveaux de gris et au clavier

- **Niveaux de gris** : Boissons reste reconnaissable grâce à son trait plein et épais ; Snacks et Hygiène gardent des styles de tirets différents, donc aucune des trois séries ne se confond avec une autre même sans couleur.
- **Clavier** : tous les points de la courbe et toutes les barres sont atteignables avec Tab (`tabindex="0"`), affichent l'info-bulle au focus et peuvent être activés avec Entrée ou Espace pour les points de la courbe.

## Fichiers

- `index.html` + `donnees/donnees.js` + `lib/d3.min.js` : la page, à ouvrir directement dans le navigateur.
- `capture_ETU002597.png` : capture d'écran de la page.
