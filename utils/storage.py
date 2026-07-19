"""
storage.py

Handles saving and loading project data.
"""

import json
import os

DATABASE = "data/database.json"


def load_data():
    """
    Load data from the JSON database.
    """

    if not os.path.exists(DATABASE):
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }

    try:
        with open(DATABASE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }


def save_data(data):
    """
    Save data to the JSON database.
    """

    with open(DATABASE, "w") as file:
        json.dump(data, file, indent=4)


def add_user(user):
    """Save a user."""

    data = load_data()
    data["users"].append(user.to_dict())
    save_data(data)


def add_project(project):
    """Save a project."""

    data = load_data()
    data["projects"].append(project.to_dict())
    save_data(data)


def add_task(task):
    """Save a task."""

    data = load_data()
    data["tasks"].append(task.to_dict())
    save_data(data)