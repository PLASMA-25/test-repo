"""
Task Model - Represents a task object
"""

from datetime import datetime
from typing import Dict, Any, Optional


class Task:
    """
    Task class to represent a task item
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task
        description (str): Detailed description of the task
        status (str): Status of the task (pending, in_progress, completed)
        priority (str): Priority level (low, medium, high)
        due_date (datetime): Optional due date for the task
        created_at (datetime): Timestamp when task was created
        updated_at (datetime): Timestamp when task was last updated
    """
    
    _id_counter = 1
    VALID_PRIORITIES = ['low', 'medium', 'high']
    
    def __init__(self, title: str, description: str = "", status: str = "pending",
                 priority: str = "medium", due_date: Optional[datetime] = None):
        """
        Initialize a Task instance
        
        Args:
            title (str): Title of the task
            description (str): Description of the task (optional)
            status (str): Initial status of the task (default: pending)
            priority (str): Priority level (default: medium)
            due_date (datetime): Optional due date
        """
        self.id = Task._id_counter
        Task._id_counter += 1
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority if priority in self.VALID_PRIORITIES else "medium"
        self.due_date = due_date
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
    
    def update(self, title: str = None, description: str = None, status: str = None,
               priority: str = None, due_date: Optional[datetime] = None) -> None:
        """
        Update task properties with validation
        
        Args:
            title (str): New title (optional)
            description (str): New description (optional)
            status (str): New status (optional)
            priority (str): New priority level (optional)
            due_date (datetime): New due date (optional)
        """
        if title:
            self.title = title
        if description is not None:
            self.description = description
        if status:
            self.status = status
        if priority and priority in self.VALID_PRIORITIES:
            self.priority = priority
        if due_date is not None:
            self.due_date = due_date
        self.updated_at = datetime.now()
    
    def complete(self) -> None:
        """Mark task as completed"""
        self.status = "completed"
        self.updated_at = datetime.now()
    
    def is_overdue(self) -> bool:
        """Check if task is overdue"""
        if self.due_date and self.status != "completed":
            return datetime.now() > self.due_date
        return False
    
    def set_priority(self, priority: str) -> bool:
        """
        Set task priority with validation
        
        Returns:
            bool: True if priority set, False if invalid
        """
        if priority in self.VALID_PRIORITIES:
            self.priority = priority
            self.updated_at = datetime.now()
            return True
        return False
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert task to dictionary representation
        
        Returns:
            Dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "is_overdue": self.is_overdue(),
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }
    
    def __repr__(self) -> str:
        """String representation of Task"""
        return f"Task(id={self.id}, title='{self.title}', priority='{self.priority}')"
