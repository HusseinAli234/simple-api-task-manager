from fastapi import FastAPI
from db import Task,TaskUpdate,TaskCreate,Status
from datetime import datetime
from fastapi import HTTPException
app = FastAPI()
tasks_db = {}
id_count = 0

@app.post("/tasks")
async def task_create(request: TaskCreate):
    global id_count
    date = datetime.now()
    task = Task(id=id_count,created_at=date,**request.model_dump())
    tasks_db[id_count] = task
    id_count +=1
    return task

@app.get("/tasks")
async def tasks_get(status: Status | None = None):
    task_list = list(tasks_db.values())
    if status:
        task_list = list(filter(lambda x: x.status == status,task_list))
        #python style 
        #task_list = [x for x in task_list if x.status == status]
    return task_list

@app.get("/tasks/{id}")
async def task_get(id: int):        
    task = tasks_db.get(id)
    if not task:
        raise HTTPException(status_code=404,detail="Task not found")
    return task

@app.get("/tasks/{id}")


@app.put("/tasks/{id}")
async def task_put(id: int,request: TaskUpdate):
    task = tasks_db.get(id)
    if not task:
        raise HTTPException(status_code=404,detail="Task not found")
    task.status = request.status
    return task
@app.delete("/tasks/{id}")
async def task_delete(id: int):
    try:
        task = tasks_db.pop(id)
    except KeyError:
        raise HTTPException(status_code=404,detail="Task not found")
    return {"message":"Task deleted"}

    
