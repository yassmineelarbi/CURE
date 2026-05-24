# app/schemas.py
from pydantic import BaseModel, Field
from typing import Optional, List

class AccessEvent(BaseModel):
    access_rate_1h:       float = Field(..., ge=0)
    hour_of_day:          int   = Field(..., ge=0, le=23)
    is_weekend:           int   = Field(..., ge=0, le=1)
    unique_patients_1h:   int   = Field(..., ge=0)
    post_revocation:      int   = Field(..., ge=0, le=1)
    session_duration_min: float = Field(..., ge=0)
    resource_diversity:   float = Field(..., ge=0, le=1)
    specialty_match:      float = Field(..., ge=0, le=1)
    repeat_patient_ratio: float = Field(..., ge=0, le=1)
    access_burst_score:   float = Field(..., ge=0)

    class Config:
        json_schema_extra = {
            "example": {
                "access_rate_1h": 2.5, "hour_of_day": 3,
                "is_weekend": 0, "unique_patients_1h": 15,
                "post_revocation": 0, "session_duration_min": 0.8,
                "resource_diversity": 0.95, "specialty_match": 0.1,
                "repeat_patient_ratio": 0.05, "access_burst_score": 4.2
            }
        }

class ShapFeature(BaseModel):
    feature:   str
    impact:    float
    direction: str

# ── Réponse normale ──────────────────────────────────────────
class NormalResponse(BaseModel):
    decision:          str   = "NORMAL"
    alert_level:       str   = "NORMAL"
    fraud_probability: float
    action:            str   = "Aucune action"

# ── Réponse fraude ───────────────────────────────────────────
class FraudResponse(BaseModel):
    decision:            str
    alert_level:         str        # MEDIUM / HIGH / CRITICAL
    fraud_probability:   float
    action:              str        # action déclenchée
    pattern:             str
    pattern_confidence:  float
    pattern_explanation: str
    shap_explanation:    List[ShapFeature]