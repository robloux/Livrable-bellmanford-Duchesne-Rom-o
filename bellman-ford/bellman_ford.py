# Troisième livrable : algorithme de Bellman-Ford

import sys
from decimal import Decimal, InvalidOperation

INFINI = Decimal("Infinity")


# ETAPE 1 : lecture du fichier

# Poids : nombre entier ou décimal
def lire_poids(texte, numero):
    try:
        poids = Decimal(texte)
    except InvalidOperation:
        raise ValueError(f"ligne {numero}, le poids '{texte}' n'est pas un nombre.")
    if not poids.is_finite():
        raise ValueError(f"ligne {numero}, le poids '{texte}' n'est pas un nombre.")
    return poids


# Graphe : liste des noeuds et liste des arêtes (départ, arrivée, poids)
def lire_graphe(chemin):
    noeuds = {}
    aretes = []
    with open(chemin, encoding="utf-8-sig") as fichier:
        for numero, ligne in enumerate(fichier, 1):
            mots = ligne.split()
            # Ligne vide : ignorée
            if len(mots) == 0:
                continue
            # Un seul mot : noeud isolé
            if len(mots) == 1:
                noeuds[mots[0]] = True
            # Trois mots : une arête
            elif len(mots) == 3:
                depart, arrivee = mots[0], mots[1]
                noeuds[depart] = True
                noeuds[arrivee] = True
                aretes.append((depart, arrivee, lire_poids(mots[2], numero)))
            else:
                raise ValueError(f"ligne {numero}, il faut : noeud_depart noeud_arrivee poids.")
    return list(noeuds), aretes


# ETAPE 2 : Bellman-Ford, complexité O(V x E)

def bellman_ford(noeuds, aretes, source):
    # Initialisation : 0 pour la source, infini pour les autres
    distances = {noeud: INFINI for noeud in noeuds}
    predecesseurs = {noeud: None for noeud in noeuds}
    distances[source] = Decimal(0)

    # Relaxation de toutes les arêtes, V - 1 fois
    for _ in range(len(noeuds) - 1):
        for u, v, poids in aretes:
            if distances[u] + poids < distances[v]:
                distances[v] = distances[u] + poids
                predecesseurs[v] = u

    # Passage en plus : si une distance baisse encore, il y a un cycle négatif
    cycle_negatif = False
    for u, v, poids in aretes:
        if distances[u] + poids < distances[v]:
            cycle_negatif = True

    return distances, predecesseurs, cycle_negatif


# Chemin : on remonte les prédécesseurs, puis on inverse
def reconstruire_chemin(predecesseurs, noeud):
    chemin = []
    while noeud is not None:
        chemin.append(noeud)
        noeud = predecesseurs[noeud]
    chemin.reverse()
    return chemin


# ETAPE 3 : affichage

def afficher(noeuds, source, distances, predecesseurs, cycle_negatif):
    print(f"Plus courts chemins depuis le nœud {source} :")
    if cycle_negatif:
        print("ALERTE : cycle de poids négatif détecté, pas de plus court chemin.")
        return
    for noeud in noeuds:
        if noeud == source:
            continue
        if distances[noeud] == INFINI:
            print(f"Vers {noeud} : non atteignable")
        else:
            distance = f"{distances[noeud].normalize():f}"
            chemin = " → ".join(reconstruire_chemin(predecesseurs, noeud))
            print(f"Vers {noeud} : distance = {distance}, chemin : {chemin}")


# Programme principal
def main():
    sys.stdout.reconfigure(encoding="utf-8")

    if len(sys.argv) not in (2, 3):
        print("Utilisation : python bellman_ford.py fichier [source]")
        return

    # Erreurs de fichier
    try:
        noeuds, aretes = lire_graphe(sys.argv[1])
    except FileNotFoundError:
        print(f"Erreur : le fichier '{sys.argv[1]}' n'existe pas.")
        return
    except (OSError, UnicodeDecodeError):
        print(f"Erreur : impossible de lire le fichier '{sys.argv[1]}'.")
        return
    except ValueError as erreur:
        print(f"Erreur : {erreur}")
        return

    # Graphe vide
    if len(noeuds) == 0:
        print("Erreur : le graphe est vide.")
        return

    # Source : donnée en paramètre, sinon le premier noeud
    source = sys.argv[2] if len(sys.argv) == 3 else noeuds[0]
    if source not in noeuds:
        print(f"Erreur : le nœud '{source}' n'est pas dans le graphe.")
        return

    distances, predecesseurs, cycle_negatif = bellman_ford(noeuds, aretes, source)
    afficher(noeuds, source, distances, predecesseurs, cycle_negatif)


if __name__ == "__main__":
    main()
