from fastapi import FastAPI, Depends
from .dependencies import get_db
from .schema.user import UserCreate
from .routes.user import user
from .routes.profile import profile
from sqlalchemy.orm import Session
from typing import Annotated
from .routes.task import task
from .routes.todos import todo
app = FastAPI()



app.include_router(user)
app.include_router(profile)
app.include_router(task)
app.include_router(todo)