from fastapi.testclient import TestClient
from app.main import app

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
    
    client.delete("/api/calculator/history")

def test_add():
    response = client.post("/api/calculator/add", json={"a": 5.0, "b": 3.0})
    assert response.status_code == 200
    data = response.json()
    assert data == {"operation": "add", "a": 5.0, "b": 3.0, "result": 8.0}

def test_subtract():
    response = client.post("/api/calculator/subtract", json={"a": 10.5, "b": 2.5})
    assert response.status_code == 200
    data = response.json()
    assert data == {"operation": "subtract", "a": 10.5, "b": 2.5, "result": 8.0}

def test_multiply():
    response = client.post("/api/calculator/multiply", json={"a": 4.0, "b": 2.5})
    assert response.status_code == 200
    data = response.json()
    assert data == {"operation": "multiply", "a": 4.0, "b": 2.5, "result": 10.0}

def test_divide_success():
    response = client.post("/api/calculator/divide", json={"a": 9.0, "b": 3.0})
    assert response.status_code == 200
    data = response.json()
    assert data == {"operation": "divide", "a": 9.0, "b": 3.0, "result": 3.0}

def test_divide_by_zero():
    response = client.post("/api/calculator/divide", json={"a": 5.0, "b": 0.0})
    assert response.status_code == 400
    assert "Division by zero" in response.json()["detail"]

def test_history_and_clear():
    # perform calculations
    client.post("/api/calculator/add", json={"a": 1, "b": 2})
    client.post("/api/calculator/multiply", json={"a": 3, "b": 4})

    # check history
    res = client.get("/api/calculator/history?limit=10")
    assert res.status_code == 200
    history = res.json()["history"]
    assert len(history) == 2
    # Most recent first
    assert history[0]["operation"] == "multiply"
    assert history[0]["result"] == 12.0

    # clear history
    del_res = client.delete("/api/calculator/history")
    assert del_res.status_code == 200
    assert del_res.json() == {"status": "cleared", "deleted_count": 2}

    # check history empty
    res_empty = client.get("/api/calculator/history")
    assert res_empty.json() == {"history": []}
