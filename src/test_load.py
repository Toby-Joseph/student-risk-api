import joblib
import pandas as pd
import os

def test_model():
    model_path = "src/models/student_risk_model.joblib"
    
    if not os.path.exists(model_path):
        print("Model file not found!")
        return
    
    #Loading the full pipeline
    model = joblib.load(model_path)
    
    #Let's create a dummy student (one row)
    #We take a sample from our processed data to ensure columns match
    sample_df = pd.read_csv("data/processed_students.csv").drop(columns=['is_at_risk']).iloc[0:1]
    
    #Predict
    prediction = model.predict(sample_df)
    probability = model.predict_proba(sample_df)
    
    print(f"Prediction for first student: {'At-Risk' if prediction[0] == 1 else 'Safe'}")
    print(f"Confidence: {probability[0][prediction[0]]:.2%}")
    
if __name__ == "__main__":
    test_model()