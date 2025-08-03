from sqlalchemy.orm import Session
from app.domain.user.user_schema import UserCreate
from app.model import User

def create_user(db: Session, user_create: UserCreate):
    db_user = User(username=user_create.username, password=user_create.password1, email=user_create.email)
    db.add(db_user)
    db.commit()

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()
