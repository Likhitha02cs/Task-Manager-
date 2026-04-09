import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("Error reading file. Starting with empty task list.")
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    task = {"id": len(tasks) + 1, "title": title}
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        print(f"{task['id']}. {task['title']}")

def delete_task(tasks):
    view_tasks(tasks)
    try:
        task_id = int(input("Enter task ID to delete: "))
        for task in tasks:
            if task["id"] == task_id:
                tasks.remove(task)
                save_tasks(tasks)
                print("Task deleted.")
                return
        print("Task not found.")
    except ValueError:
        print("Please enter a valid number.")

def update_task(tasks):
    view_tasks(tasks)
    try:
        task_id = int(input("Enter task ID to update: "))
        for task in tasks:
            if task["id"] == task_id:
                new_title = input("Enter new title: ").strip()
                if not new_title:
                    print("Title cannot be empty.")
                    return
                task["title"] = new_title
                save_tasks(tasks)
                print("Task updated.")
                return
        print("Task not found.")
    except ValueError:
        print("Please enter a valid number.")

def menu():
    tasks = load_tasks()
    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.")

menu()