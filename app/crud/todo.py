from sqlalchemy import select, update, delete
from ..models.todo import Task, Todo
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

async def get_all_todo(task_id: int, user_id: int, db):
    result = await db.execute(
        select(Todo)
        .join(Task)
        .where(
            Task.id == task_id,
            Task.created_by_id == user_id
        )
    )
    return result.scalars().all()


async def get_todo(todo_id: int, user_id: int, db):
    result = await db.execute(
        select(Todo)
        .join(Task)
        .where(
            Todo.id == todo_id,
            Task.created_by_id == user_id
        )
    )
    return result.scalar_one_or_none()


async def create_todo(task_id: int, description: str, user_id: int, db):
    try:
        task_result = await db.execute(
        select(Task).where(
            Task.id == task_id,
            Task.created_by_id == user_id
        )
    )

        task = task_result.scalar_one_or_none()

        if not task:
            return None

        todo = Todo(
            description=description,
            task_id=task_id
        )

        db.add(todo)
        await db.commit()
        await db.refresh(todo)
    except IntegrityError:
        raise HTTPException(status_code=400,detail="task with same topic already exist")

    return todo


async def update_todo(todo_id: int, data: dict, user_id: int, db):
    stmt = (
        update(Todo)
        .where(
            Todo.id == todo_id,
            Todo.task_id == Task.id,
            Task.created_by_id == user_id
        )
        .values(**data)
        .returning(Todo)
    )

    result = await db.execute(stmt)
    await db.commit()

    return result.scalar_one_or_none()


async def delete_todo(todo_id: int, user_id: int, db):
    stmt = (
        delete(Todo)
        .where(
            Todo.id == todo_id,
            Todo.task_id == Task.id,
            Task.created_by_id == user_id
        )
    )

    result = await db.execute(stmt)
    await db.commit()

    return result.rowcount