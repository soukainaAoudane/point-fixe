import pandas as pd

def exporter_csv(resultats, fichier="results/comparaison.csv"):
    donnees = []
    
    for methode, (solution, erreur, iterations) in resultats.items():
        donnees.append({
            "méthode": methode,
            "solution": solution,
            "erreur": erreur,
            "iterations": iterations
        })
        
    df = pd.DataFrame(donnees)
    df.to_csv(fichier, index=False, encoding="utf-8-sig")