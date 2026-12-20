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


def afficher_convergence(historiques, solution_reference, nom_fonction):
    os.makedirs("results/graphs", exist_ok=True)

    plt.figure(figsize=(9, 5))

    for methode, historique in historiques.items():
        erreurs = [abs(x - solution_reference) for x in historique]

        iterations = range(len(erreurs))

        plt.semilogy(iterations, erreurs, marker="o", label=methode)

    plt.title(f"Evolution de l'erreur - {nom_fonction}")
    plt.xlabel("Nombre d'iterations")
    plt.ylabel("Erreur réelle |xn - x*|")
    plt.legend()
    plt.grid(True, which="both", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(f"results/graphs/evolution_erreur_{nom_fonction}.png", dpi=300)

    plt.show()
    plt.close()
