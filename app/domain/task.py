from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from app.enums import Priority, Status


@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    status: Status = Status.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    due_date: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    is_deleted: bool = False

    def complete(self) -> None:
        self.status = Status.COMPLETED
        self.completed_at = datetime.now()
        self.updated_at = datetime.now()

    def archive(self) -> None:
        self.status = Status.ARCHIVED
        self.updated_at = datetime.now()

    def delete(self) -> None:
        self.is_deleted = True
        self.status = Status.DELETED
        self.updated_at = datetime.now()

    def restore(self) -> None:
        self.is_deleted = False
        self.status = Status.PENDING
        self.updated_at = datetime.now()

    def update_title(self, title: str) -> None:
        self.title = title.strip()
        self.updated_at = datetime.now()

    def update_description(self, description: str) -> None:
        self.description = description.strip()
        self.updated_at = datetime.now()

    def update_priority(self, priority: Priority) -> None:
        self.priority = priority
        self.updated_at = datetime.now()

    @property
    def is_completed(self) -> bool:
        return self.status == Status.COMPLETED

    def __str__(self) -> str:
        return (
            f"[{self.id}] "
            f"{self.title} "
            f"({self.priority.value}) "
            f"- {self.status.value}"
        )