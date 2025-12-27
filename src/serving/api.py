from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
import os

app = FastAPI()

# Prometheus metriklerini topla ve /metrics adresinden yayınla
Instrumentator().instrument(app).expose(app)

@app.get("/")
def read_root():
    # Mesajı güncelledik ki monitoring'in aktif olduğunu bilelim
    return {"status": "active", "message": "MLOps Projesi API Servisi Ayakta! (Monitoring Aktif)"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/predict")
def mock_predict():
    return {"prediction": 0, "note": "Bu bir mock tahmindir."}