"""Retrieval accuracy: is the expected text in the top 5 passages?  Run: python evaluate.py"""
from backend import rag
TESTS = [("courses in semester 5", "semester 5 courses"), ("credit hours of Database Systems", "Database Systems"),
         ("topics in Operating Systems", "Operating Systems"), ("who is Ms. Sample Fatima", "Fatima"),
         ("book on design patterns", "Design Patterns"), ("Clean Code author", "Clean Code"),
         ("exam date for Computer Networks", "Computer Networks"), ("which department offers BBA", "BBA"),
         ("CSE-202", "Requirements"), ("learning how to keep programs secure", "Information Security")]
score = 0
for question, expected in TESTS:
    mode, hits = rag.search(question, 5)
    ok = any(expected in h["text"] for h in hits)
    score += ok
    print("PASS" if ok else "MISS", question)
print(f"{score}/{len(TESTS)} using {mode} search")
