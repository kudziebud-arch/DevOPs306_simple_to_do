"""Task storage: keeps tasks in a JSON file."""
import json
from datetime import datetime
from pathlib import Path

DEFAULT_FILE = Path.home() / ".todo_app.json"


class TodoList:
    def __init__(self, file=DEFAULT_FILE):
        self.file = Path(file)
        self.tasks = self._load()

    def _load(self):
        if not self.file.exists():
            return []
        try:
            return json.loads(self.file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []

    def _save(self):
        self.file.write_text(json.dumps(self.tasks, indent=2), encoding="utf-8")

    def _find(self, task_id):
        for t in self.tasks:
            if t["id"] == task_id:
                return t
        raise ValueError(f"No task with id {task_id}.")

    def add(self, title, priority="medium"):
        next_id = max((t["id"] for t in self.tasks), default=0) + 1
        task = {
            "id": next_id,
            "title": title,
            "priority": priority,
            "done": False,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
        self.tasks.append(task)
        self._save()
        return task

    def list(self, show="all"):
        if show == "pending":
            return [t for t in self.tasks if not t["done"]]
        if show == "done":
            return [t for t in self.tasks if t["done"]]
        return list(self.tasks)

    def complete(self, task_id):
        task = self._find(task_id)
        task["done"] = True
        self._save()
        return task

    def edit(self, task_id, title):
        task = self._find(task_id)
        task["title"] = title
        self._save()
        return task

    def delete(self, task_id):
        task = self._find(task_id)
        self.tasks.remove(task)
        self._save()
        return task

    def clear_done(self):
        removed = len([t for t in self.tasks if t["done"]])
        self.tasks = [t for t in self.tasks if not t["done"]]
        self._save()
        return removed
