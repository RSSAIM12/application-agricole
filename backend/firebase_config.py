import firebase_admin
from firebase_admin import credentials, firestore, auth
import os
from dotenv import load_dotenv

load_dotenv()

class FirebaseService:
    def __init__(self):
        try:
            # Configuration Firebase (à remplacer par ton fichier de configuration)
            self.cred = credentials.Certificate({
                "type": "service_account",
                "project_id": os.getenv('FIREBASE_PROJECT_ID'),
                "private_key_id": os.getenv('FIREBASE_PRIVATE_KEY_ID'),
                "private_key": os.getenv('FIREBASE_PRIVATE_KEY').replace('\\n', '\n'),
                "client_email": os.getenv('FIREBASE_CLIENT_EMAIL'),
                "client_id": os.getenv('FIREBASE_CLIENT_ID'),
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs"
            })
            
            firebase_admin.initialize_app(self.cred)
            self.db = firestore.client()
            print("✅ Firebase initialisé avec succès")
            
        except Exception as e:
            print(f"❌ Erreur Firebase: {e}")
            # Mode démo sans Firebase
            self.db = None

    def save_analysis(self, user_id, analysis_data):
        if self.db:
            doc_ref = self.db.collection('analyses').document()
            analysis_data['user_id'] = user_id
            analysis_data['created_at'] = firestore.SERVER_TIMESTAMP
            doc_ref.set(analysis_data)
            return doc_ref.id
        return None

    def get_user_analyses(self, user_id):
        if self.db:
            analyses_ref = self.db.collection('analyses').where('user_id', '==', user_id)
            docs = analyses_ref.stream()
            return [doc.to_dict() for doc in docs]
        return []

# Instance globale
firebase_service = FirebaseService()