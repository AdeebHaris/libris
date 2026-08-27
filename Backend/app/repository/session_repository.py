from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.reading_session import ReadingSession
from app.schemas.reading_session import ReadingSessionCreate

def add_reading_session(db: Session, data: ReadingSessionCreate, user_id: int):
    session = ReadingSession(
        user_id=user_id,
        book_id=data.book_id,
        date=data.date,
        duration_seconds=data.duration_seconds
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    return session

def get_daily_reading_stats(db: Session, user_id: int):
    results = db.query(
        ReadingSession.date,
        func.sum(ReadingSession.duration_seconds).label("total_seconds")
    ).filter(
        ReadingSession.user_id == user_id
    ).group_by(
        ReadingSession.date
    ).all()
    
    return {row.date: row.total_seconds for row in results}
