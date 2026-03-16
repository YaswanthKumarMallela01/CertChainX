import streamlit as st
from PIL import Image
from utils.streamlit_utils import apply_custom_css, render_header, COLLEGE_NAME
from streamlit_extras.switch_page_button import switch_page

st.set_page_config(
    page_title=f"Certificate Validation | {COLLEGE_NAME}",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)
apply_custom_css()
render_header("Secure • Verifiable • Blockchain-Powered")

st.markdown("<br>", unsafe_allow_html=True)

# Role selection cards
st.markdown("""
    <div style="text-align:center; margin-bottom:1.5rem;">
        <span style="color:#94a3b8; font-size:1rem;">Select your role to continue</span>
    </div>
""", unsafe_allow_html=True)

col1, spacer, col2 = st.columns([1, 0.15, 1])

with col1:
    st.markdown("""
        <div style="
            background: linear-gradient(135deg, rgba(124,58,237,0.2), rgba(79,70,229,0.1));
            border: 1px solid rgba(124,58,237,0.5);
            border-radius: 16px;
            padding: 2rem;
            text-align: center;
            margin-bottom: 1rem;
            box-shadow: 0 4px 20px rgba(124,58,237,0.2);
        ">
            <div style="font-size:3.5rem; margin-bottom:0.8rem;">🏛️</div>
            <div style="font-size:1.3rem; font-weight:700; color:#a78bfa; margin-bottom:0.5rem;">Institute</div>
            <div style="font-size:0.88rem; color:#94a3b8; line-height:1.5;">
                Generate & issue blockchain-verified certificates for students
            </div>
        </div>
    """, unsafe_allow_html=True)
    if st.button("Login as Institute", key="btn_institute"):
        st.session_state.profile = "Institute"
        switch_page('login')

with col2:
    st.markdown("""
        <div style="
            background: linear-gradient(135deg, rgba(16,185,129,0.2), rgba(5,150,105,0.1));
            border: 1px solid rgba(16,185,129,0.5);
            border-radius: 16px;
            padding: 2rem;
            text-align: center;
            margin-bottom: 1rem;
            box-shadow: 0 4px 20px rgba(16,185,129,0.2);
        ">
            <div style="font-size:3.5rem; margin-bottom:0.8rem;">🔍</div>
            <div style="font-size:1.3rem; font-weight:700; color:#34d399; margin-bottom:0.5rem;">Verifier</div>
            <div style="font-size:0.88rem; color:#94a3b8; line-height:1.5;">
                Verify the authenticity of certificates on the blockchain
            </div>
        </div>
    """, unsafe_allow_html=True)
    if st.button("Login as Verifier", key="btn_verifier"):
        st.session_state.profile = "Verifier"
        switch_page('login')

st.markdown("<br>", unsafe_allow_html=True)

# Feature info strip
st.markdown("""
    <div style="
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        display: flex;
        justify-content: space-around;
        text-align: center;
    ">
        <div style="flex:1;">
            <div style="font-size:1.5rem;">⛓️</div>
            <div style="font-size:0.8rem; color:#a78bfa; font-weight:600; margin-top:0.3rem;">Blockchain Secured</div>
        </div>
        <div style="flex:1; border-left:1px solid rgba(255,255,255,0.1);">
            <div style="font-size:1.5rem;">📄</div>
            <div style="font-size:0.8rem; color:#60a5fa; font-weight:600; margin-top:0.3rem;">IPFS Storage</div>
        </div>
        <div style="flex:1; border-left:1px solid rgba(255,255,255,0.1);">
            <div style="font-size:1.5rem;">🔒</div>
            <div style="font-size:0.8rem; color:#34d399; font-weight:600; margin-top:0.3rem;">Tamper-Proof</div>
        </div>
        <div style="flex:1; border-left:1px solid rgba(255,255,255,0.1);">
            <div style="font-size:1.5rem;">⚡</div>
            <div style="font-size:0.8rem; color:#fbbf24; font-weight:600; margin-top:0.3rem;">Instant Verify</div>
        </div>
    </div>
""", unsafe_allow_html=True)
