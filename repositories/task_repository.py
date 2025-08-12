from sqlalchemy.orm import Session

from models.task import Task
from schemes.task_scheme import TaskCreate
from schemes.task_scheme import Task as TaskScheme
class TaskRepository: #Aquí no heredan
    #Aquí iran las funciones que permitirán realizar la logica de almacenamiento, extracción, actualización, etc de la base de datos
    async def create(db: Session, task: TaskCreate):
        db_task = Task(title=task.title,subtitle=task.subtitle,end_date=task.end_date,content=task.content, user_id = task.user_id)
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task
    
    def fetch_by_id(db: Session,_id:int):
        return db.query(Task).filter(Task.id == _id).first()
    
    def fetch_by_title(db: Session,title:str):
        return db.query(Task).filter(Task.title == title).first()
    
    def fetch_all(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Task).offset(skip).limit(limit).all()
    
    async def delete(db: Session,_id:int):
        db_task= db.query(Task).filter_by(id=_id).first()
        db.delete(db_task)
        db.commit()
    
    async def update(db: Session,task_data):
        updated_task  = db.merge(task_data)
        db.commit()
        return updated_task