# CertChainX — Blockchain-Powered Certificate Validation

This project is a decentralized application (dApp) designed to provide a secure, tamper-proof, and transparent mechanism for the issuance and verification of academic certificates. It leverages the **Ethereum Blockchain** for record-keeping and **IPFS (via Pinata)** for decentralized storage.

## 🚀 Key Features

### 1. Decentralized Storage (IPFS)
*   All certificate PDFs are stored on the **InterPlanetary File System (IPFS)**.
*   IPFS provides content-addressing via a unique **CID (Content Identifier)**.
*   Integrating **Pinata API** ensures permanent pinning and reliable retrieval through a global gateway.

### 2. Immutable Blockchain Ledger (Ethereum)
*   The **Certification.sol** smart contract stores the certificate metadata (Student Name, UID, Course, Org) along with its IPFS hash.
*   Once recorded, the record cannot be altered or deleted, ensuring absolute integrity.
*   Verification checks are performed directly against the blockchain records.

### 3. Modern Glassmorphism UI/UX
*   A stunning **Dark Glassmorphism** theme implemented via custom CSS in Streamlit.
*   Intuitive role-based navigation for **Institutes** and **Verifiers**.
*   Custom headers, floating cards, and smooth transitions for a premium experience.
*   Configurable institution branding for deployment at any organization.

### 4. Robust Verification Mechanisms
*   **Verification via PDF Upload**: Extracts text from the PDF, computes the SHA-256 hash, and verifies it against the blockchain.
*   **Verification via Certificate ID**: Instant lookup using the unique 64-character hash.
*   **Tamper Detection**: Even a single character change in the PDF results in a "Validation Failed" status.

### 5. Secure Identity Management
*   **Firebase Authentication** manages verifier accounts.
*   Secure login/registration flow integrated with the Python backend.

---

## 🛠 Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Blockchain** | Ethereum (Solidity 0.8.13) |
| **Development Framework** | Truffle Suite & Ganache |
| **Decentralized Storage** | IPFS (via Pinata API) |
| **Web Framework** | Streamlit (Python 3.9) |
| **Identity/Auth** | Firebase Authentication |
| **Libraries** | Web3.py, ReportLab (PDF Gen), pdfplumber (Extract) |

---

## 📂 Project Structure

*   `contracts/`: Solidity smart contracts.
*   `migrations/`: Truffle deployment scripts.
*   `application/`: Main Python backend and Streamlit pages.
    *   `app.py`: Homepage and navigation.
    *   `connection.py`: Blockchain bridge.
    *   `pages/`: Role-specific portals (Institute, Verifier, Login).
    *   `utils/`: UI styling and PDF utilities.
    *   `db/`: Firebase authentication bridge.
*   `Project_Report.docx`: The 150+ page comprehensive project documentation.

---

## 🏁 Quick Start Guide

### 1. Prerequisites
*   Python 3.9
*   Node.js (for Ganache/Truffle)
*   A Pinata API account (for IPFS)
*   A Firebase project (for Auth)

### 2. Installation
```powershell
# Install Node packages
npm install -g truffle ganache-cli

# Install Python requirements
pip install -r application/requirements.txt
```

### 3. Setup
1. Create a `.env` file in the root with your Pinata and Firebase keys.
2. Start Ganache for persistent storage:
   ```powershell
   ganache-cli -h 127.0.0.1 -p 8545 --db ./ganache_data
   ```
3. Deploy Contracts:
   ```powershell
   truffle migrate
   ```

### 4. Running the App
```powershell
cd application
streamlit run app.py
```

---

---

## 📄 Documentation
A massive **150+ page report** has been generated as `MASSIVE_150_PAGE_PROJECT_REPORT.docx`. This includes:
*   Detailed System Analysis & Design (DFDs, UML).
*   In-depth Theoretical Background on Blockchain & IPFS.
*   Full Source Code Appendix.
*   Extensive Testing Suite (100+ scenarios).
