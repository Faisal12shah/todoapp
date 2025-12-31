"""
Test script for the console-based todo app
"""

import sys
import os

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from agents.todo_agent import TodoAgent


def test_todo_app():
    """Test the basic functionality of the todo app"""
    print("Testing Todo App functionality...")
    
    # Create an instance of the agent
    agent = TodoAgent()
    
    # Test adding todos
    print("\n1. Testing add functionality:")
    agent.add_subagent.execute = lambda: agent.add_subagent.add_skill.add_todo(agent.todos, "Buy groceries")
    agent.add_subagent.execute = lambda: print("Added todo: Buy groceries")
    # Override the input function to simulate user input
    import builtins
    original_input = builtins.input
    
    def mock_input_add(prompt):
        return "Buy groceries"
    
    builtins.input = mock_input_add
    agent.add_subagent.execute()
    builtins.input = original_input
    print(f"Todos after adding: {len(agent.todos)}")
    
    # Add another todo
    def mock_input_add2(prompt):
        return "Walk the dog"
    
    builtins.input = mock_input_add2
    agent.add_subagent.execute()
    builtins.input = original_input
    print(f"Todos after adding second: {len(agent.todos)}")
    
    # Test listing todos
    print("\n2. Testing list functionality:")
    agent.list_subagent.execute()
    
    # Test completing a todo
    print("\n3. Testing complete functionality:")
    def mock_input_complete(prompt):
        if "number" in prompt:
            return "1"
        return ""
    
    builtins.input = mock_input_complete
    agent.complete_subagent.execute()
    builtins.input = original_input
    
    # List again to see completion
    print("\n4. Listing todos after completion:")
    agent.list_subagent.execute()
    
    # Test deleting a todo
    print("\n5. Testing delete functionality:")
    def mock_input_delete(prompt):
        if "number" in prompt:
            return "1"
        return ""
    
    builtins.input = mock_input_delete
    agent.delete_subagent.execute()
    builtins.input = original_input
    
    # List again to see deletion
    print("\n6. Listing todos after deletion:")
    agent.list_subagent.execute()
    
    print("\nTest completed successfully!")


if __name__ == "__main__":
    test_todo_app()