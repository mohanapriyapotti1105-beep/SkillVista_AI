import streamlit as st
from modules.auth import register_user

st.set_page_config(
    page_title="Register",
    page_icon="📝",
    layout="centered"
)

st.title("📝 Create Your Account")

st.write("Join SkillVista AI")

with st.form("register_form"):

    fullname = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    college = st.text_input("College")
    branch = st.text_input("Branch")

    current_year = st.selectbox(
        "Current Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    cgpa = st.number_input(
        "CGPA",
        min_value=0.0,
        max_value=10.0,
        step=0.01
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password"
    )

    submitted = st.form_submit_button("Register")

if submitted:

    if password != confirm_password:
        st.error("Passwords do not match.")

    elif fullname == "" or email == "":
        st.error("Please fill all required fields.")

    else:

        success = register_user(
            fullname,
            email,
            phone,
            college,
            branch,
            current_year,
            cgpa,
            password
        )

        if success:
            st.success("Registration Successful!")
            st.info("Go to Login page.")

        else:
            st.error("Email already exists.")