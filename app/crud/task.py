from sqlalchemy import select, update, delete
from ..models.todo import Task
from sqlalchemy.orm import selectinload
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

async def tasks_by_user_id(user_id: int, db):
    result = await db.execute(
        select(Task).where(Task.created_by_id == user_id)
    )
    tasks = result.scalars().all()
    return tasks


async def create_task(user_id: int, topic: str, description: str, db):
    try:
        task = Task(
        topic=topic,
        description=description,
        created_by_id=user_id
    )

        db.add(task)
        await db.commit()
        await db.refresh(task)
    
    except IntegrityError:
        raise HTTPException(status_code=400,detail="task with same topic already exist")

    return task


async def get_task_id(task_id: int, db):
    try:
        result = await db.execute(
        select(Task)
        .options(selectinload(Task.todo))
        .where(Task.id == task_id)
        )
        return result.scalar_one_or_none()
    except Exception as e:
        raise HTTPException(status_code=400, detail = 'task does not exisst')


async def update_task(task_id: int, data: dict, db):
    data = data.model_dump()
    print("hello", data)
    stmt = (
        update(Task)
        .where(Task.id == task_id)
        .values(**data)
    )

    await db.execute(stmt)
    await db.commit()
    return await get_task_id(task_id,db)


async def delete_task(task_id: int, db):
    stmt = delete(Task).where(Task.id == task_id)
    await db.execute(stmt)
    await db.commit()