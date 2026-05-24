# app/config.py
from pathlib import Path

# Dossier racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Chemins vers les modèles sauvegardés
MODELS = {
    "binary":       BASE_DIR / "models" / "model_binary.pkl",
    "scaler_bin":   BASE_DIR / "models" / "scaler_binary.pkl",
    "pattern":      BASE_DIR / "models" / "model_pattern.pkl",
    "scaler_pat":   BASE_DIR / "models" / "scaler_pattern.pkl",
    "encoder":      BASE_DIR / "models" / "label_encoder.pkl",
    "explainer":    BASE_DIR / "models" / "shap_explainer.pkl",}