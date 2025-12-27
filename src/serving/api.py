from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "active", "message": "MLOps Projesi API Servisi Ayakta!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/predict")
def mock_predict():
    return {"prediction": 0, "note": "Bu bir mock tahmindir."}