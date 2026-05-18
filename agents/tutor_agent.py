# tutor_agent.py

from core.retriever import Retriever
from core.story_engine import StoryEngine


class TutorAgent:

    def __init__(self):

        self.retriever = Retriever()

        self.story_engine = StoryEngine()

    def build_knowledge(self, chunks):

        self.retriever.build_index(chunks)

    def teach(self, question, mode="story"):

        best_text = self.retriever.retrieve(question)

        story = self.story_engine.generate_story(
            topic = question,
            context = best_text,
            mode = mode
        )

        return story