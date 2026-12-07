from fastapi import FastAPI, HTTPException
from typing import List
from pydantic import BaseModel

class Task(BaseModel):
    task:str 
    is_done:bool = False

app=FastAPI()

tasks:List[Task]=[]

@app.get("/")
def root():
    return "Welcome to Task Manager"

@app.post("/tasks")
def create_task(task:Task):
    tasks.append(task)
    return tasks

@app.get("/tasks", response_model=List[Task])
def task_list(limit:int=10)->List:
    return tasks[0:limit]

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id:int) -> Task:
    if task_id<len(tasks):
        return tasks[task_id]
    else:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")