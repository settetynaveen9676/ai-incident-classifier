import pytest
from app import app

client = app.test_client()

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_prediction():
    response = client.post("/predict", json={
        "incident": "Database connection failed"
    })
    assert response.status_code == 200
    assert response.json["category"] == "Database"
    assert response.json["priority"] == "High"

def test_empty_incident():
    response = client.post("/predict", json={
        "incident": ""
    })
    assert response.status_code == 400

def test_missing_incident():
    response = client.post("/predict", json={})
    assert response.status_code == 400

def test_invalid_type():
    response = client.post("/predict", json={
        "incident": 123
    })
    assert response.status_code == 400

def test_invalid_json():
    response = client.post("/predict", data="invalid")
    assert response.status_code == 400

def test_confidence():
    response = client.post("/predict", json={
        "incident": "Network connection dropped"
    })
    assert response.status_code == 200
    assert 0 <= response.json["confidence"] <= 1

def test_unseen_incident():
    response = client.post("/predict", json={
        "incident": "Unable to access corporate VPN"
    })
    assert response.status_code == 200
    assert "recommended_action" in response.json