from fastapi import FastAPI, Depends
from .dependencies import get_db
from .schema.user import UserCreate
from .routes.user import user
from .routes.profile import profile
from sqlalchemy.orm import Session
from typing import Annotated
app = FastAPI()



app.include_router(user)
app.include_router(profile)