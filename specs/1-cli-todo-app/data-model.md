# Data Model: CLI Todo Application (In-Memory)

## Task Entity

The core entity for the CLI Todo Application is the Task, which represents a single todo item.

### Attributes

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | Integer | Yes | Auto-incrementing unique identifier for the task |
| title | String | Yes | The main title/description of the task |
| description | String | No | Optional detailed description of the task |
| completed | Boolean | Yes | Status indicator showing if the task is complete (true) or incomplete (false) |

### State Transitions

Tasks can transition between two states:
- Incomplete (completed = false) → Complete (completed = true)
- Complete (completed = true) → Incomplete (completed = false)

### Validation Rules

1. **Title Required**: Every task must have a non-empty title
2. **Unique ID**: Each task must have a unique auto-incrementing ID
3. **Boolean Status**: The completed field must be either true or false

### Relationships

The Task entity exists independently - there are no relationships with other entities in this simple todo application.

## In-Memory Storage Model

Tasks are stored in a Python dictionary where:
- Keys are the unique task IDs (integers)
- Values are Task objects or dictionaries containing the task attributes

Example structure:
```
{
  1: {"id": 1, "title": "Sample task", "description": "Sample description", "completed": false},
  2: {"id": 2, "title": "Another task", "description": "", "completed": true}
}
```

## Data Access Patterns

1. **Create**: Add a new task with auto-generated ID
2. **Read**: Retrieve all tasks or a specific task by ID
3. **Update**: Modify task attributes by ID
4. **Delete**: Remove a task by ID
5. **Toggle Status**: Change the completed status by ID