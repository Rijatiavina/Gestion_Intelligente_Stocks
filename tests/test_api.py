
from fastapi.testclient import TestClient

from api.principal import application

client = TestClient(application)


def test_accueil():
    reponse = client.get("/")

    assert reponse.status_code == 200
    assert reponse.json()["message"] == "Bienvenue sur l'API Gestion Intelligente des Stocks"


def test_prediction_risque():
    donnees = {
        "produit": "Riz",
        "stock_actuel": 10,
        "ventes_7_jours": 50,
        "moyenne_ventes_jour": 8.5,
        "delai_livraison": 7,
        "quantite_commande": 50
    }

    reponse = client.post("/predire", json=donnees)

    assert reponse.status_code == 200
    assert reponse.json()["produit"] == "Riz"
    assert reponse.json()["risque_rupture"] in [0, 1]


def test_validation_donnees():
    donnees = {
        "produit": "Riz",
        "stock_actuel": -10,
        "ventes_7_jours": 50,
        "moyenne_ventes_jour": 8.5,
        "delai_livraison": 7,
        "quantite_commande": 50
    }

    reponse = client.post("/predire", json=donnees)

    assert reponse.status_code == 422
