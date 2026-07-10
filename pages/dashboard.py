import streamlit as st

st.set_page_config(
    page_title="Dashboard",
    page_icon="🏠",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.warning("Please login first.")
    st.switch_page("app.py")

user = st.session_state.user

st.title("🏠 Dashboard")

st.success(f"Welcome {user[1]} 👋")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.metric("College", user[4])

with col2:
    st.metric("Branch", user[5])

col3, col4 = st.columns(2)

with col3:
    st.metric("Current Year", user[6])

with col4:
    st.metric("CGPA", user[7])

st.markdown("---")

st.info("Resume Status : Not Uploaded")

st.info("Interview Attempts : 0")

st.info("Average Score : --")

st.markdown("---")

if st.button("Logout"):

    st.session_state.clear()

    st.switch_page("app.py")