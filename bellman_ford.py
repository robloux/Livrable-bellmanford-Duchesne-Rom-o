import sys

fichier = sys.argv[1]
aretes = []
noeuds = []
for ligne in open(fichier):
    p = ligne.split()
    if len(p) == 3:
        aretes.append((p[0], p[1], float(p[2])))
        for n in p[:2]:
            if n not in noeuds:
                noeuds.append(n)

source = sys.argv[2] if len(sys.argv) > 2 else noeuds[0]

dist = {}
pred = {}
for n in noeuds:
    dist[n] = float("inf")
    pred[n] = None
dist[source] = 0

for i in range(len(noeuds) - 1):
    for u, v, w in aretes:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
            pred[v] = u

cycle = False
for u, v, w in aretes:
    if dist[u] + w < dist[v]:
        cycle = True

if cycle:
    print("Attention : cycle de poids negatif detecte")
else:
    print("Plus courts chemins depuis le noeud", source, ":")
    for n in noeuds:
        if n != source:
            if dist[n] == float("inf"):
                print("Vers", n, ": inatteignable")
            else:
                chemin = [n]
                while pred[chemin[0]] is not None:
                    chemin.insert(0, pred[chemin[0]])
                d = int(dist[n]) if dist[n] == int(dist[n]) else dist[n]
                print("Vers", n, ": distance =", str(d) + ", chemin :", " → ".join(chemin))


# a faire encore : mettre les commentaires dans le code car c'est demender dans l'enoncé, gerer le fichier qui existe pas, une ligne mal ecrite et un poid qui n'est pas un nombre, graphe vide car pour l'instant ca plante sur noeuds[0], mettre au moins 3 fichiers de test avec et sans cycle negatif, verifier que la source donné existe dans le graphe, ecrire la doc avec comment lancer, des exemples et la complexiter O(V x E), creer le depot github avec un readme et envoyer le lien avent le 18 decembre, decouper en fonctions testable si on veut faire des tests unitaires
