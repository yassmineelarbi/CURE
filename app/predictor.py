# app/predictor.py
import joblib
import numpy as np
from app.config import MODELS

# ── Chargement des modèles ───────────────────────────────────
model_binary   = joblib.load(MODELS["binary"])
scaler_binary  = joblib.load(MODELS["scaler_bin"])
model_pattern  = joblib.load(MODELS["pattern"])
scaler_pattern = joblib.load(MODELS["scaler_pat"])
label_encoder  = joblib.load(MODELS["encoder"])
explainer      = joblib.load(MODELS["explainer"])

FEATURE_NAMES = [
    "access_rate_1h", "hour_of_day", "is_weekend",
    "unique_patients_1h", "post_revocation", "session_duration_min",
    "resource_diversity", "specialty_match", "repeat_patient_ratio",
    "access_burst_score"
]

PATTERN_EXPLANATIONS = {
    "massif":          "Accès massif automatisé — trop de dossiers consultés en peu de temps",
    "nocturne":        "Accès nocturne suspect — activité détectée entre 0h et 6h du matin",
    "post_revocation": "Accès post-révocation — droits retirés mais tentative d'accès détectée",
    "weekend":         "Activité anormale le weekend — hors contexte médical habituel",
    "multiressources": "Scraping FHIR — diversité excessive de ressources médicales consultées"
}

# ════════════════════════════════════════════════════════════
# SECTION 1 — Calcul du niveau d'alerte
# ════════════════════════════════════════════════════════════

def get_alert_level(fraud_proba: float) -> dict:
    """
    Convertit la probabilité de fraude en niveau d'alerte
    et retourne l'action associée.
    """
    if fraud_proba >= 0.90:
        return {
            "alert_level": "CRITICAL",
            "action":      "Suspension blockchain immédiate"
        }
    elif fraud_proba >= 0.70:
        return {
            "alert_level": "HIGH",
            "action":      "Notification équipe médicale"
        }
    elif fraud_proba >= 0.40:
        return {
            "alert_level": "MEDIUM",
            "action":      "Log + surveillance renforcée"
        }
    else:
        return {
            "alert_level": "NORMAL",
            "action":      "Aucune action"
        }


# ════════════════════════════════════════════════════════════
# SECTION 2 — Fonction SHAP
# ════════════════════════════════════════════════════════════

def explain_alert(event_vector: np.ndarray, top_n: int = 3):
    sv = explainer.shap_values(event_vector.reshape(1, -1))
    if isinstance(sv, list):
        sv = sv[1]
    shap_vals = sv[0]

    top = sorted(
        zip(FEATURE_NAMES, shap_vals),
        key=lambda x: abs(x[1]),
        reverse=True
    )[:top_n]

    return [
        {
            "feature":   f,
            "impact":    round(float(v), 4),
            "direction": "→ fraude" if v > 0 else "→ normal"
        }
        for f, v in top
    ]


# ════════════════════════════════════════════════════════════
# SECTION 3 — Pipeline d'inférence principal
# ════════════════════════════════════════════════════════════

def predict(event: dict) -> dict:
    # Convertit en array numpy
    raw    = np.array([event[f] for f in FEATURE_NAMES])
    scaled = scaler_binary.transform(raw.reshape(1, -1))

    # ── Modèle 1 : binaire ───────────────────────────────────
    is_fraud    = int(model_binary.predict(scaled)[0])
    fraud_proba = float(model_binary.predict_proba(scaled)[0][1])

    # Calcule le niveau d'alerte dans tous les cas
    alert_info  = get_alert_level(fraud_proba)

    # ── Cas Normal ───────────────────────────────────────────
    if is_fraud == 0:
        return {
            "decision":          "NORMAL",
            "alert_level":       alert_info["alert_level"],
            "fraud_probability": round(fraud_proba, 4),
            "action":            alert_info["action"]
        }

    # ── Cas Fraude : SHAP ────────────────────────────────────
    shap_explanation = explain_alert(scaled[0])

    # ── Cas Fraude : Modèle pattern ──────────────────────────
    scaled_p       = scaler_pattern.transform(raw.reshape(1, -1))
    pattern_probas = model_pattern.predict_proba(scaled_p)[0]
    pattern_idx    = int(np.argmax(pattern_probas))
    pattern_name   = label_encoder.classes_[pattern_idx]
    pattern_conf   = float(pattern_probas[pattern_idx])

    return {
        "decision":            "FRAUDE",
        "alert_level":         alert_info["alert_level"],
        "fraud_probability":   round(fraud_proba, 4),
        "action":              alert_info["action"],
        "pattern":             pattern_name,
        "pattern_confidence":  round(pattern_conf, 4),
        "pattern_explanation": PATTERN_EXPLANATIONS[pattern_name],
        "shap_explanation":    shap_explanation
    }