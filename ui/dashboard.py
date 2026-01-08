import streamlit as st
from db.database import SessionLocal
from db.models import Document

def dashboard():
    db = SessionLocal()
    docs = db.query(Document).all()

    total = len(docs)
    approved = len([d for d in docs if d.approved])
    pending = total - approved

    st.subheader("📊 Agent Performance")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Documents", total)
    col2.metric("Approved", approved)
    col3.metric("Pending HITL", pending)

    db.close()
