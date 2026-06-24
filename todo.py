import json
import os

FILE_NAME = "tasks.json"


class Task:
    def __init__(self, title, description, category, completed=False):
        self.title = title
        self.description = description
        self.category = category
        self.completed = completed

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "completed": self.completed
        }


# ------------------------------
# File Handling Functions
# ------------------------------

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            return [Task(**task) for task in data]
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump([task.to_dict() for task in tasks], file, indent=4)


# ------------------------------
# Task Operations
# ------------------------------

def add_task(tasks):
    title = input("Enter Task Title: ")
    description = input("Enter Description: ")
    category = input("Enter Category (Work/Personal/Urgent): ")

    task = Task(title, description, category)
    tasks.append(task)

    save_tasks(tasks)
    print("\n✅ Task Added Successfully!\n")


def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.\n")
        return

    print("\n========== TASK LIST ==========")

    for i, task in enumerate(tasks, start=1):
        status = "✔ Completed" if task.completed else "✘ Pending"

        print(f"\nTask {i}")
        print(f"Title       : {task.title}")
        print(f"Description : {task.description}")
        print(f"Category    : {task.category}")
        print(f"Status      : {status}")

    print("\n===============================\n")


def mark_completed(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        index = int(input("Enter Task Number to Mark Completed: ")) - 1

        if 0 <= index < len(tasks):
            tasks[index].completed = True
            save_tasks(tasks)
            print("\n✅ Task Marked as Completed!\n")
        else:
            print("Invalid Task Number.")

    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        index = int(input("Enter Task Number to Delete: ")) - 1

        if 0 <= index < len(tasks):
            deleted = tasks.pop(index)
            save_tasks(tasks)
            print(f"\n🗑 Task '{deleted.title}' Deleted Successfully!\n")
        else:
            print("Invalid Task Number.")

    except ValueError:
        print("Please enter a valid number.")


def edit_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        index = int(input("Enter Task Number to Edit: ")) - 1

        if 0 <= index < len(tasks):

            print("\nLeave blank to keep existing value.\n")

            title = input(f"New Title ({tasks[index].title}): ")
            description = input(
                f"New Description ({tasks[index].description}): ")
            category = input(f"New Category ({tasks[index].category}): ")

            if title:
                tasks[index].title = title

            if description:
                tasks[index].description = description

            if category:
                tasks[index].category = category

            save_tasks(tasks)

            print("\n✅ Task Updated Successfully!\n")

        else:
            print("Invalid Task Number.")

    except ValueError:
        print("Please enter a valid number.")


# ------------------------------
# Main Menu
# ------------------------------

def main():
    tasks = load_tasks()

    while True:
        print("\n========== TO-DO LIST ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Edit Task")
        print("4. Mark Task as Completed")
        print("5. Delete Task")
        print("6. Exit")
        print("================================")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            edit_task(tasks)

        elif choice == "4":
            mark_completed(tasks)

        elif choice == "5":
            delete_task(tasks)

        elif choice == "6":
            save_tasks(tasks)
            print("\nThank you for using To-Do List Application!")
            break

        else:
            print("\n❌ Invalid Choice. Try Again.\n")


if __name__ == "__main__":
    main()