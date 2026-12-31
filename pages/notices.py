"""Notices page."""
from components.cards import D, cards, pdf_button, top

def notices():
    top("Notices", "Campus announcements (sample data).")
    cards([(n["title"], n["date"], n["text"]) for n in D["notices"]], 1)
    pdf_button("notices", "Download PDF")
