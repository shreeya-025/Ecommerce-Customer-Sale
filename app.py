# ================================
#  Ecommerce Sales Prediction App
#  Uses saved model (.pkl file)
# ================================

import streamlit as st
import pandas as pd
import joblib

# --- Page Setup ---
st.set_page_config(page_title="Sales Predictor", page_icon="🛍️")

st.title("🛍️ Ecommerce Yearly Sales Predictor")
st.markdown("Enter customer details to predict how much they will spend yearly.")

# --- Load the Saved Model ---
# joblib.load() reads the .pkl file we saved in the notebook
model = joblib.load("linear_regression_model.pkl")

st.divider()

# --- Input Fields ---
avg_session = st.number_input("📱 Avg. Session Length (minutes)", min_value=0.0, max_value=60.0, value=33.0, step=0.1)
time_on_app = st.number_input("📲 Time on App (minutes)",         min_value=0.0, max_value=30.0, value=12.0, step=0.1)
time_on_web = st.number_input("💻 Time on Website (minutes)",     min_value=0.0, max_value=60.0, value=37.0, step=0.1)
membership  = st.number_input("🏅 Length of Membership (years)",  min_value=0.0, max_value=10.0, value=4.0,  step=0.1)

st.divider()

# --- Predict Button ---
if st.button("🚀 Predict Yearly Spending", use_container_width=True):

    # Put inputs into a DataFrame (same format the model was trained on)
    user_input = pd.DataFrame({
        "Avg. Session Length":  [avg_session],
        "Time on App":          [time_on_app],
        "Time on Website":      [time_on_web],
        "Length of Membership": [membership]
    })

    # Make prediction
    result = model.predict(user_input)[0]

    st.success(f"💰 Predicted Yearly Amount Spent: **${result:,.2f}**")
    st.balloons()
