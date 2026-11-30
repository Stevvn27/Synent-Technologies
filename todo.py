def show_menu():
    print("\n" + "=" * 40)
    print("      SYNENT PYTHON TASK 3: TO-DO LIST MANAGER")
    print("=" * 40)
    print("  1. View Tasks")
    print("  2. Add Task")
    print("  3. Delete Task")
    print("  4. Exit")
    print("-" * 40)

def todo_list_app():
    tasks = []

    while True:
        show_menu()
        choice = input("Select an option (1-4): ").strip()

        if choice == '1':
            print("\n--- YOUR TO-DO LIST ---")
            if not tasks:
                print("Your to-do list is currently empty.")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"  {index}. {task}")
            print("-" * 23)

        elif choice == '2':
            task_name = input("\nEnter the task description: ").strip()
            if task_name:
                tasks.append(task_name)
                print(f"✅ Task added successfully: '{task_name}'")
            else:
                print("⚠️ Task description cannot be empty.")

        elif choice == '3':
            if not tasks:
                print("\n⚠️ No tasks available to delete.")
                continue

            print("\n--- CURRENT TASKS ---")
            for index, task in enumerate(tasks, start=1):
                print(f"  {index}. {task}")
            print("-" * 21)

            try:
                task_num = int(input("Enter the task number to delete: "))
                if 1 <= task_num <= len(tasks):
                    removed_task = tasks.pop(task_num - 1)
                    print(f"🗑️ Deleted task: '{removed_task}'")
                else:
                    print("⚠️ Invalid task number. Please choose a valid number from the list.")
            except ValueError:
                print("⚠️ Invalid input. Please enter a valid number.")

        elif choice == '4':
            print("\nExiting To-Do List application. Good luck with Task 3!")
            break
        else:
            print("⚠️ Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    todo_list_app()