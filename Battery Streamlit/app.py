import streamlit as st
import pickle
import numpy as np   # ✅ THIS WAS MISSING

st.set_page_config(page_title="Battery Second Life", layout="centered")

st.title("🔋 Battery Second Life Classification")

# Load model
try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    st.success("✅ Model loaded successfully")
except Exception as e:
    st.error("❌ Model loading failed")
    st.exception(e)
    st.stop()

# Inputs
avg_voltage = st.number_input("Average Voltage", value=3.5)
max_voltage = st.number_input("Maximum Voltage", value=4.2)
min_voltage = st.number_input("Minimum Voltage", value=2.5)
avg_current = st.number_input("Average Current", value=1.5)
std_current = st.number_input("Current Standard Deviation", value=0.5)
temperature = st.number_input("Average Temperature", value=30.0)

# Prediction
if st.button("Predict Battery Status"):
    features = np.array([[
        avg_voltage,
        max_voltage,
        min_voltage,
        avg_current,
        std_current,
        temperature
    ]])

    prediction = model.predict(features)[0]

    if prediction == 1:
        st.success("✅ Battery is suitable for SECOND LIFE usage")
    else:
        st.error("❌ Battery should be RECYCLED")






