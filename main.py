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
    print("0. Exit")


def choose_priority() -> Priority:
    print("\nPriority:")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    print("4. Critical")

    choice = input("Select: ").strip()

    priorities = {
        "1": Priority.LOW,
        "2": Priority.MEDIUM,
        "3": Priority.HIGH,
        "4": Priority.CRITICAL,
    }

    return priorities.get(choice, Priority.MEDIUM)


def main() -> None:
    service = TaskService()

    while True:
        print_menu()

        choice = input("\nChoice: ").strip()

        if choice == "1":
            title = input("Title: ").strip()
            description = input("Description: ").strip()
            priority = choose_priority()

            task = service.create_task(title, description, priority)

            print(f"\nTask #{task.id} created.")

        elif choice == "2":
            tasks = service.get_all_tasks()

            if not tasks:
                print("\nNo tasks found.")
                continue

            print()

            for task in tasks:
                print(task)

        elif choice == "3":
            task_id = int(input("Task ID: "))
            title = input("New title: ").strip()
            description = input("New description: ").strip()
            priority = choose_priority()

            if service.edit_task(task_id, title, description, priority):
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

        elif choice == "0":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice.")


if __name__ == "__main__":
    main()