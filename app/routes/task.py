from fastapi import APIRouter, Depends, HTTPException
from ..dependencies import get_user, get_db
from typing import Annotated
from ..models.user import User
from ..crud.task import tasks_by_user_id, create_task, get_task_id, update_task, delete_task
from sqlalchemy.orm import Session
from ..schema.task import CreateTask, TaskResponseModel, TaskUpdateModel
from .todos import todo


task = APIRouter(prefix = "/task",tags=['Tasks'])



@task.get("/",response_model=list[TaskResponseModel])
async def getTask(user: Annotated[User, Depends(get_user)], db: Annotated[Session,Depends(get_db)]):
    all_tasks = await tasks_by_user_id(user.id,db)
    return all_tasks


@task.post("/", response_model=TaskResponseModel)
async def createTask(user: Annotated[User, Depends(get_user)], db: Annotated[Session,Depends(get_db)], payload: CreateTask):
    created_task = await create_task(user.id, payload.topic, payload.description, db)
    return created_task


@task.get("/{task_id}",response_model=TaskResponseModel)
async def getTaskId(user: Annotated[User, Depends(get_user)], db: Annotated[Session,Depends(get_db)], task_id:int):
    task = await get_task_id(task_id,db)

    if not task:
        raise HTTPException(status_code=401, detail = "task does not exists")
    if task.created_by_id!=user.id:
        raise HTTPException(status_code=401, detail = "task is not creted by you")
    return task


@task.patch("/{task_id}",response_model=TaskResponseModel)
async def updateTask(user: Annotated[User, Depends(get_user)], db: Annotated[Session,Depends(get_db)], task_id:int, payload: TaskUpdateModel):
    print("hello ")
    task = await get_task_id(task_id,db)
    print(task)
    if not task:
        raise HTTPException(status_code=401, detail = "task does not exists")
    if task.created_by_id!=user.id:
        raise HTTPException(status_code=401, detail = "task is not creted by you")
    payload = payload.model_dump(exclude_unset=True)
    task_model = CreateTask.model_validate(task)
    updated_data = task_model.model_copy(update=payload)
    updated_task = await update_task(task_id, updated_data,db)
    return updated_task



@task.delete("/{task_id}")
async def deleteTask(user: Annotated[User, Depends(get_user)], db: Annotated[Session,Depends(get_db)], task_id:int):
    task = await get_task_id(task_id,db)
    if not task:
        raise HTTPException(status_code=401, detail = "task does not exists")
    if task.created_by_id!=user.id:
        raise HTTPException(status_code=401, detail = "task is not creted by you")
    await delete_task(task_id,db)
    return {
        "response":"task gets deleted successfully"
    }
    


    
    