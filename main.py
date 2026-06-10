from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress

# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            try:
                task = add_task(title, description, due_date)
                print(f"Task added successfully: {task['title']}")
            except Exception as error:
                print(f"Error adding task: {error}")

        elif choice == "2":
            pending = view_pending_tasks()
            if not pending:
                print("No pending tasks to complete.")
                continue
            for idx, task in enumerate(pending, start=1):
                print(f"{idx}. {task['title']} (due {task['due_date']})")
            try:
                task_index = int(input("Enter the pending task number to mark complete: "))
                completed_task = mark_task_as_complete(task_index)
                print(f"Task marked as complete: {completed_task['title']}")
            except Exception as error:
                print(f"Error marking task complete: {error}")

        elif choice == "3":
            pending = view_pending_tasks()
            if not pending:
                print("No pending tasks.")
            else:
                print("Pending tasks:")
                for idx, task in enumerate(pending, start=1):
                    print(f"{idx}. {task['title']} - due {task['due_date']}")

        elif choice == "4":
            progress = calculate_progress()
            print(f"Progress: {progress}% complete")

        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")
        
if __name__ == "__main__":
    main()
