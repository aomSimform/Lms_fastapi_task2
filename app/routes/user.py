from fastapi import APIRouter, Depends
from ..schema.user import UserCreate, UserResponse, loginUser, TokenResponse
from ..dependencies import get_db
from sqlalchemy.orm import Session
from typing import Annotated
from ..crud.user import registerUser
from pwdlib import PasswordHash
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from ..service.user import LoginUser
from ..utils.security import password_hash
user=APIRouter()


@user.post("/Register/",response_model = UserResponse)
async def register(user: UserCreate, session:Annotated[Session,Depends(get_db)]):
    password = user.password
    user.password = password_hash.hash(password)
    usermodel = await registerUser(user,session)
    return usermodel



@user.post("/Login/",response_model=TokenResponse)
async def Login(session: Annotated[Session, Depends(get_db)], form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    print('cndjvdjvdjvvjhjffjvbn')
    token = await LoginUser(form_data.username, form_data.password,session)
    return {
        "access_token":token, "token_type":"bearer"
    }