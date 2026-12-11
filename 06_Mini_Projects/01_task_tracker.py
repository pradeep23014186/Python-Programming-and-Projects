# A small command-line task tracker
tasks = []

def show_tasks():
    if not tasks:
        print("No tasks yet.")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{index}. {task['title']} - {status}")

while True:
    print("\n1. Add task  2. Complete task  3. Show tasks  4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        title = input("Task: ").strip()
        if title:
            tasks.append({"title": title, "done": False})
    elif choice == "2":
        show_tasks()
        try:
            number = int(input("Task number: "))
            if 1 <= number <= len(tasks):
                tasks[number - 1]["done"] = True
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number.")
    elif choice == "3":
        show_tasks()
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
