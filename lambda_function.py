from fastapi import FastAPI, HTTPException
import uuid
from datetime import datetime

app = FastAPI()

tasks = {}

@app.post("/task")
def create_task(task: dict):
    if "title" not in task or "description" not in task:
        raise HTTPException(status_code=400, detail="Missing fields")

    task_id = str(uuid.uuid4())

    tasks[task_id] = {
        "task_id": task_id,
        "title": task["title"],
        "description": task["description"],
        "status": "Pending",
        "created_at": datetime.utcnow().isoformat()
    }

    return tasks[task_id]

@app.get("/tasks")
def get_tasks():
    return list(tasks.values())

@app.get("/task/{task_id}")
def get_task(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]

@app.put("/task/{task_id}")
def update_task(task_id: str, status: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks[task_id]["status"] = status
    return {"message": "Task updated"}

@app.delete("/task/{task_id}")
def delete_task(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
    return {"message": "Task deleted"}
