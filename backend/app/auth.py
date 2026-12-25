from fastapi import status,HTTPException,Depends
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordBearer
from app.deps import get_db 
from app.core.security import decod_token
from app.cruds import get_user
from app.model import User
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials

auth_scheme = HTTPBearer()


# outh2schema=OAuth2PasswordBearer(tokenUrl='/api/auth/token')
async def get_current_user(token:HTTPAuthorizationCredentials=Depends(auth_scheme),db:AsyncSession=Depends(get_db))->User:
    cred_error=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='caould not validation cred',headers={'WWW-Authenticate':'Bearer'})
    try:
        payload=decod_token(token=token.credentials)
     
        if payload.get('type')!='access':
            raise cred_error
        user_id=int(payload.get('sub'))
    except Exception :
        raise cred_error
    user=await get_user(user_id=user_id,db=db)
    if user is None:
        raise cred_error
    return user


        

