from src.aitken import aitken
import math


def test_aitken():
    solution, erreur, iterations = aitken(1)

    assert abs(solution - math.sqrt(2)) < 1e-6
    assert erreur < 1e-6
    assert iterations <= 100
