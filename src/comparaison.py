from src.point_fixe import point_fixe
from src.aitken import aitken
from src.steffensen import steffensen

def comparer_methodes(g, x0=1, epsilon=1e-6, max_iter=100):
    resultats = {}
    
    resultats["Point fixe"] = point_fixe(x0, epsilon, max_iter)
    resultats["Aitken"] = aitken(x0, epsilon, max_iter)
    resultats["Steffensen"] = steffensen(x0, epsilon, max_iter)

    return resultats