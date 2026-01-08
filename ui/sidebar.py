import streamlit as st
import os
from graph import build_graph
from state import AgentState

def sidebar():
    st.sidebar.title("📂 Document Manager")

    uploaded_file = st.sidebar.file_uploader(
        "Upload Document",
        type=["pdf", "png", "jpg"]
    )

    if uploaded_file:
        os.makedirs("uploads", exist_ok=True)
        file_path = os.path.join("uploads", uploaded_file.name)

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.sidebar.success("File uploaded")

        if "processed_files" not in st.session_state:
            st.session_state.processed_files = set()

        if uploaded_file.name not in st.session_state.processed_files:
            app = build_graph()
            state = AgentState(
                file_name=uploaded_file.name,
                file_path=file_path
            )
            app.invoke(state)

            st.session_state.processed_files.add(uploaded_file.name)
            st.sidebar.success("Document processed")
        else:
            st.sidebar.info("Document already processed")

    st.sidebar.markdown("---")
    return st.sidebar.text_input("Enter document name")
