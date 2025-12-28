# 🚀 End-to-End MLOps Pipeline (Capstone Project)

![CI/CD Status](https://github.com/EyupcanIsikgor/MLOps-Capstone-Project/actions/workflows/deploy.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Docker](https://img.shields.io/badge/Docker-Compose-orange)
![Azure](https://img.shields.io/badge/Cloud-Azure-0078D4)
![MLflow](https://img.shields.io/badge/MLflow-Tracking-blueviolet)

## 📖 Project Overview
This project represents a fully automated **MLOps (Machine Learning Operations) pipeline** deployed on **Microsoft Azure**. It is designed to handle the complete lifecycle of a machine learning model, from training to deployment and monitoring, ensuring **Continuous Integration (CI)**, **Continuous Deployment (CD)**, and **Continuous Training (CT)**.

The system is containerized using **Docker** and orchestrated via **Docker Compose**, running on a cloud-based Virtual Machine.

---

## 🏗️ Architecture & Tech Stack

The pipeline integrates the following technologies:

| Component | Technology | Description |
|-----------|------------|-------------|
| **Cloud Infrastructure** | Microsoft Azure VM | Ubuntu 24.04 LTS host for the pipeline. |
| **Containerization** | Docker & Docker Compose | Ensures environment consistency and isolation. |
| **CI/CD Pipeline** | GitHub Actions | Automates testing and deployment to Azure via SSH. |
| **Model Tracking** | MLflow | Tracks experiments, parameters, and stores model artifacts. |
| **Model Serving** | FastAPI | Exposes the model as a REST API for real-time predictions. |
| **Monitoring** | Prometheus | Scrapes real-time metrics from the API. |
| **Visualization** | Grafana | Visualizes API traffic, latency, and system health. |

---

## ⚡ Features

- **Automated Deployment:** Any push to the `main` branch triggers GitHub Actions to update the Azure VM automatically.
- **Experiment Tracking:** All model training runs are logged in MLflow with metrics (Accuracy, RMSE) and parameters.
- **Scalable Serving:** The API is served using FastAPI with Uvicorn workers.
- **Live Monitoring:** Real-time dashboards showing request counts and system status.
- **Infrastructure as Code:** The entire environment is defined in `docker-compose.yml`.

---

## 🛠️ Installation & Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/EyupcanIsikgor/MLOps-Capstone-Project.git](https://github.com/EyupcanIsikgor/MLOps-Capstone-Project.git)
cd MLOps-Capstone-Project

2. Run with Docker (Locally)
Make sure you have Docker installed.

Bash

docker compose up --build
3. Access the Services
Once the containers are running, you can access the services at:

Prediction API: http://localhost:8000

MLflow UI: http://localhost:5000

Grafana Dashboard: http://localhost:3000 (User: xxx / Pass: xxx)

Prometheus: http://localhost:9090

🚀 Deployment (CI/CD)
This project uses GitHub Actions for continuous deployment.

Code is pushed to GitHub.

The workflow authenticates with the Azure VM via SSH.

It pulls the latest changes and rebuilds the Docker containers.

The system updates with zero downtime (using detached mode).

Secrets used in GitHub Actions: AZURE_HOST, AZURE_USERNAME, AZURE_PASSWORD.

📊 Monitoring & Observability
The system implements a Continuous Evaluation pattern using Prometheus and Grafana.

FastAPI Instrumentator exposes metrics at /metrics.

Prometheus scrapes these metrics every 5 seconds.

Grafana visualizes:

Total HTTP Requests

Request Duration / Latency

Prediction Drift (Planned)

📂 Project Structure
Bash

├── .github/workflows   # CI/CD Pipeline definitions (YAML)
├── configs/            # Configuration files (Prometheus, etc.)
├── docker/             # Dockerfiles for each service
├── mlruns/             # MLflow artifact storage (Volume)
├── src/                # Source code
│   ├── pipelines/      # Training scripts
│   ├── serving/        # API (FastAPI) code
│   └── monitoring/     # Custom metric exporters
├── docker-compose.yml  # Orchestration file
├── requirements.txt    # Python dependencies
└── README.md           # Documentation
