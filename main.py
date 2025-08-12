
import uvicorn
from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import JSONResponse
from schemes import task_scheme, user_scheme
from repositories.task_repository import TaskRepository
from repositories. user_repository import UserRepository
from db import get_db, engine, Base
from sqlalchemy.orm import Session
from typing import List,Optional
from fastapi.encoders import jsonable_encoder

app = FastAPI()

@app.get("/")
def bienvenida():
 return {"message": "Bienvenidos al Blog para hacer operaciones Crud con FastAPI"}

Base.metadata.create_all(bind=engine)

@app.get('/task', tags=["Task"],response_model=List[task_scheme.Task])
def get_all_items(title: Optional[str] = None,db: Session = Depends(get_db)):
    """
    Get all the task stored in database
    """
    if title:
        tasks =[]
        db_task = TaskRepository.fetch_by_title(db,title)
        tasks.append(db_task)
        return tasks
    else:
        return TaskRepository.fetch_all(db)

@app.get('/task/{task_id}', tags=["Task"],response_model=task_scheme.Task)
def get_item(task_id: int,db: Session = Depends(get_db)):
    """
    Get the task with the given ID provided by User stored in database
    """
    db_task = TaskRepository.fetch_by_id(db,task_id)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found with the given ID")
    return db_task

@app.post('/task', tags=["Task"],response_model=task_scheme.Task,status_code=201)
async def create_task(task_request: task_scheme.TaskCreate, db: Session = Depends(get_db)):
    """
    Create an task and store it in the database
    """
    
    db_task = TaskRepository.fetch_by_title(db, title=task_request.title)
    if db_task:
        raise HTTPException(status_code=400, detail="task already exists!")

    return await TaskRepository.create(db=db, task=task_request)

@app.delete('/task/{task_id}', tags=["Task"])
async def delete_task(task_id: int,db: Session = Depends(get_db)):
    """
    Delete the task with the given ID provided by User stored in database
    """
    db_task = TaskRepository.fetch_by_id(db,task_id)
    if db_task is None:
        raise HTTPException(status_code=404, detail="task not found with the given ID")
    await TaskRepository.delete(db,task_id)
    return "task deleted successfully!"

@app.put('/task/{task_id}', tags=["Task"],response_model=task_scheme.Task)
async def update_task(task_id: int,task_request: task_scheme.Task, db: Session = Depends(get_db)):
    """
    Update an Task stored in the database
    """
    db_task = TaskRepository.fetch_by_id(db, task_id)
    if db_task:
        update_task_encoded = jsonable_encoder(task_request)
        db_task.title = update_task_encoded['title']
        db_task.subtitle = update_task_encoded['subtitle']
        db_task.end_date = update_task_encoded['end_date']
        db_task.user_id = update_task_encoded['user_id']
        return await TaskRepository.update(db=db, task_data=db_task)
    else:
        raise HTTPException(status_code=400, detail="Task not found with the given ID")

@app.get('/user', tags=["User"],response_model=List[user_scheme.User])
def get_all_user(name: Optional[str] = None,db: Session = Depends(get_db)):
    """
    Get all the users stored in database
    """
    if name:
        users =[]
        db_store = UserRepository.fetch_by_name(db,name)
        print(db_store)
        users.append(db_store)
        return users
    else:
        return UserRepository.fetch_all(db)
    
@app.get('/user/{user_id}', tags=["User"],response_model=user_scheme.User)
def get_user(user_id: int,db: Session = Depends(get_db)):
    """
    Get the user with the given ID provided by User stored in database
    """
    db_user = UserRepository.fetch_by_id(db,user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="user not found with the given ID")
    return db_user    

@app.post('/user', tags=["User"],response_model=user_scheme.User,status_code=201)
async def create_user(user_request: user_scheme.UserCreate, db: Session = Depends(get_db)):
    """
    Create an user and store it in the database
    """
    
    db_user = UserRepository.fetch_by_name(db, name=user_request.name)
    if db_user:
        raise HTTPException(status_code=400, detail="User already exists!")

    return await UserRepository.create(db=db, user=user_request)

@app.delete('/user/{user_id}', tags=["User"])
async def delete_user(user_id: int,db: Session = Depends(get_db)):
    """
    Delete the User with the given ID provided by User stored in database
    """
    db_store = UserRepository.fetch_by_id(db,user_id)
    if db_store is None:
        raise HTTPException(status_code=404, detail="Store not found with the given ID")
    await UserRepository.delete(db,user_id)
    return "Store deleted successfully!"



