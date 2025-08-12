from typing import List, Optional

from pydantic import BaseModel

from schemes import task_scheme

class UserBase(BaseModel):
    name: str
    tasks: List[task_scheme.Task] = []

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    
    class Config:
        orm_mode = True