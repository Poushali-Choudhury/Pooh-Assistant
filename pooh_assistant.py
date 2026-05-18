#pooh_assistant.py

from pathlib import Path

from agents.tutor_agent import TutorAgent
from agents.memory_agent import MemoryAgent
from agents.task_agent import TaskAgent
from agents.supervisor_agent import SupervisorAgent
from pypdf import PdfReader



class PoohAssistant:

    def __init__(self):

        self.name = "POOH"

        self.documents = []
        self.chunks = []

        self.materials_dir = Path("data/materials")

        self.tutor_agent = TutorAgent()
        self.memory_agent = MemoryAgent()
        self.task_agent = TaskAgent()
        self.supervisor = SupervisorAgent()

        self.load_materials()

        self.tutor_agent.build_knowledge(self.chunks)



    def load_materials(self):

        self.documents = []

        for file in self.materials_dir.glob("*"):

            try:

                # TXT and MD files
                if file.suffix.lower() in [".txt", ".md"]:

                    text = file.read_text(encoding="utf-8")

                # PDF files
                elif file.suffix.lower() == ".pdf":

                    reader = PdfReader(str(file))

                    text = ""

                    for page in reader.pages:

                        extracted = page.extract_text()

                        if extracted:
                            text += extracted + "\n"

                else:
                    continue

                self.documents.append({
                    "name": file.name,
                    "text": text
                })

            except Exception as e:

                print(f"Error reading {file.name}: {e}")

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