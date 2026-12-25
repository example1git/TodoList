from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException,status
from sqlalchemy import select,update,delete 
from app import schema
from app.model import User,Todo 
 
from app.core.security import get_hash_password 


async def get_user_by_email(email:str,db:AsyncSession):
    stmt= await db.execute(select(User).where(User.email==email))
    user=stmt.scalar_one_or_none()
    return  user
async def create_user(usercreate:schema.UserCreate,db:AsyncSession):

    user=User(email=usercreate.email,password=usercreate.password)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return  user
async def get_user(user_id:int,db:AsyncSession)->User:
    stmt= await db.execute(select(User).where(User.id==user_id))
    user=stmt.scalar_one_or_none()
    return  user
async def get_users(db:AsyncSession):
    stmt= await db.execute(select(User))
    users=stmt.scalars().all()
    return  users
async def create_todo(todocreate:schema.TodoCreate,db:AsyncSession,owner_id:int):

    todo=Todo(title=todocreate.title,desc=todocreate.desc,owner_id=owner_id)
    db.add(todo)
    await db.commit()
    await db.refresh(todo)
    return  todo
async def get_todo(id:int,db:AsyncSession):
    stmt= await db.execute(select(Todo).where(Todo.id==id))
    return  stmt.scalar_one_or_none()
async def get_todos_for_user(user_id:int,db:AsyncSession):
    stmt= await db.execute(select(Todo).where(Todo.owner_id==user_id))
    todos=stmt.scalars().all()
    return  todos

async def  update_todo(todoupdate:schema.TodoUpdate,todo_id:int,db:AsyncSession):
    stmt= await db.execute(select(Todo).where(Todo.id==todo_id))
    todo=stmt.scalar_one_or_none()
    if todo is None:
        raise HTTPException(detail='no todo found',status_code=400)
    if todoupdate.title is not None:
        todo.title=todoupdate.title
    if todoupdate.desc is not None:
        todo.desc=todoupdate.desc
    if todoupdate.is_completed is not None:
        todo.is_completed=todoupdate.is_completed
    
    await db.execute(update(Todo).where(Todo.id==todo_id).values(title=todo.title,desc=todo.desc,is_completed=todo.is_completed))
    await db.commit()
    return  todo

async def delete_todo(todo_id:int,db:AsyncSession):
    await db.execute(delete(Todo).where(Todo.id==todo_id))
    await db.commit()  
    return  