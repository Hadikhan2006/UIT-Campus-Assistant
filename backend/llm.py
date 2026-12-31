"""Talks to Google Gemini: answers and embeddings."""
import os
import numpy as np

NOT_FOUND = "I couldn't find that in the campus documents."

def client():
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if not key:
        return None
    try:
        from google import genai
        return genai.Client(api_key=key)
    except Exception as e:
        print("Gemini unavailable:", e)

def embed(c, texts):
    vectors = []
    for i in range(0, len(texts), 100):
        r = c.models.embed_content(model="gemini-embedding-001", contents=texts[i:i + 100])
        vectors += [e.values for e in r.embeddings]
    return np.array(vectors)

def generate(prompt):
    c = client()
    if not c:
        return None
    for model in [os.getenv("GEMINI_MODEL") or "gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-2.5-flash"]:
        try:
            text = c.models.generate_content(model=model, contents=prompt).text
            if text:
                return text.strip()
        except Exception as e:
            print(model, "failed:", e)
