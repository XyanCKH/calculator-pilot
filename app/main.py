from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
import math
import time

app = FastAPI(title="Calculator System")

calculation_history = []

class AddRequest(BaseModel):
    a: float
    b: float

class SubtractRequest(BaseModel):
    a: float
    b: float

class MultiplyRequest(BaseModel):
    a: float
    b: float

class DivideRequest(BaseModel):
    a: float
    b: float

class PowerRequest(BaseModel):
    base: float
    exponent: float

class SqrtRequest(BaseModel):
    number: float

class FactorialRequest(BaseModel):
    n: int = Field(..., ge=0)

@app.get("/health")
def health():
    return {"status": "ok"}

def log_calculation(operation: str, result: float, **kwargs):
    calc_id = str(len(calculation_history) + 1)
    record = {
        "id": calc_id,
        "operation": operation,
        "result": result,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        **kwargs
    }
    calculation_history.append(record)
    return record

@app.post("/api/calculator/add")
def add_calc(req: AddRequest):
    result = req.a + req.b
    log_calculation("add", result, a=req.a, b=req.b)
    return {"operation": "add", "a": req.a, "b": req.b, "result": result}

@app.post("/api/calculator/subtract")
def subtract_calc(req: SubtractRequest):
    result = req.a - req.b
    log_calculation("subtract", result, a=req.a, b=req.b)
    return {"operation": "subtract", "a": req.a, "b": req.b, "result": result}

@app.post("/api/calculator/multiply")
def multiply_calc(req: MultiplyRequest):
    result = req.a * req.b
    log_calculation("multiply", result, a=req.a, b=req.b)
    return {"operation": "multiply", "a": req.a, "b": req.b, "result": result}

@app.post("/api/calculator/divide")
def divide_calc(req: DivideRequest):
    if req.b == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed.")
    result = req.a / req.b
    log_calculation("divide", result, a=req.a, b=req.b)
    return {"operation": "divide", "a": req.a, "b": req.b, "result": result}

@app.post("/api/calculator/power")
def power_calc(req: PowerRequest):
    try:
        result = math.pow(req.base, req.exponent)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    log_calculation("power", result, base=req.base, exponent=req.exponent)
    return {"operation": "power", "base": req.base, "exponent": req.exponent, "result": result}

@app.post("/api/calculator/sqrt")
def sqrt_calc(req: SqrtRequest):
    if req.number < 0:
        raise HTTPException(status_code=400, detail="Square root of negative number is not allowed.")
    result = math.sqrt(req.number)
    log_calculation("sqrt", result, number=req.number)
    return {"operation": "sqrt", "number": req.number, "result": result}

@app.post("/api/calculator/factorial")
def factorial_calc(req: FactorialRequest):
    try:
        result = math.factorial(req.n)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    log_calculation("factorial", float(result), n=req.n)
    return {"operation": "factorial", "n": req.n, "result": result}

@app.get("/api/calculator/history")
def get_history(limit: int = Query(10, ge=1)):
    recent = calculation_history[-limit:] if limit < len(calculation_history) else calculation_history
    return {"history": list(reversed(recent))}

@app.delete("/api/calculator/history")
def clear_history():
    global calculation_history
    deleted_count = len(calculation_history)
    calculation_history = []
    return {"status": "cleared", "deleted_count": deleted_count}
