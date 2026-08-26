from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_prediction_endpoint():
    payload = {
        "driver_age": 30,
        "claim_history_count": 0,
        "vehicle_power_kw": 90.0,
        "credit_score_index": 0.9,
        "annual_mileage_km": 12000
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "risk_score" in data
    assert "high_risk_flag" in data