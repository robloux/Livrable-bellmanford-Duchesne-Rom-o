# Bellman-Ford

Programme qui calcul les plus courts chemins depuis un noeud de depart. Il dit aussi si il y a un cycle negatif.

## Pour tester

Il faut python 3.

```
python bellman_ford.py graphe.txt
```

On peut mettre une source en plus, sinon c'est le premier noeud :

```
python bellman_ford.py graphe.txt B
```

Le fichier graphe.txt contient une arete par ligne, par exemple :

```
A B 4
A C 2
B C -3
B D 2
C D 3
D B 1
```

## A faire

complexite, fichiers de test, erreurs
