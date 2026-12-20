from src.point_fixe import point_fixe
from src.aitken import aitken
from src.steffensen import steffensen


solution, erreur, iterations = point_fixe(1)

print("Solution approchée :", solution)
print("Erreur finale :", erreur)
print("Nombre d'itérations :", iterations)

solution, erreur, iterations = aitken(1)

print("Solution approchée :", solution)
print("Erreur finale :", erreur)
print("Nombre d'itérations :", iterations)

solution, erreur, iterations = steffensen(1)

print("Méthode de Steffensen :")
print("Solution approchée :", solution)
print("Erreur finale :", erreur)
print("Nombre d'itérations :", iterations)
