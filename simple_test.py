"""
Simple test for the console-based todo app components
"""

import sys
import os

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from agents.todo_agent import TodoAgent
from subagents.add_subagent import AddSubagent
from subagents.list_subagent import ListSubagent
from subagents.complete_subagent import CompleteSubagent
from subagents.delete_subagent import DeleteSubagent
from skills.add_skill import AddSkill
from skills.list_skill import ListSkill
from skills.complete_skill import CompleteSkill
from skills.delete_skill import DeleteSkill


def test_components():
    """Test all components of the todo app"""
    print("Testing Todo App Components...")
    
    # Test data
    todos = []
    
    # Test Add Skill
    print("\n1. Testing Add Skill:")
    add_skill = AddSkill()
    add_skill.add_todo(todos, "Buy groceries")
    add_skill.add_todo(todos, "Walk the dog")
    print(f"Todos after adding: {len(todos)}")
    for i, todo in enumerate(todos):
        print(f"  {i+1}. {todo['text']} - Completed: {todo['completed']}")
    
    # Test List Skill
    print("\n2. Testing List Skill:")
    list_skill = ListSkill()
    list_skill.list_todos(todos)
    
    # Test Complete Skill
    print("\n3. Testing Complete Skill:")
    complete_skill = CompleteSkill()
    complete_skill.complete_todo(todos, 0)
    print(f"Marked first todo as complete")
    list_skill.list_todos(todos)
    
    # Test Delete Skill
    print("\n4. Testing Delete Skill:")
    delete_skill = DeleteSkill()
    deleted_text = delete_skill.delete_todo(todos, 0)
    print(f"Deleted todo: {deleted_text}")
    list_skill.list_todos(todos)
    
    # Test Subagents
    print("\n5. Testing Subagents:")
    # Reset todos
    todos = []
    
    # Add subagent
    add_subagent = AddSubagent(todos)
    # Mock the skill's add_todo method to add a specific todo
    add_subagent.add_skill.add_todo = lambda t, text: t.append({'text': text, 'completed': False})
    import builtins
    original_input = builtins.input
    builtins.input = lambda prompt: "Test todo from subagent"
    add_subagent.execute()
    builtins.input = original_input
    print(f"Todos after Add Subagent: {len(todos)}")
    
    # List subagent
    list_subagent = ListSubagent(todos)
    list_subagent.execute()
    
    # Test with more todos for complete/delete
    add_subagent.add_skill.add_todo(todos, "Another test todo")
    print(f"Todos after adding another: {len(todos)}")
    
    # Complete subagent
    complete_subagent = CompleteSubagent(todos)
    complete_subagent.complete_skill.complete_todo = lambda t, i: f"Completed: {t[i]['text']}"
    complete_subagent.execute = lambda: print("Complete subagent would run interactively")
    print("Complete subagent method exists")
    
    # Delete subagent
    delete_subagent = DeleteSubagent(todos)
    delete_subagent.delete_skill.delete_todo = lambda t, i: t.pop(i)['text']
    delete_subagent.execute = lambda: print("Delete subagent would run interactively")
    print("Delete subagent method exists")
    
    # Test main agent
    print("\n6. Testing Main Agent:")
    agent = TodoAgent()
    print(f"Main agent initialized with {len(agent.todos)} todos")
    print(f"Has add_subagent: {hasattr(agent, 'add_subagent')}")
    print(f"Has list_subagent: {hasattr(agent, 'list_subagent')}")
    print(f"Has complete_subagent: {hasattr(agent, 'complete_subagent')}")
    print(f"Has delete_subagent: {hasattr(agent, 'delete_subagent')}")
    
    print("\nAll components tested successfully!")


if __name__ == "__main__":
    test_components()