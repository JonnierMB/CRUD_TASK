from sqlalchemy import Column, ForeignKey, Integer, String, Float
from sqlalchemy.orm import relationship

from db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True,index=True)
    name = Column(String(80), nullable=False, unique=True,index=True)
    tasks = relationship("Task",primaryjoin="User.id == Task.user_id",cascade="all, delete-orphan")
    def __repr__(self):
        return f'This is the class User, id: {self.id}, name: {self.name}, tasks: {self.tasks}'


