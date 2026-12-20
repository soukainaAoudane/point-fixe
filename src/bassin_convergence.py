from src.comparaison import comparer_methodes


def etudier_bassin(
    g, valeurs_initiales, solution_reference, epsilon=1e-6, max_iter=100, tolerance=1e-5
):
    resultats = []

    for x0 in valeurs_initiales:

        comparaisons = comparer_methodes(
            g, x0=x0, epsilon=epsilon, max_iter=max_iter, return_history=False
        )

        for methode, resultat in comparaisons.items():

            if isinstance(resultat, dict):
                resultats.append(
                    {
                        "x0": x0,
                        "methode": methode,
                        "solution": None,
                        "erreur_reelle": None,
                        "iterations": None,
                        "statut": "Echec",
                        "message": resultat["erreur"],
                    }
                )

            else:
                solution, erreur, iterations = resultat

                erreur_reelle = abs(solution - solution_reference)

                statut = (
                    "Convergence" if erreur_reelle < tolerance else "Non-convergence"
                )

                resultats.append(
                    {
                        "x0": x0,
                        "methode": methode,
                        "solution": solution,
                        "erreur_reelle": erreur_reelle,
                        "iterations": iterations,
                        "statut": statut,
                        "message": "",
                    }
                )

    return resultats
