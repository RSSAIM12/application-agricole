import pandas as pd
from datetime import datetime

class PredictionService:
    def __init__(self):
        self.culture_mapping = {'blé': 0, 'maïs': 1, 'orge': 2, 'tomate': 3, 'olivier': 4}
        self.sol_mapping = {'argileux': 0, 'sableux': 1, 'limoneux': 2}
        self.ville_mapping = {'Casablanca': 0, 'Rabat': 1, 'Marrakech': 2, 'Fès': 3, 'Tanger': 4}
        self.irrigation_mapping = {'aucune': 0, 'goutte-à-goutte': 1, 'aspersion': 2}

    def prepare_features(self, analysis_request):
        """Prépare les features pour le modèle ML"""
        mois = datetime.strptime(analysis_request.date_semis, '%Y-%m-%d').month
        
        features = {
            'culture_code': self.culture_mapping.get(analysis_request.culture, 0),
            'surface_ha': analysis_request.surface,
            'sol_code': self.sol_mapping.get(analysis_request.type_sol, 0),
            'ville_code': self.ville_mapping.get(analysis_request.ville, 0),
            'irrigation_code': self.irrigation_mapping.get(analysis_request.irrigation, 0),
            'mois_de_l_annee': mois,
            'temperature_moyenne': 25.0,  # À remplacer par API météo
            'humidite_moyenne': 60.0,    # À remplacer par API météo
            'precipitation': 10.0        # À remplacer par API météo
        }
        
        return features

    def generate_advice(self, ndvi, features, culture, type_sol):
        """Génère des conseils basés sur la prédiction"""
        conseils = []
        
        # Conseils NDVI
        if ndvi < 0.3:
            conseils.append("🚨 Santé végétale faible - Vérifiez irrigation et fertilisation")
            conseils.append("💧 Augmentez la fréquence d'arrosage")
            conseils.append("🌱 Considérez une analyse de sol détaillée")
        elif 0.3 <= ndvi < 0.6:
            conseils.append("✅ Santé végétale moyenne - Maintenez les bonnes pratiques")
            conseils.append("📊 Surveillez régulièrement l'humidité du sol")
        else:
            conseils.append("🎉 Excellente santé végétale - Continuez ces pratiques")
            conseils.append("⭐ Votre culture est en pleine croissance")
        
        # Conseils spécifiques à la culture
        if culture == "blé":
            conseils.append("🌾 Pour le blé: Surveillez les maladies fongiques")
        elif culture == "maïs":
            conseils.append("🌽 Pour le maïs: Contrôlez les mauvaises herbes")
        
        # Conseils type de sol
        if type_sol == "argileux":
            conseils.append("🟫 Sol argileux: Améliorez le drainage")
        elif type_sol == "sableux":
            conseils.append("🟨 Sol sableux: Augmentez la rétention d'eau")
        
        return conseils

prediction_service = PredictionService()