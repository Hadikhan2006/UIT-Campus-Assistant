"""Build the search index: python ingest.py"""
import os
from backend import rag

docs, *_, vectors = rag.index(os.getenv("GEMINI_API_KEY", "").strip())
print(f"Indexed {len(docs)} passages. ChromaDB vectors: {'saved' if vectors else 'skipped (no working API key)'}")
