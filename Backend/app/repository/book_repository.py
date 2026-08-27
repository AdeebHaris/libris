from datetime import datetime
from sqlalchemy.orm import Session
from app.models.book import Book
from app.schemas.book import BookAdd, BookUpdate

def get_all_books(db: Session, user_id: int):
    return db.query(Book).filter(Book.user_id == user_id).all()

def get_book_by_id(db:Session, book_id: int, user_id: int):
    return db.query(Book).filter(Book.id == book_id, Book.user_id == user_id).first()

def add_book(db: Session, data: BookAdd, user_id: int):
    book = Book(**data.model_dump(), user_id=user_id)
    book.authors = ",".join(data.authors)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def update_book(db: Session, book_id: int, user_id: int, changes: BookUpdate):
    book = get_book_by_id(db, book_id, user_id)
    if not book:
        return None
    for field, value in changes.model_dump(exclude_none=True).items():
        if field == "authors":
            setattr(book, field, ",".join(value))
        else:
            setattr(book, field, value)
            

    if book.total_pages and book.total_pages > 0:
        today_str = datetime.utcnow().date().isoformat()
        if book.pages_read >= book.total_pages:
            book.status = "Read"
            if not book.date_finished:
                book.date_finished = today_str
        else:

            book.status = "Reading" if book.pages_read > 0 else "Want to Read"
            book.date_finished = None
            if book.pages_read > 0 and not book.date_started:
                book.date_started = today_str
    elif book.status != "Read":
        book.date_finished = None

    db.commit()
    db.refresh(book)
    return book


def delete_book(db: Session, book_id: int, user_id: int):
    book = get_book_by_id(db, book_id, user_id)
    if not book:
        return False
    db.delete(book)
    db.commit()
    return True

def delete_all_books(db: Session, user_id: int) -> int:
    count = db.query(Book).filter(Book.user_id == user_id).delete()
    db.commit()
    return count


def save_pdf(db: Session, book_id: int, user_id: int, pdf_bytes: bytes, filename: str):
    book = get_book_by_id(db, book_id, user_id)
    if not book:
        return None
    book.pdf_data = pdf_bytes
    book.pdf_filename = filename
    db.commit()
    db.refresh(book)
    return book

def get_pdf(db: Session, book_id: int, user_id: int):
    book = get_book_by_id(db, book_id, user_id)
    if not book or not book.pdf_data:
        return None, None
    return book.pdf_data, book.pdf_filename
