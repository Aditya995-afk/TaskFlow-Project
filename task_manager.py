"""Functions for creating, reading, updating, deleting and searching tasks."""
import csv
import os
import uuid
from datetime import datetime

class TaskManager:
    FIELDS = ["task_id", "title", "description", "category", "priority",
              "due_date", "status", "created_at", "completed_at"]

    def __init__(self, file_path="tasks.csv"):
        self.file_path = file_path
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=self.FIELDS)
                writer.writeheader()

    def _read_all(self):
        with open(self.file_path, "r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))

    def _write_all(self, tasks):
        with open(self.file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=self.FIELDS)
            writer.writeheader()
            writer.writerows(tasks)

    @staticmethod
    def _validate(title, category, priority, due_date, status="Pending"):
        if not title.strip():
            raise ValueError("Task title cannot be empty.")
        if not category.strip():
            raise ValueError("Category cannot be empty.")
        if priority.capitalize() not in ("High", "Medium", "Low"):
            raise ValueError("Priority must be High, Medium or Low.")
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Due date must use YYYY-MM-DD format.")
        if status.capitalize() not in ("Pending", "Completed"):
            raise ValueError("Status must be Pending or Completed.")

    def add_task(self, title, description, category, priority, due_date):
        self._validate(title, category, priority, due_date)
        tasks = self._read_all()
        task = {
            "task_id": uuid.uuid4().hex[:8].upper(),
            "title": title.strip(),
            "description": description.strip(),
            "category": category.strip().title(),
            "priority": priority.capitalize(),
            "due_date": due_date,
            "status": "Pending",
            "created_at": datetime.now().strftime("%Y-%m-%d"),
            "completed_at": ""
        }
        tasks.append(task)
        self._write_all(tasks)
        return task

    def update_task(self, task_id, title, description, category, priority, due_date, status):
        self._validate(title, category, priority, due_date, status)
        tasks = self._read_all()
        found = False
        for task in tasks:
            if task["task_id"].upper() == task_id.upper():
                old_status = task["status"]
                task.update({
                    "title": title.strip(), "description": description.strip(),
                    "category": category.strip().title(), "priority": priority.capitalize(),
                    "due_date": due_date, "status": status.capitalize()
                })
                if task["status"] == "Completed" and old_status != "Completed":
                    task["completed_at"] = datetime.now().strftime("%Y-%m-%d")
                elif task["status"] == "Pending":
                    task["completed_at"] = ""
                found = True
                break
        if found:
            self._write_all(tasks)
        else:
            raise ValueError("Task ID not found.")

    def delete_task(self, task_id):
        tasks = self._read_all()
        remaining = [task for task in tasks if task["task_id"].upper() != task_id.upper()]
        if len(remaining) == len(tasks):
            return False
        self._write_all(remaining)
        return True

    def get_task(self, task_id):
        for task in self._read_all():
            if task["task_id"].upper() == task_id.upper():
                return task
        return None

    def display_tasks(self, tasks=None):
        tasks = self._read_all() if tasks is None else tasks
        if not tasks:
            print("No tasks to display.")
            return
        print("\n{:<10} {:<22} {:<13} {:<9} {:<12} {}".format(
            "ID", "TITLE", "CATEGORY", "PRIORITY", "STATUS", "DUE DATE"))
        print("-" * 88)
        for t in tasks:
            print("{:<10} {:<22} {:<13} {:<9} {:<12} {}".format(
                t["task_id"], t["title"][:21], t["category"][:12],
                t["priority"], t["status"], t["due_date"]))

    def search_tasks(self, query):
        q = query.casefold()
        matches = [t for t in self._read_all()
                   if any(q in t[field].casefold()
                          for field in ("title", "category", "priority", "status"))]
        self.display_tasks(matches)
        return matches
