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
    assert task.is_deleted is False


def test_complete_task():
    task = Task(id=1, title="Learn Python")

    task.complete()

    assert task.status == Status.COMPLETED
    assert task.is_completed is True
    assert task.completed_at is not None


def test_delete_task():
    task = Task(id=1, title="Learn Python")

    task.delete()

    assert task.is_deleted is True
    assert task.status == Status.DELETED


def test_restore_task():
    task = Task(id=1, title="Learn Python")

    task.delete()
    task.restore()

    assert task.is_deleted is False
    assert task.status == Status.PENDING


def test_archive_task():
    task = Task(id=1, title="Learn Python")

    task.archive()

    assert task.status == Status.ARCHIVED