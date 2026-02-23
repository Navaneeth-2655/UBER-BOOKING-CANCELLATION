import streamlit as st
import pandas as pd
import pickle

# Load trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.set_page_config(page_title="Uber Booking Prediction")
st.title("🚕 Uber Booking Status Prediction")

vehicle = st.selectbox("Vehicle Type",
                       ["Bike", "Mini", "Prime Sedan", "Prime SUV", "eBike"])

pickup = st.text_input("Pickup Location")
drop = st.text_input("Drop Location")

payment = st.selectbox("Payment Method",
                       ["Cash", "UPI", "Credit Card", "Debit Card"])

distance = st.number_input("Ride Distance (km)", min_value=0.0)
value = st.number_input("Booking Value", min_value=0.0)

vehicle_map = {"Bike":0, "Mini":1, "Prime Sedan":2, "Prime SUV":3, "eBike":4}
payment_map = {"Cash":0, "UPI":1, "Credit Card":2, "Debit Card":3}

if st.button("Predict"):
    input_df = pd.DataFrame([[
        vehicle_map[vehicle],
        hash(pickup) % 1000,
        hash(drop) % 1000,
        payment_map[payment],
        distance,
        value
    ]])

    pred = model.predict(input_df)[0]

    status = {
        0: "Cancelled by Customer",
        1: "Cancelled by Driver",
        2: "Booking Successful"
    }

    st.success(f"Prediction: {status[pred]}")