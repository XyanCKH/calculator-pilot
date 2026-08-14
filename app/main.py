from fastapi import FastAPI
from app.routers import calculator

app = FastAPI(title="Calculator System")

app.include_router(calculator.router)

@app.get("/health")
def health():
    return {"status": "ok"}
