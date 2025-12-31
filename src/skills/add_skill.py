"""
Add Skill - Skill for adding todos
"""


class AddSkill:
    """
    Skill for adding new todos to the list
    """
    
    def add_todo(self, todos, todo_text):
        """Add a new todo to the list"""
        todos.append({
            'text': todo_text,
            'completed': False
        })