"""
Task Routes - API endpoints for task management
"""

from flask import request, jsonify
from app.routes import tasks_bp
from app.services.task_service import TaskService

# Create a task service instance
task_service = TaskService()


@tasks_bp.route('/', methods=['GET'])
def get_tasks():
    """
    Get all tasks with optional filtering
    
    Query Parameters:
        status (str): Filter by status (optional)
        priority (str): Filter by priority (optional)
        search (str): Search in title/description (optional)
    
    Returns:
        json: List of tasks with optional filters applied
    """
    status = request.args.get('status')
    priority = request.args.get('priority')
    search = request.args.get('search')
    
    if search:
        tasks = task_service.search_tasks(search)
    elif status and priority:
        status_tasks = task_service.get_tasks_by_status(status)
        tasks = [t for t in status_tasks if t.priority == priority]
    elif status:
        tasks = task_service.get_tasks_by_status(status)
    elif priority:
        tasks = task_service.get_tasks_by_priority(priority)
    else:
        tasks = task_service.get_all_tasks()
    
    return jsonify({
        'success': True,
        'count': len(tasks),
        'tasks': [task.to_dict() for task in tasks]
    }), 200


@tasks_bp.route('/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """
    Get a specific task by ID
    
    Args:
        task_id (int): ID of the task
    
    Returns:
        json: Task details or 404 if not found
    """
    task = task_service.get_task_by_id(task_id)
    
    if not task:
        return jsonify({
            'success': False,
            'error': f'Task with ID {task_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'task': task.to_dict()
    }), 200


@tasks_bp.route('/', methods=['POST'])
def create_task():
    """
    Create a new task
    
    Request Body:
        {
            "title": "Task title",
            "description": "Task description" (optional),
            "priority": "low|medium|high" (optional)
        }
    
    Returns:
        json: Created task details
    """
    data = request.get_json()
    
    if not data or 'title' not in data:
        return jsonify({
            'success': False,
            'error': 'Title is required'
        }), 400
    
    try:
        task = task_service.create_task(
            title=data['title'],
            description=data.get('description', ''),
            priority=data.get('priority', 'medium')
        )
        return jsonify({
            'success': True,
            'message': 'Task created successfully',
            'task': task.to_dict()
        }), 201
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@tasks_bp.route('/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """
    Update an existing task
    
    Args:
        task_id (int): ID of the task to update
    
    Request Body:
        {
            "title": "New title" (optional),
            "description": "New description" (optional),
            "status": "New status" (optional),
            "priority": "low|medium|high" (optional)
        }
    
    Returns:
        json: Updated task details or 404 if not found
    """
    data = request.get_json() or {}
    
    task = task_service.update_task(
        task_id,
        title=data.get('title'),
        description=data.get('description'),
        status=data.get('status'),
        priority=data.get('priority')
    )
    
    if not task:
        return jsonify({
            'success': False,
            'error': f'Task with ID {task_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'message': 'Task updated successfully',
        'task': task.to_dict()
    }), 200


@tasks_bp.route('/<int:task_id>/complete', methods=['PATCH'])
def complete_task(task_id):
    """
    Mark a task as completed
    
    Args:
        task_id (int): ID of the task to complete
    
    Returns:
        json: Completed task details or 404 if not found
    """
    task = task_service.complete_task(task_id)
    
    if not task:
        return jsonify({
            'success': False,
            'error': f'Task with ID {task_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'message': 'Task marked as completed',
        'task': task.to_dict()
    }), 200


@tasks_bp.route('/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """
    Delete a task
    
    Args:
        task_id (int): ID of the task to delete
    
    Returns:
        json: Success message or 404 if not found
    """
    deleted = task_service.delete_task(task_id)
    
    if not deleted:
        return jsonify({
            'success': False,
            'error': f'Task with ID {task_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'message': f'Task {task_id} deleted successfully'
    }), 200


@tasks_bp.route('/stats/count', methods=['GET'])
def get_task_count():
    """
    Get total count of tasks
    
    Returns:
        json: Total number of tasks
    """
    count = task_service.get_task_count()
    return jsonify({
        'success': True,
        'total_tasks': count
    }), 200


@tasks_bp.route('/search', methods=['GET'])
def search_tasks_endpoint():
    """
    Search tasks by title or description
    
    Query Parameters:
        q (str): Search query (required)
    
    Returns:
        json: List of matching tasks
    """
    query = request.args.get('q', '').strip()
    
    if not query:
        return jsonify({
            'success': False,
            'error': 'Search query (q) is required'
        }), 400
    
    tasks = task_service.search_tasks(query)
    
    return jsonify({
        'success': True,
        'query': query,
        'count': len(tasks),
        'tasks': [task.to_dict() for task in tasks]
    }), 200


@tasks_bp.route('/priority/<priority>', methods=['GET'])
def get_tasks_by_priority_endpoint(priority):
    """
    Get all tasks with a specific priority
    
    Args:
        priority (str): Priority level (low, medium, high)
    
    Returns:
        json: List of tasks with specified priority
    """
    tasks = task_service.get_tasks_by_priority(priority)
    
    return jsonify({
        'success': True,
        'priority': priority,
        'count': len(tasks),
        'tasks': [task.to_dict() for task in tasks]
    }), 200


@tasks_bp.route('/overdue', methods=['GET'])
def get_overdue_tasks():
    """
    Get all overdue tasks
    
    Returns:
        json: List of overdue tasks
    """
    tasks = task_service.get_overdue_tasks()
    
    return jsonify({
        'success': True,
        'count': len(tasks),
        'tasks': [task.to_dict() for task in tasks]
    }), 200


@tasks_bp.route('/high-priority', methods=['GET'])
def get_high_priority_tasks():
    """
    Get all high priority tasks
    
    Returns:
        json: List of high priority tasks
    """
    tasks = task_service.get_high_priority_tasks()
    
    return jsonify({
        'success': True,
        'count': len(tasks),
        'tasks': [task.to_dict() for task in tasks]
    }), 200


@tasks_bp.route('/stats/all', methods=['GET'])
def get_task_statistics():
    """
    Get comprehensive task statistics
    
    Returns:
        json: Detailed statistics about tasks
    """
    stats = task_service.get_task_statistics()
    
    return jsonify({
        'success': True,
        'statistics': stats
    }), 200


@tasks_bp.route('/bulk/complete', methods=['PATCH'])
def bulk_complete_tasks_endpoint():
    """
    Complete multiple tasks at once
    
    Request Body:
        {
            "task_ids": [1, 2, 3]
        }
    
    Returns:
        json: Number of tasks completed
    """
    data = request.get_json() or {}
    task_ids = data.get('task_ids', [])
    
    if not task_ids:
        return jsonify({
            'success': False,
            'error': 'task_ids array is required'
        }), 400
    
    count = task_service.bulk_complete_tasks(task_ids)
    
    return jsonify({
        'success': True,
        'message': f'{count} tasks marked as completed',
        'completed_count': count
    }), 200
