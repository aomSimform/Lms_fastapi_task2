from ..models.user import User
async def registerUser(user, db):
    user = User(**user.model_dump(exclude={"confirmPassword"}))
    db.add(user)
    await db.commit()
    db.refresh(user)
    return user