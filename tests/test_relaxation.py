from src.point_fixe import point_fixe
from src.aitken import aitken
from src.steffensen import steffensen

from src.fonctions import f1, g1_3, f2, g2_3, f3, g3_3


def test_relaxation_f1():
    for methode in [point_fixe, aitken, steffensen]:
        solution, erreur, iterations = methode(g1_3, 0.5)

        assert abs(f1(solution)) < 1e-5
        assert erreur < 1e-6
        assert iterations <= 100


def test_relaxation_f2():
    for methode in [point_fixe, aitken, steffensen]:
        solution, erreur, iterations = methode(g2_3, 0.5)

        assert abs(f2(solution)) < 1e-5
        assert erreur < 1e-6
        assert iterations <= 100


def test_relaxation_f3():
    for methode in [point_fixe, aitken, steffensen]:
        solution, erreur, iterations = methode(g3_3, 0.5)

        assert abs(f3(solution)) < 1e-5
        assert erreur < 1e-6
        assert iterations <= 100
