from datetime import datetime

from app.domain import Task
from app.enums import Priority, Status


def test_create_task():
    task = Task(
        id=1,
        title="Learn Python",
        priority=Priority.HIGH,
    )

    assert task.id == 1
    assert task.title == "Learn Python"
    assert task.priority == Priority.HIGH
    assert task.status == Status.PENDING
    assert task.category == "General"
    assert task.tags == []


def test_complete_task():
    task = Task(id=1, title="Learn Python")

    task.complete()

    assert task.status == Status.COMPLETED
    assert task.completed_at is not None


def test_delete_task():
    task = Task(id=1, title="Learn Python")

    task.delete()

    assert task.status == Status.DELETED
    assert task.is_deleted is True


def test_restore_task():
    task = Task(id=1, title="Learn Python")

    task.delete()
    task.restore()

    assert task.status == Status.PENDING
    assert task.is_deleted is False


def test_archive_task():
    task = Task(id=1, title="Learn Python")

    task.archive()

    assert task.status == Status.ARCHIVED


def test_update_due_date():
    task = Task(id=1, title="Learn Python")

    due_date = datetime(2026, 12, 31, 18, 0)

    task.update_due_date(due_date)

    assert task.due_date == due_date


def test_update_category():
    task = Task(id=1, title="Learn Python")

    task.update_category("Programming")

    assert task.category == "Programming"


def test_update_tags():
    task = Task(id=1, title="Learn Python")

    task.update_tags(["python", "backend"])

    assert task.tags == ["python", "backend"]