"""Shared page parts."""
from html import escape
import streamlit as st
from backend import rag

D = rag.DATA
P = {}  # filled by app.py

def top(title, text):
    st.markdown(f'<div class="bar"><span>UIT Campus Assistant</span><span>UIT University</span></div><div class="head"><h1>{title}</h1><span class="crumb">Home &gt; {title}</span><p>{text}</p></div>', unsafe_allow_html=True)

def cards(items, cols=2):
    if not items:
        st.info("Nothing matches. Try a different search or filter.")
    columns = st.columns(cols)
    for i, (title, *lines) in enumerate(items):
        body = "".join(f"<small>{escape(str(x))}</small>" for x in lines)
        columns[i % cols].markdown(f'<div class="card"><b>{escape(str(title))}</b><div>{body}</div></div>', unsafe_allow_html=True)

def pdf_button(kind, label):
    path = rag.ROOT / "data" / rag.PDFS[kind]
    st.download_button(label, path.read_bytes(), path.name, "application/pdf")
