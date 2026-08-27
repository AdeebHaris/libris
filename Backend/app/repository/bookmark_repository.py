from datetime import datetime
from sqlalchemy.orm import Session
from app.models.bookmark import Bookmark
from app.schemas.bookmark import BookmarkCreate, BookmarkUpdate

def get_bookmarks_by_book(db: Session, book_id: int, user_id: int):
    return db.query(Bookmark).filter(
        Bookmark.book_id == book_id,
        Bookmark.user_id == user_id
    ).order_by(Bookmark.page_number.asc()).all()

def get_bookmark_by_id(db: Session, bookmark_id: int, user_id: int):
    return db.query(Bookmark).filter(
        Bookmark.id == bookmark_id,
        Bookmark.user_id == user_id
    ).first()

def create_bookmark(db: Session, book_id: int, user_id: int, data: BookmarkCreate):
    created_at = datetime.utcnow().isoformat()
    bookmark = Bookmark(
        book_id = book_id,
        user_id = user_id,
        page_number = data.page_number,
        note = data.note,
        snippet = data.snippet,
        created_at = created_at
    )
    db.add(bookmark)
    db.commit()
    db.refresh(bookmark)
    return bookmark

def update_bookmark(db: Session, bookmark_id: int, user_id: int, changes: BookmarkUpdate):
    bookmark = get_bookmark_by_id(db, bookmark_id, user_id)
    if not bookmark:
        return None
    if changes.note is not None:
        bookmark.note = changes.note
    db.commit()
    db.refresh(bookmark)
    return bookmark
    
def delete_bookmark(db: Session, bookmark_id: int, user_id: int)-> bool:
    bookmark = get_bookmark_by_id(db, bookmark_id, user_id)
    if not bookmark:
        return False
    db.delete(bookmark)
    db.commit()
    return True


def get_bookmark_by_book_page(db: Session, book_id: int, user_id: int, page_number: int):
    return db.query(Bookmark).filter(
        Bookmark.book_id == book_id,
        Bookmark.user_id == user_id,
        Bookmark.page_number == page_number
    ).first()
