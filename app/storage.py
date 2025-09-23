import uuid
import logging
from logger import logger
from datetime import datetime
from typing import List, Optional, Dict
from models import TaskCreate, Task, TaskComplete, ApplicationLog

logger = logging.getLogger(__name__)

class InMemoryStorage:
    def __init__(self):
        self.tasks: Dict[str, Task] = {}  # task_id: Task
        self.application_logs: List[ApplicationLog] = [] # all app logs
    
    def create_task(self, task_data: TaskCreate) -> Task:
        task_id = str(uuid.uuid4())
        new_task = Task(
            id=task_id,
            **task_data.model_dump(),
            is_completed=False,
            created_at=datetime.now(),
            completed_at=None
        )
        self.tasks[task_id] = new_task
        logger.info(f"Task created: {new_task.title} (ID: {task_id})")
        return new_task
    
    def get_all_tasks(self, completed: Optional[bool] = None) -> List[Task]:
        if completed is None:
            return list(self.tasks.values())
        return [task for task in self.tasks.values() if task.is_completed == completed] # filtering by completeness
    
    def get_task(self, task_id: str) -> Optional[Task]: # by id
        return self.tasks.get(task_id)
    
    def complete_task(self, task_id: str, completion_data: TaskComplete) -> Optional[Task]:
        if task_id not in self.tasks:
            return None
        task = self.tasks[task_id]
        task.is_completed = True
        task.completed_at = datetime.now()
        logger.info(f"Task completed: {task.title} (ID: {task_id})")
        return task
    
    def add_application_log(self, log_data: ApplicationLog):
        self.application_logs.append(log_data)
    
    def get_application_logs(self) -> List[ApplicationLog]:
        return self.application_logs.copy()
    
    def clear(self): # for tests only
        self.tasks.clear()
        self.application_logs.clear()
        logger.info("Storage has been cleared")

storage = InMemoryStorage()