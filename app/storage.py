import uuid
import logging
from datetime import datetime
from typing import List, Optional, Dict
from models import TaskCreate, Task, TaskCompletionUpdate, ExecutionLog

logger = logging.getLogger(__name__)

class InMemoryStorage:
    def __init__(self):
        self.tasks: Dict[str, Task] = {}  # task_id: Task
        self.execution_logs: List[ExecutionLog] = []
    
    def create_task(self, task_data: TaskCreate) -> Task:
        task_id = str(uuid.uuid4())
        new_task = Task(
            id=task_id,
            *task_data.model_dump(),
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
    
    def complete_task(self, task_id: str, completion_data: TaskCompletionUpdate) -> Optional[Task]:
        if task_id not in self.tasks:
            return None
        task = self.tasks[task_id]
        task.is_completed = True
        task.completed_at = datetime.now()
        execution_log = ExecutionLog(
            task_id=task_id,
            task_title=task.title,
            estimated_duration=task.duration,
            actual_duration=completion_data.actual_duration,
            completion_date=datetime.now(),
            notes=completion_data.notes
        )
        self.execution_logs.append(execution_log)
        logger.info(f"Task completed: {task.title} (ID: {task_id})")
        return task
    
    def get_execution_logs(self) -> List[ExecutionLog]: # all
        return self.execution_logs.copy()
    
    def clear_storage(self): # for tests only
        self.tasks.clear()
        self.execution_logs.clear()
        logger.info("Storage has been cleared")

storage = InMemoryStorage()