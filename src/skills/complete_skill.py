"""
Complete Skill - Skill for marking todos as complete
"""


class CompleteSkill:
    """
    Skill for marking todos as complete
    """
    
    def list_todos_with_index(self, todos):
        """List todos with their index for completion"""
        if not todos:
            print("No todos to complete!")
            return

        print("\nYour Todos:")
        for i, todo in enumerate(todos, 1):
            status = "X" if todo['completed'] else "O"
            print(f"{i}. [{status}] {todo['text']}")
    
    def complete_todo(self, todos, index):
        """Mark a todo at the specified index as complete"""
        if not todos[index]['completed']:
            todos[index]['completed'] = True
            return todos[index]['text']
        else:
            return f"{todos[index]['text']} (already completed)"