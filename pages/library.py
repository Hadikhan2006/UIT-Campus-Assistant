"""Library page."""
import pandas as pd
import streamlit as st
from components.cards import D, pdf_button, top

def library():
    top("Library", "Software engineering books (sample copies and racks).")
    pairs = [b["Avail/Total"].split("/") for b in D["books"]]
    for col, (label, n) in zip(st.columns(3), [("Titles", len(pairs)), ("Copies", sum(int(p[1]) for p in pairs)), ("Available", sum(int(p[0]) for p in pairs))]):
        col.markdown(f'<div class="card stat"><b>{label}</b><div><strong>{n}</strong></div></div>', unsafe_allow_html=True)
    a, b = st.columns([3, 1])
    q = a.text_input("Search").lower()
    pick = b.selectbox("Category", ["All"] + sorted({r["Category"] for r in D["books"]}))
    rows = [r for r in D["books"] if pick in ("All", r["Category"]) and q in " ".join(r.values()).lower()]
    if rows:
        st.dataframe(pd.DataFrame(rows), hide_index=True)
    else:
        st.info("Nothing matches. Try a different search or filter.")
    pdf_button("library", "Download PDF")
