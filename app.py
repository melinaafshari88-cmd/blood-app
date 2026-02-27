import streamlit as st

USERNAME = "admin"
PASSWORD = "1234"

if "login" not in st.session_state:
    st.session_state.login = False

if not st.session_state.login:
    st.title("Login")

    user = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if user == USERNAME and password == PASSWORD:
            st.session_state.login = True
            st.rerun()
        else:
            st.error("Wrong username or password")

else:
    st.title("Blood Test Analyzer")

    if st.button("Logout"):
        st.session_state.login = False
        st.rerun()

    hb = st.number_input("Hb", value=14.0)
    wbc = st.number_input("WBC", value=7000)
    platelet = st.number_input("Platelet", value=250000)

    if st.button("Analyze"):
        st.success("Results processed successfully!")
