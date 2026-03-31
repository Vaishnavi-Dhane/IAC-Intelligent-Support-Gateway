import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Cloud Counselage | IAC AI Support Gateway",
    page_icon="🤖",
    layout="wide"
)

# 2. Professional Styling (Matching Cloud Counselage Brand)
st.markdown("""
    <style>
    /* Main background */
    .stApp { background-color: #ffffff; }
    
    /* Header styling */
    .main-header {
        background-color: #002D62; /* Navy Blue */
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 30px;
    }
    .main-header h1 { color: #FFD700; margin: 0; } /* Yellow Text */
    .main-header p { color: white; font-size: 1.1em; }

    /* Card styling */
    .platform-card {
        background-color: #f8f9fa;
        border: 2px solid #eeeeee;
        border-radius: 15px;
        padding: 25px;
        text-align: center;
        transition: 0.3s;
        margin-bottom: 10px;
    }
    .platform-card:hover {
        border-color: #FFD700;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    }
    
    /* Button styling */
    .stButton>button {
        width: 100%;
        background-color: #FFD700 !important;
        color: #002D62 !important;
        font-weight: bold !important;
        border: none !important;
        height: 3em !important;
        border-radius: 8px !important;
    }
    .stButton>button:hover {
        background-color: #002D62 !important;
        color: #ffffff !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Top Branding Header
st.markdown("""
    <div class="main-header">
        <h1>IAC Intelligent Support Portal</h1>
        <p>Official AI-Powered Assistant for the Industry Academia Community</p>
    </div>
    """, unsafe_allow_html=True)

st.write("### 🚀 Connect with us on your preferred platform")
st.info("Our AI Agent is equipped with **RAG (Retrieval-Augmented Generation)** to provide accurate IAC policy details and **Whisper AI** for voice note processing.")

# 4. Platform Grid
col1, col2, col3, col4 = st.columns(4)

# --- TELEGRAM ---
with col1:
    st.markdown("""<div class="platform-card">
        <img src="https://cdn-icons-png.flaticon.com/512/2111/2111646.png" width="70">
        <h3>Telegram</h3>
    </div>""", unsafe_allow_html=True)
    # REPLACE with your link
    st.link_button("Start Telegram Chat", "https://t.me/iac_internship_chatbot_bot")


# --- INSTAGRAM ---
with col2:
    st.markdown("""<div class="platform-card">
        <img src="https://cdn-icons-png.flaticon.com/512/174/174855.png" width="70">
        <h3>Instagram</h3>
    </div>""", unsafe_allow_html=True)
    # REPLACE with your handle
    st.link_button("Start Instagram Chat", "https://ig.me/m/iac_assistant")

# --- MESSENGER ---
with col3:
    st.markdown("""<div class="platform-card">
        <img src="https://cdn-icons-png.flaticon.com/512/733/733547.png" width="70">
        <h3>Messenger</h3>
    </div>""", unsafe_allow_html=True)
    # REPLACE with your Page ID/Name
    st.link_button("Start Facebook Chat", "https://m.me/61581591384739")

# --- WHATSAPP ---
with col4:
    st.markdown("""<div class="platform-card">
        <img src="https://cdn-icons-png.flaticon.com/512/733/733585.png" width="70">
        <h3>WhatsApp</h3>
    </div>""", unsafe_allow_html=True)
    # REPLACE with your phone (Format: 91XXXXXXXXXX)
    st.link_button("Start WhatsApp Chat", "https://wa.me/15556468062")


st.divider()

# 5. Technical Footer for the Demo
with st.expander("🛠️ System Architecture & Tech Stack (For Interviewers)"):
    st.columns(3)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.write("**Backend Framework**")
        st.code("FastAPI\nLangChain\nPython 3.10")
    with c2:
        st.write("**AI Models**")
        st.code("Groq LLaMA-3 (RAG)\nOpenAI Whisper (STT)")
    with c3:
        st.write("**Multi-Channel API**")
        st.code("Meta Graph API\nTelegram Bot API")

st.caption("Developed by [Your Name] | Cloud Counselage Intern Project 2026")