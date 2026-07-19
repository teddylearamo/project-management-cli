"""
helpers.py

Utility functions for displaying users, projects and tasks.
"""

from rich.console import Console
from rich.table import Table

console = Console()


def display_users(users):
    """Display all users in a table."""

    table = Table(title="Users")

    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Email", style="yellow")

    for user in users:
        table.add_row(
            str(user["id"]),
            user["name"],
            user["email"]
        )

    console.print(table)


def display_projects(projects):
    """Display all projects."""

    table = Table(title="Projects")

    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Description")
    table.add_column("Due Date")

    for project in projects:
        table.add_row(
            str(project["id"]),
            project["title"],
            project["description"],
            project["due_date"]
        )

    console.print(table)


def display_tasks(tasks):
    """Display all tasks."""

    table = Table(title="Tasks")

    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Assigned To")
    table.add_column("Status")

    for task in tasks:
        table.add_row(
            str(task["id"]),
            task["title"],
            task["assigned_to"],
            task["status"]
        )

    console.print(table)