from src.aitken import aitken
from src.fonctions import f1, g1_1, g1_2, f2, g2_1, g2_2, f3, g3_1, g3_2
import pytest

def test_aitken_f1_g1_1():
    solution, erreur, iterations = aitken(g1_1, 0.5)

    assert abs(f1(solution)) < 1e-5
    assert erreur < 1e-6
    assert iterations <= 100


def test_aitken_f1_g1_2():
    with pytest.raises(ValueError):
        aitken(g1_2, 0.5)


def test_aitken_f2_g2_1():
    solution, erreur, iterations = aitken(g2_1, 0.5)

    assert abs(f2(solution)) < 1e-5
    assert erreur < 1e-6
    assert iterations <= 100


def test_aitken_f2_g2_2():
    solution, erreur, iterations = aitken(g2_2, 0.5)

    assert abs(f2(solution)) < 1e-5
    assert erreur < 1e-6
    assert iterations <= 100


def test_aitken_f3_g3_1():
    solution, erreur, iterations = aitken(g3_1, 0.5)

    assert abs(f3(solution)) < 1e-5
    assert erreur < 1e-6
    assert iterations <= 100


def test_aitken_f3_g3_2():
    with pytest.raises(ValueError):
        aitken(g3_2, 0.5)
