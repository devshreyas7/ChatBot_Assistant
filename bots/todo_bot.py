import json
import os

class ToDoBot:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks() # Automatically load existing tasks on startup

    def load_tasks(self):
        """Reads the JSON file and populates the task list."""
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                self.tasks = json.load(file)
        else:
            self.tasks = []

    def save_tasks(self):
        """Writes the current task list back to the JSON file."""
        with open(self.filename, "w") as file:
            json.dump(self.tasks, file, indent=4)

    # ---------- Core Operations ----------

    def add_task(self, task: str) -> str:
        self.tasks.append({"task": task, "completed": False})
        self.save_tasks()
        return "✅ Task added successfully."

    def get_all_tasks(self):
        return self.tasks

    def get_pending_tasks(self):
        return [t for t in self.tasks if not t["completed"]]

    def get_completed_tasks(self):
        return [t for t in self.tasks if t["completed"]]

    def complete_task(self, index: int) -> str:
        """Marks a task as True (completed) based on list index."""
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            self.save_tasks()
            return "✅ Task marked as completed."
        return "❌ Invalid task number."

    def remove_task(self, index: int) -> str:
        """Deletes a task from the list and updates the file."""
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            self.save_tasks()
            return "🗑 Task removed."
        return "❌ Invalid task number."