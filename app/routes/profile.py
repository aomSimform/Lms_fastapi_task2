from fastapi import APIRouter
from ..schema.user import getUserProfile, getAdminProfile

profile = APIRouter(prefix = "/profile",tags=["Profile"])



@profile.get("/me/")
async def getProfile():
    return {"message":"hello welcome to profile page"}


@profile.patch("/me/")
async def updateProfile():
    return {"message":"profile gets updated suvvessfully"}