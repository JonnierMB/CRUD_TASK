
from typing import Optional

from pydantic import BaseModel

class TaskBase(BaseModel): # Pydantic permite hacer validaciones, es quema base de las tareas - Es la forma en que recibe o entrega los datos
    title: Optional[str] = None
    subtitle: Optional[str] = None
    end_date: Optional[str] = None
    content: Optional[str] = None
    user_id: int
    #Plantilla base

class TaskCreate(TaskBase): # Para crear Tareas
    pass

class Task(TaskBase): # Se utiliza normalmente para actualizar
    id: int

    class Config:
        orm_mode = True # Hace algo interno
