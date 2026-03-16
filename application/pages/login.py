import streamlit as st
from db.firebase_app import login
from dotenv import load_dotenv
import os
from streamlit_extras.switch_page_button import switch_page
from utils.streamlit_utils import apply_custom_css, render_header, COLLEGE_NAME

st.set_page_config(
    page_title=f"Login | {COLLEGE_NAME}",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)
apply_custom_css()
load_dotenv()

render_header("Secure Login")

st.markdown("<br>", unsafe_allow_html=True)

# Center narrow form
col_l, col_center, col_r = st.columns([1, 1.8, 1])
with col_center:
    profile = st.session_state.get("profile", "Verifier")
    icon = "🏛️" if profile == "Institute" else "🔍"
    role_color = "#a78bfa" if profile == "Institute" else "#34d399"

    st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, rgba(124,58,237,0.12), rgba(79,70,229,0.06));
            border: 1px solid rgba(167,139,250,0.3);
            border-radius: 16px;
            padding: 2.5rem 2.5rem 2rem;
            box-shadow: 0 8px 32px rgba(0,0,0,0.4);
            margin-bottom: 1rem;
        ">
            <div style="text-align:center; margin-bottom:1.8rem;">
                <div style="font-size:2.8rem;">{icon}</div>
                <div style="font-size:1.25rem; font-weight:700; color:{role_color}; margin-top:0.4rem;">
                    {profile} Login
                </div>
                <div style="font-size:0.82rem; color:#64748b; margin-top:0.2rem;">
                    Enter your credentials to access the system
                </div>
            </div>
    """, unsafe_allow_html=True)

    with st.form("login_form"):
        email = st.text_input("📧  Email Address", placeholder="Enter your email")
        password = st.text_input("🔑  Password", type="password", placeholder="Enter your password")
        submit = st.form_submit_button("Login  →")

    st.markdown("</div>", unsafe_allow_html=True)

    if submit:
        if profile == "Institute":
            valid_email = os.getenv("institute_email")
            valid_pass = os.getenv("institute_password")
            if email == valid_email and password == valid_pass:
                switch_page("institute")
            else:
                st.error("❌ Invalid credentials. Please check your email and password.")
        else:
            result = login(email, password)
            if result == "success":
                st.success("✅ Login successful! Redirecting...")
                switch_page("verifier")
            else:
                st.error("❌ Invalid credentials. Please check your email and password.")

    if profile != "Institute":
        st.markdown("<div style='text-align:center; margin-top:0.8rem;'>", unsafe_allow_html=True)
        if st.button("✨  New user? Register here", key="go_register"):
            switch_page("register")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("← Back to Home", key="back_home"):
        switch_page("app")