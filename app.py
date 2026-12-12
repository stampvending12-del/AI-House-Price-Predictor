
import streamlit as st

st.set_page_config(
    page_title="AI House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 AI House Price Predictor")

st.write(
    "Estimate your house price using Machine Learning."
)

st.divider()

st.subheader("Enter Property Details")

size = st.number_input(
    "House Size (Marla)",
    min_value=1,
    max_value=100,
    value=5
)

location = st.selectbox(
    "Select City",
    ["Islamabad", "Rawalpindi", "Lahore", "Karachi"]
)

if st.button("Predict House Price"):
    st.info(f"House Size: {size} Marla")
    st.info(f"Location: {location}")
    st.success("Your property details have been received!")

st.caption("AI House Price Predictor | Version 1.0")
