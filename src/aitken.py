def aitken(g, x0, epsilon=1e-6, max_iter=100, return_history=False):
    x = x0
    x1 = g(x)
    x2 = g(x1)

    x_precedent = None
    erreur = float("inf")
    historique = [x0]

    for i in range(max_iter):

        denominateur = x2 - 2 * x1 + x

        if abs(denominateur) < 1e-15:
            raise ArithmeticError("Denominateur trop proche de zero.")

        x_acc = x - ((x1 - x) ** 2) / denominateur
        historique.append(x_acc)

        if x_precedent is not None:
            erreur = abs(x_acc - x_precedent)

            if erreur < epsilon:
                if return_history:
                    return x_acc, erreur, i + 1, historique

                return x_acc, erreur, i + 1

        x_precedent = x_acc

        x, x1, x2 = x1, x2, g(x2)

    if return_history:
        return x_precedent, erreur, max_iter, historique

    return x_precedent, erreur, max_iter
