import streamlit as st
import pandas as pd
import joblib

# Load trained ML model
model = joblib.load("models/food_delivery_time_predictor.pkl")

# Page configuration
st.set_page_config(
    page_title="Food Delivery Time Predictor",
    page_icon="🍔",
    layout="centered"
)

# Website heading
st.title("🍔 Food Delivery Time Predictor")

st.write(
    "Predict how long your food order will take "
    "using Machine Learning!"
)

st.divider()

# Input form
st.subheader("Enter Your Delivery Details")

with st.form("delivery_form"):

    distance = st.number_input(
        "Delivery Distance (km)",
        min_value=0.1,
        max_value=100.0,
        value=5.5
    )

    weather = st.selectbox(
        "Weather",
        ["Clear", "Cloudy", "Rain", "Fog", "Storm"]
    )

    traffic = st.selectbox(
        "Traffic",
        ["Low", "Medium", "High", "Jam"]
    )

    vehicle = st.selectbox(
        "Vehicle Type",
        ["Motorcycle", "Scooter", "Bicycle", "Car"]
    )

    items = st.number_input(
        "Number of Items",
        min_value=1,
        max_value=50,
        value=3
    )

    experience = st.number_input(
        "Courier Experience (Months)",
        min_value=0,
        max_value=300,
        value=12
    )

    prep_time = st.number_input(
        "Estimated Preparation Time (Minutes)",
        min_value=1,
        max_value=180,
        value=15
    )

    order_hour = st.slider(
        "Order Hour",
        min_value=0,
        max_value=23,
        value=14
    )

    days = {
        "Monday": 0,
        "Tuesday": 1,
        "Wednesday": 2,
        "Thursday": 3,
        "Friday": 4,
        "Saturday": 5,
        "Sunday": 6
    }

    order_day = st.selectbox(
        "Order Day",
        list(days.keys())
    )

    submit = st.form_submit_button(
        "Predict Delivery Time 🚀"
    )

# Make prediction
if submit:

    input_data = pd.DataFrame([{
        "distance_km": distance,
        "weather": weather,
        "traffic": traffic,
        "vehicle_type": vehicle,
        "num_items": items,
        "courier_experience_months": experience,
        "estimated_prep_min": prep_time,
        "order_hour": order_hour,
        "order_day": days[order_day]
    }])

    prediction = model.predict(input_data)[0]

    st.success(
        f"Estimated Delivery Time: {prediction:.1f} minutes"
    )

    st.balloons()
