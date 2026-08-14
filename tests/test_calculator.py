from fastapi.testclient import TestClient
from app.main import app, calculation_history

client = TestClient(app)

def setup_function():
    calculation_history.clear()

def test_power_operation():
    response = client.post("/api/calculator/power", json={"base": 2.0, "exponent": 3.0})
    assert response.status_code == 200
    data = response.json()
    assert data["operation"] == "power"
    assert data["base"] == 2.0
    assert data["exponent"] == 3.0
    assert data["result"] == 8.0

def test_sqrt_operation():
    response = client.post("/api/calculator/sqrt", json={"number": 9.0})
    assert response.status_code == 200
    data = response.json()
    assert data["operation"] == "sqrt"
    assert data["number"] == 9.0
    assert data["result"] == 3.0

def test_sqrt_negative_error():
    response = client.post("/api/calculator/sqrt", json={"number": -4.0})
    assert response.status_code == 400
    assert "Square root of negative number" in response.json()["detail"]

def test_factorial_operation():
    response = client.post("/api/calculator/factorial", json={"n": 5})
    assert response.status_code == 200
    data = response.json()
    assert data["operation"] == "factorial"
    assert data["n"] == 5
    assert data["result"] == 120

def test_factorial_negative_error():
    response = client.post("/api/calculator/factorial", json={"n": -1})
    assert response.status_code == 422  # Pydantic validation error for ge=0

def test_calculator_history_and_clear():
    client.post("/api/calculator/power", json={"base": 2.0, "exponent": 2.0})
    client.post("/api/calculator/sqrt", json={"number": 16.0})
    
    res = client.get("/api/calculator/history?limit=10")
    assert res.status_code == 200
    history = res.json()["history"]
    assert len(history) == 2
    
    res_del = client.delete("/api/calculator/history")
    assert res_del.status_code == 200
    assert res_del.json()["deleted_count"] == 2
    
    res_empty = client.get("/api/calculator/history")
    assert res_empty.json()["history"] == []
