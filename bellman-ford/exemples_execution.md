# Exemples d'exécution

## Graphe de l'énoncé

![Graphe de l'énoncé](images/graphe.png)

```
> python bellman_ford.py graphes/graphe.txt
Plus courts chemins depuis le nœud A :
Vers B : distance = 4, chemin : A → B
Vers C : distance = 1, chemin : A → B → C
Vers D : distance = 4, chemin : A → B → C → D

> python bellman_ford.py graphes/graphe.txt B
Plus courts chemins depuis le nœud B :
Vers A : non atteignable
Vers C : distance = -3, chemin : B → C
Vers D : distance = 0, chemin : B → C → D
```

## Graphe du cours

![Graphe du cours](images/cours.png)

```
> python bellman_ford.py graphes/cours.txt
Plus courts chemins depuis le nœud A :
Vers B : distance = 4, chemin : A → B
Vers C : distance = 2, chemin : A → C
Vers D : distance = 5, chemin : A → C → D

> python bellman_ford.py graphes/cours.txt B
Plus courts chemins depuis le nœud B :
Vers A : non atteignable
Vers C : distance = 1, chemin : B → C
Vers D : distance = 4, chemin : B → C → D
```

## Cycle négatif

![Cycle négatif](images/cycle_negatif.png)

```
> python bellman_ford.py graphes/cycle_negatif.txt
Plus courts chemins depuis le nœud A :
ALERTE : cycle de poids négatif détecté, pas de plus court chemin.
```

## Noeuds non atteignables et noeud isolé

![Noeuds non atteignables et noeud isolé](images/non_atteignable.png)

```
> python bellman_ford.py graphes/non_atteignable.txt
Plus courts chemins depuis le nœud A :
Vers B : distance = 1, chemin : A → B
Vers C : non atteignable
Vers D : non atteignable
Vers E : non atteignable
```

## Noeuds en nombres et poids décimaux

![Noeuds en nombres et poids décimaux](images/nombres.png)

```
> python bellman_ford.py graphes/nombres.txt
Plus courts chemins depuis le nœud 1 :
Vers 2 : distance = 2.5, chemin : 1 → 2
Vers 3 : distance = 1, chemin : 1 → 2 → 3
Vers 4 : distance = 1.25, chemin : 1 → 2 → 3 → 4
```

## Erreurs

```
> python bellman_ford.py graphes/vide.txt
Erreur : le graphe est vide.

> python bellman_ford.py rien.txt
Erreur : le fichier 'rien.txt' n'existe pas.

> python bellman_ford.py graphes/graphe.txt Z
Erreur : le nœud 'Z' n'est pas dans le graphe.
```
