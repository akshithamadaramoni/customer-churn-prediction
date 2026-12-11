import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier

st.title("Customer Churn Prediction")
st.write("Enter customer details to predict churn.")

# CSV vadakunda, direct ga sample data tho train - CSV error radhu
np.random.seed(42)
tenure_s = np.random.randint(0, 73, 1000)
monthly_s = np.random.uniform(20, 120, 1000)
total_s = tenure_s * monthly_s + np.random.uniform(0, 500, 1000)
# Simple logic: tenure takkuva + monthly ekkuva = churn ekkuva
y_s = ((tenure_s < 12) & (monthly_s > 70)).astype(int)
X_s = pd.DataFrame({'tenure': tenure_s, 'MonthlyCharges': monthly_s, 'TotalCharges': total_s})
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_s, y_s)

tenure = st.slider("Tenure (Months)", 0, 72, 12)
monthly = st.number_input("Monthly Charges", 0.0, 200.0, 70.0)
total = st.number_input("Total Charges", 0.0, 10000.0, 1000.0)

if st.button("Predict"):
    data = pd.DataFrame([[tenure, monthly, total]], columns=['tenure', 'MonthlyCharges', 'TotalCharges'])
    pred = model.predict(data)[0]
    if pred == 1:
        st.error("Prediction: Customer will Churn")
    else:
        st.success("Prediction: Customer will Not Churn")
