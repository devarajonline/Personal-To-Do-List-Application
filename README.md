# Personal To-Do List Application

## Project Overview

The Personal To-Do List Application is a Python-based command-line application that helps users organize and manage their daily tasks efficiently. The application allows users to create, view, edit, complete, and delete tasks while storing all task information in a local JSON file for persistence.

This project demonstrates the use of Python programming concepts such as object-oriented programming, file handling, JSON data storage, and user interaction through a command-line interface.

---

## Features

### Task Management
- Add new tasks with title, description, and category.
- View all existing tasks.
- Edit task details.
- Mark tasks as completed.
- Delete tasks.

### Task Categorization
Tasks can be categorized into:
- Work
- Personal
- Urgent
- Any custom category

### Data Persistence
- Tasks are stored in a local JSON file (`tasks.json`).
- Data remains available even after closing the application.

### User-Friendly Interface
- Simple menu-driven command-line interface.
- Clear prompts and feedback messages for user actions.

---

## Technologies Used

- Python 3.x
- JSON File Handling
- Object-Oriented Programming (OOP)

---

## Project Structure

```text
todo_app/
│
├── todo.py          # Main application file
├── tasks.json       # Stores task data
└── README.md        # Project documentation