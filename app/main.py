# app/main.py
from fastapi import FastAPI, HTTPException
from app.schemas import AccessEvent, FraudResponse, NormalResponse
from app.predictor import predict
from typing import Union

app = FastAPI(
    title       = "Fraud AI Service",
    description = "Détection de fraude sur les accès aux dossiers médicaux FHIR",
    version     = "1.0.0"
)

@app.get("/health")
def health():
    return {"status": "ok", "service": "fraud-ai-service"}

@app.post(
    "/predict",
    response_model=Union[FraudResponse, NormalResponse],
    summary="Analyser un événement d'accès"
)
def predict_endpoint(event: AccessEvent):
    try:
        return predict(event.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))