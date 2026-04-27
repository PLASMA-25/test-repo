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
    Get all tasks with optional status filter
    
    Query Parameters:
        status (str): Filter by status (optional)
    
    Returns:
        json: List of all tasks or filtered by status
    """
    status = request.args.get('status')
    
    if status:
        tasks = task_service.get_tasks_by_status(status)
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
            "description": "Task description" (optional)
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
            description=data.get('description', '')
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
            "status": "New status" (optional)
        }
    
    Returns:
        json: Updated task details or 404 if not found
    """
    data = request.get_json() or {}
    
    task = task_service.update_task(
        task_id,
        title=data.get('title'),
        description=data.get('description'),
        status=data.get('status')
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
