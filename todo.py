

tasks = []

def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("✅ Task added")

def view_tasks():
    if not tasks:
        print("No tasks")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def delete_task():
    view_tasks()
    num = int(input("Enter task number to delete: "))
    if 0 < num <= len(tasks):
        tasks.pop(num - 1)
        print("✅ Task deleted")
    else:
        print("❌ Invalid number")

while True:
    print("\n1.Add 2.View 3.Delete 4.Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        delete_task()
    elif choice == '4':
        break
    else:
        print("Invalid choice")