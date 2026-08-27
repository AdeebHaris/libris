from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repository import session_repository, book_repository
from app.schemas.reading_session import ReadingSessionCreate

def log_session(db: Session, data: ReadingSessionCreate, user_id: int):
    book = book_repository.get_book_by_id(db, data.book_id, user_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found in library")
        
    return session_repository.add_reading_session(db, data, user_id)

def get_stats(db: Session, user_id: int):
    return session_repository.get_daily_reading_stats(db, user_id)
