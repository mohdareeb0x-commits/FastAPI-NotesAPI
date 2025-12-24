from fastapi import FastAPI
from app.schema import TaskBase

app = FastAPI()

data = {1: {"task": "Do the laundry", "status": "pending"}}


@app.get("/task")
async def get_tasks():
    return data


@app.get("/task/{task_id}")
async def get_task(task_id: int):
    return data.get(task_id)


@app.post("/task/{task_id}")
async def create_task(task: TaskBase):
    if data.get(task.id):
        return {"error": "Task ID already exists."}
    data[task.id] = {"task": task, "status": task.completed}
    return data[task.id]


@app.put("/task/{task_id}")
async def update_task(task: TaskBase):
    if not data.get(task.id):
        return {"error": "Task ID not found."}
    if task:
        data[task.id]["task"] = task
    if task.completed:
        data[task.id]["status"] = task.completed
    return data[task.id]


@app.delete("/task/{task_id}")
async def delete_task(task: TaskBase):
    if not data.get(task.id):
        return {"error": "Task ID not found."}
    deleted_task = data.pop(task.id)
    return {"deleted": deleted_task}
