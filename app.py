import streamlit as st
from modules.database import create_tables

# Create database tables
create_tables()

# Page configuration
st.set_page_config(
    page_title="SkillVista AI",
    page_icon="🎯",
    layout="wide"
)

# Initialize session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Welcome Screen
st.title("🎯 SkillVista AI")

st.subheader("AI-Powered Interview Assessment & Candidate Evaluation Platform")

st.markdown("---")

st.markdown("""
### Practice Smarter.
### Interview Better.
### Get Hired Faster.
""")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    if st.button("🔐 Login", use_container_width=True):
        st.switch_page("pages/login.py")

with col2:
    if st.button("📝 Register", use_container_width=True):
        st.switch_page("pages/register.py")

st.markdown("---")

st.caption("Developed by Mohana Priya ❤️")