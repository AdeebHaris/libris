from fastapi import APIRouter, Depends
from app.schemas.user import UserSignup, UserLogin, UserResponse, UserUpdate
from app.middleware.auth_middleware import get_current_user
from app.controllers import auth_controller
from app.dependencies import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/signup", response_model = UserResponse)
def signup(data: UserSignup, db: Session = Depends(get_db)):
    return auth_controller.signup(data, db)

@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    return auth_controller.login(data, db)

@router.get("/user", response_model=UserResponse)
def get_user(current_user=Depends(get_current_user)):
    return auth_controller.get_user(current_user)

@router.put("/user", response_model=UserResponse)
def update_user(changes: UserUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return auth_controller.update_user(current_user, changes, db)

@router.delete("/user")
def delete_user(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return auth_controller.delete_user(current_user, db)