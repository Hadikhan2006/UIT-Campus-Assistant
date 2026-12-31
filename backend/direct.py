"""Clear answers straight from the records, without needing the AI."""
import re

NOT_AVAILABLE = "This information isn't available here. Please contact the relevant UIT office."
DECLINE = "I can only help with campus and study matters, such as courses, teachers, books, exams or leave."
FILLER = set("""who what which when where how is are am was the a an of in on for to and or my me i we our us you your it its this that
these those there do does can could will would show list all tell give please about any some have has available campus uit
university name names know want need info information details much many their them they he she""".split())
TOPICS = {"faculty": "teacher faculty professor lecturer staff", "books": "book library",
          "exams": "exam paper timetable datesheet", "departments": "department", "notices": "notice announcement",
          "courses": "course subject syllabus"}
CAMPUS = r"uit|universit|campus|class|course|exam|teach|faculty|book|librar|depart|notice|semester|fee|admi|scholar|attend|gpa|grade|leave|hostel|intern|transcript|regist|stud|result|transport|holiday|timing"

def words(question):
    text = re.sub(r"\bsem\b", "semester", question.lower())
    return [re.sub(r"(?<=\w{3})s$", "", w) for w in re.findall(r"[a-z0-9]+", text) if w not in FILLER]

def vague(question):
    """Nothing to search for, for example 'when is it?'."""
    return not words(question)

def records(question, data):
    """Full list for simple requests such as 'teachers' or 'sem 5 exams', otherwise None."""
    found = words(question)
    number = re.search(r"semester\s*([1-8])\b", " ".join(found))
    n = number[1] if number else None
    rest = [w for w in found if w not in ("semester", n)]
    topic = next((t for t, s in TOPICS.items() if rest and set(rest) <= set(s.split())), None)
    if n and not rest:
        topic = "courses"
    if not topic:
        return None
    if topic == "courses":
        lines = [f"**Semester {s}:** " + ", ".join(c["name"] for c in v) for s, v in data["semesters"].items() if n in (None, s)]
    else:
        key, line = {"faculty": ("faculty", lambda r: f"**{r['Faculty Name']}**, {r['Designation']}, {r['Department']}, room {r['Room']}"),
                     "books": ("books", lambda r: f"{r['Book Title']} ({r['Author']}), rack {r['Rack']}"),
                     "exams": ("exams", lambda r: f"{r['Date']}: {r['Subject Code and Name']}, semester {r['Sem']}, {r['Exam Hall']}"),
                     "departments": ("departments", lambda r: f"**{r['name']}**: {r['programmes']}"),
                     "notices": ("notices", lambda r: f"{r['date']}: **{r['title']}**. {r['text']}")}[topic]
        lines = [line(r) for r in data[key] if topic != "exams" or n in (None, str(r["Sem"]))]
    return "\n".join("- " + x for x in lines) + "\n\n*Source: campus records (sample data).*" if lines else NOT_AVAILABLE
