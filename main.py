from src.comparaison import comparer_methodes
from src.exportation import exporter_csv
from src.visualisation import afficher_graphique

resultats = comparer_methodes()


print(f"{'Méthode':<15} {'Solution':<22} {'Erreur':<18} {'Itérations'}")

for methode, (solution, erreur, iterations) in resultats.items():
    print(f"{methode:<15} " f"{solution:<22.15f} " f"{erreur:<18.3e} " f"{iterations}")

exporter_csv(resultats)
print("les résultats on eté exportées dans results/comparaison.csv")

afficher_graphique(resultats)
