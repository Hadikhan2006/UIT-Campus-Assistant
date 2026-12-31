"""Home page."""
import datetime as dt
import pandas as pd
import streamlit as st
from components.cards import D, P, cards, top

def home():
    top("Dashboard", "BS Software Engineering. Ask about courses, teachers, books and exams.")
    stats = [("Courses", sum(map(len, D["semesters"].values())), "across 8 semesters"), ("Faculty", len(D["faculty"]), "sample profiles"),
             ("Library titles", len(D["books"]), "software engineering"), ("Exam papers", len(D["exams"]), "Fall 2026, sample")]
    for col, (label, number, note) in zip(st.columns(4), stats):
        col.markdown(f'<div class="card stat"><b>{label}</b><div><strong>{number}</strong><small>{note}</small></div></div>', unsafe_allow_html=True)
    with st.form("ask"):
        q = st.text_input("What do you want to know?", placeholder="Which courses are in semester 5?")
        if st.form_submit_button("Ask", type="primary") and q:
            st.session_state["pending"] = q
            st.switch_page(P["chat"])
    for col, key in zip(st.columns(4), ["syllabus", "faculty", "library", "exams"]):
        col.page_link(P[key], label=P[key].title, icon=P[key].icon)
    st.subheader("Next exams")
    exams = sorted(D["exams"], key=lambda e: dt.datetime.strptime(e["Date"], "%d-%b-%Y"))
    cards([(e["Date"], e["Subject Code and Name"], e["Time"], f"Semester {e['Sem']}, {e['Exam Hall']}") for e in exams[:4]], 4)
    left, right = st.columns(2)
    with left.container(border=True):
        st.subheader("Books by category")
        st.bar_chart(pd.Series([b["Category"] for b in D["books"]]).value_counts(), color="#0B4EA2", horizontal=True)
    with right.container(border=True):
        st.subheader("Credit hours by semester")
        st.bar_chart(pd.DataFrame({"Semester": list(D["semesters"]), "Credits": [sum(int(c["credits"]) for c in v) for v in D["semesters"].values()]}), x="Semester", y="Credits", color="#1F2638")
    st.caption("Student project. Contains sample data and is not an official UIT system.")
