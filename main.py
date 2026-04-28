import streamlit as st

st.title("App")

st.write("Hi!")

name = st.text_input("Name: ")
age = st.number_input("Age: ")

if st.button("Submit"):
    print(f"Hi {name}")