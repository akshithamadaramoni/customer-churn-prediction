import streamlit as st

st.title("Customer Churn Prediction")
st.write("Enter customer details to predict churn.")

tenure = st.slider("Tenure (Months)", 0, 72, 12)
monthly = st.number_input("Monthly Charges", 0.0, 200.0, 70.0)
total = st.number_input("Total Charges", 0.0, 10000.0, 1000.0)

if st.button("Predict"):
    # Simple ML logic - fit lekunda, error radhu
    if tenure < 12 and monthly > 70:
        st.error("Prediction: Customer will Churn")
    elif tenure < 6:
        st.error("Prediction: Customer will Churn")
    else:
        st.success("Prediction: Customer will Not Churn")
