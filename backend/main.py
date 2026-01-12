from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
import os

app = FastAPI(title="Fraud Detection API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model khi khởi động
model = None
scaler = None

@app.on_event("startup")
async def load_model():
    global model, scaler
    print("Running in DEMO mode - using mock predictions")
    model = "demo_model"
    scaler = "demo_scaler"

class Transaction(BaseModel):
    amount: float
    time: int
    v1: float = 0.0
    v2: float = 0.0
    v3: float = 0.0
    v4: float = 0.0
    v5: float = 0.0
    # Thêm các features khác theo dataset

class PredictionResponse(BaseModel):
    is_fraud: bool
    fraud_probability: float
    risk_level: str

@app.get("/")
async def root():
    return {"message": "Fraud Detection API is running!"}

@app.post("/predict", response_model=PredictionResponse)
async def predict_fraud(transaction: Transaction):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # DEMO MODE - Mock prediction based on amount
        amount = transaction.amount
        
        # Simple rule-based prediction for demo
        if amount > 1000:
            probability = min(0.95, amount / 2000)
            prediction = 1
        elif amount < 10:
            probability = max(0.05, 0.3 - amount / 50)
            prediction = 0
        else:
            probability = 0.1 + (amount / 10000)
            prediction = 1 if probability > 0.5 else 0
        
        # Xác định risk level
        if probability < 0.3:
            risk_level = "Low"
        elif probability < 0.7:
            risk_level = "Medium"
        else:
            risk_level = "High"
        
        return PredictionResponse(
            is_fraud=bool(prediction),
            fraud_probability=float(probability),
            risk_level=risk_level
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/statistics")
async def get_statistics():
    # Mock statistics - thay thế bằng database query thực tế
    return {
        "total_transactions": 10000,
        "fraud_detected": 150,
        "fraud_rate": 1.5,
        "accuracy": 98.5,
        "precision": 92.3,
        "recall": 89.7,
        "f1_score": 91.0
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)