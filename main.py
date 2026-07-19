"""
main.py

Entry point for the Project Management CLI.
"""

import argparse

from models.user import User
from models.project import Project
from models.task import Task

from utils.storage import (
    load_data,
    add_user,
    add_project,
    add_task
)

from utils.helpers import (
    display_users,
    display_projects,
    display_tasks
)


parser = argparse.ArgumentParser(
    description="Project Management CLI"
)

subparsers = parser.add_subparsers(dest="command")


# --------------------
# ADD USER
# --------------------

user_parser = subparsers.add_parser("add-user")
user_parser.add_argument("--name", required=True)
user_parser.add_argument("--email", required=True)


# --------------------
# LIST USERS
# --------------------

subparsers.add_parser("list-users")


# --------------------
# ADD PROJECT
# --------------------

project_parser = subparsers.add_parser("add-project")

project_parser.add_argument("--title", required=True)
project_parser.add_argument("--description", required=True)
project_parser.add_argument("--due-date", required=True)


# --------------------
# LIST PROJECTS
# --------------------

subparsers.add_parser("list-projects")


# --------------------
# ADD TASK
# --------------------

task_parser = subparsers.add_parser("add-task")

task_parser.add_argument("--title", required=True)
task_parser.add_argument(
    "--assigned-to",
    default="Unassigned"
)


# --------------------
# LIST TASKS
# --------------------

subparsers.add_parser("list-tasks")


args = parser.parse_args()


if args.command == "add-user":

    user = User(args.name, args.email)
    add_user(user)

    print("User added successfully!")


elif args.command == "list-users":

    data = load_data()
    display_users(data["users"])


elif args.command == "add-project":

    project = Project(
        args.title,
        args.description,
        args.due_date
    )

    add_project(project)

    print("Project added successfully!")


elif args.command == "list-projects":

    data = load_data()
    display_projects(data["projects"])


elif args.command == "add-task":

    task = Task(
        args.title,
        args.assigned_to
    )

    add_task(task)

    print("Task added successfully!")


elif args.command == "list-tasks":

    data = load_data()
    display_tasks(data["tasks"])
    
else:

    parser.print_help()