"""
Complete Subagent - Handles marking todos as complete
"""

from skills.complete_skill import CompleteSkill


class CompleteSubagent:
    """
    Subagent responsible for marking todos as complete
    """
    
    def __init__(self, todos):
        self.todos = todos
        self.complete_skill = CompleteSkill()
        
    def execute(self):
        """Execute the complete todo operation"""
        if not self.todos:
            print("No todos to complete!")
            return
            
        self.complete_skill.list_todos_with_index(self.todos)
        
        try:
            index = int(input("Enter the number of the todo to mark as complete: ")) - 1
            if 0 <= index < len(self.todos):
                completed_todo = self.complete_skill.complete_todo(self.todos, index)
                print(f"Marked as complete: {completed_todo}")
            else:
                print("Invalid index!")
        except ValueError:
            print("Please enter a valid number!")