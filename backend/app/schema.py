from pydantic import BaseModel,EmailStr
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    email:EmailStr
    password:str
class UserLogin(BaseModel):
    email:EmailStr
    password:str
class UserOut(BaseModel):
    id:int
    
    email:EmailStr
    password:str
    is_active:bool
    create_at:datetime

    class Config:
        from_attributes=True

class Token(BaseModel):
    access_token:str
    type_token:str='Bearer'
    refresh_token:Optional[str]=None

class TokenPayload(BaseModel):
    sub:Optional[int]=None
class TodoCreate(BaseModel):
    title:str
    desc:Optional[str]=None
class TodoUpdate(BaseModel):
    title:Optional[str]=None
    desc:Optional[str]=None
    is_completed:Optional[bool]=None
class TodoOut(BaseModel):
    id:int
    title:str
    desc:Optional[str]
    is_completed:bool
    owner_id:int
    create_at:datetime

    class Config:
        from_attributes=True