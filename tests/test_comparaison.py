from src.comparaison import comparer_methodes
from src.fonctions import f1, g1_1, g1_2


def test_comparer_methodes():
    resultats = comparer_methodes(g1_1, 0.5)

    assert "Point fixe" in resultats
    assert "Aitken" in resultats
    assert "Steffensen" in resultats

    for solution, erreur, iterations in resultats.values():
        assert abs(f1(solution)) < 1e-5
        assert erreur < 1e-6
        assert iterations <= 100

def test_comparer_methodes_continue_apres_erreur():
    resultats = comparer_methodes(g1_2, 0.5)

    assert "erreur" in resultats["Point fixe"]
    assert "erreur" in resultats["Aitken"]

    solution, erreur, iterations = resultats["Steffensen"]

    assert abs(f1(solution)) < 1e-5
    assert erreur < 1e-6
    assert iterations <= 100
