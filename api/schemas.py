
from pydantic import BaseModel, Field


class Produit(BaseModel):
    produit: str = Field(..., min_length=1)
    stock_actuel: int = Field(..., ge=0)
    ventes_7_jours: int = Field(..., ge=0)
    moyenne_ventes_jour: float = Field(..., ge=0)
    delai_livraison: int = Field(..., ge=1)
    quantite_commande: int = Field(..., ge=0)


class ResultatPrediction(BaseModel):
    produit: str
    risque_rupture: int
    interpretation: str
