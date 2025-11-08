from fastapi import *
from pydantic import BaseModel
import joblib
import os
import numpy as np


app = FastAPI(title="Diabetes Prediction API")

model = joblib.load("data/models/diabetes_model.pkl")
scaler = joblib.load("data/models/scaler.pkl")

class DiabetesInput(BaseModel):
    Pregnancies: int
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int

@app.get("/")
def home():
    return {"message": "Welcome to the Diabetes Prediction API"}

@app.post("/predict")
def predict_diabetes(data: DiabetesInput):
    input_data = np.array([[data.Pregnancies, data.Glucose, data.BloodPressure,
                            data.SkinThickness, data.Insulin, data.BMI,
                            data.DiabetesPedigreeFunction, data.Age]])
    
    scaled_input = scaler.transform(input_data)
    prediction = model.predict(scaled_input)
    result = "Diabetic" if prediction[0] == 1 else "Non-Diabetic"
    return {"prediction": result}