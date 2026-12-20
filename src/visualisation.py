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

    categories = {
        ("Convergence", True): "o",
        ("Convergence", False): "D",
        ("Non-convergence", True): "s",
        ("Non-convergence", False): "^",
    }

    fig, ax = plt.subplots(figsize=(11, 7))

    echecs = []

    for methode in methodes:
        for (statut, precision), marqueur in categories.items():
            valeurs_x0 = []
            iterations = []

            for resultat in resultats:
                if resultat["methode"] != methode:
                    continue

                if (
                    resultat["statut"] == statut
                    and resultat["precision_atteinte"] == precision
                ):
                    valeurs_x0.append(resultat["x0"])
                    iterations.append(resultat["iterations"])

            if valeurs_x0:
                points = sorted(zip(valeurs_x0, iterations))
                x, y = zip(*points)

                ax.scatter(
                    x,
                    y,
                    marker=marqueur,
                    s=65,
                    label=f"{methode} - {statut} - précision {precision}",
                )

    for resultat in resultats:
        if resultat["statut"] == "Echec":
            echecs.append(f"{resultat['methode']} : x0={resultat['x0']}")

    ax.set_title(f"Influence de x0 sur la convergence - {nom_fonction}")
    ax.set_xlabel("Valeur initiale x0")
    ax.set_ylabel("Nombre réel d'itérations")

    ax.yaxis.set_major_locator(plt.MaxNLocator(integer=True))

    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="best")

    if echecs:
        texte_echecs = "Échecs : " + " | ".join(echecs)
        fig.text(
            0.08, 0.02, texte_echecs, ha="left", va="bottom", fontsize=8, wrap=True
        )

    fig.subplots_adjust(bottom=0.25)
    fig.savefig(
        f"results/graphs/bassin_convergence_{nom_fonction}.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()
    plt.close(fig)
