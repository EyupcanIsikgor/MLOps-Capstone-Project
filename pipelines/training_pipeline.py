import mlflow
import os
import time

def main():
    # Windows/Docker ortam degiskeninden URI al
    mlflow_uri = os.getenv("MLFLOW_TRACKING_URI", "http://localhost:5000")
    mlflow.set_tracking_uri(mlflow_uri)
    
    print(f"Baglanti kuruluyor: {mlflow_uri}...")
    
    mlflow.set_experiment("DevOps_Test_Run")
    
    with mlflow.start_run():
        print("Mock Egitim basladi...")
        mlflow.log_param("model_type", "MockModel")
        time.sleep(2)
        mlflow.log_metric("accuracy", 0.95)
        print("Egitim bitti ve metrikler loglandi!")

if __name__ == "__main__":
    main()