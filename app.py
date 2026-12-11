import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier

st.title("Customer Churn Prediction")
st.write("Enter customer details to predict churn.")

def train_model():
    df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")
    df = df.drop(columns=['customerID'])
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.fillna(0)
    df = pd.get_dummies(df, drop_first=True)
    df = df.replace([np.inf, -np.inf], 0).fillna(0)
    df = df.astype(float)
    y = df['Churn_Yes'].astype(int)
    X = df.drop(columns=['Churn_Yes'])
    X = X.replace([np.inf, -np.inf], 0).fillna(0).astype(float)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model, list(X.columns)

model, cols = train_model()

tenure = st.slider("Tenure (Months)", 0, 72, 12)
monthly = st.number_input("Monthly Charges", 0.0, 200.0, 70.0)
total = st.number_input("Total Charges", 0.0, 10000.0, 1000.0)

if st.button("Predict"):
    data = pd.DataFrame([np.zeros(len(cols))], columns=cols)
    if 'tenure' in data.columns:
        data['tenure'] = tenure
    if 'MonthlyCharges' in data.columns:
        data['MonthlyCharges'] = monthly
    if 'TotalCharges' in data.columns:
        data['TotalCharges'] = total
    data = data.fillna(0).astype(float)
    pred = model.predict(data)[0]
    if pred == 1:
        st.error("Prediction: Customer will Churn")
    else:
        st.success("Prediction: Customer will Not Churn")
