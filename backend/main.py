from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Temporary storage for tasks
tasks = []

# Task data model
class Task(BaseModel):
    title: str
    completed: bool = False


# Health endpoint
@app.get("/health")
def health():
    return {"status": "ok"}


# GET: Retrieve all tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# POST: Create a new task
@app.post("/tasks")
def create_task(task: Task):
    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "completed": task.completed
    }

    tasks.append(new_task)

    return new_task