from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.reading_session import ReadingSessionCreate, ReadingSessionResponse
from app.controllers import session_controller
from app.dependencies import get_db
from app.middleware.auth_middleware import get_current_user

router = APIRouter()

@router.post("/", response_model=ReadingSessionResponse)
def log_session(
    data: ReadingSessionCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return session_controller.log_session(db, data, current_user.id)

@router.get("/stats", response_model=dict[str, int])
def get_stats(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return session_controller.get_stats(db, current_user.id)
