import uuid
from datetime import datetime
from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

router = APIRouter(prefix="/api/calculator", tags=["calculator"])

# In-memory history store as per specification
calculator_history: List[dict] = []
calc_id_counter = 1

class ArithmeticInput(BaseModel):
    a: float
    b: float

class AddResponse(BaseModel):
    operation: str = "add"
    a: float
    b: float
    result: float

class SubtractResponse(BaseModel):
    operation: str = "subtract"
    a: float
    b: float
    result: float

class MultiplyResponse(BaseModel):
    operation: str = "multiply"
    a: float
    b: float
    result: float

class DivideResponse(BaseModel):
    operation: str = "divide"
    a: float
    b: float
    result: float

class HistoryItem(BaseModel):
    id: str
    operation: str
    result: float
    timestamp: str

class HistoryResponse(BaseModel):
    history: List[HistoryItem]

class ClearHistoryResponse(BaseModel):
    status: str
    deleted_count: int

def _log_calculation(operation: str, result: float, details: dict):
    global calc_id_counter
    calc_id = str(calc_id_counter)
    calc_id_counter += 1
    timestamp = datetime.utcnow().isoformat()
    
    record = {
        "id": calc_id,
        "operation": operation,
        "result": result,
        "timestamp": timestamp,
        **details
    }
    calculator_history.insert(0, record)
    return record

@router.post("/add", response_model=AddResponse)
def add(payload: ArithmeticInput):
    result = payload.a + payload.b
    _log_calculation("add", result, {"a": payload.a, "b": payload.b})
    return {"operation": "add", "a": payload.a, "b": payload.b, "result": result}

@router.post("/subtract", response_model=SubtractResponse)
def subtract(payload: ArithmeticInput):
    result = payload.a - payload.b
    _log_calculation("subtract", result, {"a": payload.a, "b": payload.b})
    return {"operation": "subtract", "a": payload.a, "b": payload.b, "result": result}

@router.post("/multiply", response_model=MultiplyResponse)
def multiply(payload: ArithmeticInput):
    result = payload.a * payload.b
    _log_calculation("multiply", result, {"a": payload.a, "b": payload.b})
    return {"operation": "multiply", "a": payload.a, "b": payload.b, "result": result}

@router.post("/divide", response_model=DivideResponse)
def divide(payload: ArithmeticInput):
    if payload.b == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed.")
    result = payload.a / payload.b
    _log_calculation("divide", result, {"a": payload.a, "b": payload.b})
    return {"operation": "divide", "a": payload.a, "b": payload.b, "result": result}

@router.get("/history", response_model=HistoryResponse)
def get_history(limit: int = Query(10, ge=1)):
    items = calculator_history[:limit]
    return {"history": items}

@router.delete("/history", response_model=ClearHistoryResponse)
def clear_history():
    global calculator_history, calc_id_counter
    count = len(calculator_history)
    calculator_history = []
    calc_id_counter = 1
    return {"status": "cleared", "deleted_count": count}
