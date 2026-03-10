# %%
import pandas as pd
import joblib
import os
from fastapi import FastAPI, HTTPException
from schemas import StudentData
import logging
from datetime import datetime

# %%

#Configuring logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)
logger= logging.getLogger(__name__)

app = FastAPI(title="Student Performance Risk API")

#loading model on startup
MODEL_PATH = os.path.join("src", "models/student_risk_model.joblib")
if not os.path.exists(MODEL_PATH):
    raise RuntimeError(f"Model not found at {MODEL_PATH}")

model = joblib.load(MODEL_PATH)

@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": True}

@app.post("/predict")
def predict(student: StudentData):
    try:
        #1. Converting Pydantic model to DataFrame for the pipeline
        logger.info(f"Prediction requested at {datetime.now()}")
        input_df = pd.DataFrame([student.model_dump()])
    
        #2. Making prediction
        prediction = model.predict(input_df)[0]
        probability = model.predict_proba(input_df)[0]
        
        logger.info(f"Result: {prediction} with prob {probability[1]:.2f}")
    
        return{
            "is_at_risk": int(prediction),
            "risk_probability": round(float(probability[1]), 4),
            "status": "At-Risk" if prediction == 1 else "Safe"
        }
    except Exception as e:
        logger.error(f"Prediction failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")
    
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


