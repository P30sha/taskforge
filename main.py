from datetime import datetime

from app.enums import Priority, Status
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
    print("11. Filter by Status")
    print("12. Filter by Priority")
    print("13. Sort by Title")
    print("14. Sort by Priority")
    print("15. Sort by Due Date")
    print("16. Dashboard")
    print("17. Permanent Delete")
    print("0. Exit")


def choose_priority() -> Priority:
    print("\nPriority")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    print("4. Critical")

    mapping = {
        "1": Priority.LOW,
        "2": Priority.MEDIUM,
        "3": Priority.HIGH,
        "4": Priority.CRITICAL,
    }

    return mapping.get(input("Select: ").strip(), Priority.MEDIUM)


def choose_status() -> Status:
    print("\nStatus")
    print("1. Pending")
    print("2. Completed")
    print("3. Archived")
    print("4. Deleted")

    mapping = {
        "1": Status.PENDING,
        "2": Status.COMPLETED,
        "3": Status.ARCHIVED,
        "4": Status.DELETED,
    }

    return mapping.get(input("Select: ").strip(), Status.PENDING)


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


def main():
    service = TaskService()

    while True:
        print_menu()

        choice = input("\nChoice: ").strip()

        if choice == "1":
            task = service.create_task(
                title=input("Title: ").strip(),
                description=input("Description: ").strip(),
                priority=choose_priority(),
                category=input("Category: ").strip() or "General",
                due_date=read_due_date(),
            )

            print(f"\nTask #{task.id} created.")

        elif choice == "2":
            show_tasks(service.get_active_tasks())

        elif choice == "3":
            task_id = int(input("Task ID: "))

            if service.edit_task(
                task_id,
                input("New Title: ").strip(),
                input("New Description: ").strip(),
                choose_priority(),
                input("New Category: ").strip(),
                read_due_date(),
            ):
                print("\nTask updated.")
            else:
                print("\nTask not found.")

        elif choice == "4":
            service.complete_task(int(input("Task ID: ")))

        elif choice == "5":
            service.delete_task(int(input("Task ID: ")))

        elif choice == "6":
            service.restore_task(int(input("Task ID: ")))

        elif choice == "7":
            service.archive_task(int(input("Task ID: ")))

        elif choice == "8":
            show_tasks(service.get_completed_tasks())

        elif choice == "9":
            show_tasks(service.get_deleted_tasks())

        elif choice == "10":
            show_tasks(service.search_tasks(input("Search: ")))

        elif choice == "11":
            show_tasks(service.filter_by_status(choose_status()))

        elif choice == "12":
            show_tasks(service.filter_by_priority(choose_priority()))

        elif choice == "13":
            show_tasks(service.sort_by_title())

        elif choice == "14":
            show_tasks(service.sort_by_priority())

        elif choice == "15":
            show_tasks(service.sort_by_due_date())
        
        elif choice == "16":
            dashboard = service.get_dashboard()

            print()
            for key, value in dashboard.items():
                print(f"{key.capitalize()}: {value}")

        elif choice == "17":
            task_id = int(input("Task ID: "))

            if service.permanent_delete_task(task_id):
                print("\nTask permanently deleted.")
            else:
                print("\nTask not found.")

        elif choice == "0":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice.")


if __name__ == "__main__":
    main()