import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("best_electricity_model.pkl")

st.title("⚡ Electricity Bill Predictor")

st.markdown("### Enter your household details:")

# Inputs
house_size = st.selectbox("🏠 House Size (m²)", [800, 1200, 1500, 2000])
members = st.number_input("👨‍👩‍👧 Number of family members", min_value=1, max_value=20, value=4)

ac_hours = st.slider("❄️ AC Usage (hours/day)", 0, 12, 4)
ceiling_fans = st.number_input("🌀 Number of Ceiling Fans", min_value=0, max_value=10, value=2)
ceiling_fan_hours = st.slider("Ceiling Fan Hours/Day", 0, 24, 6)

table_fans = st.number_input("🌀 Number of Table Fans", min_value=0, max_value=10, value=1)
table_fan_hours = st.slider("Table Fan Hours/Day", 0, 24, 6)

heater_hours = st.slider("🔥 Heater Usage (hours/day)", 0, 10, 0)
fridges = st.number_input("🧊 Number of Fridges", min_value=0, max_value=5, value=1)
tvs = st.number_input("📺 Number of TVs", min_value=0, max_value=5, value=1)

# --- Convert to kWh ---
daily_kWh = (
    (house_size / 100) * 0.5  # lighting approx
    + members * 0.2
    + ac_hours * 1.2
    + ceiling_fans * ceiling_fan_hours * 0.03
    + table_fans * table_fan_hours * 0.017
    + heater_hours * 1.5
    + fridges * 1.0
    + tvs * 0.15
)

peak_usage = ac_hours  # assume AC is main peak
num_high_usage_days = 10 if daily_kWh > 20 else 3

# Prediction
features = np.array([[daily_kWh, peak_usage, num_high_usage_days]])
pred = model.predict(features)[0]

if st.button("💡 Predict Bill"):
    st.success(f"Estimated Monthly Bill: LKR {pred:,.0f}")
