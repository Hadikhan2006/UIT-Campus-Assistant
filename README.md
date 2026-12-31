# UIT Campus Assistant
A campus assistant for BS Software Engineering at UIT University. AI course group project. Sample data; not an official UIT system.

## Technology
| Part | Tool |
|---|---|
| Front end | Streamlit |
| Back end | Python 3.13 |
| AI model | Google Gemini (`google-genai`), 3.5 Flash Lite |
| Retrieval | TF-IDF and cosine similarity, plus Gemini embeddings |
| Vector storage | ChromaDB |
| PDF processing | LangChain PyPDFLoader, PyPDF |
| Environment / storage | python-dotenv / Joblib |

## Structure
  UIT-Campus-Assistant-v4/
│
├── app.py
├── README.md
├── requirements.txt
├── ingest.py
├── evaluate.py
├── make_data.py
├── .env
│
├── components/
│   ├── cards.py
│   ├── sidebar.py
│   └── __init__.py
│
├── backend/
│   ├── llm.py
│   ├── pdf_loader.py
│   ├── intent.py
│   ├── vector_db.py
│   ├── rag.py
│   └── __init__.py
│
├── pages/
│   ├── home.py
│   ├── chatbot.py
│   ├── syllabus.py
│   ├── faculty.py
│   ├── library.py
│   ├── exams.py
│   ├── departments.py
│   ├── notices.py
│   ├── leave_letter.py
│   ├── admin.py
│   └── __init__.py
│
├── assets/
│   └── logo.png
│
├── data/
│   ├── campus.json
│   ├── library/
│   ├── exams/
│   ├── syllabus/
│   ├── departments/
│   ├── notices/
│   └── faculty/
│
├── uploads/
│   └── .keep
│
├── vector_db/
│   └── .keep
│
└── .streamlit/
    └── config.toml

uv venv --python 3.13 --clear
uv pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py

## How it works
Question → intent detection → keyword and meaning search → best passages → Gemini → answer with sources.

## Run
uv venv --python 3.13 --clear
uv pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
