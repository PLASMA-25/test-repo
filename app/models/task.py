"""
Task Model - Represents a task object
"""

from datetime import datetime
from typing import Dict, Any


class Task:
    """
    Task class to represent a task item
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task
        description (str): Detailed description of the task
        status (str): Status of the task (pending, in_progress, completed)
        created_at (datetime): Timestamp when task was created
        updated_at (datetime): Timestamp when task was last updated
    """
    
    _id_counter = 1
    
    def __init__(self, title: str, description: str = "", status: str = "pending"):
        """
        Initialize a Task instance
        
        Args:
            title (str): Title of the task
            description (str): Description of the task (optional)
            status (str): Initial status of the task (default: pending)
        """
        self.id = Task._id_counter
        Task._id_counter += 1
        self.title = title
        self.description = description
        self.status = status
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
    
    def update(self, title: str = None, description: str = None, status: str = None) -> None:
        """
        Update task properties
        
        Args:
            title (str): New title (optional)
            description (str): New description (optional)
            status (str): New status (optional)
        """
        if title:
            self.title = title
        if description is not None:
            self.description = description
        if status:
            self.status = status
        self.updated_at = datetime.now()
    
    def complete(self) -> None:
        """Mark task as completed"""
        self.status = "completed"
        self.updated_at = datetime.now()
    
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
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }
    
    def __repr__(self) -> str:
        """String representation of Task"""
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"
