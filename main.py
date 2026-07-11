from datetime import datetime

from app.enums import Priority
from app.services import TaskService


def print_menu() -> None:
    print("\n========== TaskForge ==========")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Edit Task")
    print("4. Complete Task")
    print("5. Delete Task")
    print("6. Restore Task")
    print("7. Archive Task")
    print("8. Show Completed Tasks")
    print("9. Show Deleted Tasks")
    print("10. Search Tasks")
    print("0. Exit")


def choose_priority() -> Priority:
    print("\nPriority")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    print("4. Critical")

    choice = input("Select: ").strip()

    mapping = {
        "1": Priority.LOW,
        "2": Priority.MEDIUM,
        "3": Priority.HIGH,
        "4": Priority.CRITICAL,
    }

    return mapping.get(choice, Priority.MEDIUM)


def read_due_date():
    value = input("Due Date (YYYY-MM-DD HH:MM) [Enter to skip]: ").strip()

    if not value:
        return None

    try:
        return datetime.strptime(value, "%Y-%m-%d %H:%M")
    except ValueError:
        print("Invalid date format.")
        return None


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
        return

    print()

    for task in tasks:
        print(task)


def main() -> None:
    service = TaskService()

    while True:
        print_menu()

        choice = input("\nChoice: ").strip()

        if choice == "1":
            title = input("Title: ").strip()
            description = input("Description: ").strip()
            category = input("Category: ").strip() or "General"
            priority = choose_priority()
            due_date = read_due_date()

            task = service.create_task(
                title=title,
                description=description,
                priority=priority,
                category=category,
                due_date=due_date,
            )

            print(f"\nTask #{task.id} created.")

        elif choice == "2":
            show_tasks(service.get_active_tasks())

        elif choice == "3":
            task_id = int(input("Task ID: "))

            title = input("New Title: ").strip()
            description = input("New Description: ").strip()
            category = input("New Category: ").strip()
            priority = choose_priority()
            due_date = read_due_date()

            if service.edit_task(
                task_id=task_id,
                title=title,
                description=description,
                priority=priority,
                category=category,
                due_date=due_date,
            ):
                print("\nTask updated.")
            else:
                print("\nTask not found.")

        elif choice == "4":
            task_id = int(input("Task ID: "))

            if service.complete_task(task_id):
                print("\nTask completed.")
            else:
                print("\nTask not found.")

        elif choice == "5":
            task_id = int(input("Task ID: "))

            if service.delete_task(task_id):
                print("\nTask deleted.")
            else:
                print("\nTask not found.")

        elif choice == "6":
            task_id = int(input("Task ID: "))

            if service.restore_task(task_id):
                print("\nTask restored.")
            else:
                print("\nTask not found.")

        elif choice == "7":
            task_id = int(input("Task ID: "))

            if service.archive_task(task_id):
                print("\nTask archived.")
            else:
                print("\nTask not found.")

        elif choice == "8":
            show_tasks(service.get_completed_tasks())

        elif choice == "9":
            show_tasks(service.get_deleted_tasks())

        elif choice == "10":
            keyword = input("Search: ").strip()
            show_tasks(service.search_tasks(keyword))

        elif choice == "0":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice.")


if __name__ == "__main__":
    main()