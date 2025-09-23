import logging
from typing import Optional
from fastapi import FastAPI, status, HTTPException
from storage import storage
from models import TaskCreate, TaskComplete

# configuring logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Eunoia API", 
    description="Automated planning system with contextual scheduler",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {"message": "Eunoia MVP - Automated Planning System", "status": "working"}

@app.post("/tasks/", status_code=status.HTTP_201_CREATED)
async def create_new_task(task: TaskCreate):
    try:
        logger.info(f"Creating a new task: {task.title}")
        new_task = storage.create_task(task)
        return {
            "success": True,
            "message": "Task has been created",
            "task": new_task
        }
    except ValueError as e:
        logger.warning(f"Validation error when creating a task: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.warning(f"Unexpected error when creating a task: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error when creating a task")

@app.get("/tasks/")
async def get_all_tasks(completed: Optional[bool] = None):
    try:
        logger.info(f"Getting tasks: completed={completed}")
        tasks = storage.get_all_tasks(completed)
        return {
            "success": True,
            "total_tasks": len(tasks),
            "tasks": tasks
        }
    except Exception as e:
        logger.error(f"Error when receiving tasks: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error when receiving tasks")

@app.get("/tasks/{task_id}")
async def get_task(task_id: str):
    try:
        task = storage.get_task(task_id)
        if not task:
            logger.warning(f"Task {task_id} is not found")
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        return {
            "success": True,
            "task": task
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Task {task_id} receipt error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.put("/tasks/{task_id}/complete")
async def complete_task(
    task_id: str,
    completion_data: TaskComplete
):
    try:
        task = storage.complete_task(task_id, completion_data)
        if not task:
            logger.warning(f"Task {task_id} is not found")
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task is not found")
        logger.info(f"Task {task_id} completed successfully")
        return {
            "success": True,
            "message": "Task completed successfully",
            "task": task
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error at the end of task: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Error at the end of task: {str(e)}")

@app.get("/execution-logs/")
async def get_execution_logs():
    try:
        logger.info(f"Getting execution logs")
        logs = storage.get_execution_logs() 
        return {
            "success": True,
            "total_logs": len(logs),
            "logs": logs
        }
    except Exception as e:
        logger.error(f"Error when receiving logs: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Error when receiving logs: {str(e)}")

@app.delete("/reset/")
async def reset_storage():
    try:
        storage.clear()
        return {
            "success": True,
            "message": "Storage has been cleared"
        }
    except Exception as e:
        logger.error(f"Storage cleanup error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8000
    )