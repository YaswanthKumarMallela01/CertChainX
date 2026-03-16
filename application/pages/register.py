import streamlit as st
from db.firebase_app import register
from streamlit_extras.switch_page_button import switch_page
from utils.streamlit_utils import apply_custom_css, render_header, COLLEGE_NAME

st.set_page_config(
    page_title=f"Register | {COLLEGE_NAME}",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)
apply_custom_css()

render_header("Create an Account")
st.markdown("<br>", unsafe_allow_html=True)

col_l, col_center, col_r = st.columns([1, 1.8, 1])
with col_center:
    st.markdown("""
        <div style="
            background: linear-gradient(135deg, rgba(16,185,129,0.12), rgba(5,150,105,0.06));
            border: 1px solid rgba(52,211,153,0.3);
            border-radius: 16px;
            padding: 2.5rem 2.5rem 2rem;
            box-shadow: 0 8px 32px rgba(0,0,0,0.4);
        ">
            <div style="text-align:center; margin-bottom:1.8rem;">
                <div style="font-size:2.8rem;">✨</div>
                <div style="font-size:1.25rem; font-weight:700; color:#34d399; margin-top:0.4rem;">
                    New Verifier Account
                </div>
                <div style="font-size:0.82rem; color:#64748b; margin-top:0.2rem;">
                    Create an account to verify certificates
                </div>
            </div>
    """, unsafe_allow_html=True)

    with st.form("register_form"):
        email = st.text_input("📧  Email Address", placeholder="Enter your email")
        password = st.text_input("🔑  Password", type="password", placeholder="Create a strong password")
        submit = st.form_submit_button("Create Account  →")

    st.markdown("</div>", unsafe_allow_html=True)

    if submit:
        if not email or not password:
            st.error("❌ Please fill in all fields.")
        else:
            result = register(email, password)
            if result == "success":
                st.success("✅ Account created successfully! Redirecting...")
                switch_page("verifier")
            else:
                st.error("❌ Registration failed. This email might already be registered.")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("← Back to Login", key="back_login"):
        switch_page("login")