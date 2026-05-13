#pooh_assistant.py

from pathlib import Path

from agents.tutor_agent import TutorAgent
from agents.memory_agent import MemoryAgent
from agents.task_agent import TaskAgent


class PoohAssistant:

    def __init__(self):

        self.name = "POOH"

        self.documents = []
        self.chunks = []

        self.materials_dir = Path("data/materials")

        self.tutor_agent = TutorAgent()
        self.memory_agent = MemoryAgent()
        self.task_agent = TaskAgent()

        self.load_materials()

        self.tutor_agent.build_knowledge(self.chunks)

    def load_materials(self):

        self.documents = []

        for file in self.materials_dir.glob("*"):

            if file.suffix.lower() in [".txt", ".md"]:

                text = file.read_text(encoding="utf-8")

                self.documents.append({
                    "name": file.name,
                    "text": text
                })

        self.build_chunks()

    def build_chunks(self, chunk_size=400):

        self.chunks = []

        for doc in self.documents:

            words = doc["text"].split()

            for i in range(0, len(words), chunk_size):

                chunk = " ".join(words[i:i + chunk_size])

                self.chunks.append({
                    "source": doc["name"],
                    "text": chunk
                })

    def teach(self, question):

        response = self.tutor_agent.teach(question)

        self.memory_agent.remember(question, response)

        return response