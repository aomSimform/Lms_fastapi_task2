from fastapi import FastAPI
from .dependencies import get_db
app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Hello FastAPI"}



@app.get("/register")
async def Register():
    pass