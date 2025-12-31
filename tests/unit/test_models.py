"""
Unit tests for the Task model and InMemoryTaskStorage
"""

import pytest
from src.models import Task, InMemoryTaskStorage


class TestTask:
    """Test cases for the Task model"""
    
    def test_task_creation(self):
        """Test creating a new task with valid attributes"""
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=False)
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_task_creation_defaults(self):
        """Test creating a task with default values"""
        task = Task(task_id=1, title="Test Task")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False

    def test_task_repr(self):
        """Test the string representation of a task"""
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=False)
        expected = "[ ] 1. Test Task - Test Description"
        assert repr(task) == expected
        
        task.completed = True
        expected = "[✓] 1. Test Task - Test Description"
        assert repr(task) == expected

    def test_task_to_dict(self):
        """Test converting task to dictionary"""
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=True)
        expected_dict = {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description",
            "completed": True
        }
        
        assert task.to_dict() == expected_dict


class TestInMemoryTaskStorage:
    """Test cases for the InMemoryTaskStorage"""
    
    def test_add_task(self):
        """Test adding a task to storage"""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test Title", "Test Description")
        
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False
        assert storage.get_task(1) == task

    def test_add_task_without_description(self):
        """Test adding a task without description"""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test Title")
        
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == ""
        assert task.completed is False

    def test_add_task_empty_title_error(self):
        """Test that adding a task with empty title raises ValueError"""
        storage = InMemoryTaskStorage()
        
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            storage.add_task("")

    def test_add_task_whitespace_title_error(self):
        """Test that adding a task with whitespace-only title raises ValueError"""
        storage = InMemoryTaskStorage()
        
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            storage.add_task("   ")

    def test_get_task(self):
        """Test getting a task by ID"""
        storage = InMemoryTaskStorage()
        added_task = storage.add_task("Test Title")
        
        retrieved_task = storage.get_task(added_task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title

    def test_get_nonexistent_task(self):
        """Test getting a task that doesn't exist"""
        storage = InMemoryTaskStorage()
        
        task = storage.get_task(999)
        assert task is None

    def test_get_all_tasks(self):
        """Test getting all tasks"""
        storage = InMemoryTaskStorage()
        task1 = storage.add_task("Task 1")
        task2 = storage.add_task("Task 2")
        
        all_tasks = storage.get_all_tasks()
        assert len(all_tasks) == 2
        assert task1.id in all_tasks
        assert task2.id in all_tasks
        assert all_tasks[task1.id] == task1
        assert all_tasks[task2.id] == task2

    def test_update_task(self):
        """Test updating a task's title and description"""
        storage = InMemoryTaskStorage()
        original_task = storage.add_task("Original Title", "Original Description")
        
        updated_task = storage.update_task(original_task.id, "New Title", "New Description")
        
        assert updated_task is not None
        assert updated_task.id == original_task.id
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.completed == original_task.completed

    def test_update_task_partial(self):
        """Test updating only title or description"""
        storage = InMemoryTaskStorage()
        original_task = storage.add_task("Original Title", "Original Description")
        
        # Update only title
        updated_task = storage.update_task(original_task.id, title="New Title")
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"
        
        # Update only description
        updated_task = storage.update_task(original_task.id, description="New Description")
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist"""
        storage = InMemoryTaskStorage()
        
        result = storage.update_task(999, "New Title")
        assert result is None

    def test_update_task_empty_title_error(self):
        """Test that updating a task with empty title raises ValueError"""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Original Title")
        
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            storage.update_task(task.id, title="")

    def test_delete_task(self):
        """Test deleting a task"""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test Title")
        
        result = storage.delete_task(task.id)
        assert result is True
        assert storage.get_task(task.id) is None

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist"""
        storage = InMemoryTaskStorage()
        
        result = storage.delete_task(999)
        assert result is False

    def test_mark_complete(self):
        """Test marking a task as complete"""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test Title")
        assert task.completed is False
        
        result = storage.mark_complete(task.id)
        assert result is True
        assert task.completed is True

    def test_mark_incomplete(self):
        """Test marking a task as incomplete"""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test Title")
        storage.mark_complete(task.id)
        assert task.completed is True
        
        result = storage.mark_incomplete(task.id)
        assert result is True
        assert task.completed is False

    def test_mark_nonexistent_task(self):
        """Test marking completion status of a task that doesn't exist"""
        storage = InMemoryTaskStorage()
        
        result = storage.mark_complete(999)
        assert result is False
        
        result = storage.mark_incomplete(999)
        assert result is False

    def test_auto_increment_id(self):
        """Test that task IDs are auto-incremented"""
        storage = InMemoryTaskStorage()
        task1 = storage.add_task("Task 1")
        task2 = storage.add_task("Task 2")
        task3 = storage.add_task("Task 3")
        
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3