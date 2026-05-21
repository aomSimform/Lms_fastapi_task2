from pydantic import BaseModel, Field, field_validator, model_validator, ValidationInfo, ConfigDict
from typing import Annotated

class UserBase(BaseModel):
    first_name: Annotated[str, Field(min_length=2, max_length=50)]
    last_name: Annotated[str, Field(min_length=2, max_length=50)]
    username: Annotated[str, Field(min_length=6, max_length=20)]
    
    model_config = ConfigDict(from_attributes=True)
    
    


class UserCreate(UserBase):
    password: Annotated[str, Field(min_length=6)]
    confirmPassword: Annotated[str, Field(min_length=6)]
    @field_validator("first_name","last_name","username","password", mode="before")
    @classmethod
    def validate_strip(cls,value):
        return value.strip()
    
    
    @field_validator("first_name","last_name")
    @classmethod
    def validate_field(cls,value,info: ValidationInfo):
        if any(char.isdigit() for char in value):
            raise ValueError(f"{info.field_name} cannot contains digits")
        return value
    
    @model_validator(mode="after")
    def validate_password(self):
        if self.password!=self.confirmPassword:
            raise ValueError("password does not matches")
        return self
    
    
class UserResponse(UserBase):
    id:int
    model_config = ConfigDict(from_attributes=True)



class TokenResponse(BaseModel):
    access_token: str 
    token_type: str 
    
    
class loginUser(BaseModel):
    username:str 
    password: str 
    
    @field_validator('username','password')
    @classmethod
    def validate_strip(cls,value,info: ValidationInfo):
        if any(char.strip()=="" for char in value):
            raise ValueError(f"{info.field_name} cannot be an empty string")
        return value



class getUserProfile(BaseModel):
    bio: str|None
    address: str|None
    phone:int|None
    
    model_config = ConfigDict(from_attributes=True)
    
    


class getAdminProfile(getUserProfile):
    role: str | None = None

    model_config = ConfigDict(from_attributes=True)


class getfullprofile(getAdminProfile):
    user: UserBase

    model_config = ConfigDict(from_attributes=True)
    
    