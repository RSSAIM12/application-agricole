from flask import Flask, request, jsonify
from flask_cors import CORS
from models import AnalysisRequest, AnalysisResponse
from services.auth_service import auth_service
from services.prediction_service import prediction_service
from firebase_config import firebase_service
from models import prediction_model
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app, origins=["http://localhost:3000", "http://127.0.0.1:5500"])  # Autoriser le frontend

# Middleware pour vérifier l'authentification
def require_auth(f):
    def decorated_function(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token manquant'}), 401
        
        # Enlever 'Bearer ' du token
        if token.startswith('Bearer '):
            token = token[7:]
        
        user = auth_service.verify_token(token)
        if not user:
            return jsonify({'error': 'Token invalide'}), 401
        
        request.user = user
        return f(*args, **kwargs)
    
    decorated_function.__name__ = f.__name__
    return decorated_function

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'OK', 'message': 'API AgriSmart fonctionnelle'})

@app.route('/api/predict', methods=['POST'])
@require_auth
def predict():
    try:
        data = request.get_json()
        
        # Validation des données
        analysis_request = AnalysisRequest(**data)
        analysis_request.user_id = request.user['uid']
        
        # Préparation des features
        features = prediction_service.prepare_features(analysis_request)
        
        # Prédiction
        ndvi_predicted = prediction_model.predict(features)
        
        # Génération des conseils
        conseils = prediction_service.generate_advice(
            ndvi_predicted, features, 
            analysis_request.culture, 
            analysis_request.type_sol
        )
        
        # Sauvegarde dans Firebase
        analysis_data = {
            'culture': analysis_request.culture,
            'surface': analysis_request.surface,
            'type_sol': analysis_request.type_sol,
            'ville': analysis_request.ville,
            'date_semis': analysis_request.date_semis,
            'irrigation': analysis_request.irrigation,
            'ndvi_predicted': ndvi_predicted,
            'user_id': analysis_request.user_id
        }
        
        analysis_id = firebase_service.save_analysis(analysis_request.user_id, analysis_data)
        
        response = AnalysisResponse(
            status='success',
            ndvi_predicted=round(ndvi_predicted, 3),
            conseils=conseils,
            analysis_id=analysis_id
        )
        
        return jsonify(response.dict())
        
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/analyses', methods=['GET'])
@require_auth
def get_analyses():
    try:
        analyses = firebase_service.get_user_analyses(request.user['uid'])
        return jsonify({'status': 'success', 'analyses': analyses})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/weather/<ville>', methods=['GET'])
def get_weather(ville):
    """Endpoint pour les données météo"""
    try:
        # Simulation de données météo
        weather_data = {
            'temperature': 22,
            'humidity': 65,
            'precipitation': 5,
            'wind_speed': 12,
            'condition': 'Ensoleillé'
        }
        return jsonify(weather_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)