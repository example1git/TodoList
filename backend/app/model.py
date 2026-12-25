from app.db.base import Base
from sqlalchemy import Column,String,Integer,ForeignKey,Boolean,DateTime,func
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__='users'
    id=Column(Integer,index=True,primary_key=True)
    email=Column(String,index=True,nullable=False,unique=True)
    password=Column(String,nullable=False)
    is_active=Column(Boolean,default=True)
    create_at=Column(DateTime(timezone=True),server_default=func.now())
    todoes=relationship('Todo',back_populates='owner',cascade='all,delete')
class Todo(Base):
    __tablename__='todos'

    id=Column(Integer,index=True,primary_key=True)
    title=Column(String,nullable=False,unique=True)
    desc=Column(String)

    is_completed=Column(Boolean,default=False)

    create_at=Column(DateTime(timezone=True),server_default=func.now())
    owner_id=Column(Integer,ForeignKey('users.id'))
    owner=relationship('User',back_populates='todoes')