"""
Delete Subagent - Handles deleting todos
"""

from skills.delete_skill import DeleteSkill


class DeleteSubagent:
    """
    Subagent responsible for deleting todos
    """
    
    def __init__(self, todos):
        self.todos = todos
        self.delete_skill = DeleteSkill()
        
    def execute(self):
        """Execute the delete todo operation"""
        if not self.todos:
            print("No todos to delete!")
            return
            
        self.delete_skill.list_todos_with_index(self.todos)
        
        try:
            index = int(input("Enter the number of the todo to delete: ")) - 1
            if 0 <= index < len(self.todos):
                deleted_todo = self.delete_skill.delete_todo(self.todos, index)
                print(f"Deleted todo: {deleted_todo}")
            else:
                print("Invalid index!")
        except ValueError:
            print("Please enter a valid number!")