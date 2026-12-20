import matplotlib.pyplot as plt
import os


def afficher_graphique(resultats):
    methodes = []
    erreurs = []
    iterations_liste = []

    for methode, (solution, erreur, iterations) in resultats.items():
        methodes.append(methode)
        erreurs.append(erreur)
        iterations_liste.append(iterations)

    os.makedirs("results/graphs", exist_ok=True)

    plt.figure(figsize=(9, 5))
    plt.bar(methodes, erreurs)
    plt.yscale("log")
    plt.title("Comparaison des erreurs des méthodes")
    plt.xlabel("Méthodes numériques")
    plt.ylabel("Erreur (échelle logarithmique)")

    plt.tight_layout()
    plt.savefig("results/graphs/comparaison_erreurs.png", dpi=300)
    plt.show()
    plt.close()

    plt.figure(figsize=(9, 5))
    plt.bar(methodes, iterations_liste)
    plt.title("comparaisons du nombre d'itérations")
    plt.xlabel("Méthodes numériques")
    plt.ylabel("Nombre d'itérations")
    plt.tight_layout()
    plt.savefig("results/graphs/comparaison_iterations.png", dpi=300)
    plt.show()
    plt.close()
