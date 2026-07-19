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

def complete_task(task_id):
    """
    Mark a task as completed.
    """

    data = load_data()

    for task in data["tasks"]:
        if task["id"] == task_id:
            task["status"] = "Completed"
            save_data(data)
            return True

    return False


def delete_task(task_id):
    """
    Delete a task.
    """

    data = load_data()

    original_length = len(data["tasks"])

    data["tasks"] = [
        task for task in data["tasks"]
        if task["id"] != task_id
    ]

    save_data(data)

    return len(data["tasks"]) < original_length


def search_users(keyword):
    """
    Search users by name.
    """

    data = load_data()

    return [
        user for user in data["users"]
        if keyword.lower() in user["name"].lower()
    ]


def search_projects(keyword):
    """
    Search projects by title.
    """

    data = load_data()

    return [
        project for project in data["projects"]
        if keyword.lower() in project["title"].lower()
    ]