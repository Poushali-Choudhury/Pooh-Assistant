# core/retriever.py

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class Retriever:
    def __init__(self):
        self.vectorizer = None
        self.matrix = None
        self.chunks = []

    def build_index(self, chunks):
        self.chunks = chunks

        texts = [c["text"] for c in chunks]

        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform(texts)

    def retrieve(self, query):
        query = query.strip()

        if not query:
            return "Please ask a real question."

        q_vec = self.vectorizer.transform([query])

        scores = cosine_similarity(q_vec, self.matrix).flatten()

        best_idx = scores.argmax()

        best = self.chunks[best_idx]

        return f"From {best['source']}:\n{best['text'][:1500]}"