"""
Routes Package - Contains API endpoint definitions
"""

from flask import Blueprint

# Create blueprint for tasks
tasks_bp = Blueprint('tasks', __name__, url_prefix='/api/tasks')

# Import routes to register them
from app.routes.tasks import *

__all__ = ['tasks_bp']
