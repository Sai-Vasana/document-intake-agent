import sys
import os
import streamlit as st

# -------------------------------------------------
# Add project root to Python path
# -------------------------------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from ui.sidebar import sidebar
from ui.chat import chat_ui
from ui.dashboard import dashboard

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="Document Intelligence Platform",
    page_icon="📄",
    layout="wide"
)

# -------------------------------------------------
# Load CSS (Professional Styling)
# -------------------------------------------------
css_path = os.path.join(os.path.dirname(__file__), "styles.css")
if os.path.exists(css_path):
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.markdown(
    """
    <h1 style='margin-bottom:0;'>📄 Document Intelligence Platform</h1>
    <p style='color:gray;margin-top:0;'>
    AI-powered document intake, classification, validation & HITL
    </p>
    <hr/>
    """,
    unsafe_allow_html=True
)

# -------------------------------------------------
# SIDEBAR (Upload & Search)
# -------------------------------------------------
doc_name = sidebar()

# -------------------------------------------------
# MAIN CONTENT
# -------------------------------------------------
tab_chat, tab_dashboard = st.tabs(["💬 Document Chat", "📊 Agent Performance"])

with tab_chat:
    st.subheader("Chat with your document")
    chat_ui(doc_name)

with tab_dashboard:
    dashboard()

# -------------------------------------------------
# FOOTER
# -------------------------------------------------
st.markdown(
    "<hr/><center style='color:gray;'>Built with LangGraph • Ollama • Streamlit</center>",
    unsafe_allow_html=True
)
