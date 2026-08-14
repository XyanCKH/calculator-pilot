from fastapi import FastAPI

app = FastAPI(title="Calculator System")

@app.get("/health")
def health():
    return {"status": "ok"}
