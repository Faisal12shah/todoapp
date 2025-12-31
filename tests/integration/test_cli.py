"""
Integration tests for the CLI interface
"""

from unittest.mock import patch
from src.models import InMemoryTaskStorage
from src.services import TaskService
from src.cli.interface import CLIInterface


class TestCLIInterface:
    """Integration tests for the CLI interface"""
    
    def setup_method(self):
        """Set up a fresh CLI interface for each test"""
        self.storage = InMemoryTaskStorage()
        self.task_service = TaskService(self.storage)
        self.cli_interface = CLIInterface(self.task_service)

    def test_add_task_integration(self):
        """Test adding a task through the CLI interface"""
        # Mock user input for title and description
        with patch('builtins.input', side_effect=['Test Title', 'Test Description']):
            self.cli_interface.add_task()
        
        # Verify the task was added to storage
        tasks = self.task_service.get_all_tasks()
        assert len(tasks) == 1
        
        task = list(tasks.values())[0]
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_add_task_without_description_integration(self):
        """Test adding a task without description through the CLI interface"""
        # Mock user input for title only
        with patch('builtins.input', side_effect=['Test Title', '']):
            self.cli_interface.add_task()
        
        # Verify the task was added to storage
        tasks = self.task_service.get_all_tasks()
        assert len(tasks) == 1
        
        task = list(tasks.values())[0]
        assert task.title == "Test Title"
        assert task.description == ""
        assert task.completed is False

    def test_list_tasks_integration(self):
        """Test listing tasks through the CLI interface"""
        # Add some tasks
        task1 = self.task_service.add_task("Task 1", "Description 1")
        task2 = self.task_service.add_task("Task 2", "Description 2")
        
        # Capture the output of list_tasks
        import io
        import sys
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli_interface.list_tasks()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        
        # Verify the output contains the tasks
        assert str(task1.id) in output
        assert task1.title in output
        assert task1.description in output
        assert str(task2.id) in output
        assert task2.title in output
        assert task2.description in output

    def test_update_task_integration(self):
        """Test updating a task through the CLI interface"""
        # Add a task first
        original_task = self.task_service.add_task("Original Title", "Original Description")
        
        # Mock user input for task ID, new title, and new description
        with patch('builtins.input', side_effect=[str(original_task.id), 'New Title', 'New Description']):
            self.cli_interface.update_task()
        
        # Verify the task was updated
        updated_task = self.task_service.get_task(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_delete_task_integration(self):
        """Test deleting a task through the CLI interface"""
        # Add a task first
        task = self.task_service.add_task("Task to Delete", "Description")
        
        # Mock user input for task ID
        with patch('builtins.input', return_value=str(task.id)):
            self.cli_interface.delete_task()
        
        # Verify the task was deleted
        deleted_task = self.task_service.get_task(task.id)
        assert deleted_task is None

    def test_mark_complete_integration(self):
        """Test marking a task as complete through the CLI interface"""
        # Add a task first
        task = self.task_service.add_task("Task to Complete", "Description")
        assert task.completed is False
        
        # Mock user input for task ID
        with patch('builtins.input', return_value=str(task.id)):
            self.cli_interface.mark_complete()
        
        # Verify the task was marked complete
        completed_task = self.task_service.get_task(task.id)
        assert completed_task is not None
        assert completed_task.completed is True

    def test_mark_incomplete_integration(self):
        """Test marking a task as incomplete through the CLI interface"""
        # Add a task first and mark it complete
        task = self.task_service.add_task("Task to Incomplete", "Description")
        self.task_service.mark_complete(task.id)
        assert task.completed is True
        
        # Mock user input for task ID
        with patch('builtins.input', return_value=str(task.id)):
            self.cli_interface.mark_incomplete()
        
        # Verify the task was marked incomplete
        incomplete_task = self.task_service.get_task(task.id)
        assert incomplete_task is not None
        assert incomplete_task.completed is False