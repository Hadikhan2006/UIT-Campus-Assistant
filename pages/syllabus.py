"""Syllabus page."""
import streamlit as st
from components.cards import D, pdf_button, top

def syllabus():
    top("Syllabus", "BS Software Engineering, semester by semester.")
    pdf_button("syllabus", "Download syllabus PDF")
    for tab, (n, courses) in zip(st.tabs([f"Semester {n}" for n in D["semesters"]]), D["semesters"].items()):
        with tab:
            for c in courses:
                with st.expander(f"{c['code']}  {c['name']} ({c['credits']} credits)"):
                    st.write("\n".join(f"{i}. {u}" for i, u in enumerate(c["units"].split(";"), 1)) if c["units"] else "Topics depend on the course or project chosen.")
