# Task Manager API

A professional Python REST API application for managing tasks with proper project structure, classes, functions, and API endpoints.

## Project Structure

```
task_manager_app/
├── app/
│   ├── __init__.py              # Application factory
│   ├── main.py                  # Entry point
│   ├── models/
│   │   ├── __init__.py          # Model package initialization
│   │   └── task.py              # Task model class
│   ├── services/
│   │   ├── __init__.py          # Service package initialization
│   │   └── task_service.py      # Business logic for task management
│   └── routes/
│       ├── __init__.py          # Routes package initialization
│       └── tasks.py             # API endpoints for tasks
├── config.py                    # Configuration settings
├── requirements.txt             # Project dependencies
└── README.md                    # This file
```

## Features

- **Classes**: `Task` model and `TaskService` for business logic
- **Functions**: CRUD operations, filtering, and status management
- **API**: RESTful endpoints for complete task management
- **Proper Imports**: All packages properly initialized with `__init__.py` files
- **Modular Design**: Separation of concerns (models, services, routes)

## Installation

### 1. Create Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python -m app.main
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Get All Tasks
```
GET /api/tasks
Query Parameters: status (optional) - Filter by status
Response: List of all tasks
```

### Get Specific Task
```
GET /api/tasks/<task_id>
Response: Single task details
```

### Create Task
```
POST /api/tasks
Body: {"title": "Task Title", "description": "Optional description"}
Response: Created task details
```

### Update Task
```
PUT /api/tasks/<task_id>
Body: {"title": "New Title", "description": "New Description", "status": "in_progress"}
Response: Updated task details
```

### Complete Task
```
PATCH /api/tasks/<task_id>/complete
Response: Task marked as completed
```

### Delete Task
```
DELETE /api/tasks/<task_id>
Response: Success message
```

### Get Task Count
```
GET /api/tasks/stats/count
Response: Total number of tasks
```

## Example Usage

### Create a Task
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'
```

### Get All Tasks
```bash
curl http://localhost:5000/api/tasks
```

### Get Pending Tasks
```bash
curl "http://localhost:5000/api/tasks?status=pending"
```

### Update a Task
```bash
curl -X PUT http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

### Complete a Task
```bash
curl -X PATCH http://localhost:5000/api/tasks/1/complete
```

### Delete a Task
```bash
curl -X DELETE http://localhost:5000/api/tasks/1
```

## Package Structure Explanation

### `app/__init__.py`
- Contains the application factory function `create_app()`
- Registers all blueprints
- Manages Flask app initialization

### `app/models/task.py`
- **Task Class**: Data model with attributes and methods
  - Attributes: id, title, description, status, timestamps
  - Methods: update(), complete(), to_dict()

### `app/services/task_service.py`
- **TaskService Class**: Business logic implementation
- Methods: CRUD operations, filtering, status management
- Handles all task-related business logic

### `app/routes/tasks.py`
- API endpoint definitions
- Uses TaskService for business logic
- Handles request/response serialization

## Task Status Values

- `pending`: Task is pending
- `in_progress`: Task is being worked on
- `completed`: Task is completed

## Configuration

Edit `config.py` to modify application settings:
- `DevelopmentConfig`: For development with debugging enabled
- `TestingConfig`: For running tests
- `ProductionConfig`: For production deployment

## Key Features Implemented

✅ **Proper Project Structure**: Organized directories with separate concerns
✅ **Classes**: Task model and TaskService for business logic
✅ **Functions**: Comprehensive CRUD and utility functions
✅ **API**: Complete REST API with proper HTTP methods
✅ **Package Initialization**: All `__init__.py` files for proper imports
✅ **Error Handling**: Proper HTTP status codes and error messages
✅ **Documentation**: Docstrings for all classes and functions
