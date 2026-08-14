from fastapi.testclient import TestClient
from app.main import app
from app.history import audit_store

client = TestClient(app)

def setup_function():
    audit_store.clear_history()

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

def test_calculator_history_endpoints():
    # Initially empty history
    res = client.get("/api/calculator/history")
    assert res.status_code == 200
    data = res.json()
    assert "history" in data
    assert isinstance(data["history"], list)
    assert len(data["history"]) == 0

    # Add dummy record manually to audit_store
    audit_store.add_record(operation="add", result=5.0, details={"a": 2.0, "b": 3.0})
    audit_store.add_record(operation="subtract", result=1.0, details={"a": 3.0, "b": 2.0})

    # Test GET /api/calculator/history
    res = client.get("/api/calculator/history?limit=1")
    assert res.status_code == 200
    data = res.json()
    assert len(data["history"]) == 1
    assert data["history"][0]["operation"] == "subtract"
    assert data["history"][0]["result"] == 1.0

    # Test GET with larger limit
    res = client.get("/api/calculator/history?limit=10")
    assert res.status_code == 200
    assert len(res.json()["history"]) == 2

    # Test DELETE /api/calculator/history
    res = client.delete("/api/calculator/history")
    assert res.status_code == 200
    assert res.json() == {"status": "cleared", "deleted_count": 2}

    # Verify cleared
    res = client.get("/api/calculator/history")
    assert res.json()["history"] == []
