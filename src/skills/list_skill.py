"""
List Skill - Skill for listing todos
"""


class ListSkill:
    """
    Skill for listing all todos
    """
    
    def list_todos(self, todos):
        """List all todos with their completion status"""
        if not todos:
            print("No todos yet!")
            return

        print("\nYour Todos:")
        for i, todo in enumerate(todos, 1):
            status = "X" if todo['completed'] else "O"
            print(f"{i}. [{status}] {todo['text']}")