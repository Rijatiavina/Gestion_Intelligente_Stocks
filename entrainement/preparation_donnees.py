
import pandas as pd
import os

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer

chemin = "donnees/brutes/ventes.csv"

df = pd.read_csv(chemin)

df["date"] = pd.to_datetime(df["date"])

colonnes = [
    "produit",
    "stock_actuel",
    "ventes_7_jours",
    "moyenne_ventes_jour",
    "delai_livraison",
    "quantite_commande"
]

X = df[colonnes]
y = df["risque_rupture"]

colonnes_categorielles = ["produit"]

colonnes_numeriques = [
    "stock_actuel",
    "ventes_7_jours",
    "moyenne_ventes_jour",
    "delai_livraison",
    "quantite_commande"
]

preprocesseur = ColumnTransformer(
    transformers=[
        ("categoriel", OneHotEncoder(handle_unknown="ignore"), colonnes_categorielles),
        ("numerique", StandardScaler(), colonnes_numeriques)
    ]
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

X_train_prepare = preprocesseur.fit_transform(X_train)
X_test_prepare = preprocesseur.transform(X_test)

os.makedirs("donnees/traitees", exist_ok=True)

pd.DataFrame(
    X_train_prepare.toarray() if hasattr(X_train_prepare, "toarray") else X_train_prepare
).to_csv("donnees/traitees/entrainement.csv", index=False)

pd.DataFrame(
    X_test_prepare.toarray() if hasattr(X_test_prepare, "toarray") else X_test_prepare
).to_csv("donnees/traitees/test.csv", index=False)

print("Prétraitement terminé !")
print("Nombre de données d'entraînement :", X_train.shape[0])
print("Nombre de données de test :", X_test.shape[0])
print("Nombre de variables après transformation :", X_train_prepare.shape[1])
print("Répartition des classes dans l'entraînement :")
print(y_train.value_counts())
print("Répartition des classes dans le test :")
print(y_test.value_counts())
