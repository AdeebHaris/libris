from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repository import book_repository
from app.schemas.book import BookAdd, BookUpdate

def get_all(db: Session, user_id: int):
    return book_repository.get_all_books(db, user_id)

def add(db: Session, data: BookAdd, user_id: int):
    return book_repository.add_book(db, data, user_id)

def update(db: Session, book_id: int, user_id: int, changes: BookUpdate):
    book = book_repository.update_book(db, book_id, user_id, changes)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

def delete(db: Session, book_id: int, user_id: int):
    success = book_repository.delete_book(db, book_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted"}

def delete_all(db: Session, user_id: int):
    count = book_repository.delete_all_books(db, user_id)
    return {"message": f"{count} books deleted"}


def upload_pdf(db: Session, book_id: int, user_id: int, pdf_bytes: bytes, filename: str):
    book = book_repository.save_pdf(db, book_id, user_id, pdf_bytes, filename)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "PDF uploaded successfully", "filename": filename}

def download_pdf(db: Session, book_id: int, user_id: int):
    pdf_bytes, filename = book_repository.get_pdf(db, book_id, user_id)
    if not pdf_bytes:
        raise HTTPException(status_code=404, detail="No PDF found for this book")
    return pdf_bytes, filename

