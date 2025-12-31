"""
Unit tests for the TaskService
"""

import pytest
from src.models import InMemoryTaskStorage
from src.services import TaskService


class TestTaskService:
    """Test cases for the TaskService"""
    
    @pytest.fixture
    def task_service(self):
        """Create a TaskService instance for testing"""
        storage = InMemoryTaskStorage()
        return TaskService(storage)

    def test_add_task(self, task_service):
        """Test adding a task through the service"""
        task = task_service.add_task("Test Title", "Test Description")
        
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False
        
        # Verify the task was stored
        retrieved_task = task_service.get_task(1)
        assert retrieved_task == task

    def test_add_task_without_description(self, task_service):
        """Test adding a task without description"""
        task = task_service.add_task("Test Title")
        
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == ""
        assert task.completed is False

    def test_add_task_empty_title_error(self, task_service):
        """Test that adding a task with empty title raises ValueError"""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            task_service.add_task("")

    def test_add_task_whitespace_title_error(self, task_service):
        """Test that adding a task with whitespace-only title raises ValueError"""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            task_service.add_task("   ")

    def test_get_task(self, task_service):
        """Test getting a task by ID"""
        added_task = task_service.add_task("Test Title")
        
        retrieved_task = task_service.get_task(added_task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title

    def test_get_nonexistent_task(self, task_service):
        """Test getting a task that doesn't exist"""
        task = task_service.get_task(999)
        assert task is None

    def test_get_all_tasks(self, task_service):
        """Test getting all tasks"""
        task1 = task_service.add_task("Task 1")
        task2 = task_service.add_task("Task 2")
        
        all_tasks = task_service.get_all_tasks()
        assert len(all_tasks) == 2
        assert task1.id in all_tasks
        assert task2.id in all_tasks
        assert all_tasks[task1.id] == task1
        assert all_tasks[task2.id] == task2

    def test_update_task(self, task_service):
        """Test updating a task's title and description"""
        original_task = task_service.add_task("Original Title", "Original Description")
        
        updated_task = task_service.update_task(original_task.id, "New Title", "New Description")
        
        assert updated_task is not None
        assert updated_task.id == original_task.id
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.completed == original_task.completed

    def test_update_task_partial(self, task_service):
        """Test updating only title or description"""
        original_task = task_service.add_task("Original Title", "Original Description")
        
        # Update only title
        updated_task = task_service.update_task(original_task.id, title="New Title")
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"
        
        # Update only description
        updated_task = task_service.update_task(original_task.id, description="New Description")
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_nonexistent_task(self, task_service):
        """Test updating a task that doesn't exist"""
        result = task_service.update_task(999, "New Title")
        assert result is None

    def test_update_task_empty_title_error(self, task_service):
        """Test that updating a task with empty title raises ValueError"""
        task = task_service.add_task("Original Title")
        
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            task_service.update_task(task.id, title="")

    def test_delete_task(self, task_service):
        """Test deleting a task"""
        task = task_service.add_task("Test Title")
        
        result = task_service.delete_task(task.id)
        assert result is True
        assert task_service.get_task(task.id) is None

    def test_delete_nonexistent_task(self, task_service):
        """Test deleting a task that doesn't exist"""
        result = task_service.delete_task(999)
        assert result is False

    def test_mark_complete(self, task_service):
        """Test marking a task as complete"""
        task = task_service.add_task("Test Title")
        assert task.completed is False
        
        result = task_service.mark_complete(task.id)
        assert result is True
        assert task.completed is True

    def test_mark_incomplete(self, task_service):
        """Test marking a task as incomplete"""
        task = task_service.add_task("Test Title")
        task_service.mark_complete(task.id)
        assert task.completed is True
        
        result = task_service.mark_incomplete(task.id)
        assert result is True
        assert task.completed is False

    def test_mark_nonexistent_task(self, task_service):
        """Test marking completion status of a task that doesn't exist"""
        result = task_service.mark_complete(999)
        assert result is False
        
        result = task_service.mark_incomplete(999)
        assert result is False