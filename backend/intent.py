"""Intent detection: what is the student asking about?"""
import re

REPLIES = {"greeting": "Hello! Ask me about courses, faculty, books, exams, departments or notices.",
           "thanks": "You're welcome. Ask me anything else about the campus.",
           "about": "I am UIT Campus Assistant. I search the campus PDFs and answer with sources."}
SMALL_TALK = {"greeting": r"(hi|hello|hey|salam|assalam ?o ?alaikum)", "thanks": r"(thanks|thank you|shukriya)",
              "about": r"(who are you|what can you do)"}
TOPICS = {"exams": r"exam|paper|timetable", "faculty": r"teacher|faculty|professor|lecturer|hod|office hours",
          "library": r"book|library|author|isbn", "notices": r"notice|announcement|holiday",
          "departments": r"department|programme", "syllabus": r"course|subject|syllabus|semester|credit"}

def detect(question):
    text = question.lower().strip(" ?!.")
    for name, pattern in SMALL_TALK.items():
        if re.fullmatch(pattern, text):
            return name
    for name, pattern in TOPICS.items():
        if re.search(pattern, text):
            return name
    return "general"
