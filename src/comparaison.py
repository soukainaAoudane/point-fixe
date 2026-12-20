from src.point_fixe import point_fixe
from src.aitken import aitken
from src.steffensen import steffensen


def comparer_methodes(g, x0=1, epsilon=1e-6, max_iter=100, return_history=False):
    resultats = {}

    methodes = {"Point fixe": point_fixe, "Aitken": aitken, "Steffensen": steffensen}

    for nom, methode in methodes.items():
        try:
            resultats[nom] = methode(
                g, x0, epsilon, max_iter, return_history=return_history
            )

        except (ValueError, ArithmeticError) as erreur:
            resultats[nom] = {"erreur": str(erreur)}

    return resultats
