from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repository import bookmark_repository, book_repository
from app.schemas.bookmark import BookmarkCreate, BookmarkUpdate

def get_bookmarks(db: Session, book_id: int, user_id: int):
    book = book_repository.get_book_by_id(db, book_id, user_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return bookmark_repository.get_bookmarks_by_book(db, book_id, user_id)

def add_bookmark(db: Session, book_id: int, user_id: int, data: BookmarkCreate):
    book = book_repository.get_book_by_id(db, book_id, user_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    existing = bookmark_repository.get_bookmark_by_book_page(db, book_id, user_id, data.page_number)
    if existing:
        raise HTTPException(status_code=400, detail="Bookmark already exists")
    return bookmark_repository.create_bookmark(db, book_id, user_id, data)

def update_bookmark(db: Session, bookmark_id: int, user_id: int, data: BookmarkUpdate):
    bookmark = bookmark_repository.update_bookmark(db, bookmark_id, user_id, data)
    if not bookmark:
        raise HTTPException(status_code=404, detail="Bookmark not found")
    return bookmark

def delete_bookmark(db: Session, bookmark_id: int, user_id: int):
    success = bookmark_repository.delete_bookmark(db, bookmark_id, user_id)
    if not success:
        raise HTTPException(status_code=404,detail="Bookmark not found")
    return {"message": "Bookmark deleted successfully"}