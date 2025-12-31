"""
Business logic layer for the CLI Todo Application
Implements the TaskService with all required operations
"""

from typing import Dict, Optional
from .models import Task, InMemoryTaskStorage


class TaskService:
    """
    Business logic layer for task operations
    """
    def __init__(self, storage: InMemoryTaskStorage):
        self.storage = storage

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task with validation
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        return self.storage.add_task(title, description)

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by ID
        """
        return self.storage.get_task(task_id)

    def get_all_tasks(self) -> Dict[int, Task]:
        """
        Get all tasks
        """
        return self.storage.get_all_tasks()

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update a task's title and/or description with validation
        """
        return self.storage.update_task(task_id, title, description)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID
        """
        return self.storage.delete_task(task_id)

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete
        """
        return self.storage.mark_complete(task_id)

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete
        """
        return self.storage.mark_incomplete(task_id)

    def clear_all_tasks(self):
        """
        Clear all tasks (for reset purposes)
        """
        self.storage.clear_all()