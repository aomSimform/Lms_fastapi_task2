from fastapi import APIRouter, Depends
from ..schema.user import getUserProfile, getAdminProfile
from ..db.session import SessionLocal
from sqlalchemy.orm import Session, query
from typing import Annotated
from ..crud.user import get_profile
from ..dependencies import get_user, get_db, get_dynamic_profile, getProfileFull
from ..models.user import User, Profile
from sqlalchemy import update

profile = APIRouter(prefix = "/profile",tags=["Profile"])



@profile.get("/me/", response_model=getUserProfile|getAdminProfile)
async def getProfile(user: Annotated[User, Depends(get_user)],db:Annotated[Session,Depends(get_db)]):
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
async def getProfileUser(profile:Annotated[getAdminProfile,Depends(getProfileFull)]):
    return profile  


@profile.patch("/me/{user_id}/")
async def getProfileUser(profile:Annotated[getAdminProfile,Depends(getProfileFull)]):
    return profile  


