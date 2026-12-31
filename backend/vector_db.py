"""Storage: TF-IDF model saved with Joblib, Gemini vectors saved in ChromaDB."""
import hashlib
import chromadb, joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from .llm import client, embed
from .pdf_loader import ROOT

FOLDER = ROOT / "vector_db"

def build_keywords(texts):
    model = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), token_pattern=r"(?u)\b\w+\b", sublinear_tf=True)
    matrix = model.fit_transform(texts)
    joblib.dump((model, matrix), FOLDER / "tfidf.joblib")
    return model, matrix

def build_vectors(texts):
    """Returns a ChromaDB collection, or None without a working key. Unchanged documents are not embedded again."""
    api = client()
    if not api:
        return None
    try:
        store = chromadb.PersistentClient(path=str(FOLDER))
        name = "campus_" + hashlib.md5("".join(texts).encode()).hexdigest()[:12]
        collection = store.get_or_create_collection(name, metadata={"hnsw:space": "cosine"}, embedding_function=None)
        if collection.count() != len(texts):
            collection.upsert(ids=[str(i) for i in range(len(texts))], embeddings=embed(api, texts).tolist(), documents=texts)
        for old in store.list_collections():
            old_name = getattr(old, "name", old)
            if old_name != name:
                store.delete_collection(old_name)
        return collection
    except Exception as e:
        print("Embeddings unavailable:", e)

def similarity(collection, question):
    """Meaning similarity between the question and every passage."""
    vector = embed(client(), [question]).tolist()
    found = collection.query(query_embeddings=vector, n_results=collection.count())
    scores = np.zeros(collection.count())
    for i, distance in zip(found["ids"][0], found["distances"][0]):
        scores[int(i)] = 1 - distance
    return scores
