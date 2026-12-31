"""UIT Campus Assistant. Start with: streamlit run app.py"""
import streamlit as st
from backend.pdf_loader import ROOT
from components.cards import P
from components.sidebar import style
from pages.admin import admin
from pages.chatbot import chat
from pages.departments import departments
from pages.exams import exams
from pages.faculty import faculty
from pages.home import home
from pages.leave_letter import leave
from pages.library import library
from pages.notices import notices
from pages.syllabus import syllabus

st.set_page_config(page_title="UIT Campus Assistant", page_icon=str(ROOT / "assets/logo.png"), layout="wide")
style()

P.update({f.__name__: st.Page(f, title=t, icon=f":material/{i}:", default=f is home) for f, t, i in [
    (home, "Home", "home"), (chat, "Chatbot", "chat"), (syllabus, "Syllabus", "menu_book"), (faculty, "Faculty", "group"), (library, "Library", "local_library"),
    (exams, "Exams", "event"), (departments, "Departments", "apartment"), (leave, "Leave letter", "mail"), (admin, "Admin", "lock"), (notices, "Notices", "campaign")]})
st.navigation({"Assistant": [P["home"], P["chat"]], "Academics": [P[k] for k in ("syllabus", "faculty", "library", "exams", "departments", "notices")],
               "Services": [P["leave"], P["admin"]]}).run()

