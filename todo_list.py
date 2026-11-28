tasks = []
def add_task():
    task = input("Enter new task: ")
    tasks.append({"task": task, "status": "Pending"})
    print("Task added successfully!")
def view_tasks():
    if not tasks:
        print("No tasks found!")
    else:
        print("\nYour To-Do List:")
        for i, t in enumerate(tasks, 1):
            print(i, ".", t["task"], "-", t["status"])
def update_task():
    view_tasks()
    if tasks:
        try:
            n = int(input("Enter task number to update: "))
            if 1 <= n <= len(tasks):
                tasks[n-1]["task"] = input("Enter updated task: ")
                print("Task updated successfully!")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number")
def delete_task():
    view_tasks()
    if tasks:
        try:
            n = int(input("Enter task number to delete: "))
            if 1 <= n <= len(tasks):
                tasks.pop(n-1)
                print("Task deleted successfully")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number")
def complete_task():
    view_tasks()
    if tasks:
        try:
            n = int(input("Enter task number to complete:"))
            if 1 <= n <= len(tasks):
                tasks[n-1]["status"] = "Completed"
                print("Task marked as completed")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number!")
while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Complete Task")
    print("6. Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        complete_task()
    elif choice == "6":
        print("Thank you for using To-Do List")
        break
    else:
        print("Invalid choice! Please try again")




                