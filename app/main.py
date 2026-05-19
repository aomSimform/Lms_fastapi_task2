from fastapi import FastAPI, Depends
from .dependencies import get_db
from .schema.user import UserCreate
from .routes.user import user
from sqlalchemy.orm import Session
from typing import Annotated
app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Hello FastAPI"}



app.include_router(user)