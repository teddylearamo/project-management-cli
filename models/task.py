"""
task.py

Defines the Task class.
"""


class Task:
    """Represents a project task."""

    id_counter = 1

    def __init__(self, title, assigned_to="Unassigned"):
        """
        Initialize a Task.

        Args:
            title (str): Task title.
            assigned_to (str): Assigned user.
        """
        self.id = Task.id_counter
        Task.id_counter += 1

        self.title = title
        self.assigned_to = assigned_to
        self.status = "Pending"

    def mark_complete(self):
        """
        Mark the task as completed.
        """
        self.status = "Completed"

    def to_dict(self):
        """
        Convert task to dictionary.
        """
        return {
            "id": self.id,
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status
        }

    def __str__(self):
        """
        String representation.
        """
        return (
            f"[{self.id}] {self.title}\n"
            f"Assigned To: {self.assigned_to}\n"
            f"Status: {self.status}"
        )