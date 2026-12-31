"""Leave Letter page."""
import datetime as dt, io
from html import escape
import streamlit as st
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from backend import letter
from components.cards import top

def leave():
    top("Leave letter", "Fill in the form. The request is checked before a letter is written.")
    left, right = st.columns(2)
    name, roll = left.text_input("Full name"), left.text_input("Roll number")
    kind = left.selectbox("Leave type", letter.TYPES)
    reason = left.text_area("Reason", placeholder="Example: I have a fever and my doctor advised two days of rest")
    start = left.date_input("From", dt.date.today())
    end = left.date_input("To", start)
    if left.button("Draft letter", type="primary"):
        st.session_state.pop("letter", None)
        if problem := letter.check(name, roll, reason, start, end):
            left.warning(problem)
        else:
            st.session_state["letter"] = letter.write(name, roll, kind, reason, start, end)
    if "letter" not in st.session_state:
        right.info("Your draft will appear here.")
        return
    text = right.text_area("Draft", key="letter", height=520)
    buf, style = io.BytesIO(), getSampleStyleSheet()["Normal"]
    SimpleDocTemplate(buf).build([x for p in text.split("\n") for x in (Paragraph(escape(p), style), Spacer(1, 6))])
    right.download_button("Download letter PDF", buf.getvalue(), "leave_letter.pdf", "application/pdf")
