"""
List Subagent - Handles listing todos
"""

from skills.list_skill import ListSkill


class ListSubagent:
    """
    Subagent responsible for listing todos
    """
    
    def __init__(self, todos):
        self.todos = todos
        self.list_skill = ListSkill()
        
    def execute(self):
        """Execute the list todos operation"""
        self.list_skill.list_todos(self.todos)