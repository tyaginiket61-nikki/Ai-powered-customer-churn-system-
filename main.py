from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import numpy as np
import joblib

# ==================================================
# LOAD MODEL + SCALER
# ==================================================

pipeline = joblib.load("churn_pipeline.pkl")
model_columns = joblib.load("model02_columns.pkl")
# ==================================================
# FASTAPI APP
# ==================================================

app = FastAPI(
    title="AI Customer Churn Prediction API"
)

# ==================================================
# INPUT SCHEMA
# ==================================================

class CustomerData(BaseModel):

    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float

# ==================================================
# HOME ROUTE
# ==================================================

@app.get("/")
def home():

    return {
        "message": "Churn Prediction API Running"
    }

# ==================================================
# PREDICTION ROUTE
# ==================================================

@app.post("/predict")
def predict(data: CustomerData):

    # Convert input to DataFrame
    input_dict = data.dict()
    df = pd.DataFrame([input_dict])

    # Binary Encoding
    binary_map = {
        "Yes": 1,
        "No": 0,
        "Male": 1,
        "Female": 0
    }

    binary_cols = [
        "gender",
        "Partner",
        "Dependents",
        "PhoneService",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
        "PaperlessBilling"
    ]

    for col in binary_cols:
        df[col] = df[col].map(binary_map)

    # One-Hot Encoding
    df = pd.get_dummies(df)

    # Match training columns
    df = df.reindex(columns=model_columns, fill_value=0)

    # Prediction using Pipeline
    prediction = pipeline.predict(df)[0]

    probability = pipeline.predict_proba(df)[0][1]

    # Risk Level
    if probability > 0.7:
        risk = "High Risk"
        action = "Offer discount + priority support"

    elif probability > 0.4:
        risk = "Medium Risk"
        action = "Send personalized retention email"

    else:
        risk = "Low Risk"
        action = "Normal engagement"

    return {
        "Prediction": int(prediction),
        "Churn Probability": round(float(probability), 2),
        "Risk Level": risk,
        "Retention Action": action
    }