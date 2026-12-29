
import os
import random
import pandas as pd
from datetime import datetime, timedelta

random.seed(42)

produits = [
    "Riz",
    "Huile",
    "Sucre",
    "Savon",
    "Lait",
    "Farine",
    "Café",
    "Sel",
    "Pâtes",
    "Biscuit"
]

donnees = []

date_depart = datetime(2025, 1, 1)

for i in range(1000):
    produit = random.choice(produits)
    date = date_depart + timedelta(days=random.randint(0, 364))

    stock_actuel = random.randint(5, 200)
    ventes_7_jours = random.randint(0, 70)
    ventes_30_jours = random.randint(5, 250)
    moyenne_ventes_jour = ventes_30_jours / 30
    delai_livraison = random.randint(1, 10)
    quantite_commande = random.randint(10, 150)

    consommation_prevue = moyenne_ventes_jour * (delai_livraison + 7)

    risque_rupture = int(stock_actuel < consommation_prevue)

    donnees.append({
        "date": date.strftime("%Y-%m-%d"),
        "produit": produit,
        "stock_actuel": stock_actuel,
        "ventes_7_jours": ventes_7_jours,
        "ventes_30_jours": ventes_30_jours,
        "moyenne_ventes_jour": round(moyenne_ventes_jour, 2),
        "delai_livraison": delai_livraison,
        "quantite_commande": quantite_commande,
        "risque_rupture": risque_rupture
    })

df = pd.DataFrame(donnees)

dossier = os.path.join("donnees", "brutes")
os.makedirs(dossier, exist_ok=True)

chemin = os.path.join(dossier, "ventes.csv")
df.to_csv(chemin, index=False, encoding="utf-8-sig")

print("Dataset généré avec succès !")
print(f"Nombre de lignes : {len(df)}")
print(f"Fichier enregistré : {chemin}")
print(df.head())
