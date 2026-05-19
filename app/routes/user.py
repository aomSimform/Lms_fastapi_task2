from fastapi import APIRouter, Depends
from ..schema.user import UserCreate
from ..dependencies import get_db
from sqlalchemy.orm import Session
from typing import Annotated
from ..crud.user import registerUser

user=APIRouter()


@user.post("/Register/")
async def register(user: UserCreate, session:Annotated[Session,Depends(get_db)]):
    usermodel = await registerUser(user,session)
    return usermodel