from fastapi import APIRouter,Depends,HTTPException
from app.deps import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.schema import Token,UserCreate,UserOut,UserLogin
from typing import List
from app.cruds import get_user_by_email,create_user,get_user,get_users
from app.core.security import get_hash_password,create_token,verfy_password,decod_token

auth_route=APIRouter(prefix='/api/auth',tags=['auth'])

@auth_route.post('/register',response_model=Token)
async def register(user_payload:UserCreate,db:AsyncSession=Depends(get_db)):
    exist_user=await get_user_by_email( email= user_payload.email,db=db)
    if exist_user:
        raise HTTPException(detail='error user is alerdy exist',status_code=400)

    hashed_password=get_hash_password(user_payload.password)
    user=await create_user(usercreate= UserCreate(email=user_payload.email,password=hashed_password),db=db)
    access,refresh= create_token(user_id=user.id)
    return Token(access_token=access,refresh_token=refresh,type_token='bearer')

@auth_route.post('/token',response_model=Token)
async def login(user_payload:UserLogin,db:AsyncSession=Depends(get_db)):
    user=await get_user_by_email(email= user_payload.email,db=db)
    if user is None:
        raise HTTPException(detail='error user not user found by email',status_code=400)


    verfiy=verfy_password(user_payload.password,user.password)

    if not verfiy:
        raise HTTPException(detail='error user no verfiyt',status_code=400)

    access,refresh= create_token(user_id=user.id)
    return Token(access_token=access,refresh_token=refresh,type_token='bearer')


@auth_route.post('/refresh',response_model=Token)
async def refresh_token(refreshs_token_new:str):
    payload=decod_token(refreshs_token_new)
    user_id=payload.get('sub')
    if payload.get('type')!='refresh':
        raise HTTPException(detail='error refresh token',status_code=400)

    user_id=payload.get('sub')
    user=await get_user(user_id=user_id)
    if user is None:
        raise HTTPException(detail='error user no user refresh token',status_code=400)
    access,refresh=await create_token(user_id=user.id)
    return Token(access_token=access,refresh_token=refresh,type_token='bearer')


@auth_route.get('/users',response_model=List[UserOut])
async def get_user(db:AsyncSession=Depends(get_db)):
    users=await get_users(db=db)
    for u in users:
        print(u.email)
    return users