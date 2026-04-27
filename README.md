# Task Manager API

A professional Python REST API application for managing tasks with proper project structure, classes, functions, and API endpoints.

## 🎯 What's New

✨ **Enhanced Features Added:**
- Priority levels (low, medium, high)
- Due date tracking with overdue detection
- Full-text search functionality
- Advanced filtering by status and priority
- Task statistics and analytics
- Bulk operations (complete multiple tasks)
- Multiple new API endpoints

## Project Structure

```
task_manager_app/
├── app/
│   ├── __init__.py              # Application factory
│   ├── main.py                  # Entry point
│   ├── models/
│   │   ├── __init__.py          # Model package initialization
│   │   └── task.py              # Task model class (enhanced)
│   ├── services/
│   │   ├── __init__.py          # Service package initialization
│   │   └── task_service.py      # Business logic (with new methods)
│   └── routes/
│       ├── __init__.py          # Routes package initialization
│       └── tasks.py             # API endpoints (expanded)
├── config.py                    # Configuration settings
├── requirements.txt             # Project dependencies
└── README.md                    # This file
```

## Features

- **Classes**: `Task` model (now with priority and due dates) and `TaskService` for business logic
- **Functions**: CRUD operations, search, filtering, statistics, and bulk operations
- **API**: RESTful endpoints with advanced filtering and search capabilities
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
python run.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Basic CRUD Operations

#### Get All Tasks (with optional filters)
```
GET /api/tasks?status=pending&priority=high&search=query
Query Parameters:
  - status (str): Filter by status (optional)
  - priority (str): Filter by priority (optional)
  - search (str): Search in title/description (optional)
Response: List of all tasks
```

#### Get Specific Task
```
GET /api/tasks/<task_id>
Response: Single task details
```

#### Create Task
```
POST /api/tasks
Body: {
  "title": "Task Title" (required),
  "description": "Optional description",
  "priority": "low|medium|high" (default: medium)
}
Response: Created task details
```

#### Update Task
```
PUT /api/tasks/<task_id>
Body: {
  "title": "New Title" (optional),
  "description": "New Description" (optional),
  "status": "New status" (optional),
  "priority": "low|medium|high" (optional)
}
Response: Updated task details
```

#### Complete Task
```
PATCH /api/tasks/<task_id>/complete
Response: Task marked as completed
```

#### Delete Task
```
DELETE /api/tasks/<task_id>
Response: Success message
```

### Advanced Search & Filtering

#### Search Tasks
```
GET /api/tasks/search?q=search+query
Response: List of matching tasks
```

#### Get Tasks by Priority
```
GET /api/tasks/priority/<priority>
Response: List of tasks with specified priority
```

#### Get Overdue Tasks
```
GET /api/tasks/overdue
Response: List of tasks past their due date
```

#### Get High Priority Tasks
```
GET /api/tasks/high-priority
Response: List of high priority tasks
```

### Statistics & Bulk Operations

#### Get Task Count
```
GET /api/tasks/stats/count
Response: Total number of tasks
```

#### Get Task Statistics
```
GET /api/tasks/stats/all
Response: Comprehensive statistics (total, completed, pending, etc.)
```

#### Bulk Complete Tasks
```
PATCH /api/tasks/bulk/complete
Body: {
  "task_ids": [1, 2, 3]
}
Response: Number of tasks completed
```

## Task Attributes

- **id**: Unique identifier (auto-generated)
- **title**: Task name (required)
- **description**: Task details
- **status**: pending | in_progress | completed
- **priority**: low | medium | high (default: medium)
- **due_date**: Optional due date for the task
- **is_overdue**: Boolean indicating if task is overdue
- **created_at**: Creation timestamp
- **updated_at**: Last modification timestamp

## Example Usage

### Create a Task with Priority
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "priority": "high"}'
```

### Search Tasks
```bash
curl "http://localhost:5000/api/tasks/search?q=groceries"
```

### Get High Priority Tasks
```bash
curl "http://localhost:5000/api/tasks/high-priority"
```

### Get Statistics
```bash
curl "http://localhost:5000/api/tasks/stats/all"
```

### Get Overdue Tasks
```bash
curl "http://localhost:5000/api/tasks/overdue"
```

### Update Task Priority
```bash
curl -X PUT http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"priority": "high"}'
```

### Bulk Complete Tasks
```bash
curl -X PATCH http://localhost:5000/api/tasks/bulk/complete \
  -H "Content-Type: application/json" \
  -d '{"task_ids": [1, 2, 3]}'
```

## Package Structure Explanation

### `app/__init__.py`
- Contains the application factory function `create_app()`
- Registers all blueprints
- Manages Flask app initialization

### `app/models/task.py`
- **Task Class**: Data model with attributes and methods
  - Attributes: id, title, description, status, **priority**, **due_date**, timestamps
  - Methods: update(), complete(), **is_overdue()**, **set_priority()**, to_dict()
  - Methods support priority validation and date handling

### `app/services/task_service.py`
- **TaskService Class**: Business logic implementation
- Standard Methods: CRUD operations, filtering by status
- **New Methods**: 
  - `get_tasks_by_priority()` - Filter by priority
  - `search_tasks()` - Full-text search
  - `get_overdue_tasks()` - Find overdue tasks
  - `get_high_priority_tasks()` - Quick access to urgent tasks
  - `bulk_complete_tasks()` - Complete multiple tasks
  - `bulk_delete_tasks()` - Delete multiple tasks
  - `get_task_statistics()` - Get comprehensive stats

### `app/routes/tasks.py`
- API endpoint definitions
- Uses TaskService for business logic
- Handles request/response serialization
- **New Endpoints**: Search, priority filtering, overdue, statistics, bulk operations

## Task Priority Values

- `low`: Low priority task
- `medium`: Normal priority task (default)
- `high`: High priority task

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
✅ **NEW - Priority Support**: Tasks now have priority levels
✅ **NEW - Search Functionality**: Full-text search in titles and descriptions
✅ **NEW - Advanced Filtering**: Filter by multiple criteria
✅ **NEW - Statistics**: Comprehensive task analytics
✅ **NEW - Bulk Operations**: Complete or delete multiple tasks at once

