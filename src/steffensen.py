def steffensen(g, x0, epsilon=1e-6, max_iter=100, return_history=False):
    x = x0
    historique = [x0]

    for i in range(max_iter):
        x1 = g(x)
        x2 = g(x1)

        denominateur = x2 - 2 * x1 + x

        if abs(denominateur) < 1e-15:
            raise ArithmeticError("Denominateur trop proche de zero")

        x_new = x - ((x1 - x) ** 2) / denominateur
        erreur = abs(x_new - x)

        historique.append(x_new)

        if erreur < epsilon:
            if return_history:
                return x_new, erreur, i + 1, historique

            return x_new, erreur, i + 1

        x = x_new

    if return_history:
        return x, erreur, max_iter, historique

    return x, erreur, max_iter
