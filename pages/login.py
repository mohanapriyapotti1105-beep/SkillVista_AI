import streamlit as st
from modules.auth import login_user

st.set_page_config(
    page_title="Login",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 Login")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Login", use_container_width=True):

    user = login_user(email, password)

    if user:

        st.session_state.logged_in = True
        st.session_state.user = user

        st.success("Login Successful!")

        st.switch_page("pages/dashboard.py")

    else:

        st.error("Invalid Email or Password")