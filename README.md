# Student Performance Risk Prediction API

A production-ready FastAPI service that predicts whether a student is at academic risk (G3 < 10) based on demographic and behavioral features.

## 🚀 Features
- **Random Forest Classifier**: Optimized for **Recall** (0.88) to minimize missing at-risk students.
- **Data Pipeline**: Automated preprocessing with One-Hot Encoding and Scaling.
- **FastAPI**: High-performance REST API with Pydantic data validation.
- **Dockerized**: Fully containerized for consistent deployment.
- **Logging**: Structured INFO/ERROR logs for monitoring.

## 🛠️ Setup & Installation
1. **Clone the repo**
2. **Build the Docker Image**:
   ```bash
   docker build -t student-risk-api .
