"""Admin page."""
import os
import streamlit as st
from backend import rag
from components.cards import top

def admin():
    top("Admin", "Add extra campus PDFs for the assistant to search.")
    password = os.getenv("ADMIN_PASSWORD", "")
    if not password:
        st.info("Set ADMIN_PASSWORD in the .env file to use this page.")
        return
    if st.text_input("Password", type="password") != password:
        return
    files = st.file_uploader("PDF files", type="pdf", accept_multiple_files=True)
    if files and st.button("Save files"):
        for f in files:
            (rag.UPLOADS / os.path.basename(f.name)).write_bytes(f.getbuffer())
        rag.index.clear()
        st.success("Saved and added to search.")
    for pdf in rag.UPLOADS.glob("*.pdf"):
        if st.button(f"Delete {pdf.name}"):
            pdf.unlink()
            rag.index.clear()
            st.rerun()
    if st.button("Rebuild search index"):
        rag.index.clear()
        st.success("The index will rebuild on the next question.")
