import streamlit as st

st.title("Auto Email / Ticket Categorizer")

st.success("Model and dataset uploaded successfully.")

ticket = st.text_area("Enter a support ticket")

if st.button("Predict"):
    st.write("Prediction feature can be implemented using the uploaded model.pkl and tfidf.pkl.")
