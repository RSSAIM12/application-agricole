from firebase_admin import auth
from ..models import User

class AuthService:
    def verify_token(self, token):
        """Vérifie le token Firebase"""
        try:
            decoded_token = auth.verify_id_token(token)
            return decoded_token
        except Exception as e:
            print(f"Erreur vérification token: {e}")
            return None

    def get_user_info(self, uid):
        """Récupère les infos utilisateur"""
        try:
            user = auth.get_user(uid)
            return User(
                uid=user.uid,
                email=user.email,
                full_name=user.display_name or user.email.split('@')[0],
                created_at=user.user_metadata.creation_time
            )
        except Exception as e:
            print(f"Erreur récupération user: {e}")
            return None

auth_service = AuthService()