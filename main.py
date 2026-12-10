"""TaskFlow - Productivity Management System
Run with: python main.py
Dependencies: pandas, matplotlib
"""
from task_manager import TaskManager
from analytics import ProductivityAnalytics

def show_menu():
    print("\n" + "=" * 48)
    print("             TASKFLOW PRODUCTIVITY SYSTEM")
    print("=" * 48)
    print("1. Add task")
    print("2. View all tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Search tasks")
    print("6. Productivity summary")
    print("7. Generate charts")
    print("8. Exit")
    print("-" * 48)

def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: this field cannot be empty.")

def main():
    manager = TaskManager()
    analytics = ProductivityAnalytics(manager.file_path)

    print("\nWelcome to TaskFlow!")
    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()
        try:
            if choice == "1":
                title = get_non_empty("Task title: ")
                description = input("Description (optional): ").strip()
                category = get_non_empty("Category (Study/Personal/Work/Health/Other): ")
                priority = get_non_empty("Priority (High/Medium/Low): ").capitalize()
                due_date = get_non_empty("Due date (YYYY-MM-DD): ")
                manager.add_task(title, description, category, priority, due_date)
                print("Task added successfully.")
            elif choice == "2":
                manager.display_tasks()
            elif choice == "3":
                manager.display_tasks()
                task_id = get_non_empty("Enter task ID to update: ")
                task = manager.get_task(task_id)
                if task is None:
                    print("No task found with that ID.")
                    continue
                print("Press Enter to keep the current value.")
                title = input(f"Title [{task['title']}]: ").strip() or task["title"]
                description = input(f"Description [{task['description']}]: ").strip() or task["description"]
                category = input(f"Category [{task['category']}]: ").strip() or task["category"]
                priority = input(f"Priority [{task['priority']}]: ").strip() or task["priority"]
                due_date = input(f"Due date [{task['due_date']}]: ").strip() or task["due_date"]
                status = input(f"Status (Pending/Completed) [{task['status']}]: ").strip() or task["status"]
                manager.update_task(task_id, title, description, category, priority, due_date, status)
                print("Task updated successfully.")
            elif choice == "4":
                manager.display_tasks()
                task_id = get_non_empty("Enter task ID to delete: ")
                if manager.delete_task(task_id):
                    print("Task deleted successfully.")
                else:
                    print("No task found with that ID.")
            elif choice == "5":
                query = get_non_empty("Search by title, category, priority or status: ")
                manager.search_tasks(query)
            elif choice == "6":
                analytics.show_summary()
            elif choice == "7":
                analytics.generate_charts()
            elif choice == "8":
                print("Thank you for using TaskFlow. Goodbye!")
                break
            else:
                print("Invalid choice. Enter a number from 1 to 8.")
        except ValueError as error:
            print(f"Input error: {error}")
        except (OSError, csv.Error) as error:
            print(f"File error: {error}")
        except Exception as error:
            print(f"Unexpected error: {error}")

if __name__ == "__main__":
    import csv
    main()
