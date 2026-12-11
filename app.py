import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

st.title("📉 Customer Churn Prediction")
st.write("Customer details ivvandi, vellipothado ledo chepthanu!")

@st.cache_resource
def train_model():
    df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df = df.dropna()
    df = df.drop(columns=['customerID'])
    le = LabelEncoder()
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = le.fit_transform(df[col].astype(str))
    X = df.drop('Churn', axis=1)
    y = df['Churn']
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model, list(X.columns)

model, cols = train_model()

tenure = st.slider("Tenure (Months)", 0, 72, 12)
monthly = st.number_input("Monthly Charges", 0.0, 200.0, 70.0)
total = st.number_input("Total Charges", 0.0, 10000.0, 1000.0)
contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
gender = st.selectbox("Gender", ["Female", "Male"])

if st.button("Predict"):
    # Simple mapping - model expects encoded values, using average for others
    input_data = pd.DataFrame([np.zeros(len(cols))], columns=cols)
    # Fill known cols if present
    for c in cols:
        if 'tenure' in c.lower():
            input_data[c] = tenure
        if 'MonthlyCharges' in c:
            input_data[c] = monthly
        if 'TotalCharges' in c:
            input_data[c] = total
    pred = model.predict(input_data)[0]
    if pred == 1:
        st.error("⚠️ Ee customer vellipoye chance ekkuva! (Churn)")
    else:
        st.success("✅ Ee customer undipoye chance ekkuva! (No Churn)")ility: {prob:.1f}%")
    else:
        st.success(f"✅ Customer Stay Avthadu! Churn Probability: {prob:.1f}%")
