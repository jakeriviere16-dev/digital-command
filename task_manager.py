import json
import os

FILE = "tasks.json"

def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    with open(FILE, "w") as file:
        json.dump(tasks, file, indent=4)

tasks = load_tasks()

while True:
    print("\n=== DIGITAL TASK MANAGER ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({"task": task, "done": False})
        save_tasks(tasks)
        print("Task saved.")

    elif choice == "2":
        for i, task in enumerate(tasks):
            status = "DONE" if task["done"] else "PENDING"
            print(i + 1, task["task"], "-", status)

    elif choice == "3":
        for i, task in enumerate(tasks):
            print(i + 1, task["task"])

        try:
            number = int(input("Task number: ")) - 1
            if 0 <= number < len(tasks):
                tasks[number]["done"] = True
                save_tasks(tasks)
                print("Task completed.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number.")

    elif choice == "4":
        print("COMMAND CENTRE OFFLINE.")
        break

    else:
        print("Invalid selection.")
0

