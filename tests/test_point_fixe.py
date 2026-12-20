from src.point_fixe import point_fixe
import math


def test_point_fixe():
    solution, erreur, iterations = point_fixe(1)

    assert abs(solution - math.sqrt(2)) < 1e-6
    assert erreur < 1e-6
    assert iterations <= 100
