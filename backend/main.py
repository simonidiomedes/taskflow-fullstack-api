from fastapi import FastAPI, HTTPException, status
from schemas import TaskCreate, TaskResponse, TaskUpdate

app = FastAPI(title="TaskFlow API", version="1.0.0")

tasks_db: list[dict] = []
next_id: int = 1


@app.get("/")
def health_check():
    return {"status": "ok", "message": "TaskFlow API is running"}


@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks():
    return tasks_db


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")


@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    global next_id
    new_task = {
        "id": next_id,
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority,
        "completed": False,
    }
    tasks_db.append(new_task)
    next_id += 1
    return new_task


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, payload: TaskUpdate):
    for task in tasks_db:
        if task["id"] == task_id:
            updates = payload.model_dump(exclude_unset=True)
            task.update(updates)
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    for index, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db.pop(index)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")