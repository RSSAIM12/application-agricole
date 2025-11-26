# entrainement_modele.py
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import pickle
import os

print("🔧 Création du modèle de prédiction NDVI...")

# --- OPTION 1 : Si tu as un DataFrame Spark ---
# from pyspark.sql import SparkSession
# spark = SparkSession.builder.appName("Training").getOrCreate()
# df_spark = spark.read.parquet("hdfs:///chemin/vers/ton/dataset_final")  # Adapte le chemin
# df_pandas = df_spark.toPandas()  # Conversion en Pandas pour scikit-learn

# --- OPTION 2 : Si tu as déjà un CSV ou Parquet Pandas ---
# Charge ton dataset final (remplace par ton vrai chemin)
try:
    # Exemple avec CSV - adapte le nom de fichier
    df = pd.read_csv('dataset_final_clean.csv')
    # Ou si c'est un fichier Parquet
    # df = pd.read_parquet('dataset_final_clean.parquet')
except FileNotFoundError:
    print("❌ Fichier dataset non trouvé. Création d'un dataset exemple pour tester...")
    # Création d'un dataset EXAMPLE pour tester rapidement
    np.random.seed(42)
    n_samples = 1000
    
    df = pd.DataFrame({
        'culture_code': np.random.choice([0, 1, 2], n_samples),  # blé, maïs, orge
        'surface_ha': np.random.uniform(1, 50, n_samples),
        'sol_code': np.random.choice([0, 1, 2], n_samples),      # argileux, sableux, limoneux
        'ville_code': np.random.choice([0, 1, 2, 3], n_samples), # Casablanca, Rabat, etc.
        'irrigation_code': np.random.choice([0, 1, 2], n_samples),
        'mois_de_l_annee': np.random.randint(1, 13, n_samples),
        'temperature_moyenne': np.random.uniform(10, 35, n_samples),
        'humidite_moyenne': np.random.uniform(30, 80, n_samples),
        'precipitation': np.random.exponential(10, n_samples),
        # Ajoute d'autres features que tu as dans ton vrai dataset
    })
    
    # Création d'une target NDVI synthétique
    df['ndvi'] = (0.3 + 
                  0.1 * df['culture_code'] + 
                  0.002 * df['surface_ha'] + 
                  0.05 * df['sol_code'] + 
                  0.02 * df['temperature_moyenne'] - 
                  0.001 * df['temperature_moyenne']**2 + 
                  0.001 * df['humidite_moyenne'] + 
                  np.random.normal(0, 0.1, n_samples))
    
    df['ndvi'] = np.clip(df['ndvi'], 0, 1)  # NDVI entre 0 et 1
    df.to_csv('dataset_exemple.csv', index=False)
    print("✅ Dataset exemple créé 'dataset_exemple.csv'")

print(f"📊 Dataset chargé : {df.shape[0]} lignes, {df.shape[1]} colonnes")
print("Colonnes disponibles :", df.columns.tolist())

# --- PRÉPARATION DES DONNÉES ---
# Identifie ta colonne target (NDVI ou rendement)
target_col = 'ndvi'  # Change si nécessaire

# Vérifie que la target existe
if target_col not in df.columns:
    print(f"❌ Colonne target '{target_col}' non trouvée. Colonnes disponibles : {df.columns.tolist()}")
    # Sélectionne une colonne numérique comme target alternative
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    target_col = numeric_cols[0]  # Prend la première colonne numérique
    print(f"🔄 Utilisation de '{target_col}' comme target à la place")

# Features : sélectionne les colonnes numériques (ajuste selon ton dataset)
feature_cols = [col for col in df.columns if col != target_col and df[col].dtype in [np.int64, np.float64]]
# Ou spécifie manuellement les features :
# feature_cols = ['culture_code', 'surface_ha', 'sol_code', 'ville_code', 'irrigation_code', 'mois_de_l_annee', 'temperature_moyenne', 'humidite_moyenne']

print(f"🎯 Target : {target_col}")
print(f"📈 Features : {feature_cols}")

X = df[feature_cols]
y = df[target_col]

# Séparation train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"📚 Données d'entraînement : {X_train.shape[0]} échantillons")
print(f"🧪 Données de test : {X_test.shape[0]} échantillons")

# --- ENTRAÎNEMENT DU MODÈLE ---
print("🤖 Entraînement du Random Forest...")
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=10,
    random_state=42,
    n_jobs=-1  # Utilise tous les coeurs CPU
)

model.fit(X_train, y_train)

# --- ÉVALUATION ---
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)

print(f"✅ Modèle entraîné !")
print(f"📊 Performance (MAE) : {mae:.4f}")
print(f"📊 Plage des vraies valeurs : {y_test.min():.2f} à {y_test.max():.2f}")
print(f"📊 Plage des prédictions : {y_pred.min():.2f} à {y_pred.max():.2f}")

# --- SAUVEGARDE DU MODÈLE ---
model_filename = 'modele_ndvi_sklearn.pkl'
with open(model_filename, 'wb') as f:
    pickle.dump(model, f)

print(f"💾 Modèle sauvegardé : {model_filename}")

# --- SAUVEGARDE DES FEATURES (important pour l'API) ---
feature_info = {
    'feature_cols': feature_cols,
    'target_col': target_col,
    'feature_means': X_train.mean().to_dict()  # Pour imputer les valeurs manquantes si besoin
}

with open('feature_info.pkl', 'wb') as f:
    pickle.dump(feature_info, f)

print("💾 Informations des features sauvegardées : feature_info.pkl")
print("🎉 Tout est prêt ! Tu peux maintenant lancer app.py")