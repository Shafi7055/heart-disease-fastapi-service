import os
from fastapi import FastAPI
import joblib
import pandas as pd
from app.schemas import HeartDiseaseInput

app = FastAPI(
    title="Heart Disease Prediction API",
    description="FastAPI backend serving machine learning predictions.",
    version="1.0.0"
)

# Load the saved model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "../model/heart_model.joblib")
model = joblib.load(MODEL_PATH)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Heart Disease Prediction API!",
        "api_docs": "/docs",
        "health_check": "/health"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/info")
def get_info():
    return {
        "model_type": "RandomForestClassifier",
        "features": [
            'age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg',
            'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'
        ]
    }

@app.post("/predict")
def predict(input_data: HeartDiseaseInput):
    # Convert Pydantic model to dict, then dataframe to match features
    data_dict = input_data.model_dump()
    input_df = pd.DataFrame([data_dict])

    # Predict
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    return {
        "heart_disease": bool(prediction),
        "probability": float(probability)
    }
