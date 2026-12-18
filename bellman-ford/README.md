# Algorithme de Bellman-Ford

Roméo Duchesne

## Instalation

Il faut Python 3, rien d'autre a installer.

## Utilisation

Partir du premier noeud du fichier :

```
python bellman_ford.py graphes/graphe.txt
```

Choisir le noeud de départ :

```
python bellman_ford.py graphes/graphe.txt B
```

## Format du fichier

Une arête par ligne :

```
noeud_depart noeud_arrivee poids
```

Un noeud tout seul sur une ligne est un noeud isolé.

## Complexité

O(V x E) : on regarde les E arêtes V - 1 fois, plus une derniere fois pour les cycles négatifs.
(V = nombre de noeuds, E = nombre d'arêtes)

## Exemples

Les graphes de test sont dans le dossier `graphes`.
Les exemples d'éxécution sont dans `exemples_execution.md`.
