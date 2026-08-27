from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.middleware.auth_middleware import get_current_user
from app.schemas.bookmark import BookmarkCreate, BookmarkUpdate, BookmarkResponse
from app.controllers import bookmark_controller

router = APIRouter()

@router.get("/books/{book_id}/bookmarks", response_model=list[BookmarkResponse])
def get_bookmarks(book_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return bookmark_controller.get_bookmarks(db, book_id, current_user.id)


@router.post("/books/{book_id}/bookmarks", response_model=BookmarkResponse)
def create_bookmark(book_id: int, data: BookmarkCreate, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    return bookmark_controller.add_bookmark(db, book_id, current_user.id, data)


@router.put("/bookmarks/{bookmark_id}",response_model = BookmarkResponse)
def update_bookmark(bookmark_id: int, data: BookmarkUpdate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return bookmark_controller.update_bookmark(db, bookmark_id, current_user.id, data)


@router.delete("/bookmarks/{bookmark_id}")
def delete_bookmark(bookmark_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return bookmark_controller.delete_bookmark(db, bookmark_id, current_user.id)