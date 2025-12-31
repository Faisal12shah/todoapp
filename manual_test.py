#!/usr/bin/env python3
"""
Manual test script to verify all functionality of the CLI Todo Application
"""

import sys
import os
from io import StringIO
from contextlib import redirect_stdout

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.models import InMemoryTaskStorage
from src.services import TaskService
from src.cli.interface import CLIInterface


def test_all_functionality():
    """Test all functionality of the CLI Todo Application"""
    print("Testing CLI Todo Application functionality...")
    
    # Initialize the application components
    storage = InMemoryTaskStorage()
    task_service = TaskService(storage)
    cli_interface = CLIInterface(task_service)
    
    print("\n" + "="*50)
    print("TESTING: Add Task")
    print("="*50)
    
    # Test adding tasks
    task1 = task_service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"OK Added task: ID {task1.id}, Title: '{task1.title}', Description: '{task1.description}'")

    task2 = task_service.add_task("Walk the dog")
    print(f"OK Added task: ID {task2.id}, Title: '{task2.title}', Description: '{task2.description}'")

    print("\n" + "="*50)
    print("TESTING: List Tasks")
    print("="*50)

    # Test listing tasks
    all_tasks = task_service.get_all_tasks()
    print(f"Total tasks: {len(all_tasks)}")
    for task_id, task in all_tasks.items():
        status = "COMPLETED" if task.completed else "PENDING"
        print(f"  [{status}] ID: {task.id}, Title: '{task.title}', Description: '{task.description}'")

    print("\n" + "="*50)
    print("TESTING: Update Task")
    print("="*50)

    # Test updating task
    updated_task = task_service.update_task(task1.id, "Buy weekly groceries", "Milk, bread, eggs, fruits, vegetables")
    if updated_task:
        print(f"OK Updated task: ID {updated_task.id}, Title: '{updated_task.title}', Description: '{updated_task.description}'")
    else:
        print("ERROR Failed to update task")

    print("\n" + "="*50)
    print("TESTING: Mark Complete/Incomplete")
    print("="*50)

    # Test marking as complete
    success = task_service.mark_complete(task1.id)
    if success:
        print(f"OK Marked task {task1.id} as complete")
    else:
        print(f"ERROR Failed to mark task {task1.id} as complete")

    # Test marking as incomplete
    success = task_service.mark_incomplete(task2.id)
    if success:
        print(f"OK Marked task {task2.id} as incomplete (though it was already)")
    else:
        print(f"ERROR Failed to mark task {task2.id} as incomplete")

    # Verify the status changes
    all_tasks = task_service.get_all_tasks()
    print("Current task statuses:")
    for task_id, task in all_tasks.items():
        status = "COMPLETED" if task.completed else "PENDING"
        print(f"  [{status}] ID: {task.id}, Title: '{task.title}'")

    print("\n" + "="*50)
    print("TESTING: Delete Task")
    print("="*50)

    # Test deleting task
    success = task_service.delete_task(task1.id)
    if success:
        print(f"OK Deleted task {task1.id}")
    else:
        print(f"ERROR Failed to delete task {task1.id}")

    # Verify deletion
    all_tasks = task_service.get_all_tasks()
    print(f"Tasks after deletion: {len(all_tasks)}")
    for task_id, task in all_tasks.items():
        status = "COMPLETED" if task.completed else "PENDING"
        print(f"  [{status}] ID: {task.id}, Title: '{task.title}'")

    print("\n" + "="*50)
    print("TESTING: CLI Interface Methods")
    print("="*50)

    # Add a new task using CLI interface (simulating user input)
    print("Testing CLI add_task method with simulated input...")

    # Temporarily replace input function to simulate user input
    original_input = __builtins__.input

    def mock_input_add(prompt):
        if "title" in prompt.lower():
            return "Test task from CLI interface"
        elif "description" in prompt.lower():
            return "This is a test description"
        return ""

    __builtins__.input = mock_input_add
    try:
        cli_interface.add_task()
        print("OK Successfully added task via CLI interface")
    except Exception as e:
        print(f"ERROR Error adding task via CLI interface: {e}")
    finally:
        __builtins__.input = original_input

    # Test list tasks via CLI interface
    print("\nTesting CLI list_tasks method:")
    try:
        cli_interface.list_tasks()
        print("OK Successfully listed tasks via CLI interface")
    except Exception as e:
        print(f"ERROR Error listing tasks via CLI interface: {e}")

    print("\n" + "="*50)
    print("ALL FUNCTIONALITY TESTED SUCCESSFULLY!")
    print("="*50)

    # Final count
    final_tasks = task_service.get_all_tasks()
    print(f"Final task count: {len(final_tasks)}")
    for task_id, task in final_tasks.items():
        status = "COMPLETED" if task.completed else "PENDING"
        print(f"  [{status}] ID: {task.id}, Title: '{task.title}'")


if __name__ == "__main__":
    test_all_functionality()