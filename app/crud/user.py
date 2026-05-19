from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from ..models.user import User
from sqlalchemy import select

async def registerUser(data, db):
    try:
        user_data = data.model_dump(exclude={"confirmPassword"})

        new_user = User(**user_data)

        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)

        return new_user

    except IntegrityError:
        await db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Username already exists"
        )
        
        
async def get_user_by_username(username,db):
    result = await db.execute(
        select(User).where(User.username == username)
    )
    print('hdjbhdbvhdbhdbh')
    user = result.scalar_one_or_none()
    return user
    