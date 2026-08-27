from sqlalchemy import Column, Integer, String, ForeignKey;
from sqlalchemy.orm import relationship
from app.database import Base

class Bookmark(Base):
    __tablename__="bookmarks"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    page_number = Column(Integer, nullable=False)
    note = Column(String, nullable=True)
    snippet = Column(String, nullable=True)
    created_at = Column(String, nullable=True)

    user = relationship("User")
    book = relationship("Book", back_populates="bookmarks")