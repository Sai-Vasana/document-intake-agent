import streamlit as st
from db.crud import (
    get_document_by_name,
    update_document_approval
)

def chat_ui(doc_name):
    if not doc_name:
        st.info("Select a document from the sidebar.")
        return

    doc = get_document_by_name(doc_name)
    if not doc:
        st.error("Document not found.")
        return

    st.subheader("📄 Document Overview")

    col1, col2 = st.columns(2)
    col1.metric("Document Type", doc.document_type)
    col2.metric(
        "Approval Status",
        "Approved ✅" if doc.approved else "Pending ⏳"
    )

    st.markdown("---")

    # -------------------------
    # HITL APPROVAL CONTROLS
    # -------------------------
    if not doc.approved:
        st.subheader("🧑‍⚖️ Human Review Required")

        approve_col, reject_col = st.columns(2)

        if approve_col.button("✅ Approve"):
            update_document_approval(doc_name, True)
            st.success("Document approved successfully")
            st.rerun()


        if reject_col.button("❌ Reject"):
            update_document_approval(doc_name, False)
            st.warning("Document rejected")
            st.rerun()


    st.markdown("---")

    # -------------------------
    # CHAT INTERACTION
    # -------------------------
    st.subheader("💬 Chat with Document")

    query = st.text_input("Ask about this document")

    if query:
        st.markdown(f"**You:** {query}")

        if "summary" in query.lower():
            response = doc.summary
        elif "classification" in query.lower():
            response = doc.document_type
        elif "validation" in query.lower():
            response = doc.validation_errors
        elif "approval" in query.lower():
            response = "Approved" if doc.approved else "Pending approval"
        else:
            response = (
                "You can ask about summary, classification, "
                "validation, or approval status."
            )

        st.markdown(f"**Assistant:** {response}")
