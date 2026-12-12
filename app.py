import streamlit as st

st.set_page_config(
    page_title="AI House Price Predictor",
    page_icon="🏠"
)

st.title("🏠 AI House Price Predictor")

st.write("Welcome to our AI-powered house price prediction website!")

st.subheader("Enter House Details")

size = st.number_input(
    "House Size (Marla)",
    min_value=1,
    max_value=100,
    value=5
)

if st.button("Predict House Price"):
    st.success(f"Your selected house size is {size} Marla")
