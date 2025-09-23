from enum import Enum
from typing import Optional
from pydantic import BaseModel
from datetime import datetime, date

class Priority(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    duration: int # in minutes
    priority: Priority
    deadline: Optional[date] = None

class TaskCreate(TaskBase):
    pass

class Task(TaskBase):
    id: str
    is_completed: bool
    created_at: datetime
    completed_at: Optional[datetime] = None

class TaskComplete(BaseModel):
    actual_duration: Optional[int] = None
    notes: Optional[str] = None

class TaskCompletionRecord(BaseModel):
    task_id: str
    task_title: str
    estimated_duration: int
    actual_duration: Optional[int] = None
    completion_date: datetime
    notes: Optional[str] = None

class ApplicationLog(BaseModel):
    timestamp: datetime
    level: str  # info, warning, error, ...
    message: str