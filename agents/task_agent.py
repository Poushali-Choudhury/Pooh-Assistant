import json
from pathlib import Path
from datetime import datetime


class TaskAgent:
    def __init__(self, tasks_file="data/tasks.json"):
        self.tasks_file = Path(tasks_file)

        if not self.tasks_file.exists():
            with open(self.tasks_file, "w") as f:
                json.dump([], f)

    def load_tasks(self):

        with open(self.tasks_file, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_tasks(self, tasks):

        with open(self.tasks_file, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2)

    def add_task(self, text):

        tasks = self.load_tasks()

        task = {
            "id": len(tasks) + 1,
            "text": text,
            "done": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        tasks.append(task)

        self.save_tasks(tasks)

        return "Task added successfully."

    def get_tasks(self):

        return self.load_tasks()