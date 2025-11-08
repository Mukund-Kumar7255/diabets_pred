import streamlit as st
import requests

# FastAPI endpoint
API_URL = "http://127.0.0.1:8000/predict"

# Page title
st.set_page_config(page_title="Diabetes Prediction App", layout="centered")
st.title("🩺 Diabetes Prediction System")
st.write("Enter patient details below to predict the likelihood of diabetes.")

# Input fields
pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=1)
glucose = st.number_input("Glucose Level", min_value=0, max_value=300, value=120)
blood_pressure = st.number_input("Blood Pressure", min_value=0, max_value=200, value=70)
skin_thickness = st.number_input("Skin Thickness", min_value=0, max_value=100, value=20)
insulin = st.number_input("Insulin Level", min_value=0, max_value=900, value=80)
bmi = st.number_input("BMI", min_value=0.0, max_value=70.0, value=25.3)
dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.45)
age = st.number_input("Age", min_value=1, max_value=120, value=35)

# Predict button
if st.button("🔍 Predict"):
    input_data = {
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "BloodPressure": blood_pressure,
        "SkinThickness": skin_thickness,
        "Insulin": insulin,
        "BMI": bmi,
        "DiabetesPedigreeFunction": dpf,
        "Age": age
    }

    # Send POST request to FastAPI
    try:
        response = requests.post(API_URL, json=input_data)
        if response.status_code == 200:
            result = response.json()["prediction"]
            if result == "Diabetic":
                st.error("⚠️ The patient is likely Diabetic.")
            else:
                st.success("✅ The patient is likely Non-Diabetic.")
        else:
            st.warning("API Error: Unable to fetch prediction.")
    except Exception as e:
        st.warning(f"Connection error: {e}")
