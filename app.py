import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title="Customer Churn Predictor", page_icon="📉")
st.title("📉 Customer Churn Prediction")
st.write("Customer details ivvandi, vellipothado ledo chepthanu!")

# Model load
with open('churn_model.pkl', 'rb') as f:
    model = pickle.load(f)

# User inputs
col1, col2 = st.columns(2)
with col1:
    gender = st.selectbox("Gender", ["Male", "Female"])
    SeniorCitizen = st.selectbox("Senior Citizen", [0, 1])
    Partner = st.selectbox("Partner", ["Yes", "No"])
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    MonthlyCharges = st.number_input("Monthly Charges", 20.0, 120.0, 70.0)
    TotalCharges = st.number_input("Total Charges", 20.0, 9000.0, 1000.0)

with col2:
    Contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    PaymentMethod = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
    InternetService = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    OnlineSecurity = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
    TechSupport = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
    PhoneService = st.selectbox("Phone Service", ["Yes", "No"])

if st.button("Predict Churn"):
    data = pd.DataFrame([{
        'gender': gender, 'SeniorCitizen': SeniorCitizen, 'Partner': Partner,
        'Dependents': 'No', 'tenure': tenure, 'PhoneService': PhoneService,
        'MultipleLines': 'No', 'InternetService': InternetService,
        'OnlineSecurity': OnlineSecurity, 'OnlineBackup': 'No',
        'DeviceProtection': 'No', 'TechSupport': TechSupport,
        'StreamingTV': 'No', 'StreamingMovies': 'No',
        'Contract': Contract, 'PaperlessBilling': 'Yes',
        'PaymentMethod': PaymentMethod, 'MonthlyCharges': MonthlyCharges,
        'TotalCharges': TotalCharges
    }])
    pred = model.predict(data)[0]
    prob = model.predict_proba(data)[0][1]*100
    if pred == 1:
        st.error(f"⚠️ Customer Churn Avvachu! Probability: {prob:.1f}%")
    else:
        st.success(f"✅ Customer Stay Avthadu! Churn Probability: {prob:.1f}%")
