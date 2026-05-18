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

    def retrieve(self, query, top_k=3):

        query = query.strip()

        if not query:
            return "Please ask a real question."

        q_vec = self.vectorizer.transform([query])

        scores = cosine_similarity(q_vec, self.matrix).flatten()

        top_indices = scores.argsort()[-top_k:][::-1]

        combined = []

        for idx in top_indices:

            chunk = self.chunks[idx]

            combined.append(chunk["text"])

        return "\n".join(combined)