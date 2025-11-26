from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class User(BaseModel):
    uid: str
    email: str
    full_name: str
    created_at: datetime

class AnalysisRequest(BaseModel):
    culture: str
    surface: float
    type_sol: str
    ville: str
    date_semis: str
    irrigation: str
    user_id: Optional[str] = None

class AnalysisResponse(BaseModel):
    status: str
    ndvi_predicted: float
    conseils: List[str]
    analysis_id: Optional[str] = None

class PredictionModel:
    def __init__(self):
        # Charger le modèle ML
        try:
            import joblib
            self.model = joblib.load('model/ndvi_model.pkl')
            self.feature_info = joblib.load('model/feature_info.pkl')
        except:
            self.model = None
            print("⚠️  Mode simulation - Modèle ML non chargé")

    def predict(self, features):
        if self.model:
            # Utiliser le vrai modèle
            prediction = self.model.predict([features])[0]
            return prediction
        else:
            # Mode simulation
            import random
            return 0.4 + random.random() * 0.3

prediction_model = PredictionModel()