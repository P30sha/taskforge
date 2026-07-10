from enum import Enum


class Status(Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"
    ARCHIVED = "Archived"
    DELETED = "Deleted"

    def __str__(self) -> str:
        return self.value