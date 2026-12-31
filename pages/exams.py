"""Exams page."""
import datetime as dt
import streamlit as st
from components.cards import D, cards, pdf_button, top

def exams():
    top("Exams", "Fall 2026 final timetable (sample dates).")
    sem = st.selectbox("Semester", ["All"] + sorted({e["Sem"] for e in D["exams"]}))
    rows = sorted([e for e in D["exams"] if sem in ("All", e["Sem"])], key=lambda e: dt.datetime.strptime(e["Date"], "%d-%b-%Y"))
    cards([(f"{e['Date']}: {e['Subject Code and Name']}", e["Time"], f"Semester {e['Sem']}, {e['Exam Hall']}") for e in rows], 1)
    st.warning("Bring your university ID and arrive 30 minutes early. Phones and smartwatches are not allowed.")
    pdf_button("exams", "Download timetable PDF")
