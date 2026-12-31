"""Reads PDFs (LangChain PyPDFLoader) and splits them into passages."""
import json
from pathlib import Path
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader

ROOT = Path(__file__).parent.parent
load_dotenv(ROOT / ".env", override=True)
DATA = json.loads((ROOT / "data/campus.json").read_text(encoding="utf-8"))
UPLOADS = ROOT / "uploads"
PDFS = {"syllabus": "syllabus/bs_software_engineering_syllabus.pdf", "faculty": "faculty/faculty_directory.pdf",
        "library": "library/library_catalog.pdf", "exams": "exams/exam_schedule.pdf",
        "departments": "departments/departments_overview.pdf", "notices": "notices/notices.pdf"}


def read(path):
    """Text of every page."""
    return [page.page_content for page in PyPDFLoader(str(path)).load()]

def chunks():
    """One passage per course or record, each with its PDF and page."""
    pages = {k: [" ".join(t.split()) for t in read(ROOT / "data" / v)] for k, v in PDFS.items()}
    out = []
    def add(kind, key, text):
        page = next((i for i, t in enumerate(pages[kind], 1) if key in t), 1)
        out.append({"file": Path(PDFS[kind]).name, "page": page, "text": text})
    for n, courses in DATA["semesters"].items():
        add("syllabus", f"SEMESTER {n}", f"BS Software Engineering semester {n} courses: " + ", ".join(c["name"] for c in courses))
        for c in courses:
            add("syllabus", c["name"], f"Course {c['code']} {c['name']}, semester {n}, {c['credits']} credit hours. Topics: {c['units']}")
    for kind, key, label, field in [("faculty", "faculty", "Faculty teacher", "Faculty Name"), ("library", "books", "Library book", "Rack"),
                                    ("exams", "exams", "Exam paper", "Subject Code and Name"), ("departments", "departments", "Department", "name"), ("notices", "notices", "Notice", "title")]:
        for r in DATA[key]:
            add(kind, str(r[field])[:12], f"{label}. " + "; ".join(f"{k}: {v}" for k, v in r.items()))
    for pdf in sorted(UPLOADS.glob("*.pdf")):
        try:
            for i, t in enumerate(read(pdf), 1):
                out += [{"file": pdf.name, "page": i, "text": t[s:s + 900]} for s in range(0, len(t), 750)]
        except Exception as e:
            print("Skipped", pdf.name, e)
    return [c for c in out if c["text"].strip()]
