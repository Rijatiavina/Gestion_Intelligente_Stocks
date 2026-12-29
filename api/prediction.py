
import joblib
import pandas as pd
import os

chemin_modele = os.path.join("modeles", "modele_rupture.pkl")

if not os.path.exists(chemin_modele):
    raise FileNotFoundError("Le modèle de prédiction est introuvable.")

modele = joblib.load(chemin_modele)


def predire_risque(donnees):
    donnees_produit = pd.DataFrame([donnees])

    prediction = modele.predict(donnees_produit)[0]

    if prediction == 1:
        interpretation = "Risque de rupture détecté"
    else:
        interpretation = "Aucun risque de rupture détecté"

    return {
        "produit": donnees["produit"],
        "risque_rupture": int(prediction),
        "interpretation": interpretation
    }
