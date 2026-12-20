import pytest

from src.point_fixe import point_fixe
from src.fonctions import f1, g1_1, g1_2, f2, g2_1, g2_2, f3, g3_1, g3_2


def test_point_fixe_f1_g1_1():
    solution, erreur, iterations = point_fixe(g1_1, 0.5)

    assert abs(f1(solution)) < 1e-6
    assert erreur < 1e-6
    assert iterations <= 100


def test_point_fixe_f1_g1_2():
    with pytest.raises(ValueError):
        point_fixe(g1_2, 0.5)


def test_point_fixe_f2_g2_1():
    solution, erreur, iterations = point_fixe(g2_1, 0.5)

    assert abs(f2(solution)) < 1e-6
    assert erreur < 1e-6
    assert iterations <= 100


def test_point_fixe_f2_g2_2():
    solution, erreur, iterations = point_fixe(g2_2, 0.5)

    assert abs(f2(solution)) < 1e-6
    assert erreur < 1e-6
    assert iterations <= 100


def test_point_fixe_f3_g3_1():
    solution, erreur, iterations = point_fixe(g3_1, 0.5)

    assert abs(f3(solution)) < 1e-6
    assert erreur < 1e-6
    assert iterations <= 100


def test_point_fixe_f3_g3_2():
    with pytest.raises(ValueError):
        point_fixe(g3_2, 0.5)
