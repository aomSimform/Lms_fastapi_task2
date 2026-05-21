<<<<<<< HEAD
from fastapi import APIRouter
from ..schema.user import getUserProfile, getAdminProfile
=======
from fastapi import APIRouter, Depends
from ..schema.user import getUserProfile, getAdminProfile, getfullprofile
from ..db.session import SessionLocal
from sqlalchemy.orm import Session, query
from typing import Annotated
from ..crud.user import get_profile
from ..dependencies import get_user, get_db, get_dynamic_profile, getProfileFull, getProfile, get_admin_user
from ..models.user import User, Profile
from sqlalchemy import update
>>>>>>> 0cc7ba475844116b626b27629ae034db893aa336

profile = APIRouter(prefix = "/profile",tags=["Profile"])



<<<<<<< HEAD
@profile.get("/me/")
async def getProfile():
    return {"message":"hello welcome to profile page"}


@profile.patch("/me/")
async def updateProfile():
    return {"message":"profile gets updated suvvessfully"}
=======
@profile.get("/me/", response_model=getUserProfile|getAdminProfile)
async def getProfil(user: Annotated[User, Depends(get_user)],db:Annotated[Session,Depends(get_db)]):
    profile = await get_profile(user.id,db)
    if profile.role=="user":
        return getUserProfile.model_validate(profile)
    return getAdminProfile.model_validate(profile)

@profile.patch("/me/", response_model=getUserProfile|getAdminProfile)
async def updateProfile(
    profile: Annotated[
        getUserProfile | getAdminProfile,
        Depends(get_dynamic_profile)
    ],
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[User, Depends(get_user)]
):
    print(profile.model_dump(exclude_unset=True))
    update_data = profile.model_dump(exclude_unset=True)
    print('hello I ma here ')
    stmt = (
        update(Profile)
        .where(Profile.user_id == user.id)
        .values(**update_data)
    )

    await db.execute(stmt)
    await db.commit()

    return profile



@profile.get("/me/{user_id}/")
async def getProfileUser(profile:Annotated[getAdminProfile,Depends(getProfileFull)], user:Annotated[User, Depends(get_admin_user)]):
    return profile  


@profile.patch("/me/{user_id}/", response_model=getfullprofile)
async def getProfileUser(profile:Annotated[getAdminProfile,Depends(getProfile)], user_id:int, db:Annotated[Session, Depends(get_db)],user:Annotated[User, Depends(get_admin_user)]):
    profile_dict = profile[1].model_dump()
    print(profile_dict)
    stmt = (
        update(Profile)
        .where(Profile.user_id == user_id)
        .values(**profile_dict)
    )
    print(profile[0])
    await db.execute(stmt)
    await db.commit()
    print('profile:-',profile[0])
    return profile[0]
    
    


>>>>>>> 0cc7ba475844116b626b27629ae034db893aa336
