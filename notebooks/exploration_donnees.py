
import pandas as pd

chemin = "donnees/brutes/ventes.csv"

df = pd.read_csv(chemin)

print("\n===== APERÇU DES DONNÉES =====")
print(df.head(10))

print("\n===== DIMENSIONS DU DATASET =====")
print(df.shape)

print("\n===== INFORMATIONS GÉNÉRALES =====")
df.info()

print("\n===== STATISTIQUES DESCRIPTIVES =====")
print(df.describe())

print("\n===== VALEURS MANQUANTES =====")
print(df.isnull().sum())

print("\n===== VALEURS DUPLIQUÉES =====")
print(df.duplicated().sum())

print("\n===== RÉPARTITION DES RISQUES =====")
print(df["risque_rupture"].value_counts())

print("\n===== POURCENTAGE DES RISQUES =====")
print(df["risque_rupture"].value_counts(normalize=True) * 100)

print("\n===== NOMBRE DE PRODUITS DIFFÉRENTS =====")
print(df["produit"].nunique())

print("\n===== STOCK MOYEN PAR PRODUIT =====")
print(df.groupby("produit")["stock_actuel"].mean().round(2))

print("\n===== VENTES MOYENNES PAR PRODUIT =====")
print(df.groupby("produit")["ventes_30_jours"].mean().round(2))
