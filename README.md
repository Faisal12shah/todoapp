# CLI Todo Application (In-Memory)

A command-line todo application that stores tasks in memory only (no database or file persistence) and supports all basic CRUD and task-status operations.

## Features

- Add new tasks with title and optional description
- View all tasks with ID, title, description, and completion status
- Update task details (title and description)
- Delete tasks by ID
- Mark tasks as complete/incomplete
- Clean exit functionality

## Technology Stack

- Python 3.13+
- Standard library components only (no external dependencies)

## Setup

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python -m src.main`

## Usage

The application provides an interactive menu-driven interface with numbered options:

```
CLI Todo Application
====================
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit
```

## Architecture

The application follows clean architecture principles with separation of concerns:

- `src/models.py`: Task data model and in-memory storage
- `src/services.py`: Business logic for task operations
- `src/cli/interface.py`: CLI interface and user interaction logic
- `src/main.py`: Main application entry point

## Testing

Run the tests using pytest:

```bash
pytest tests/
```