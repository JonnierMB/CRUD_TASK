from sqlalchemy.orm import Session

from models.user import User
from schemes.user_scheme import UserCreate

class UserRepository:
    async def create(db: Session, user: UserCreate):
        db_user = User(name=user.name)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    
    def fetch_by_id(db: Session,_id:int):
        return db.query(User).filter(User.id == _id).first()
    
    def fetch_by_name(db: Session,name):
        return db.query(User).filter(User.name == name).first()

    def fetch_all(db: Session, skip: int = 0, limit: int = 100):
        return db.query(User).offset(skip).limit(limit).all()
    
    async def delete(db: Session,user_id):
        db_user= db.query(User).filter_by(id=user_id).first()
        db.delete(db_user)
        db.commit()
     
    async def update(db: Session,user_data):
        updated_user = db.merge(user_data)
        db.commit()
        return updated_user    