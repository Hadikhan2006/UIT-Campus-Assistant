"""Chatbot page."""
import streamlit as st
from backend import rag
from components.cards import cards, top

def chat():
    top("Ask the assistant", "Answers come from campus documents, with page sources.")
    log = st.session_state.setdefault("log", [])
    q = st.session_state.pop("pending", None)
    cols = st.columns(4)
    for col, s in zip(cols, ["Courses in semester 5", "Who teaches in Computer Science?", "Books on design patterns"]):
        if col.button(s):
            q = s
    if cols[3].button("Clear chat"):
        log.clear()
    q = st.chat_input("Type your question") or q
    if q:
        with st.spinner("Searching campus documents..."):
            reply, mode, hits = rag.answer(q, [(x[0], x[1]) for x in log])
        log.append((q, reply, mode, hits))
    for q, reply, mode, hits in log:
        st.chat_message("user").write(q)
        with st.chat_message("assistant"):
            st.markdown(reply)
            if hits:
                with st.expander(f"Sources ({mode} search)"):
                    cards([(f"{h['file']}, page {h['page']}", h["text"][:220]) for h in hits[:4]], 1)
