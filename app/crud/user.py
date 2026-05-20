from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from ..models.user import User, Profile
from sqlalchemy import select
from sqlalchemy.orm import selectinload

async def registerUser(data, db):
    try:
        user_data = data.model_dump(exclude={"confirmPassword"})

        new_user = User(**user_data)

        db.add(new_user)
        await db.flush()
        await db.refresh(new_user)
        await create_profile(new_user.id,db)
        await db.commit()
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
    

async def create_profile(id,db):
    profile = Profile(user_id=id)
    db.add(profile)
    return profile



async def get_profile(user_id,db):
    result = await db.execute(
    select(Profile)
    .options(selectinload(Profile.user))
    .where(Profile.user_id == user_id)
)

    profile = result.scalar_one()
    print("profile:- ",profile)
    return profile