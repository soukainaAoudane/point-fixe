from src.comparaison import comparer_methodes
from src.exportation import exporter_csv
from src.visualisation import afficher_graphique, afficher_convergence
from src.bassin_convergence import etudier_bassin
from src.visualisation import afficher_bassin_convergence

from src.fonctions import (f1,g1_1,g1_2,g1_3,f2,g2_1,g2_2,g2_3,f3,g3_1,g3_2,g3_3,)


solutions_reference = {
    "f1_g1_1": 0.5671432904097838,
    "f1_g1_2": 0.5671432904097838,
    "f2_g2_1": 0.6823278038280193,
    "f2_g2_2": 0.6823278038280193,
    "f3_g3_1": 0.7390851332151607,
    "f3_g3_2": 0.7390851332151607,
    "f1_g1_3": 0.5671432904097838,
    "f2_g2_3": 0.6823278038280193,
    "f3_g3_3": 0.7390851332151607,
}


cas = [
    ("f1_g1_1", f1, g1_1, 0.5),
    ("f1_g1_2", f1, g1_2, 0.5),
    ("f2_g2_1", f2, g2_1, 0.5),
    ("f2_g2_2", f2, g2_2, 0.5),
    ("f3_g3_1", f3, g3_1, 0.5),
    ("f3_g3_2", f3, g3_2, 0.7),
    ("f1_g1_3", f1, g1_3, 0.5),
    ("f2_g2_3", f2, g2_3, 0.5),
    ("f3_g3_3", f3, g3_3, 0.5),
]
valeurs_initiales = {
    "f1": [0, 0.2, 0.5, 1, 2, 5],
    "f2": [-2, -1, 0, 0.2, 0.5, 1, 2, 5],
    "f3": [-2, -1, 0, 0.2, 0.5, 1, 2, 5],
}
tous_resultats_csv = {}
for nom, fonction, g, x0 in cas:

    print(f"Etude de {nom}")

    resultats = comparer_methodes(g, x0=x0, return_history=True)

    print(f"{'Methode':<15} {'Solution':<22} {'Erreur':<18} {'Iterations'}")

    historiques = {}

    for methode, resultat in resultats.items():

        if isinstance(resultat, dict):
            print(f"{methode:<15} Echec : {resultat['erreur']}")
            continue

        solution, erreur, iterations, historique = resultat

        print(
            f"{methode:<15} " f"{solution:<22.15f} " f"{erreur:<18.3e} " f"{iterations}"
        )

        historiques[methode] = historique

    for methode, resultat in resultats.items():
        if not isinstance(resultat, dict):
            tous_resultats_csv[f"{nom} - {methode}"] = resultat[:3]

    if historiques:
        afficher_convergence(historiques, solutions_reference[nom], nom)
exporter_csv(tous_resultats_csv)

for nom, fonction, g, x0 in cas:

    nom_fonction = nom.split("_")[0]

    print(f"\nEtude du bassin de convergence : {nom}")

    resultats_bassin = etudier_bassin(
        g, valeurs_initiales[nom_fonction], solutions_reference[nom]
    )

    afficher_bassin_convergence(resultats_bassin, nom)
