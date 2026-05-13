import json
from pathlib import Path


class MemoryAgent:
    def __init__(self, memory_file="data/memory/history.json"):
        self.memory_file = Path(memory_file)

        if not self.memory_file.exists():
            self.memory_file.parent.mkdir(parents=True, exist_ok=True)

            with open(self.memory_file, "w") as f:
                json.dump([], f)

    def remember(self, user_input, response):

        memory = self.load_memory()

        memory.append({
            "user": user_input,
            "response": response
        })

        with open(self.memory_file, "w", encoding="utf-8") as f:
            json.dump(memory, f, indent=2, ensure_ascii=False)

    def load_memory(self):

        with open(self.memory_file, "r", encoding="utf-8") as f:
            return json.load(f)

    def get_recent(self, n=5):

        memory = self.load_memory()

        return memory[-n:]