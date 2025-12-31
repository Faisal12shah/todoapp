"""
Delete Skill - Skill for deleting todos
"""


class DeleteSkill:
    """
    Skill for deleting todos from the list
    """
    
    def list_todos_with_index(self, todos):
        """List todos with their index for deletion"""
        if not todos:
            print("No todos to delete!")
            return

        print("\nYour Todos:")
        for i, todo in enumerate(todos, 1):
            status = "X" if todo['completed'] else "O"
            print(f"{i}. [{status}] {todo['text']}")
    
    def delete_todo(self, todos, index):
        """Delete a todo at the specified index"""
        deleted_todo = todos.pop(index)
        return deleted_todo['text']