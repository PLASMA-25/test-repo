"""
Task Service - Business logic for task management
"""

from typing import List, Optional
from app.models.task import Task


class TaskService:
    """
    Service class for managing tasks
    Implements business logic for CRUD operations
    """
    
    def __init__(self):
        """Initialize the task service with empty task storage"""
        self.tasks: List[Task] = []
    
    def create_task(self, title: str, description: str = "") -> Task:
        """
        Create a new task
        
        Args:
            title (str): Title of the task
            description (str): Description of the task
            
        Returns:
            Task: The created task object
            
        Raises:
            ValueError: If title is empty
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        
        task = Task(title=title, description=description)
        self.tasks.append(task)
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks
        
        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID
        
        Args:
            task_id (int): ID of the task to retrieve
            
        Returns:
            Task: The task object or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_tasks_by_status(self, status: str) -> List[Task]:
        """
        Get all tasks with a specific status
        
        Args:
            status (str): Status to filter by
            
        Returns:
            List[Task]: List of tasks matching the status
        """
        return [task for task in self.tasks if task.status == status]
    
    def update_task(self, task_id: int, title: str = None, 
                   description: str = None, status: str = None) -> Optional[Task]:
        """
        Update a task
        
        Args:
            task_id (int): ID of the task to update
            title (str): New title (optional)
            description (str): New description (optional)
            status (str): New status (optional)
            
        Returns:
            Task: Updated task object or None if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.update(title=title, description=description, status=status)
            return task
        return None
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task
        
        Args:
            task_id (int): ID of the task to delete
            
        Returns:
            bool: True if task was deleted, False if not found
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(i)
                return True
        return False
    
    def complete_task(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as completed
        
        Args:
            task_id (int): ID of the task to complete
            
        Returns:
            Task: Completed task object or None if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.complete()
            return task
        return None
    
    def get_task_count(self) -> int:
        """
        Get total number of tasks
        
        Returns:
            int: Total number of tasks
        """
        return len(self.tasks)
