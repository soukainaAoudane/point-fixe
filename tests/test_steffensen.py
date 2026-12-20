from src.steffensen import steffensen
import math

def test_steffensen():
    solution, erreur, iterations = steffensen(1)
    
    assert abs(solution - math.sqrt(2)) < 1e-6
    assert erreur < 1e-6
    assert iterations <= 100