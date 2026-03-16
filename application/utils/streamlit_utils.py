import streamlit as st
import base64
import requests
import os

COLLEGE_NAME = "Andhra Loyola Institute of Engineering and Technology"

def apply_custom_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ─── Global Reset & Font ─── */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* ─── App Background ─── */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #1a1a4e 50%, #0d1b3e 100%);
        min-height: 100vh;
    }

    /* ─── Main content area ─── */
    .main .block-container {
        padding-top: 2rem !important;
        padding-bottom: 2rem !important;
        max-width: 900px;
    }

    /* ─── All text → white ─── */
    h1, h2, h3, h4, h5, h6, p, label, .stMarkdown, div[class*="stText"] {
        color: #e2e8f0 !important;
    }

    /* ─── Page Title ─── */
    h1 {
        font-size: 2.2rem !important;
        font-weight: 800 !important;
        background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0.3rem !important;
    }

    h2 {
        font-size: 1.3rem !important;
        font-weight: 600 !important;
        color: #94a3b8 !important;
        text-align: center;
        margin-bottom: 2rem !important;
    }

    h3 {
        font-size: 1.1rem !important;
        color: #a78bfa !important;
        font-weight: 600 !important;
    }

    /* ─── Card / Form Container ─── */
    .stForm {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(167, 139, 250, 0.3);
        border-radius: 16px;
        padding: 2rem !important;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
    }

    /* ─── Input fields ─── */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > div {
        background: rgba(255, 255, 255, 0.08) !important;
        border: 1px solid rgba(167, 139, 250, 0.4) !important;
        border-radius: 10px !important;
        color: #e2e8f0 !important;
        font-size: 0.95rem !important;
        padding: 0.6rem 1rem !important;
        transition: border-color 0.3s;
    }

    .stTextInput > div > div > input:focus {
        border-color: #a78bfa !important;
        box-shadow: 0 0 0 3px rgba(167, 139, 250, 0.2) !important;
    }

    .stTextInput > label, .stSelectbox > label {
        color: #94a3b8 !important;
        font-size: 0.85rem !important;
        font-weight: 500 !important;
        margin-bottom: 0.3rem !important;
    }

    /* ─── Buttons ─── */
    .stButton > button {
        background: linear-gradient(135deg, #7c3aed 0%, #4f46e5 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.65rem 2rem !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        letter-spacing: 0.3px !important;
        transition: all 0.3s ease !important;
        width: 100%;
        box-shadow: 0 4px 15px rgba(124, 58, 237, 0.4) !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(124, 58, 237, 0.6) !important;
        background: linear-gradient(135deg, #8b5cf6 0%, #6366f1 100%) !important;
    }

    /* Form submit button */
    .stFormSubmitButton > button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.65rem 2rem !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        width: 100%;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.4) !important;
        transition: all 0.3s ease !important;
    }

    .stFormSubmitButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(16, 185, 129, 0.6) !important;
    }

    /* ─── Selectbox dropdown ─── */
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.08) !important;
        border: 1px solid rgba(167, 139, 250, 0.4) !important;
        border-radius: 10px !important;
        color: #e2e8f0 !important;
    }

    /* ─── Success / Error / Info ─── */
    .stSuccess {
        background: rgba(16, 185, 129, 0.15) !important;
        border: 1px solid rgba(16, 185, 129, 0.4) !important;
        border-radius: 10px !important;
        color: #6ee7b7 !important;
    }

    .stError {
        background: rgba(239, 68, 68, 0.15) !important;
        border: 1px solid rgba(239, 68, 68, 0.4) !important;
        border-radius: 10px !important;
        color: #fca5a5 !important;
    }

    .stInfo {
        background: rgba(96, 165, 250, 0.15) !important;
        border: 1px solid rgba(96, 165, 250, 0.4) !important;
        border-radius: 10px !important;
        color: #93c5fd !important;
    }

    .stWarning {
        background: rgba(251, 191, 36, 0.15) !important;
        border: 1px solid rgba(251, 191, 36, 0.4) !important;
        border-radius: 10px !important;
        color: #fde68a !important;
    }

    /* ─── File uploader ─── */
    .stFileUploader {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 2px dashed rgba(167, 139, 250, 0.4) !important;
        border-radius: 12px !important;
        padding: 1rem !important;
    }

    /* ─── Hide defaults ─── */
    #MainMenu, footer, header { visibility: hidden; }
    div[data-testid="stSidebarNav"] { visibility: hidden; }

    /* ─── Divider ─── */
    hr {
        border-color: rgba(167, 139, 250, 0.2) !important;
        margin: 1.5rem 0 !important;
    }

    /* ─── Columns gap ─── */
    [data-testid="column"] {
        padding: 0.5rem !important;
    }

    /* ─── Image container ─── */
    .stImage {
        border-radius: 12px;
        overflow: hidden;
    }

    </style>
    """, unsafe_allow_html=True)


def render_header(subtitle: str = ""):
    st.markdown(f"""
        <div style="text-align:center; padding: 1.2rem 0 0.5rem 0;">
            <div style="font-size:0.85rem; letter-spacing:2px; text-transform:uppercase;
                        color:#a78bfa; font-weight:600; margin-bottom:0.4rem;">
                🎓 {COLLEGE_NAME}
            </div>
            <h1 style="font-size:2rem; font-weight:800; margin:0;
                       background: linear-gradient(90deg,#a78bfa,#60a5fa,#34d399);
                       -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
                Certificate Validation System
            </h1>
            {"<p style='color:#94a3b8; margin-top:0.3rem; font-size:0.95rem;'>"+subtitle+"</p>" if subtitle else ""}
            <div style="height:3px; width:80px; margin:0.8rem auto 0;
                        background:linear-gradient(90deg,#7c3aed,#4f46e5); border-radius:2px;"></div>
        </div>
    """, unsafe_allow_html=True)


def card(content_fn, title: str = ""):
    if title:
        st.markdown(f"""
            <div style="background:rgba(167,139,250,0.1); border-left:3px solid #7c3aed;
                        padding:0.5rem 1rem; border-radius:0 8px 8px 0; margin-bottom:1rem;">
                <span style="color:#a78bfa; font-weight:600; font-size:1rem;">{title}</span>
            </div>
        """, unsafe_allow_html=True)
    with st.container():
        content_fn()


def displayPDF(file):
    with open(file, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
    pdf_display = f'''
        <div style="border-radius:12px; overflow:hidden; border:1px solid rgba(167,139,250,0.3);
                    box-shadow:0 8px 32px rgba(0,0,0,0.4); margin:1rem 0;">
            <iframe src="data:application/pdf;base64,{base64_pdf}"
                    width="100%" height="900" type="application/pdf"
                    style="border:none; display:block;">
            </iframe>
        </div>
    '''
    st.markdown(pdf_display, unsafe_allow_html=True)


def view_certificate(certificate_id):
    from connection import contract
    if contract is None:
        st.error("⚠️ Blockchain not connected. Please run 'ganache-cli' and 'truffle migrate' first.")
        return
    result = contract.functions.getCertificate(certificate_id).call()
    ipfs_hash = result[4]
    pinata_gateway_base_url = 'https://gateway.pinata.cloud/ipfs'
    content_url = f"{pinata_gateway_base_url}/{ipfs_hash}"
    response = requests.get(content_url)
    with open("temp.pdf", 'wb') as pdf_file:
        pdf_file.write(response.content)
    displayPDF("temp.pdf")
    os.remove("temp.pdf")


# Legacy helpers — kept for compatibility
def hide_icons():
    pass  # Handled by apply_custom_css()

def hide_sidebar():
    pass  # Handled by apply_custom_css()

def remove_whitespaces():
    pass  # Handled by apply_custom_css()
