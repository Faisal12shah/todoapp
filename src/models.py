"""
Task model for the CLI Todo Application
Implements the Task entity with in-memory storage
"""

from typing import Dict, Optional


class Task:
    """
    Represents a single todo item with id, title, description, and completion status
    """
    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def __repr__(self):
        status = "✓" if self.completed else " "
        return f"[{status}] {self.id}. {self.title} - {self.description}"

    def to_dict(self):
        """Convert task to dictionary representation"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }


class InMemoryTaskStorage:
    """
    In-memory storage for tasks using a dictionary
    Keys are task IDs (integers), values are Task objects
    """
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task with auto-generated ID and return it"""
        if not title.strip():
            raise ValueError("Task title cannot be empty")
        
        task = Task(
            task_id=self._next_id,
            title=title.strip(),
            description=description.strip()
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID"""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> Dict[int, Task]:
        """Get all tasks"""
        return self._tasks.copy()

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """Update a task's title and/or description"""
        task = self.get_task(task_id)
        if not task:
            return None

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()
        
        if description is not None:
            task.description = description.strip()
        
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as complete"""
        task = self.get_task(task_id)
        if task:
            task.completed = True
            return True
        return False

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete"""
        task = self.get_task(task_id)
        if task:
            task.completed = False
            return True
        return False

    def clear_all(self):
        """Clear all tasks (for reset purposes)"""
        self._tasks.clear()
        self._next_id = 1