import streamlit as st
import joblib
import pandas as pd

st.set_page_config(
    page_title="Fraud Detection",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Fraud Detection System")

# Load model
model = joblib.load("model_fraud.joblib")

st.success("✅ Model loaded successfully")

st.header("Transaction Details")

col1, col2 = st.columns(2)

with col1:

    transaction_amount = st.number_input(
        "Transaction Amount",
        min_value=0.0
    )

    transaction_type = st.selectbox(
        "Transaction Type",
        ["Transfer", "Withdrawal", "Deposit", "Payment"]
    )

    account_balance = st.number_input(
        "Account Balance",
        min_value=0.0
    )

    channel = st.selectbox(
        "Channel",
        ["ATM", "Mobile", "POS", "Online"]
    )

    device_type = st.selectbox(
        "Device Type",
        ["Android", "iPhone", "Desktop"]
    )

    location = st.text_input("Location")

with col2:

    merchant_category = st.selectbox(
        "Merchant Category",
        ["Retail", "Fuel", "Food", "Electronics"]
    )

    customer_segment = st.selectbox(
        "Customer Segment",
        ["Low", "Medium", "High"]
    )

    customer_txn_count = st.number_input(
        "Customer Transaction Count",
        min_value=0
    )

    customer_avg_amount = st.number_input(
        "Customer Average Amount",
        min_value=0.0
    )

    amount_difference_from_avg = st.number_input(
        "Amount Difference From Average"
    )

    amount_ratio = st.number_input(
        "Amount Ratio"
    )

    previous_transaction_amount = st.number_input(
        "Previous Transaction Amount",
        min_value=0.0
    )

    time_since_previous_transaction = st.number_input(
        "Time Since Previous Transaction",
        min_value=0.0
    )

# ===========================================
# Prediction Button
# ===========================================

if st.button("Predict Fraud"):

    input_data = pd.DataFrame({

        "transaction_amount": [transaction_amount],
        "transaction_type": [transaction_type],
        "account_balance": [account_balance],
        "channel": [channel],
        "device_type": [device_type],
        "location": [location],
        "merchant_category": [merchant_category],
        "customer_segment": [customer_segment],
        "customer_txn_count": [customer_txn_count],
        "customer_avg_amount": [customer_avg_amount],
        "amount_difference_from_avg": [amount_difference_from_avg],
        "amount_ratio": [amount_ratio],
        "previous_transaction_amount": [previous_transaction_amount],
        "time_since_previous_transaction": [time_since_previous_transaction]

    })

    prediction = model.predict(input_data)

    if prediction[0] == 1:

        st.error("🚨 Fraudulent Transaction")

    else:

        st.success("✅ Legitimate Transaction")