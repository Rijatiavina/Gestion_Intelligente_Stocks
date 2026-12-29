import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

df = pd.read_csv("donnees/brutes/ventes.csv")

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

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

modele = joblib.load("modeles/modele_rupture.pkl")

predictions = modele.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions, zero_division=0)
rappel = recall_score(y_test, predictions, zero_division=0)
f1 = f1_score(y_test, predictions, zero_division=0)

matrice = confusion_matrix(y_test, predictions)

print("\n===== ÉVALUATION DU MODÈLE =====")

print(f"Accuracy : {accuracy:.4f}")
print(f"Précision : {precision:.4f}")
print(f"Rappel : {rappel:.4f}")
print(f"F1-score : {f1:.4f}")

print("\n===== MATRICE DE CONFUSION =====")
print(matrice)

print("\n===== RAPPORT DE CLASSIFICATION =====")
print(classification_report(
    y_test,
    predictions,
    target_names=["Sans risque", "Risque de rupture"],
    zero_division=0
))