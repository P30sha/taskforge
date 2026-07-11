from __future__ import annotations

from datetime import datetime
from typing import Optional

from app.domain import Task
from app.enums import Priority, Status
from app.storage.csv_storage import CSVStorage


class TaskService:
    def __init__(self, storage: Optional[CSVStorage] = None) -> None:
        self.storage = storage or CSVStorage()
        self.tasks = self.storage.load_tasks()

    def _next_id(self) -> int:
        return max((task.id for task in self.tasks), default=0) + 1

    def save(self) -> None:
        self.storage.save_tasks(self.tasks)

    def get_all_tasks(self) -> list[Task]:
        return self.tasks

    def get_active_tasks(self) -> list[Task]:
        return [task for task in self.tasks if not task.is_deleted]

    def get_completed_tasks(self) -> list[Task]:
        return [
            task
            for task in self.tasks
            if task.status == Status.COMPLETED
        ]

    def get_deleted_tasks(self) -> list[Task]:
        return [
            task
            for task in self.tasks
            if task.is_deleted
        ]

    def search_tasks(self, keyword: str) -> list[Task]:
        keyword = keyword.lower().strip()

        return [
            task
            for task in self.get_active_tasks()
            if keyword in task.title.lower()
            or keyword in task.description.lower()
        ]

    def filter_by_status(self, status: Status) -> list[Task]:
        return [
            task
            for task in self.get_active_tasks()
            if task.status == status
        ]

    def filter_by_priority(self, priority: Priority) -> list[Task]:
        return [
            task
            for task in self.get_active_tasks()
            if task.priority == priority
        ]

    def sort_by_title(self) -> list[Task]:
        return sorted(
            self.get_active_tasks(),
            key=lambda task: task.title.lower(),
        )

    def sort_by_priority(self) -> list[Task]:
        order = {
            Priority.CRITICAL: 0,
            Priority.HIGH: 1,
            Priority.MEDIUM: 2,
            Priority.LOW: 3,
        }

        return sorted(
            self.get_active_tasks(),
            key=lambda task: order[task.priority],
        )

    def sort_by_due_date(self) -> list[Task]:
        return sorted(
            self.get_active_tasks(),
            key=lambda task: task.due_date or datetime.max,
        )

    def get_task(self, task_id: int) -> Optional[Task]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def create_task(
        self,
        title: str,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
        category: str = "General",
        due_date: Optional[datetime] = None,
    ) -> Task:
        task = Task(
            id=self._next_id(),
            title=title,
            description=description,
            priority=priority,
            category=category,
            due_date=due_date,
        )

        self.tasks.append(task)
        self.save()

        return task

    def edit_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[Priority] = None,
        category: Optional[str] = None,
        due_date: Optional[datetime] = None,
    ) -> bool:
        task = self.get_task(task_id)

        if task is None:
            return False

        if title:
            task.update_title(title)

        if description:
            task.update_description(description)

        if priority:
            task.update_priority(priority)

        if category:
            task.update_category(category)

        if due_date:
            task.update_due_date(due_date)

        self.save()
        return True

    def complete_task(self, task_id: int) -> bool:
        task = self.get_task(task_id)

        if task is None:
            return False

        task.complete()
        self.save()
        return True

    def delete_task(self, task_id: int) -> bool:
        task = self.get_task(task_id)

        if task is None:
            return False

        task.delete()
        self.save()
        return True

    def restore_task(self, task_id: int) -> bool:
        task = self.get_task(task_id)

        if task is None:
            return False

        task.restore()
        self.save()
        return True

    def archive_task(self, task_id: int) -> bool:
        task = self.get_task(task_id)

        if task is None:
            return False

        task.archive()
        self.save()
        return True
    
    def permanent_delete_task(self, task_id: int) -> bool:
        task = self.get_task(task_id)

        if task is None:
            return False

        self.tasks.remove(task)
        self.save()
        return True

    def get_dashboard(self) -> dict[str, int]:
        return {
            "total": len(self.tasks),
            "active": len(self.get_active_tasks()),
            "completed": len(self.get_completed_tasks()),
            "deleted": len(self.get_deleted_tasks()),
            "archived": len(
                [task for task in self.tasks if task.status == Status.ARCHIVED]
            ),
            "pending": len(
                [task for task in self.tasks if task.status == Status.PENDING]
            ),
        }