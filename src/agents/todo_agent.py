"""
Main Todo Agent that coordinates todo operations
"""

from subagents.add_subagent import AddSubagent
from subagents.delete_subagent import DeleteSubagent
from subagents.list_subagent import ListSubagent
from subagents.complete_subagent import CompleteSubagent


class TodoAgent:
    """
    Main agent that manages todo operations by coordinating with subagents
    """
    
    def __init__(self):
        self.todos = []
        self.add_subagent = AddSubagent(self.todos)
        self.delete_subagent = DeleteSubagent(self.todos)
        self.list_subagent = ListSubagent(self.todos)
        self.complete_subagent = CompleteSubagent(self.todos)
        
    def run(self):
        """Main interactive loop for the todo app"""
        while True:
            print("\nOptions:")
            print("1. Add Todo")
            print("2. List Todos")
            print("3. Complete Todo")
            print("4. Delete Todo")
            print("5. Exit")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == "1":
                self.add_subagent.execute()
            elif choice == "2":
                self.list_subagent.execute()
            elif choice == "3":
                self.complete_subagent.execute()
            elif choice == "4":
                self.delete_subagent.execute()
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1-5.")