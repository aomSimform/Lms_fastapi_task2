from .db.session import SessionLocal
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated
from fastapi import Depends
import jwt
from sqlalchemy import select
from sqlalchemy.orm import Session
from .crud.user import get_user_by_username, get_profile
from .models.user import User
from fastapi import HTTPException, status, Request
from .schema.user import getUserProfile, getAdminProfile, getfullprofile

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/Login")


SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"


async def get_db():
    async with SessionLocal() as db:
        yield db


async def get_current_user(token: Annotated[str,Depends(oauth2_scheme)], db:Annotated[Session,Depends(get_db)] ):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms = [ALGORITHM])
        username = payload.get('sub')
        user = await get_user_by_username(username, db)
        if user is None:
            raise credentials_exception
        return user
    except:
        raise credentials_exception

async def get_user(user: Annotated[User,Depends(get_current_user)]):
    if not user.is_active:
        raise HTTPException(status_code=400, detail = "user is inactive")
    return user  




async def get_dynamic_profile(data:getUserProfile|getAdminProfile, user:Annotated[User, Depends(get_current_user)], request: Request, db: Annotated[Session, Depends(get_db)]):
    data = await request.json()
    print("hello",data)
    profile =  await get_profile(user.id, db)
    profile_model = getAdminProfile.model_validate(profile)
    profile_model=profile_model.model_copy(update=data)
    print(profile_model)
    print('completed',profile)
    if profile.role=="user":
        return profile_model
    else:
        return profile_model
    
    
async def getProfileFull(user_id:int,db:Annotated[Session,Depends(get_db)]):
    profile = await get_profile(user_id,db)
    for column in profile.__table__.columns:
        print(column.name, getattr(profile, column.name))
    full_profile = getfullprofile.model_validate(profile)
    print(full_profile)
    print(user_id)
    # result = await db.execute(select(User))
    # users = result.scalars().all()
    # for i in users:
    #     print(i.id)
    # print(users)
    if not profile:
        raise HTTPException(status_code=400, detail = "user does not exists")
    
    print(full_profile)
    return full_profile