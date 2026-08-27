from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, LargeBinary
from sqlalchemy.orm import relationship
from app.database import Base

class Book(Base):
    __tablename__="books"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"),nullable=False)

    title = Column(String, nullable=False)
    authors = Column(String)
    cover = Column(String)
    year = Column(Integer, nullable=True)
    key = Column(String)
    total_pages = Column(Integer, nullable=True)
    ebook_access = Column(String, nullable=True)
    has_fulltext = Column(Boolean, default=False)
    genre = Column(String, nullable=True)
    notes = Column(String, nullable=True)

    status = Column(String, default="Want to Read")
    rating = Column(Float, default=0)
    pages_read = Column(Integer, default=0)
    date_started = Column(String, nullable=True)
    date_finished = Column(String, nullable=True)
    pdf_data =  Column(LargeBinary, nullable=True)
    pdf_filename= Column(String,nullable=True)
    owner = relationship("User", back_populates="books")
    bookmarks = relationship("Bookmark", back_populates="book", cascade="all, delete-orphan")
    reading_sessions = relationship("ReadingSession", cascade="all, delete-orphan")

