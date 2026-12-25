from fastapi import Depends,HTTPException,APIRouter,Response,status
from app.schema import TodoOut,TodoCreate,TodoUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from app.deps import get_db
from app.cruds import create_todo,update_todo,delete_todo,get_todo,get_todos_for_user
from app.auth import get_current_user
from typing import List
todo_route=APIRouter(prefix='/api/todos',tags=['todos'])
@todo_route.post('/todocreate', response_model=TodoOut)
async def todo_create(todo:TodoCreate,db:AsyncSession=Depends(get_db),current_user=Depends(get_current_user)):
    
    return await create_todo(todocreate=todo,db=db,owner_id=current_user.id)
    
@todo_route.get('/totdo/{id}',response_model=TodoOut)
async def get_todo_by_id(id:int,db:AsyncSession=Depends(get_db),current_user=Depends(get_current_user)):
    todo=await get_todo(id=id,db=db)
    if  todo is None or todo.owner_id!=current_user.id:
        raise HTTPException(detail='error get todo id',status_code=400)
        

    return todo 
@todo_route.get('/todos_user',response_model=List[TodoOut])
async def get_todo_by_userid(db:AsyncSession=Depends(get_db),current_user=Depends(get_current_user)):
    if not current_user:
        raise HTTPException(detail='error get todo userid',status_code=400)

    return await get_todos_for_user(user_id=current_user.id,db=db)
@todo_route.put('/todo/{id}',response_model=TodoOut)
async def update_todo_by_id(todo_update:TodoUpdate,id:int,db:AsyncSession=Depends(get_db),current_user=Depends(get_current_user)):
    todo=await get_todo(id=id,db=db)

    if  todo is None or todo.owner_id!=current_user.id:
        raise HTTPException(detail='error get todo id',status_code=400)
    return await update_todo(todo_id=id,db=db,todoupdate=todo_update)
@todo_route.delete('/todo/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo_by_id(id:int, db:AsyncSession=Depends(get_db), current_user=Depends(get_current_user)):
    todo = await get_todo(id=id, db=db)
    print(todo)
    print('8'*100)

    if todo is None or todo.owner_id != current_user.id:
        raise HTTPException(status_code=400, detail="error get todo id")

    await delete_todo(todo_id=id, db=db)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


