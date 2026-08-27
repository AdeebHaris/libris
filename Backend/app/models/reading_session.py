from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class ReadingSession(Base):
    __tablename__ = "reading_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    date = Column(String, nullable=False, index=True) 
    duration_seconds = Column(Integer, nullable=False)
