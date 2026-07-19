"""
project.py

Defines the Project class.
"""

from models.task import Task


class Project:
    """Represents a project."""

    id_counter = 1

    def __init__(self, title, description, due_date):
        self.id = Project.id_counter
        Project.id_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, title, assigned_to="Unassigned"):
        """Create and add a task."""
        task = Task(title, assigned_to)
        self.tasks.append(task)
        return task

    def complete_task(self, task_id):
        """Mark a task as completed."""
        for task in self.tasks:
            if task.id == task_id:
                task.mark_complete()
                return True
        return False

    def remove_task(self, task_id):
        """Remove a task by id."""
        self.tasks = [task for task in self.tasks if task.id != task_id]

    def to_dict(self):
        """Convert project to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    def __str__(self):
        return (
            f"Project #{self.id}\n"
            f"Title: {self.title}\n"
            f"Description: {self.description}\n"
            f"Due Date: {self.due_date}\n"
            f"Tasks: {len(self.tasks)}"
        )