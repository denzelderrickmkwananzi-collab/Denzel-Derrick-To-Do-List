todolist = []

def add_task(task):
    todolist.append(task)
    print(f"Added: {task}")

def remove_task(task):
    if task in todolist:
        todolist.remove(task)
        print(f"Removed: {task}")
    else:
        print("Task not found")

def view_tasks():
    if todolist:
        print("To-Do List:")
        for task in todolist:
            print("-", task)
    else:
        print("No tasks in the list.")

while True:
    print("\nTo-Do List Manager")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. View Tasks")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter task: ")
        add_task(task)
    elif choice == "2":
        task = input("Enter task to remove: ")
        remove_task(task)
    elif choice == "3":
        view_tasks()
    elif choice == "4":
        print("Exiting To-Do List Manager.")
        break
    else:
        print("Invalid option. Please try again.")