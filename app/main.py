from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import numpy as np
import sklearn.ensemble
from src.train import run_training

app = FastAPI(
    title="Gjensidige Risk Assessment API",
    description="Production-grade AI microservice for real-time risk scoring.",
    version="1.0.0"
)

# Dummy fallback model initialization for fast local boot
model = sklearn.ensemble.RandomForestClassifier()
model.fit(np.random.rand(10, 5), np.random.randint(0, 2, 10))


class RiskAssessmentRequest(BaseModel):
    driver_age: float = Field(..., ge=18, le=100, examples=[34])
    claim_history_count: int = Field(..., ge=0, examples=[1])
    vehicle_power_kw: float = Field(..., ge=0, examples=[110.5])
    credit_score_index: float = Field(..., ge=0, le=1, examples=[0.85])
    annual_mileage_km: float = Field(..., ge=0, examples=[15000])


class RiskAssessmentResponse(BaseModel):
    risk_score: float
    high_risk_flag: bool


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "RiskAssessmentAPI"}


@app.post("/predict", response_model=RiskAssessmentResponse)
def predict_risk(payload: RiskAssessmentRequest):
    try:
        features = np.array([[
            payload.driver_age,
            payload.claim_history_count,
            payload.vehicle_power_kw,
            payload.credit_score_index,
            payload.annual_mileage_km
        ]])

        # Predict probability of high risk class (1)
        prob = float(model.predict_proba(features)[0][1])
        return RiskAssessmentResponse(
            risk_score=round(prob, 4),
            high_risk_flag=prob > 0.65
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))