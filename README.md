# TaskForge

A modern command-line task management application built with **Python**, designed using **Object-Oriented Programming (OOP)** principles and a clean project structure.

TaskForge helps users create, organize, search, and manage tasks with categories, priorities, due dates, archiving, and CSV-based persistence.

---

## Features

- ✅ Create tasks
- ✅ Edit existing tasks
- ✅ Complete tasks
- ✅ Delete & Restore tasks
- ✅ Permanent delete
- ✅ Archive tasks
- ✅ Search tasks
- ✅ Filter by status
- ✅ Filter by priority
- ✅ Sort by title
- ✅ Sort by priority
- ✅ Sort by due date
- ✅ Categories
- ✅ Priority levels
- ✅ Due dates
- ✅ Statistics dashboard
- ✅ CSV file storage
- ✅ Unit testing with Pytest
- ✅ Object-Oriented Design
- ✅ Git & GitHub version control

---

## Future Plans

- SQLite database support
- FastAPI REST API
- User authentication
- Task tags
- Task reminders
- Export to JSON
- Docker support
- Web interface

---

## Tech Stack

- Python 3
- Dataclasses
- Enum
- CSV
- Pytest
- Git
- GitHub

---

## Project Structure

```text
TaskForge/
│
├── app/
│   ├── cli/
│   ├── domain/
│   ├── enums/
│   ├── services/
│   ├── shared/
│   └── storage/
│
├── data/
│   └── tasks.csv
│
├── tests/
│   └── test_task.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

```bash
git clone https://github.com/P30sha/taskforge.git

cd taskforge

python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
```

---

## Usage

Run the application:

```bash
python main.py
```

---

## Testing

Run all tests:

```bash
pytest
```

---

## Sample Menu

```text
========== TaskForge ==========

1. Add Task
2. Show Tasks
3. Edit Task
4. Complete Task
5. Delete Task
6. Restore Task
7. Archive Task
8. Show Completed Tasks
9. Show Deleted Tasks
10. Search Tasks
11. Filter by Status
12. Filter by Priority
13. Sort by Title
14. Sort by Priority
15. Sort by Due Date
16. Dashboard
17. Permanent Delete
0. Exit
```

---

## Example Dashboard

```text
Total: 12
Active: 8
Completed: 2
Archived: 1
Deleted: 1
Pending: 6
```

---

## Why This Project?

This project was created to practice:

- Object-Oriented Programming (OOP)
- Clean Architecture
- Python Dataclasses
- Enums
- File Storage (CSV)
- Unit Testing
- Git & GitHub workflow
- Building a real-world CLI application

---

## License

This project is licensed under the MIT License.

---

## Author

**Pasha Shams**

GitHub: https://github.com/P30sha