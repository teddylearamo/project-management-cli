"""
user.py

Defines the User class.
"""

from models.person import Person


class User(Person):
    """Represents a system user."""

    def __init__(self, name, email):
        """
        Initialize a User object.

        Args:
            name (str): User's name.
            email (str): User's email.
        """
        super().__init__(name, email)
        self.projects = []

    def add_project(self, project):
        """
        Add a project to the user.

        Args:
            project (Project): Project object.
        """
        self.projects.append(project)

    def remove_project(self, project_title):
        """
        Remove a project by title.
        """
        self.projects = [
            project for project in self.projects
            if project.title != project_title
        ]

    def to_dict(self):
        """
        Convert user to dictionary.
        """
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [project.title for project in self.projects]
        }

    def __str__(self):
        """
        String representation.
        """
        return (
            f"User ID: {self.id}\n"
            f"Name: {self.name}\n"
            f"Email: {self.email}\n"
            f"Projects: {len(self.projects)}"
        )