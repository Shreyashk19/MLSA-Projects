# Smart To-Do List Pro
# Add, delete, view tasks and mark completed
# Add priority High Medium Low
# Save and load tasks from JSON file
# Creative feature: search task by keyword
import json

tasks = []
FILE_NAME = "tasks.json"

def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file)

def load_tasks():
    global tasks
    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []

def add_task():
    name = input("Enter task name: ")
    priority = input("Enter priority High/Medium/Low: ")

    task = {
        "name": name,
        "priority": priority,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks()
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Task List ---")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task['name']} | Priority: {task['priority']} | Status: {task['status']}")

def delete_task():
    view_tasks()

    if not tasks:
        return

    index = int(input("Enter task number to delete: "))

    if 1 <= index <= len(tasks):
        tasks.pop(index - 1)
        save_tasks()
        print("Task deleted successfully!")
    else:
        print("Invalid task number.")

def mark_completed():
    view_tasks()

    if not tasks:
        return

    index = int(input("Enter task number to mark completed: "))

    if 1 <= index <= len(tasks):
        tasks[index - 1]["status"] = "Completed"
        save_tasks()
        print("Task marked as completed!")
    else:
        print("Invalid task number.")

def search_task():
    keyword = input("Enter keyword to search: ").lower()

    found = False
    for task in tasks:
        if keyword in task["name"].lower():
            print(f"{task['name']} | Priority: {task['priority']} | Status: {task['status']}")
            found = True

    if not found:
        print("No matching task found.")

def menu():
    load_tasks()

    while True:
        print("\n--- Smart To-Do List Pro ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task Completed")
        print("5. Search Task")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            mark_completed()
        elif choice == "5":
            search_task()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")

menu()