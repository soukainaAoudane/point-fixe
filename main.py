from src.comparaison import comparer_methodes

resultats = comparer_methodes()


print(f"{'Méthode':<15} {'Solution':<22} {'Erreur':<18} {'Itérations'}")

for methode, (solution, erreur, iterations) in resultats.items():
    print(f"{methode:<15} " f"{solution:<22.15f} " f"{erreur:<18.3e} " f"{iterations}")
