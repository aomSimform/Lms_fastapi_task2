from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from ..dependencies import get_user, get_db, check_task_exist
from ..models.user import User
from ..schema.todo import TodoCreate, TodoUpdate
from sqlalchemy import Boolean
from ..crud.todo import (
    get_all_todo,
    get_todo,
    create_todo,
    update_todo,
    delete_todo
)

todo = APIRouter(prefix="/todo", tags=["Todo"])


@todo.get("/")
async def getAllTodo(
    task_id: int,
    user: Annotated[User, Depends(get_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
    task: Annotated[Boolean, Depends(check_task_exist)]
):
    print(task)
    todos = await get_all_todo(task_id, user.id, db)
    return todos


@todo.get("/{todo_id}")
async def getTodo(
    todo_id: int,
    user: Annotated[User, Depends(get_user)],
    db: Annotated[AsyncSession, Depends(get_db)]
):
    todo_item = await get_todo(todo_id, user.id, db)

    if not todo_item:
        raise HTTPException(status_code=404, detail="Todo not found")

    return todo_item


@todo.post("/")
async def createTodo(
    task_id: int,
    payload: TodoCreate,
    user: Annotated[User, Depends(get_user)],
    db: Annotated[AsyncSession, Depends(get_db)]
):
    todo_item = await create_todo(
        task_id,
        payload.description,
        user.id,
        db
    )

    if not todo_item:
        raise HTTPException(status_code=404, detail="Task not found")

    return todo_item


@todo.patch("/{todo_id}")
async def updateTodo(
    todo_id: int,
    payload: TodoUpdate,
    user: Annotated[User, Depends(get_user)],
    db: Annotated[AsyncSession, Depends(get_db)]
):
    update_data = payload.model_dump(exclude_unset=True)

    todo_item = await update_todo(
        todo_id,
        update_data,
        user.id,
        db
    )

    if not todo_item:
        raise HTTPException(status_code=404, detail="Todo not found")

    return todo_item


@todo.delete("/{todo_id}")
async def deleteTodo(
    todo_id: int,
    user: Annotated[User, Depends(get_user)],
    db: Annotated[AsyncSession, Depends(get_db)]
):
    deleted = await delete_todo(todo_id, user.id, db)

    if deleted == 0:
        raise HTTPException(status_code=404, detail="Todo not found")

    return {"message": "Todo deleted successfully"}