from fastapi import FastAPI
from api.schemas import Produit, ResultatPrediction
from api.prediction import predire_risque

application = FastAPI(
    title="Gestion Intelligente des Stocks",
    description="API de prédiction du risque de rupture de stock.",
    version="1.0.0"
)


@application.get("/")
def accueil():
    return {
        "message": "Bienvenue sur l'API Gestion Intelligente des Stocks"
    }


@application.post("/predire", response_model=ResultatPrediction)
def predire(produit: Produit):
    donnees = produit.model_dump()
    resultat = predire_risque(donnees)

    return resultat