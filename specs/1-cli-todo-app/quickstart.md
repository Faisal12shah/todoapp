# Quickstart Guide: CLI Todo Application

## Prerequisites

- Python 3.13 or higher installed on your system
- Basic command-line interface knowledge

## Installation

1. Clone or download the repository to your local machine
2. Navigate to the project directory in your terminal
3. Ensure you have Python 3.13+ installed by running:
   ```bash
   python --version
   ```

## Running the Application

To start the CLI Todo Application, run the following command from the project root:

```bash
python -m src.main
```

Or if the application is installed as a module:

```bash
python -m todo_app
```

## Basic Usage

Once the application starts, you'll see the main menu:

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

### Adding a Task

1. Select option `1` to add a new task
2. Enter the task title when prompted
3. Optionally enter a description when prompted
4. The task will be added with a unique ID and marked as incomplete

### Viewing Tasks

1. Select option `2` to view all tasks
2. All tasks will be displayed with their ID, title, description, and status
3. Completed tasks will show `[✓]` and incomplete tasks will show `[ ]`

### Updating a Task

1. Select option `3` to update a task
2. Enter the task ID when prompted
3. Enter the new title (or press Enter to keep the current title)
4. Enter the new description (or press Enter to keep the current description)

### Deleting a Task

1. Select option `4` to delete a task
2. Enter the task ID when prompted
3. Confirm the deletion when prompted

### Marking a Task Complete

1. Select option `5` to mark a task as complete
2. Enter the task ID when prompted
3. The task status will be updated to complete

### Marking a Task Incomplete

1. Select option `6` to mark a task as incomplete
2. Enter the task ID when prompted
3. The task status will be updated to incomplete

### Exiting the Application

Select option `7` to exit the application. All data will be lost when the application closes since it uses in-memory storage only.

## Example Workflow

Here's a simple example of using the application:

1. Start the application
2. Choose option `1` to add a task
   - Title: "Buy groceries"
   - Description: "Milk, eggs, bread"
3. Choose option `2` to view tasks
   - You'll see: "[ ] 1: Buy groceries - Milk, eggs, bread"
4. Choose option `5` to mark the task complete
   - Enter ID: `1`
5. Choose option `2` again to view tasks
   - You'll see: "[✓] 1: Buy groceries - Milk, eggs, bread"
6. Choose option `7` to exit

## Troubleshooting

- If you get a "module not found" error, ensure you're running the command from the project root directory
- If the application crashes, check that you're using Python 3.13 or higher
- Invalid task IDs will result in error messages - ensure you're using existing task IDs