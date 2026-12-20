import matplotlib.pyplot as plt


def afficher_graphique(resultats):
    methodes = []
    erreurs = []

    for methode, (solution, erreur, iterations) in resultats.items():
        methodes.append(methode)
        erreurs.append(erreur)
    plt.figure(figsize=(9, 5))
    plt.bar(methodes, erreurs)
    plt.yscale("log")
    plt.title("Comparaison des erreurs des méthodes")
    plt.xlabel("Méthodes numériques")
    plt.ylabel("Erreur (échelle logarithmique)")

    plt.tight_layout()
    plt.show()
