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


def afficher_bassin_convergence(resultats, nom_fonction):
    os.makedirs("results/graphs", exist_ok=True)

    methodes = ["Point fixe", "Aitken", "Steffensen"]

    marqueurs = {"Convergence": "o", "Non-convergence": "s", "Echec": "x"}

    plt.figure(figsize=(10, 6))

    for methode in methodes:
        for statut, marqueur in marqueurs.items():

            valeurs_x0 = []
            iterations = []

            for resultat in resultats:
                if resultat["methode"] == methode and resultat["statut"] == statut:
                    valeurs_x0.append(resultat["x0"])

                    # Pour les échecs, on utilise max_iter
                    # comme position visuelle.
                    nombre_iterations = resultat["iterations"]

                    if nombre_iterations is None:
                        nombre_iterations = 100

                    iterations.append(nombre_iterations)

            if valeurs_x0:
                points = sorted(zip(valeurs_x0, iterations))
                x, y = zip(*points)

                plt.scatter(x, y, marker=marqueur, label=f"{methode} - {statut}")

    plt.title(f"Influence de x0 sur la convergence - {nom_fonction}")
    plt.xlabel("Valeur initiale x0")
    plt.ylabel("Nombre d'iterations")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.savefig(f"results/graphs/bassin_convergence_{nom_fonction}.png", dpi=300)

    plt.show()
    plt.close()
