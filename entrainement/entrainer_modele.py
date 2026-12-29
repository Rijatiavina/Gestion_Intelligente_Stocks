
import os
import joblib
import pandas as pd
import mlflow
import mlflow.sklearn

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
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

modele = Pipeline(
    steps=[
        ("pretraitement", preprocesseur),
        ("classification", RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            class_weight="balanced"
        ))
    ]
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

mlflow.set_experiment("Gestion_Intelligente_Stocks")

with mlflow.start_run():

    modele.fit(X_train, y_train)

    predictions = modele.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, zero_division=0)
    rappel = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)

    mlflow.log_param("algorithme", "RandomForestClassifier")
    mlflow.log_param("n_estimators", 100)
    mlflow.log_param("random_state", 42)
    mlflow.log_param("class_weight", "balanced")

    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("precision", precision)
    mlflow.log_metric("recall", rappel)
    mlflow.log_metric("f1_score", f1)

    os.makedirs("modeles", exist_ok=True)

    joblib.dump(modele, "modeles/modele_rupture.pkl")

    mlflow.sklearn.log_model(
        sk_model=modele,
        name="modele_rupture",
        skops_trusted_types=["sklearn.tree._tree.Tree"]
    )

    print("Entraînement et suivi MLflow terminés !")
    print(f"Accuracy : {accuracy:.4f}")
    print(f"Précision : {precision:.4f}")
    print(f"Rappel : {rappel:.4f}")
    print(f"F1-score : {f1:.4f}")
