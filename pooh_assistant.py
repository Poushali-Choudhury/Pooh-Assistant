# pooh_assistant.py

import os
import json
import re
from pathlib import Path
from datetime import datetime

# Optional local "model" for retrieval
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    SKLEARN_AVAILABLE = True
except Exception:
    SKLEARN_AVAILABLE = False


class PoohAssistant:
    def __init__(self, materials_dir="materials", tasks_file="tasks.json"):
        self.name = "POOH"
        self.materials_dir = Path(materials_dir)
        self.tasks_file = Path(tasks_file)
        self.materials_dir.mkdir(exist_ok=True)

        self.documents = []
        self.chunks = []
        self.vectorizer = None
        self.matrix = None

        self.tasks = self.load_tasks()
        self.load_materials()
        self.build_index()

    # ---------- Memory / Files ----------
    def load_tasks(self):
        if self.tasks_file.exists():
            with open(self.tasks_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_tasks(self):
        with open(self.tasks_file, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, indent=2, ensure_ascii=False)

    def load_materials(self):
        self.documents = []
        for file in self.materials_dir.glob("*"):
            if file.suffix.lower() in [".txt", ".md"]:
                try:
                    text = file.read_text(encoding="utf-8")
                    self.documents.append({"name": file.name, "text": text})
                except Exception:
                    pass

    def chunk_text(self, text, chunk_size=400):
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size):
            chunks.append(" ".join(words[i:i + chunk_size]))
        return chunks

    def build_index(self):
        self.chunks = []
        for doc in self.documents:
            for chunk in self.chunk_text(doc["text"]):
                self.chunks.append({"source": doc["name"], "text": chunk})

        if not self.chunks:
            return

        if SKLEARN_AVAILABLE:
            self.vectorizer = TfidfVectorizer(stop_words="english")
            texts = [c["text"] for c in self.chunks]
            self.matrix = self.vectorizer.fit_transform(texts)

    # ---------- Permission ----------
    def ask_permission(self, action):
        print(f"\nPOOH wants permission to: {action}")
        ans = input("Allow? (yes/no): ").strip().lower()
        return ans in ["yes", "y"]

    # ---------- Teaching mode ----------
    def explain_story_style(self, question):
        if not self.chunks:
            return (
                f"{self.name}: I do not have study material yet. "
                f"Put your text files in the 'materials' folder, then ask me again."
            )

        best_text = self.retrieve_best_chunk(question)

        story = f"""
{self.name}: Let us turn this into a small story.

Imagine your topic as a road trip.
At first, you only see the map — that is the big idea.
Then you look closer — that is the important detail.
Finally, you understand why it matters — that is the lesson.

Here is what I found from your material:

{best_text}

Now the meaning in simple words:
- First, read the idea once.
- Then connect it with the example.
- After that, remember the purpose.
- If you can explain it back in your own words, you truly learned it.

POOH says: learning becomes easy when the topic feels like a story, not a burden.
"""
        return story.strip()

    def retrieve_best_chunk(self, query):
        query = query.strip()
        if not query:
            return "Please ask a real question."

        if SKLEARN_AVAILABLE and self.vectorizer and self.matrix is not None:
            q_vec = self.vectorizer.transform([query])
            scores = cosine_similarity(q_vec, self.matrix).flatten()
            best_idx = scores.argmax()
            best = self.chunks[best_idx]
            return f"From {best['source']}:\n{best['text'][:1500]}"

        # Fallback simple keyword match
        query_words = set(re.findall(r"\w+", query.lower()))
        best_score = -1
        best_chunk = None

        for chunk in self.chunks:
            text_words = set(re.findall(r"\w+", chunk["text"].lower()))
            score = len(query_words & text_words)
            if score > best_score:
                best_score = score
                best_chunk = chunk

        if best_chunk:
            return f"From {best_chunk['source']}:\n{best_chunk['text'][:1500]}"
        return "No relevant chunk found."

    # ---------- Daily tasks ----------
    def add_task(self, task_text):
        if not self.ask_permission(f"add task: '{task_text}'"):
            print("POOH: Task not added.")
            return
        task = {
            "id": len(self.tasks) + 1,
            "text": task_text,
            "done": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.tasks.append(task)
        self.save_tasks()
        print("POOH: Task added.")

    def list_tasks(self):
        if not self.tasks:
            print("POOH: No tasks yet.")
            return
        print("\nPOOH task list:")
        for t in self.tasks:
            status = "done" if t["done"] else "pending"
            print(f"{t['id']}. [{status}] {t['text']}")

    def complete_task(self, task_id):
        for t in self.tasks:
            if t["id"] == task_id:
                if not self.ask_permission(f"mark task {task_id} as done"):
                    print("POOH: Not changed.")
                    return
                t["done"] = True
                self.save_tasks()
                print("POOH: Task marked as done.")
                return
        print("POOH: Task not found.")

    def delete_task(self, task_id):
        for t in self.tasks:
            if t["id"] == task_id:
                if not self.ask_permission(f"delete task {task_id}"):
                    print("POOH: Not deleted.")
                    return
                self.tasks = [x for x in self.tasks if x["id"] != task_id]
                # Re-number IDs
                for i, task in enumerate(self.tasks, start=1):
                    task["id"] = i
                self.save_tasks()
                print("POOH: Task deleted.")
                return
        print("POOH: Task not found.")

    # ---------- Material management ----------
    def add_material_file(self, file_path):
        path = Path(file_path)
        if not path.exists():
            print("POOH: File not found.")
            return

        if path.suffix.lower() not in [".txt", ".md"]:
            print("POOH: Only .txt and .md files are supported in this simple version.")
            return

        if not self.ask_permission(f"import material file: {path.name}"):
            print("POOH: Not imported.")
            return

        target = self.materials_dir / path.name
        target.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        self.load_materials()
        self.build_index()
        print(f"POOH: Imported {path.name}.")

    # ---------- Main loop ----------
    def help(self):
        print("""
Commands:
  teach <question>        -> explain your materials in story style
  addmaterial <file>      -> import a .txt or .md file
  task add <text>         -> add a daily task
  task list               -> show tasks
  task done <id>          -> mark a task as done
  task delete <id>        -> delete a task
  reload                  -> reload files from materials folder
  help                    -> show commands
  exit                    -> quit
""")

    def run(self):
        print(f"{self.name} is ready.")
        print("Put your study files inside the 'materials' folder.")
        self.help()

        while True:
            try:
                cmd = input("\nYou: ").strip()
            except KeyboardInterrupt:
                print("\nPOOH: Bye.")
                break

            if not cmd:
                continue

            if cmd.lower() in ["exit", "quit"]:
                print("POOH: Bye.")
                break

            elif cmd.lower() == "help":
                self.help()

            elif cmd.lower() == "reload":
                self.load_materials()
                self.build_index()
                print("POOH: Materials reloaded.")

            elif cmd.lower().startswith("teach "):
                question = cmd[6:].strip()
                print(self.explain_story_style(question))

            elif cmd.lower().startswith("addmaterial "):
                file_path = cmd[len("addmaterial "):].strip()
                self.add_material_file(file_path)

            elif cmd.lower().startswith("task add "):
                task_text = cmd[len("task add "):].strip()
                self.add_task(task_text)

            elif cmd.lower() == "task list":
                self.list_tasks()

            elif cmd.lower().startswith("task done "):
                try:
                    task_id = int(cmd[len("task done "):].strip())
                    self.complete_task(task_id)
                except ValueError:
                    print("POOH: Please give a valid task number.")

            elif cmd.lower().startswith("task delete "):
                try:
                    task_id = int(cmd[len("task delete "):].strip())
                    self.delete_task(task_id)
                except ValueError:
                    print("POOH: Please give a valid task number.")

            else:
                print("POOH: I did not understand. Type 'help'.")


if __name__ == "__main__":
    assistant = PoohAssistant()
    assistant.run()