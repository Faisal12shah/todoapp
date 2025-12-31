"""
Add Subagent - Handles adding new todos
"""

from skills.add_skill import AddSkill


class AddSubagent:
    """
    Subagent responsible for adding new todos
    """
    
    def __init__(self, todos):
        self.todos = todos
        self.add_skill = AddSkill()
        
    def execute(self):
        """Execute the add todo operation"""
        todo_text = input("Enter new todo: ").strip()
        
        if not todo_text:
            print("Todo cannot be empty!")
            return
            
        self.add_skill.add_todo(self.todos, todo_text)
        print(f"Added todo: {todo_text}")