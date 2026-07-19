# Project Management CLI

## Overview

Project Management CLI is a command-line application built with Python that allows users to manage projects, users, and tasks. The application stores all data in a JSON file, making it simple to save and retrieve information without using a database.

This project demonstrates object-oriented programming principles, file handling, modular programming, and command-line interface development using Python.

---

## Features

- Add new users
- View all users
- Add new projects
- View all projects
- Add new tasks
- View all tasks
- Store data permanently in a JSON database
- Display information in formatted tables using the Rich library

---

## Project Structure

```
project-management-cli/
│
├── data/
│   └── database.json
│
├── models/
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   ├── task.py
│   └── __init__.py
│
├── utils/
│   ├── helpers.py
│   ├── storage.py
│   └── __init__.py
│
├── tests/
│   ├── test_user.py
│   ├── test_project.py
│   └── test_task.py
│
├── main.py
├── requirements.txt
├── Pipfile
└── README.md
```

---

## Technologies Used

- Python 3
- argparse
- JSON
- Rich

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
cd project-management-cli
```

### Install dependencies

Using pip:

```bash
pip install -r requirements.txt
```

Or using Pipenv:

```bash
pipenv install
pipenv shell
```

---

## How the Application Works

The application uses Object-Oriented Programming to represent different entities.

### Person

The `Person` class is the base class that stores common user information such as:

- ID
- Name
- Email

### User

The `User` class inherits from `Person` and represents a system user.

### Project

The `Project` class stores:

- Project ID
- Title
- Description
- Due Date

### Task

The `Task` class stores:

- Task ID
- Title
- Assigned User
- Status

---

## Data Storage

All application data is stored inside:

```
data/database.json
```

The storage utility is responsible for:

- Loading data from the JSON file
- Saving data back to the JSON file
- Adding users
- Adding projects
- Adding tasks

---

## Command Line Usage

### Add a User

```bash
python main.py add-user --name "John Doe" --email "john@example.com"
```

### List Users

```bash
python main.py list-users
```

### Add a Project

```bash
python main.py add-project --title "Website" --description "Company Website" --due-date "2026-08-30"
```

### List Projects

```bash
python main.py list-projects
```

### Add a Task

```bash
python main.py add-task --title "Design Homepage" --assigned-to "John Doe"
```

### List Tasks

```bash
python main.py list-tasks
```

---

## Code Explanation

### main.py

The main entry point of the application.

Responsibilities include:

- Creating the command-line interface using `argparse`
- Parsing user commands
- Creating User, Project, and Task objects
- Calling storage functions
- Displaying stored information

---

### storage.py

Handles all interactions with the JSON database.

Functions include:

- Loading existing data
- Saving updated data
- Adding users
- Adding projects
- Adding tasks

---

### helpers.py

Contains helper functions that display data using Rich tables.

Functions include:

- Display Users
- Display Projects
- Display Tasks

---

### Models

The application uses separate model classes to represent different objects.

- Person
- User
- Project
- Task

Each model includes methods for converting objects into dictionaries that can be stored in JSON format.

---

## Example Workflow

1. Create a user.
2. Create a project.
3. Create a task.
4. Assign the task to a user.
5. List all stored information.

All data is automatically saved inside the JSON database.

---

## Learning Objectives

This project demonstrates:

- Object-Oriented Programming (OOP)
- Inheritance
- Encapsulation
- File handling with JSON
- Python modules and packages
- Command-line applications
- Data persistence
- Code organization
- Using external libraries (Rich)

---

## Author

**Teddy Learamo**

Project developed as part of a Python OOP LEARNING EXCERCISE