"""
Main entry point for the CLI Todo Application
"""

from .models import InMemoryTaskStorage
from .services import TaskService
from .cli.interface import CLIInterface


def main():
    """
    Main function to run the CLI Todo Application
    """
    # Initialize the application components
    storage = InMemoryTaskStorage()
    task_service = TaskService(storage)
    cli_interface = CLIInterface(task_service)

    # Run the CLI interface
    cli_interface.run()


if __name__ == "__main__":
    main()