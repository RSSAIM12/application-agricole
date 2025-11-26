// Configuration Firebase - À remplacer par tes vraies clés
const firebaseConfig = {
    apiKey: "ton_api_key",
    authDomain: "ton_projet.firebaseapp.com",
    projectId: "ton_projet_id",
    storageBucket: "ton_projet.appspot.com",
    messagingSenderId: "ton_sender_id",
    appId: "ton_app_id"
};

// Initialisation Firebase
firebase.initializeApp(firebaseConfig);
const auth = firebase.auth();
const db = firebase.firestore();

// Export pour utilisation dans d'autres fichiers
window.firebaseAuth = auth;
window.firebaseDb = db;