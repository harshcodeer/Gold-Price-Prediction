
import streamlit as st
import joblib
import numpy as np

# Load the trained model
model = joblib.load("gold_price_model.pkl")

# App title
st.set_page_config(page_title="Gold Price Prediction", page_icon="🥇")

st.title("🥇 Gold Price Prediction")

st.write("Enter the values below to predict the gold price.")

# Inputs
SPX = st.number_input("SPX", value=1200.0)
USO = st.number_input("USO", value=35.0)
SLV = st.number_input("SLV", value=15.0)
EUR_USD = st.number_input("EUR/USD", value=1.20)

if st.button("Predict"):

    features = np.array([[SPX, USO, SLV, EUR_USD]])

    prediction = model.predict(features)

    st.success(f"Predicted Gold Price: ${prediction[0]:.2f}")
