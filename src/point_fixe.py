from src.fonctions import g


def point_fixe(x0, epsilon=1e-6, max_iter=100):
    x = x0
    for i in range(max_iter):
        x_new = g(x)
        erreur = abs(x_new - x)
        if erreur < epsilon:
            return x_new, erreur, i + 1
        x = x_new
    return x, erreur, max_iter
