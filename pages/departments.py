"""Departments page."""
from components.cards import D, cards, pdf_button, top

def departments():
    top("Departments", "UIT departments and programmes.")
    cards([(d["name"], d["faculty"], d["programmes"], f"Head (sample): {d['head']}") for d in D["departments"]], 1)
    pdf_button("departments", "Download PDF")
