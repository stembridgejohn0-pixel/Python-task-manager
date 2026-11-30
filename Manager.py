# Simple Task Manager in Python
tasks = []

def show_tasks():
    if not tasks:
        print("No tasks yet.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task():
    task = input("Enter new task: ")
    tasks.append(task)
    print("Task added!")

while True:
    print("\n1. View Tasks | 2. Add Task | 3. Exit")
    choice = input("Choose: ")
    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        break
    else:
        print("Invalid choice, try again.")
