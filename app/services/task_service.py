from __future__ import annotations

from typing import List, Optional

from app.domain import Task
from app.enums import Priority
from app.storage.csv_storage import CSVStorage


class TaskService:
    def __init__(self, storage: Optional[CSVStorage] = None) -> None:
        self.storage = storage or CSVStorage()
        self.tasks: List[Task] = self.storage.load_tasks()

    def _next_id(self) -> int:
        if not self.tasks:
            return 1
        return max(task.id for task in self.tasks) + 1

    def save(self) -> None:
        self.storage.save_tasks(self.tasks)

    def get_all_tasks(self) -> List[Task]:
        return self.tasks

    def create_task(
        self,
        title: str,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
    ) -> Task:
        task = Task(
            id=self._next_id(),
            title=title,
            description=description,
            priority=priority,
        )

        self.tasks.append(task)
        self.save()

        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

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