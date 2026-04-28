import streamlit as st

st.title("App")

st.write("Sup")

name = st.text_input("Enter your name: ")

age = st.number_input("Enter your age")

if st.button("Submit"):
    print(f"Hello, {name}!")