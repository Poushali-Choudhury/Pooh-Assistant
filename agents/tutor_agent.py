from core.retriever import Retriever


class TutorAgent:
    def __init__(self):
        self.retriever = Retriever()

    def build_knowledge(self, chunks):
        self.retriever.build_index(chunks)

    def teach(self, question):
        best_text = self.retriever.retrieve(question)

        story = f"""
POOH Tutor Agent:

Let us understand this like a story.

Core Idea:
Every topic begins with a foundation.

Material Insight:
{best_text}

Why It Matters:
This concept helps you build deeper understanding step by step.

Simple Understanding:
Try imagining where this concept is used in real life.

POOH says:
Learning becomes easier when knowledge feels connected.
"""

        return story.strip()