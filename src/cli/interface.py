"""
CLI interface for the Todo Application
Implements the user interface layer
"""

from typing import Optional
try:
    from ..services import TaskService
except ImportError:
    # Fallback for when running as a script
    from services import TaskService


class CLIInterface:
    """
    Command-line interface for interacting with the todo application
    """
    def __init__(self, task_service: TaskService):
        self.task_service = task_service

    def display_menu(self):
        """
        Display the main menu options
        """
        print("\nCLI Todo Application")
        print("====================")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete")
        print("6. Mark Incomplete")
        print("7. Exit")
        print()

    def get_user_choice(self) -> str:
        """
        Get user's menu choice
        """
        try:
            choice = input("Enter your choice (1-7): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            return "7"  # Treat as exit

    def add_task(self):
        """
        Handle adding a new task
        """
        try:
            title = input("Enter task title: ").strip()
            if not title:
                print("Error: Task title cannot be empty")
                return

            description = input("Enter task description (optional): ").strip()
            task = self.task_service.add_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred while adding task: {e}")

    def list_tasks(self):
        """
        Handle listing all tasks
        """
        try:
            tasks = self.task_service.get_all_tasks()
            if not tasks:
                print("No tasks found.")
                return

            print("\nYour Tasks:")
            print("-" * 50)
            for task_id, task in sorted(tasks.items()):
                status = "✓" if task.completed else " "
                print(f"[{status}] {task.id}. {task.title}")
                if task.description:
                    print(f"      Description: {task.description}")
            print("-" * 50)
        except Exception as e:
            print(f"An error occurred while listing tasks: {e}")

    def update_task(self):
        """
        Handle updating a task
        """
        try:
            task_id_str = input("Enter task ID to update: ").strip()
            if not task_id_str.isdigit():
                print("Error: Invalid task ID")
                return

            task_id = int(task_id_str)
            task = self.task_service.get_task(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found")
                return

            print(f"Current task: {task.title}")
            new_title = input(f"Enter new title (or press Enter to keep '{task.title}'): ").strip()
            new_title = new_title if new_title else None

            print(f"Current description: {task.description}")
            new_description = input(f"Enter new description (or press Enter to keep current): ").strip()
            new_description = new_description if new_description else None

            updated_task = self.task_service.update_task(task_id, new_title, new_description)
            if updated_task:
                print(f"Task {task_id} updated successfully")
            else:
                print(f"Error: Failed to update task {task_id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred while updating task: {e}")

    def delete_task(self):
        """
        Handle deleting a task
        """
        try:
            task_id_str = input("Enter task ID to delete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Invalid task ID")
                return

            task_id = int(task_id_str)
            success = self.task_service.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except Exception as e:
            print(f"An error occurred while deleting task: {e}")

    def mark_complete(self):
        """
        Handle marking a task as complete
        """
        try:
            task_id_str = input("Enter task ID to mark complete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Invalid task ID")
                return

            task_id = int(task_id_str)
            success = self.task_service.mark_complete(task_id)
            if success:
                print(f"Task {task_id} marked as complete")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except Exception as e:
            print(f"An error occurred while marking task complete: {e}")

    def mark_incomplete(self):
        """
        Handle marking a task as incomplete
        """
        try:
            task_id_str = input("Enter task ID to mark incomplete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Invalid task ID")
                return

            task_id = int(task_id_str)
            success = self.task_service.mark_incomplete(task_id)
            if success:
                print(f"Task {task_id} marked as incomplete")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except Exception as e:
            print(f"An error occurred while marking task incomplete: {e}")

    def run(self):
        """
        Main loop for the CLI interface
        """
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.list_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.mark_complete()
            elif choice == "6":
                self.mark_incomplete()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")