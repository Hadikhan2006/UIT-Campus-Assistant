"""Faculty page."""
import streamlit as st
from components.cards import D, cards, pdf_button, top

def directory(title, text, kind, rows, group, fmt):
    top(title, text)
    a, b = st.columns([3, 1])
    q = a.text_input("Search").lower()
    pick = b.selectbox(group, ["All"] + sorted({r[group] for r in rows}))
    cards([fmt(r) for r in rows if pick in ("All", r[group]) and q in " ".join(map(str, r.values())).lower()])
    pdf_button(kind, "Download PDF")

def faculty():
    directory("Faculty", "Teachers, rooms and office hours (sample data).", "faculty", D["faculty"], "Department",
              lambda r: (r["Faculty Name"], f"{r['Designation']}, {r['Department']}", f"Room {r['Room']}, {r['Office Hours']}", r["Email"]))
