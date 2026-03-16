import streamlit as st
import requests
import json
import os
from dotenv import load_dotenv
import hashlib
from utils.cert_utils import generate_certificate
from utils.streamlit_utils import view_certificate, apply_custom_css, render_header, COLLEGE_NAME
from connection import contract, w3

st.set_page_config(
    page_title=f"Institute | {COLLEGE_NAME}",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed"
)
apply_custom_css()
load_dotenv()

render_header("Institute Portal")

api_key = os.getenv("PINATA_API_KEY")
api_secret = os.getenv("PINATA_API_SECRET")


def upload_to_pinata(file_path, api_key, api_secret):
    pinata_api_url = "https://api.pinata.cloud/pinning/pinFileToIPFS"
    headers = {
        "pinata_api_key": api_key,
        "pinata_secret_api_key": api_secret,
    }
    with open(file_path, "rb") as file:
        files = {"file": (file.name, file)}
        response = requests.post(pinata_api_url, headers=headers, files=files)
        result = json.loads(response.text)
        if "IpfsHash" in result:
            return result["IpfsHash"]
        else:
            st.error(f"Pinata error: {result.get('error', {}).get('details', 'Unknown error')}")
            return None


st.markdown("<br>", unsafe_allow_html=True)

# Tab-style selector
tab_generate, tab_view = st.tabs(["📜 Generate Certificate", "🔎 View Certificate"])

# ─── GENERATE TAB ────────────────────────────────────────
with tab_generate:
    st.markdown("""
        <div style="color:#94a3b8; font-size:0.9rem; margin-bottom:1.2rem;">
            Fill in the details below to generate a blockchain-secured certificate.
        </div>
    """, unsafe_allow_html=True)

    with st.form("Generate-Certificate"):
        col1, col2 = st.columns(2)
        with col1:
            uid = st.text_input("🪪  Student UID", placeholder="e.g. 20B91A0501")
            candidate_name = st.text_input("👤  Candidate Name", placeholder="Full name of the student")
        with col2:
            course_name = st.text_input("📚  Course Name", placeholder="e.g. B.Tech Computer Science")
            org_name = st.text_input(
                "🏫  Organization Name",
                value=COLLEGE_NAME,
                placeholder="Issuing institution name"
            )

        st.markdown("<br>", unsafe_allow_html=True)
        submit = st.form_submit_button("🚀  Generate & Issue Certificate")

    if submit:
        if not all([uid, candidate_name, course_name, org_name]):
            st.error("❌ Please fill in all fields before submitting.")
        elif contract is None:
            st.error("⚠️ Blockchain not connected. Run 'ganache-cli' and 'truffle migrate' first.")
        else:
            with st.spinner("⛓️ Generating certificate and uploading to blockchain..."):
                pdf_file_path = "certificate.pdf"
                institute_logo_path = "../assets/institute_logo.jpg"
                generate_certificate(pdf_file_path, uid, candidate_name, course_name, org_name, institute_logo_path)
                ipfs_hash = upload_to_pinata(pdf_file_path, api_key, api_secret)
                if ipfs_hash:
                    os.remove(pdf_file_path)
                    data_to_hash = f"{uid}{candidate_name}{course_name}{org_name}".encode('utf-8')
                    certificate_id = hashlib.sha256(data_to_hash).hexdigest()
                    try:
                        contract.functions.generateCertificate(
                            certificate_id, uid, candidate_name, course_name, org_name, ipfs_hash
                        ).transact({'from': w3.eth.accounts[0]})
                        st.success("✅ Certificate successfully issued on the blockchain!")
                        st.markdown(f"""
                            <div style="background:rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.3);
                                        border-radius:12px; padding:1.2rem; margin-top:1rem;">
                                <div style="color:#34d399; font-weight:600; margin-bottom:0.5rem;">
                                    📋 Certificate Details
                                </div>
                                <div style="font-family:monospace; font-size:0.82rem; color:#94a3b8; word-break:break-all;">
                                    <b style="color:#e2e8f0;">Certificate ID:</b><br>{certificate_id}
                                </div>
                                <div style="font-size:0.82rem; color:#94a3b8; margin-top:0.5rem;">
                                    <b style="color:#e2e8f0;">IPFS Hash:</b> {ipfs_hash[:20]}...
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"❌ Blockchain error: {e}")

# ─── VIEW TAB ────────────────────────────────────────────
with tab_view:
    st.markdown("""
        <div style="color:#94a3b8; font-size:0.9rem; margin-bottom:1.2rem;">
            Enter a Certificate ID to view the issued certificate PDF from IPFS.
        </div>
    """, unsafe_allow_html=True)

    with st.form("View-Certificate"):
        certificate_id = st.text_input(
            "🔑  Certificate ID",
            placeholder="Paste the full SHA-256 certificate hash here"
        )
        submit_view = st.form_submit_button("🔎  View Certificate")

    if submit_view:
        if not certificate_id:
            st.error("❌ Please enter a Certificate ID.")
        elif contract is None:
            st.error("⚠️ Blockchain not connected. Run 'ganache-cli' and 'truffle migrate' first.")
        else:
            with st.spinner("🔍 Fetching certificate from blockchain and IPFS..."):
                try:
                    # First check if it exists on the blockchain
                    is_valid = contract.functions.isVerified(certificate_id).call()
                    if not is_valid:
                        st.error("❌ Certificate not found on the blockchain.")
                        st.info("""
                            💡 **Possible reasons:**
                            - Ganache was restarted (blockchain data wiped). Run ganache with:
                              `ganache-cli -h 127.0.0.1 -p 8545 --db ./ganache_data`
                            - The Certificate ID may have a typo.
                            - The certificate was not successfully issued.
                        """)
                    else:
                        view_certificate(certificate_id)
                        st.success("✅ Certificate retrieved successfully!")
                except Exception as e:
                    st.error(f"❌ Blockchain error: {str(e)}")
                    st.info("""
                        💡 **Likely cause:** Ganache was restarted and blockchain data was lost.
                        Always start Ganache with persistent storage:
                        ```
                        ganache-cli -h 127.0.0.1 -p 8545 --db ./ganache_data
                        ```
                        Then re-run `truffle migrate` and regenerate your certificates.
                    """)

