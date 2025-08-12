from sqlalchemy import Column, ForeignKey, Integer, String, Float
from sqlalchemy.orm import relationship

from db import Base

class Task(Base): # Clases en singular
    __tablename__ = "tasks" # Nombres de tablas plural
    #Intentar poner constructor
    id = Column(Integer, primary_key=True,index=True)
    title = Column(String(80), nullable=True, unique=False,index=False)
    subtitle = Column(String(80), nullable=True, unique=False,index=False)
    end_date = Column(String(80), nullable=True, unique=False,index=False)
    content = Column(String(400), nullable=True, unique=False,index=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False) # Hace referencia a la tablename y su id

    def __repr__(self):
        return f'This is the class Task, id: {self.id}, title: {self.title}, subtitle: {self.subtitle}, end_date: {self.end_date}'

#No confundir con el esquema -scheme
