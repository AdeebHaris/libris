from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key = True, index = True)
    name = Column(String, unique=True, index=True)
    email = Column(String, unique=True)
    hashed_password=Column(String)
    yearly_goal = Column(Integer, nullable=True)

    books = relationship("Book", back_populates="owner", cascade="all, delete-orphan")
    reading_sessions = relationship("ReadingSession", cascade="all, delete-orphan")