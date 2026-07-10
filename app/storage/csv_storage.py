from __future__ import annotations

import csv
from pathlib import Path
from datetime import datetime
from typing import List

from app.domain import Task
from app.enums import Priority, Status


class CSVStorage:
    def __init__(self, file_path: str = "data/tasks.csv") -> None:
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.file_path.exists():
            self._create_file()

    def _create_file(self) -> None:
        with self.file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(
                [
                    "id",
                    "title",
                    "description",
                    "priority",
                    "status",
                    "created_at",
                    "updated_at",
                    "due_date",
                    "completed_at",
                    "is_deleted",
                ]
            )

    def save_tasks(self, tasks: List[Task]) -> None:
        with self.file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(
                [
                    "id",
                    "title",
                    "description",
                    "priority",
                    "status",
                    "created_at",
                    "updated_at",
                    "due_date",
                    "completed_at",
                    "is_deleted",
                ]
            )

            for task in tasks:
                writer.writerow(
                    [
                        task.id,
                        task.title,
                        task.description,
                        task.priority.value,
                        task.status.value,
                        task.created_at.isoformat(),
                        task.updated_at.isoformat(),
                        task.due_date.isoformat() if task.due_date else "",
                        task.completed_at.isoformat() if task.completed_at else "",
                        task.is_deleted,
                    ]
                )

    def load_tasks(self) -> List[Task]:
        tasks: List[Task] = []

        with self.file_path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                tasks.append(
                    Task(
                        id=int(row["id"]),
                        title=row["title"],
                        description=row["description"],
                        priority=Priority(row["priority"]),
                        status=Status(row["status"]),
                        created_at=datetime.fromisoformat(row["created_at"]),
                        updated_at=datetime.fromisoformat(row["updated_at"]),
                        due_date=datetime.fromisoformat(row["due_date"])
                        if row["due_date"]
                        else None,
                        completed_at=datetime.fromisoformat(row["completed_at"])
                        if row["completed_at"]
                        else None,
                        is_deleted=row["is_deleted"] == "True",
                    )
                )

        return tasks