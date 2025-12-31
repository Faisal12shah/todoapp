# CLI Command Interface Specification

This document specifies the command-line interface for the CLI Todo Application, including available commands, their syntax, and expected behavior.

## Command Structure

The application provides an interactive menu-driven interface with numbered options:

```
CLI Todo Application
====================
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit
```

## Command Specifications

### 1. Add Task
**Command**: Selected via menu option 1
**Input**: 
- Title (required, string)
- Description (optional, string)
**Output**: Confirmation message with assigned task ID
**Behavior**: Creates a new task with auto-generated ID and incomplete status

### 2. List Tasks
**Command**: Selected via menu option 2
**Input**: None
**Output**: Formatted list of all tasks with ID, title, description, and status indicator
**Behavior**: Displays all tasks with [ ] for incomplete and [✓] for complete

### 3. Update Task
**Command**: Selected via menu option 3
**Input**: 
- Task ID (required, integer)
- New title (optional, string)
- New description (optional, string)
**Output**: Confirmation message or error if task not found
**Behavior**: Updates specified task fields if task exists

### 4. Delete Task
**Command**: Selected via menu option 4
**Input**: Task ID (required, integer)
**Output**: Confirmation message or error if task not found
**Behavior**: Removes task from in-memory storage if it exists

### 5. Mark Complete
**Command**: Selected via menu option 5
**Input**: Task ID (required, integer)
**Output**: Confirmation message or error if task not found
**Behavior**: Sets task's completed status to true if it exists

### 6. Mark Incomplete
**Command**: Selected via menu option 6
**Input**: Task ID (required, integer)
**Output**: Confirmation message or error if task not found
**Behavior**: Sets task's completed status to false if it exists

### 7. Exit
**Command**: Selected via menu option 7
**Input**: None
**Output**: Goodbye message
**Behavior**: Terminates the application

## Error Handling

All commands that require a task ID should handle invalid IDs gracefully with appropriate error messages.

## Validation Rules

- Task titles must not be empty when adding or updating tasks
- Task IDs must exist when performing update, delete, or status change operations