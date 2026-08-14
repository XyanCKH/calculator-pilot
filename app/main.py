from fastapi import FastAPI, Query
from app.history import audit_store

app = FastAPI(title="Calculator System")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/calculator/history")
def get_calculator_history(limit: int = Query(10, ge=1)):
    items = audit_store.get_history(limit=limit)
    return {"history": items}

@app.delete("/api/calculator/history")
def delete_calculator_history():
    count = audit_store.clear_history()
    return {"status": "cleared", "deleted_count": count}
