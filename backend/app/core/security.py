from passlib.context import CryptContext
from datetime import datetime,timedelta
from jose import jwt 
from app.core.config import settings
from typing import Tuple
pwd_context=CryptContext(schemes=["argon2"], deprecated="auto")

def verfy_password(password:str,hashed:str):
    return pwd_context.verify(password,hashed)
def get_hash_password(password:str):
    
    return pwd_context.hash(password)

def create_token(user_id:int)->Tuple[str,str]:
    now=datetime.utcnow()
    access_payload={
        'sub':str(user_id),
         'exp':now+timedelta(minutes=settings.ACCESS_TOKEN_EXP_MIN),
         'type':'access'
    }
    refresh_payload={
        'sub':str(user_id),
         'exp':now+timedelta(minutes=settings.REFRESH_TOKEN_EXP_DAYS),
         'type':'refresh'
    }

    access_token=jwt.encode(access_payload,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    refresh_token=jwt.encode(refresh_payload,settings.SECRET_KEY,algorithm=settings.ALGORITHM)

    return access_token,refresh_token

def decod_token(token:str):
    return jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])


