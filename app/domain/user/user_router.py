from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from app.database import get_db
from app.domain.user import user_crud, user_schema

router = APIRouter()

@router.post("/회원가입")
def user_create(user: user_schema.UserCreate, db: Session = Depends(get_db)):
    user_crud.create_user(db=db, user_create= user)

@router.post("/로그인")
def user_login(request : Request, user_login : user_schema.UserLogin, db : Session = Depends(get_db)) :
    user = user_crud.get_user_by_username(db, user_login.username)
    if not user or user.password != user_login.password :
        return { "message" : "로그인 못하셨어용ㅎ" }
    
    request.session["user_name"] = user.username
    return { "message": f"{user.username} 로그인 되심ㅋ" }

@router.get("/로그아웃")
def logout(request: Request):
    request.session.clear()
    return {"message": "로그아웃 되심ㅋ"}

@router.get("/me")
def get_current_user(request: Request, db: Session = Depends(get_db)):
    user_name = request.session.get("user_name")
    if not user_name:
        return {"message": "로그인되어 있지 않습니다."}

    user = user_crud.get_user_by_username(db, user_name)
    return {"id": user.id, "username": user.username}