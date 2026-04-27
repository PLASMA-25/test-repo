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
    
    def create_task(self, title: str, description: str = "", priority: str = "medium") -> Task:
        """
        Create a new task with priority support
        
        Args:
            title (str): Title of the task
            description (str): Description of the task
            priority (str): Priority level (low, medium, high)
            
        Returns:
            Task: The created task object
            
        Raises:
            ValueError: If title is empty
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        
        task = Task(title=title, description=description, priority=priority)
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
    
    def get_tasks_by_priority(self, priority: str) -> List[Task]:
        """
        Get all tasks with a specific priority
        
        Args:
            priority (str): Priority to filter by (low, medium, high)
            
        Returns:
            List[Task]: List of tasks matching the priority
        """
        return [task for task in self.tasks if task.priority == priority]
    
    def search_tasks(self, query: str) -> List[Task]:
        """
        Search tasks by title or description
        
        Args:
            query (str): Search query string
            
        Returns:
            List[Task]: List of tasks matching the query
        """
        query_lower = query.lower()
        return [task for task in self.tasks 
                if query_lower in task.title.lower() or 
                   query_lower in task.description.lower()]
    
    def get_overdue_tasks(self) -> List[Task]:
        """
        Get all overdue tasks
        
        Returns:
            List[Task]: List of overdue tasks
        """
        return [task for task in self.tasks if task.is_overdue()]
    
    def get_high_priority_tasks(self) -> List[Task]:
        """
        Get all high priority tasks
        
        Returns:
            List[Task]: List of high priority tasks
        """
        return self.get_tasks_by_priority('high')
    
    def update_task(self, task_id: int, title: str = None, 
                   description: str = None, status: str = None,
                   priority: str = None) -> Optional[Task]:
        """
        Update a task with extended parameters
        
        Args:
            task_id (int): ID of the task to update
            title (str): New title (optional)
            description (str): New description (optional)
            status (str): New status (optional)
            priority (str): New priority level (optional)
            
        Returns:
            Task: Updated task object or None if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.update(title=title, description=description, status=status, priority=priority)
            return task
        return None
    
    def bulk_complete_tasks(self, task_ids: List[int]) -> int:
        """
        Mark multiple tasks as complete
        
        Args:
            task_ids (List[int]): List of task IDs to complete
            
        Returns:
            int: Number of tasks completed
        """
        count = 0
        for task_id in task_ids:
            if self.complete_task(task_id):
                count += 1
        return count
    
    def bulk_delete_tasks(self, task_ids: List[int]) -> int:
        """
        Delete multiple tasks
        
        Args:
            task_ids (List[int]): List of task IDs to delete
            
        Returns:
            int: Number of tasks deleted
        """
        count = 0
        for task_id in task_ids:
            if self.delete_task(task_id):
                count += 1
        return count
    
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
    
    def get_task_statistics(self) -> dict:
        """
        Get statistics about tasks
        
        Returns:
            dict: Statistics including counts by status and priority
        """
        total = self.get_task_count()
        completed = len(self.get_tasks_by_status('completed'))
        pending = len(self.get_tasks_by_status('pending'))
        in_progress = len(self.get_tasks_by_status('in_progress'))
        high_priority = len(self.get_high_priority_tasks())
        overdue = len(self.get_overdue_tasks())
        
        return {
            'total_tasks': total,
            'completed': completed,
            'pending': pending,
            'in_progress': in_progress,
            'high_priority': high_priority,
            'overdue': overdue,
            'completion_rate': (completed / total * 100) if total > 0 else 0
        }
