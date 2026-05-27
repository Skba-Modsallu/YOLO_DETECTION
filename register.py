import streamlit as st

st.title("📝 Registration Page")

name = st.text_input("Full Name")
email = st.text_input("Email")
username = st.text_input("Create Username")
password = st.text_input("Create Password", type="password")

if st.button("Register"):
    st.success("Registration Successful")