
import streamlit as st
import joblib

st.set_page_config(
    page_title="AI House Price Predictor",
    page_icon="🏠"
)

@st.cache_resource
def load_model():
    return joblib.load("house_price_model.pkl")

model = load_model()

st.title("🏠 AI House Price Predictor")
st.write("Predict house prices using Machine Learning.")

st.divider()

st.subheader("Enter Property Details")

size = st.number_input(
    "House Size (Marla)",
    min_value=1,
    max_value=100,
    value=5
)

if st.button("Predict House Price"):
    prediction = model.predict([[size]])
    price = prediction[0]

    st.success("AI Prediction Successful!")
    st.metric(
        "Estimated House Price",
        f"Rs. {price:.2f} Lakh"
    )

st.caption("AI House Price Predictor | Version 2.0")
