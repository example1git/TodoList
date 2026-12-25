from fastapi import FastAPI,APIRouter
from app.router import auth,todo

app=FastAPI()

rout=APIRouter()

@rout.get('/')
def message():
    return 'heloo world'

app.include_router(rout)
app.include_router(auth.auth_route)
app.include_router(todo.todo_route)

