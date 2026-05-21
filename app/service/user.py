from ..utils.security import password_hash
from ..crud.user import get_user_by_username, get_profile
from fastapi import HTTPException
from datetime import datetime, timedelta, timezone
import jwt

SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

async def authenticate_user(username,password, db):
    print("authenticate",username,password)
    user = await get_user_by_username(username,db)
    if not user:
        return False
    user_valid = verify_password(password,user.password)
    if user_valid:
        return user
    
    print("authenticate")
    return False

def create_access_token(data:dict, expiry: timedelta|None = None):
    to_encode = data.copy()
    if expiry:
        expire = datetime.now(timezone.utc)+expiry 
    else:
        expire = datetime.now(timezone.utc)+timedelta(minutes=15)
    to_encode.update({'exp':expire})
    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm = ALGORITHM)
    return encoded_jwt

async def LoginUser(username, password,db):
    print("helllo")
    user = await authenticate_user(username,password,db)
    print('cndjvdjvfd', user)
    if not user:
        raise HTTPException(status_code = 400, detail = "username or password is incorrect")
    
    access_token_expiry = timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
    profile = await get_profile(user.id,db)
    access_token = create_access_token(data = {'sub':user.username,'role':profile.role},expiry=access_token_expiry)
    print("helllo")
    return access_token








